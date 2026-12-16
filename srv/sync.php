<?php
// Školní parťák / Portál školáka – synchronizace pro rodiče (iPad dítěte ⇄ telefon rodiče).
// PHP verze pro SiteGround (dřív api/sync.js na Vercelu). Klíč k = 32 hex znaků, zná ho jen iPad a odkaz rodiče.
declare(strict_types=1);
require __DIR__ . '/_lib.php';
json_head();

const TTL = 10368000; // data vyprší po 120 dnech bez aktualizace

try { db(); } catch (Throwable $e) { send(503, ['error' => 'nostore']); }
try {
  $m = $_SERVER['REQUEST_METHOD'] ?? 'GET';
  $body = $m === 'POST' ? read_body(450000) : [];
  // list psaní rukou odškrtnutý QR kódem z papíru (Safari bez přihlášení) – iPad si ho pak vyzvedne
  if (isset($body['psdone']) && is_string($body['psdone'])) { $id = $body['psdone']; if (!preg_match('/^[A-Za-z0-9]{6,24}$/', $id)) send(400, ['error' => 'id']); kv_set('ps:done:' . $id, (string)now_ms(), 2592000); send(200, ['ok' => true]); }
  if (isset($body['pscheck']) && is_array($body['pscheck'])) { $out = []; foreach (array_slice($body['pscheck'], 0, 40) as $id) { if (is_string($id) && preg_match('/^[A-Za-z0-9]{6,24}$/', $id) && kv_get('ps:done:' . $id) !== null) $out[] = $id; } send(200, ['done' => $out]); }
  $k = (string)($body['k'] ?? ($_GET['k'] ?? ''));
  if (!preg_match('/^[a-f0-9]{32}$/', $k)) send(400, ['error' => 'key']);
  $SK = 'pp:snap:' . $k; $PK = 'pp:patch:' . $k;
  // fotka napsaného listu (diktát ke kontrole) – jen pod klíčem rodiče
  if ($m === 'GET' && isset($_GET['img'])) { $id = (string)$_GET['img']; if (!preg_match('/^[A-Za-z0-9]{6,24}$/', $id)) send(400, ['error' => 'id']); send(200, ['img' => kv_get('pp:psimg:' . $k . ':' . $id)]); }
  if (isset($body['psphoto']) && is_array($body['psphoto'])) { $id = (string)($body['psphoto']['id'] ?? ''); $img = (string)($body['psphoto']['img'] ?? '');
    if (!preg_match('/^[A-Za-z0-9]{6,24}$/', $id) || !preg_match('#^data:image/jpeg;base64,[A-Za-z0-9+/=]+$#', $img) || strlen($img) > 420000) send(400, ['error' => 'img']);
    kv_set('pp:psimg:' . $k . ':' . $id, $img, 5184000); send(200, ['ok' => true]); }
  if ($m === 'GET') send(200, ['snap' => getJ($SK), 'patch' => getJ($PK)]);
  if ($m !== 'POST') send(405, ['error' => 'method']);
  if (!empty($body['snap']) && is_array($body['snap'])) { // iPad posílá stav, dostane zpět změny od rodiče
    if (strlen(json_encode($body['snap'], JSON_UNESCAPED_UNICODE)) > 250000) send(413, ['error' => 'big']);
    $body['snap']['srvAt'] = now_ms();
    setJ($SK, $body['snap'], TTL);
    send(200, ['ok' => true, 'patch' => getJ($PK)]);
  }
  if (!empty($body['patch']) && is_array($body['patch'])) { // rodič mění nastavení nebo posílá vzkaz
    $P = getJ($PK) ?: []; $p = $body['patch']; $now = now_ms();
    if (isset($p['fitEvery']) && in_array((int)$p['fitEvery'], [0, 2, 3, 4, 5], true) && is_numeric($p['fitEvery'])) $P['fitEvery'] = (int)$p['fitEvery'];
    if (isset($p['msg']['t']) && is_string($p['msg']['t']) && trim($p['msg']['t']) !== '') $P['msg'] = ['t' => mb_substr(trim($p['msg']['t']), 0, 300), 'from' => mb_substr((string)($p['msg']['from'] ?? 'Táta'), 0, 30), 'ts' => $now];
    if (isset($p['fitLevel']) && in_array((int)$p['fitLevel'], [1, 2, 3], true)) $P['fitLevel'] = (int)$p['fitLevel'];
    if (isset($p['fitHealth']) && in_array($p['fitHealth'], ['ok', 'sick3', 'sick7', 'gentle', 'limit'], true)) { $P['fitHealth'] = $p['fitHealth']; $P['fitHealthTs'] = $now; }
    if (isset($p['school']) && is_array($p['school'])) { $sc = isset($P['school']) && is_array($P['school']) ? $P['school'] : []; $q = $p['school'];
      if (isset($q['now']) && $q['now'] === 'auto') $sc['now'] = 'auto';
      elseif (isset($q['now']) && is_array($q['now'])) { $ids = []; foreach (array_slice($q['now'], 0, 60) as $id) if (is_string($id) && preg_match('/^[a-z0-9-]{2,40}$/', $id)) $ids[] = $id; $sc['now'] = array_values(array_unique($ids)); }
      if (isset($q['ahead']) && in_array($q['ahead'], ['on', 'off'], true)) $sc['ahead'] = $q['ahead'];
      $P['school'] = $sc; $P['schoolTs'] = $now; }
    if (isset($p['grading']) && is_array($p['grading'])) { $g = isset($P['grading']) && is_array($P['grading']) ? $P['grading'] : []; $q = $p['grading'];
      if (isset($q['tests']) && in_array($q['tests'], ['on', 'off'], true)) $g['tests'] = $q['tests'];
      if (isset($q['ps']) && in_array($q['ps'], ['on', 'off'], true)) $g['ps'] = $q['ps'];
      if (isset($q['scale']) && in_array($q['scale'], ['mild', 'school', 'strict', 'errors'], true)) $g['scale'] = $q['scale'];
      $P['grading'] = $g; $P['gradingTs'] = $now; }
    if (isset($p['vyjm']) && is_array($p['vyjm'])) { $v = array_values(array_intersect(['b', 'l', 'm', 'p', 's', 'v', 'z'], array_map('strval', $p['vyjm']))); if ($v) { $P['vyjm'] = $v; $P['vyjmTs'] = $now; } }
    if (isset($p['psgrade']['id'], $p['psgrade']['g']) && preg_match('/^[A-Za-z0-9]{6,24}$/', (string)$p['psgrade']['id']) && in_array($p['psgrade']['g'], ['', '1', '1/2', '2', '2/3', '3', '3/4', '4', '4/5', '5'], true)) { $pg = isset($P['psg']) && is_array($P['psg']) ? $P['psg'] : []; $pg[(string)$p['psgrade']['id']] = $p['psgrade']['g']; if (count($pg) > 40) $pg = array_slice($pg, -40, null, true); $P['psg'] = $pg; }
    if (isset($p['kidPlans']) && in_array($p['kidPlans'], ['off', 'approve', 'free'], true)) { $P['kidPlans'] = $p['kidPlans']; $P['kidPlansTs'] = $now; }
    if (isset($p['plan']) && is_array($p['plan']) && isset($p['plan']['id'], $p['plan']['d']) && in_array($p['plan']['d'], ['ok', 'no'], true) && preg_match('/^[A-Za-z0-9_-]{1,40}$/', (string)$p['plan']['id'])) { $pl = isset($P['plans']) && is_array($P['plans']) ? $P['plans'] : []; $pl[(string)$p['plan']['id']] = $p['plan']['d']; if (count($pl) > 60) $pl = array_slice($pl, -60, null, true); $P['plans'] = $pl; }
    if (isset($p['coins']) && is_numeric($p['coins']) && +$p['coins'] > 0 && +$p['coins'] <= 100) $P['gift'] = ['coins' => (int)round(+$p['coins']), 'ts' => $now, 'why' => mb_substr((string)($p['why'] ?? ''), 0, 80)];
    $P['ts'] = $now;
    setJ($PK, $P, TTL);
    send(200, ['ok' => true, 'patch' => $P]);
  }
  send(400, ['error' => 'empty']);
} catch (Throwable $e) {
  error_log('partak sync: ' . $e->getMessage());
  send(500, ['error' => 'server']);
}
