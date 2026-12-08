<?php
// Školní parťák / Portál školáka – účty rodin (rodič: e-mail + heslo, dítě: PIN), pozvánky, záloha dat dítěte.
// PHP verze pro SiteGround (dřív api/auth.js na Vercelu s Upstash). Stejné akce i odpovědi.
declare(strict_types=1);
require __DIR__ . '/_lib.php';
json_head();

const SESSION_TTL = 31536000; // přihlášení na zařízení vydrží rok
const ALPH = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';

function invite_code(): string { $b = random_bytes(8); $s = ''; for ($i = 0; $i < 8; $i++) $s .= ALPH[ord($b[$i]) % strlen(ALPH)]; return substr($s, 0, 4) . '-' . substr($s, 4); }
function jdec($s) { if (!is_string($s)) return null; $d = json_decode($s, true); return $d; }
// pokrok dítěte: XP zvířátka + počet pokusů v testech (obojí jen roste)
function progress(array $d): int {
  $x = 0; $P = jdec($d['skolni-partak.pet.v1'] ?? null); if (is_array($P)) $x += (int)($P['xp'] ?? 0);
  $L = jdec($d['skolni-partak.learn.v1'] ?? null);
  if (is_array($L)) foreach ($L as $k => $r) if (is_array($r)) $x += (int)($r['attempts'] ?? 0) * 5 + ($k === '_daily' ? count($r) : 0) * 5;
  return $x;
}
function pub_child(array $c): array {
  return ['id' => $c['id'], 'name' => $c['name'] ?? '', 'gender' => $c['gender'] ?? 'm', 'grade' => $c['grade'] ?? 3, 'hasPin' => !empty($c['pin']), 'color' => $c['color'] ?? 0, 'dataAt' => $c['dataAt'] ?? 0, 'forceAt' => $c['forceAt'] ?? 0];
}
function summary(array $d): array {
  $o = [];
  $P = jdec($d['skolni-partak.pet.v1'] ?? null); if (is_array($P)) { $o['pet'] = $P['name'] ?? ''; $o['xp'] = $P['xp'] ?? 0; $o['coins'] = $P['coins'] ?? 0; $o['items'] = count($P['owned'] ?? []); }
  $L = jdec($d['skolni-partak.learn.v1'] ?? null); if (is_array($L)) { $t = 0; foreach ($L as $r) if (is_array($r) && !empty($r['attempts'])) $t += (int)$r['attempts']; $o['tests'] = $t; }
  $C = jdec($d['skolni-partak.cfg.v1'] ?? null); if (is_array($C)) $o['child'] = $C['child'] ?? '';
  return $o;
}
function session_of($token): ?array {
  if (!is_string($token) || !preg_match('/^[a-f0-9]{48}$/', $token)) return null;
  $s = getJ('ss:' . $token); if (!$s) return null;
  $p = getJ('pa:' . $s['pid']); if (!$p || !empty($p['blocked'])) return null;
  if (empty($p['seen']) || now_ms() - $p['seen'] > 3600000) { $p['seen'] = now_ms(); setJ('pa:' . $p['id'], $p); }
  return $p;
}
function kill_sessions(string $pid): int { $ts = set_members('pss:' . $pid); foreach ($ts as $t) kv_del('ss:' . $t); set_del('pss:' . $pid); return count($ts); }
function children(array $p): array { $out = []; foreach ($p['kids'] ?? [] as $id) { $c = getJ('ch:' . $id); if ($c) $out[] = $c; } return $out; }
function new_session(array $p, string $how = 'login'): string {
  $t = rnd(24); setJ('ss:' . $t, ['pid' => $p['id'], 'at' => now_ms()], SESSION_TTL); set_add('pss:' . $p['id'], $t);
  $ua = (string)($_SERVER['HTTP_USER_AGENT'] ?? '');
  $dev = preg_match('/iPad/', $ua) ? 'iPad' : (preg_match('/iPhone/', $ua) ? 'iPhone' : (preg_match('/Android/', $ua) ? 'Android' : (preg_match('/Macintosh/', $ua) ? 'Mac' : (preg_match('/Windows/', $ua) ? 'Windows' : 'jiné'))));
  list_push('pl:' . $p['id'], ['at' => now_ms(), 'ip' => client_ip(), 'dev' => $dev, 'how' => $how], 20); return $t;
}
function me(array $p): array { return ['parent' => ['id' => $p['id'], 'email' => $p['email'], 'name' => $p['name'] ?? '', 'admin' => !empty($p['admin'])], 'kids' => array_map('pub_child', children($p))]; }
function owns(array $p, $id): bool { return is_string($id) && in_array($id, $p['kids'] ?? [], true); }

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') send(405, ['error' => 'method']);
try { db(); } catch (Throwable $e) { send(503, ['error' => 'nostore']); }
$ip = client_ip();
try {
  $b = read_body(12000000); $a = (string)($b['a'] ?? '');
  if ($a === 'status') send(200, ['bootstrap' => set_card('parents') === 0]);

  // ===== přesun dat z Upstash (jen do prázdné databáze) =====
  if ($a === 'import') {
    $over = set_card('parents') !== 0; // neprázdná databáze: jen správce, data se přepíšou (dorovnání po přesunu)
    if ($over) { $adm = session_of($b['token'] ?? null); if (!$adm || empty($adm['admin'])) send(403, ['error' => 'Databáze už obsahuje účty – nahrát export může jen přihlášený správce.']); }
    if (limited('imp:' . $ip, 10, 3600)) send(429, ['error' => 'Příliš mnoho pokusů.']);
    $keys = $b['dump']['keys'] ?? null; if (!is_array($keys) || !$keys) send(400, ['error' => 'Soubor neobsahuje data.']);
    $n = 0; $pdo = db(); $pdo->beginTransaction();
    try {
      foreach ($keys as $it) {
        $k = (string)($it['k'] ?? ''); $t = $it['t'] ?? ''; if ($k === '' || strlen($k) > 190) continue;
        if (preg_match('/^(rl|ss|pss):/', $k)) continue; // počítadla a přihlášení se nepřenáší
        $ttl = isset($it['ttl']) && (int)$it['ttl'] > 0 ? (int)$it['ttl'] : null;
        if ($t === 'string') kv_set($k, (string)$it['v'], $ttl);
        elseif ($t === 'set') foreach ((array)$it['v'] as $m) set_add($k, (string)$m);
        elseif ($t === 'list') { if ($over) list_del($k); foreach (array_reverse((array)$it['v']) as $v) { $d = json_decode((string)$v, true); if ($d !== null) list_push($k, $d, 50); } }
        else continue;
        $n++;
      }
      $pdo->commit();
    } catch (Throwable $e) { $pdo->rollBack(); throw $e; }
    send(200, ['ok' => true, 'keys' => $n, 'families' => set_card('parents')]);
  }

  if ($a === 'register') {
    if (limited('reg:' . $ip, 10, 3600)) send(429, ['error' => 'Příliš mnoho pokusů, zkus to za hodinu.']);
    $email = mb_strtolower(clean($b['email'] ?? '', 120)); $pw = (string)($b['pass'] ?? ''); $name = clean($b['name'] ?? '', 60);
    if (!preg_match('/^[^@\s]+@[^@\s]+\.[^@\s]+$/u', $email)) send(400, ['error' => 'Zkontroluj e-mail.']);
    if (mb_strlen($pw) < 8) send(400, ['error' => 'Heslo musí mít aspoň 8 znaků.']);
    if (kv_get('em:' . $email) !== null) send(409, ['error' => 'Tenhle e-mail už má účet – přihlas se.']);
    $first = set_card('parents') === 0; $inv = null;
    if (!$first) {
      $code = preg_replace('/^(.{4})(.{4})$/', '$1-$2', preg_replace('/[^A-Z0-9]/', '', strtoupper(clean($b['invite'] ?? '', 20))));
      $inv = getJ('inv:' . $code);
      if (!$inv || ($inv['used'] ?? 0) >= ($inv['max'] ?? 0)) send(403, ['error' => 'Pozvánkový kód neplatí nebo už byl použitý.']);
      $inv['used'] = ($inv['used'] ?? 0) + 1; $inv['by'] = array_merge($inv['by'] ?? [], [$email]); setJ('inv:' . $code, $inv);
    }
    $salt = rnd(16);
    $p = ['id' => rnd(8), 'email' => $email, 'name' => $name, 'salt' => $salt, 'pw' => hash_pw($pw, $salt), 'kids' => [], 'admin' => $first, 'at' => now_ms(), 'inv' => $inv ? $inv['code'] : null];
    setJ('pa:' . $p['id'], $p); kv_set('em:' . $email, $p['id']); set_add('parents', $p['id']);
    send(200, ['token' => new_session($p, 'registrace')] + me($p));
  }

  if ($a === 'login') {
    $email = mb_strtolower(clean($b['email'] ?? '', 120));
    if (limited('login:' . $ip, 20, 900) || limited('loginE:' . $email, 10, 900)) send(429, ['error' => 'Příliš mnoho pokusů, zkus to za 15 minut.']);
    $pid = kv_get('em:' . $email); $p = $pid ? getJ('pa:' . $pid) : null;
    if (!$p || !same(hash_pw((string)($b['pass'] ?? ''), $p['salt']), $p['pw'])) send(401, ['error' => 'Špatný e-mail nebo heslo.']);
    if (!empty($p['blocked'])) send(403, ['error' => 'Účet je zablokovaný. Ozvi se správci.']);
    send(200, ['token' => new_session($p)] + me($p));
  }

  // vše dál potřebuje přihlášení rodiny
  $p = session_of($b['token'] ?? null);
  if (!$p) send(401, ['error' => 'Přihlášení vypršelo – přihlas se znovu.']);

  if ($a === 'me') send(200, me($p));
  if ($a === 'logout') { kv_del('ss:' . $b['token']); set_rem('pss:' . $p['id'], (string)$b['token']); send(200, ['ok' => true]); }
  if ($a === 'chpw') {
    if (!same(hash_pw((string)($b['old'] ?? ''), $p['salt']), $p['pw'])) send(401, ['error' => 'Současné heslo nesedí.']);
    if (mb_strlen((string)($b['pass'] ?? '')) < 8) send(400, ['error' => 'Nové heslo musí mít aspoň 8 znaků.']);
    $p['salt'] = rnd(16); $p['pw'] = hash_pw((string)$b['pass'], $p['salt']); setJ('pa:' . $p['id'], $p); send(200, ['ok' => true]);
  }
  if ($a === 'checkPw') { if (limited('pw:' . $p['id'], 10, 900)) send(429, ['error' => 'Příliš mnoho pokusů.']); same(hash_pw((string)($b['pass'] ?? ''), $p['salt']), $p['pw']) ? send(200, ['ok' => true]) : send(401, ['error' => 'Špatné heslo.']); }

  if ($a === 'addChild' || $a === 'updChild') {
    if ($a === 'addChild') { if (count($p['kids'] ?? []) >= 8) send(400, ['error' => 'Maximálně 8 dětí na rodinu.']); $c = ['id' => rnd(8), 'pid' => $p['id'], 'at' => now_ms()]; }
    else { if (!owns($p, $b['id'] ?? null)) send(404, ['error' => 'Dítě nenalezeno.']); $c = getJ('ch:' . $b['id']); if (!$c) send(404, ['error' => 'Dítě nenalezeno.']); }
    if (array_key_exists('name', $b) && $b['name'] !== null) { $c['name'] = clean($b['name'], 40); if ($c['name'] === '') send(400, ['error' => 'Napiš jméno.']); }
    if (isset($b['gender'])) $c['gender'] = $b['gender'] === 'f' ? 'f' : 'm';
    if (isset($b['grade'])) { $g = (int)$b['grade']; $c['grade'] = $g >= 1 && $g <= 9 ? $g : 3; }
    if (isset($b['color'])) $c['color'] = ((int)$b['color']) % 8;
    if (isset($b['pin'])) { $pin = (string)$b['pin']; if ($pin !== '' && !preg_match('/^\d{4}$/', $pin)) send(400, ['error' => 'PIN musí mít 4 číslice.']); if ($pin !== '') { $c['pinSalt'] = rnd(8); $c['pin'] = hash_pw($pin, $c['pinSalt'] . $c['id']); } else { unset($c['pin']); } }
    setJ('ch:' . $c['id'], $c);
    if ($a === 'addChild') { $p['kids'] = array_merge($p['kids'] ?? [], [$c['id']]); setJ('pa:' . $p['id'], $p); }
    send(200, ['child' => pub_child($c)] + me($p));
  }
  if ($a === 'delChild') {
    if (!owns($p, $b['id'] ?? null)) send(404, ['error' => 'Dítě nenalezeno.']);
    $p['kids'] = array_values(array_filter($p['kids'], fn($x) => $x !== $b['id'])); setJ('pa:' . $p['id'], $p); kv_del('ch:' . $b['id']); kv_del('cd:' . $b['id']);
    send(200, me($p));
  }
  if ($a === 'pin') {
    if (!owns($p, $b['id'] ?? null)) send(404, ['error' => 'Dítě nenalezeno.']);
    if (limited('pin:' . $b['id'], 8, 600)) send(429, ['error' => 'Moc pokusů. Počkej 10 minut nebo zavolej rodiče.']);
    $c = getJ('ch:' . $b['id']); if (!$c || empty($c['pin'])) send(200, ['ok' => true]);
    same(hash_pw((string)($b['pin'] ?? ''), $c['pinSalt'] . $c['id']), $c['pin']) ? send(200, ['ok' => true]) : send(401, ['error' => 'Špatný PIN.']);
  }
  if ($a === 'save') {
    if (!owns($p, $b['id'] ?? null)) send(404, ['error' => 'Dítě nenalezeno.']);
    if (!isset($b['data']) || !is_array($b['data'])) send(400, ['error' => 'data']);
    $dev = clean($b['dev'] ?? '', 40);
    // ochrana: jiné zařízení s menším pokrokem nesmí přepsat data s větším pokrokem
    if (empty($b['force'])) { $old = getJ('cd:' . $b['id']); if ($old && !empty($old['data']) && ($old['dev'] ?? '') !== $dev && progress($b['data']) < progress($old['data'])) send(409, ['error' => 'older', 'at' => $old['at']]); }
    if (strlen(json_encode($b['data'], JSON_UNESCAPED_UNICODE)) > 950000) send(413, ['error' => 'Data jsou moc velká.']);
    $at = now_ms(); setJ('cd:' . $b['id'], ['at' => $at, 'dev' => $dev, 'data' => $b['data']]);
    $last = list_range('cdh:' . $b['id'], 1)[0] ?? null; if (!$last || $at - $last['at'] > 3 * 3600000) list_push('cdh:' . $b['id'], ['at' => $at, 'dev' => $dev, 'data' => $b['data']], 12);
    $c = getJ('ch:' . $b['id']); if ($c) { $c['dataAt'] = $at; setJ('ch:' . $b['id'], $c); }
    send(200, ['ok' => true, 'at' => $at]);
  }
  if ($a === 'load') {
    if (!owns($p, $b['id'] ?? null)) send(404, ['error' => 'Dítě nenalezeno.']);
    send(200, getJ('cd:' . $b['id']) ?: ['at' => 0, 'data' => null]);
  }

  // správce: najít zálohy „Rodič v telefonu“ (pro obnovu ztracených dat dítěte)
  if ($a === 'snaps') {
    if (empty($p['admin'])) send(403, ['error' => 'Jen pro správce.']);
    $out = [];
    foreach (array_slice(kv_keys('pp:snap:', 500), 0, 60) as $k) { $v = getJ($k); if (!$v) continue; $out[] = ['k' => substr($k, 8), 'at' => $v['srvAt'] ?? ($v['at'] ?? 0), 'child' => $v['child'] ?? '', 'pet' => $v['pet'] ?? null, 'tests' => count($v['recent'] ?? [])]; }
    usort($out, fn($x, $y) => $y['at'] <=> $x['at']);
    send(200, ['snaps' => $out]);
  }
  // ===== správa uživatelů (jen správce) =====
  if (strpos($a, 'adm_') === 0) {
    if (empty($p['admin'])) send(403, ['error' => 'Jen pro správce.']);
    $target = !empty($b['pid']) && is_string($b['pid']) ? getJ('pa:' . $b['pid']) : null;
    if ($a === 'adm_list') {
      $out = [];
      foreach (set_members('parents') as $id) {
        $q = getJ('pa:' . $id); if (!$q) continue; $kids = [];
        foreach (children($q) as $c) $kids[] = pub_child($c) + ['hist' => list_len('cdh:' . $c['id'])];
        $lg = list_range('pl:' . $id, 1)[0] ?? null;
        $out[] = ['id' => $id, 'email' => $q['email'], 'name' => $q['name'] ?? '', 'at' => $q['at'] ?? 0, 'admin' => !empty($q['admin']), 'blocked' => !empty($q['blocked']), 'seen' => $q['seen'] ?? 0, 'lastLogin' => $lg ? $lg['at'] : 0, 'inv' => $q['inv'] ?? null, 'sessions' => set_card('pss:' . $id), 'kids' => $kids];
      }
      usort($out, fn($x, $y) => (($y['seen'] ?: $y['at']) <=> ($x['seen'] ?: $x['at'])));
      send(200, ['families' => $out, 'me' => $p['id']]);
    }
    if ($a === 'adm_logins') { if (!$target) send(404, ['error' => 'Účet nenalezen.']); send(200, ['logins' => list_range('pl:' . $target['id'], 20)]); }
    if ($a === 'adm_setpw') { if (!$target) send(404, ['error' => 'Účet nenalezen.']); if (mb_strlen((string)($b['pass'] ?? '')) < 8) send(400, ['error' => 'Heslo musí mít aspoň 8 znaků.']);
      $target['salt'] = rnd(16); $target['pw'] = hash_pw((string)$b['pass'], $target['salt']); setJ('pa:' . $target['id'], $target); send(200, ['ok' => true, 'killed' => kill_sessions($target['id'])]); }
    if ($a === 'adm_block') { if (!$target) send(404, ['error' => 'Účet nenalezen.']); if ($target['id'] === $p['id']) send(400, ['error' => 'Sebe zablokovat nejde.']);
      $target['blocked'] = !empty($b['blocked']); setJ('pa:' . $target['id'], $target); if ($target['blocked']) kill_sessions($target['id']); send(200, ['ok' => true]); }
    if ($a === 'adm_kill') { if (!$target) send(404, ['error' => 'Účet nenalezen.']); send(200, ['ok' => true, 'killed' => kill_sessions($target['id'])]); }
    if ($a === 'adm_del') { if (!$target) send(404, ['error' => 'Účet nenalezen.']); if ($target['id'] === $p['id']) send(400, ['error' => 'Sebe smazat nejde.']);
      foreach ($target['kids'] ?? [] as $id) { kv_del('ch:' . $id); kv_del('cd:' . $id); list_del('cdh:' . $id); }
      kill_sessions($target['id']); kv_del('pa:' . $target['id']); kv_del('em:' . $target['email']); list_del('pl:' . $target['id']); set_rem('parents', $target['id']); send(200, ['ok' => true]); }
    if ($a === 'adm_hist') { $cid = (string)($b['cid'] ?? ''); $c = getJ('ch:' . $cid); if (!$c) send(404, ['error' => 'Dítě nenalezeno.']);
      $cur = getJ('cd:' . $cid); $hist = list_range('cdh:' . $cid, 12); $h2 = []; foreach ($hist as $i => $h) $h2[] = ['i' => $i, 'at' => $h['at'], 'dev' => $h['dev'] ?? ''] + summary($h['data'] ?? []);
      send(200, ['child' => pub_child($c), 'current' => ($cur && !empty($cur['data'])) ? ['at' => $cur['at'], 'dev' => $cur['dev'] ?? ''] + summary($cur['data']) : null, 'hist' => $h2]); }
    if ($a === 'adm_restore') { $cid = (string)($b['cid'] ?? ''); $c = getJ('ch:' . $cid); if (!$c) send(404, ['error' => 'Dítě nenalezeno.']);
      $h = list_range('cdh:' . $cid, 12)[(int)($b['i'] ?? -1)] ?? null; if (!$h) send(404, ['error' => 'Záloha nenalezena.']);
      $cur = getJ('cd:' . $cid); if ($cur && !empty($cur['data'])) list_push('cdh:' . $cid, ['at' => now_ms(), 'dev' => 'před obnovou', 'data' => $cur['data']], 12);
      $at = now_ms(); setJ('cd:' . $cid, ['at' => $at, 'dev' => 'správce', 'data' => $h['data']]); $c['dataAt'] = $at; $c['forceAt'] = $at; setJ('ch:' . $cid, $c); send(200, ['ok' => true]); }
    if ($a === 'adm_export') { // úplný export dat (záloha / přesun) – bez přihlášení a počítadel
      $out = []; $pdo = db();
      foreach ($pdo->query('SELECT k, v, exp FROM sp_kv') as $r) { if (preg_match('/^(rl|ss|pss):/', $r['k'])) continue; if ($r['exp'] !== null && (int)$r['exp'] < time()) continue; $out[] = ['k' => $r['k'], 't' => 'string', 'v' => $r['v'], 'ttl' => $r['exp'] !== null ? (int)$r['exp'] - time() : null]; }
      $sets = []; foreach ($pdo->query('SELECT k, m FROM sp_set') as $r) { if (preg_match('/^(rl|ss|pss):/', $r['k'])) continue; $sets[$r['k']][] = $r['m']; }
      foreach ($sets as $k => $ms) $out[] = ['k' => $k, 't' => 'set', 'v' => $ms, 'ttl' => null];
      $lists = []; foreach ($pdo->query('SELECT k, v FROM sp_list ORDER BY id DESC') as $r) $lists[$r['k']][] = $r['v'];
      foreach ($lists as $k => $vs) $out[] = ['k' => $k, 't' => 'list', 'v' => $vs, 'ttl' => null];
      send(200, ['v' => 1, 'at' => now_ms(), 'from' => 'mysql', 'keys' => $out]);
    }
    if ($a === 'adm_invdel') { $code = clean($b['code'] ?? '', 20); kv_del('inv:' . $code); set_rem('invites', $code); send(200, ['ok' => true]); }
    send(400, ['error' => 'akce']);
  }
  // správa pozvánek – jen správce (první registrovaný účet)
  if ($a === 'invite' || $a === 'invites') {
    if (empty($p['admin'])) send(403, ['error' => 'Jen pro správce.']);
    if ($a === 'invite') { $code = invite_code(); $inv = ['code' => $code, 'max' => min(20, max(1, (int)($b['max'] ?? 1))), 'used' => 0, 'note' => clean($b['note'] ?? '', 60), 'at' => now_ms()]; setJ('inv:' . $code, $inv); set_add('invites', $code); }
    $list = []; foreach (set_members('invites') as $c) { $i = getJ('inv:' . $c); if ($i) $list[] = $i; }
    usort($list, fn($x, $y) => $y['at'] <=> $x['at']);
    send(200, ['invites' => array_slice($list, 0, 50), 'families' => set_card('parents')]);
  }
  send(400, ['error' => 'akce']);
} catch (Throwable $e) {
  error_log('partak auth: ' . $e->getMessage());
  send(500, ['error' => 'Chyba serveru, zkus to znovu.']);
}
