<?php
// Školní parťák / Portál školáka – společná knihovna pro PHP API (SiteGround, MySQL).
// Úložiště napodobuje dřívější Redis (Upstash): klíč–hodnota s expirací, množiny a seznamy.
// Přístup k databázi je v souboru partak-config.php MIMO public_html (nikdy v repozitáři):
//   <?php return ['db_host'=>'localhost','db_name'=>'…','db_user'=>'…','db_pass'=>'…'];
declare(strict_types=1);

function cfg(): array {
  static $c = null;
  if ($c !== null) return $c;
  $paths = [dirname(__DIR__, 2) . '/partak-config.php', dirname(__DIR__, 3) . '/partak-config.php', dirname(__DIR__) . '/../partak-config.php'];
  foreach ($paths as $p) if (is_file($p)) { $c = require $p; return $c; }
  $c = [];
  if (getenv('PARTAK_DSN')) $c = ['dsn' => getenv('PARTAK_DSN'), 'db_user' => getenv('PARTAK_DB_USER') ?: null, 'db_pass' => getenv('PARTAK_DB_PASS') ?: null];
  return $c;
}

function db(): PDO {
  static $pdo = null;
  if ($pdo) return $pdo;
  $c = cfg();
  if (!$c) throw new RuntimeException('nostore');
  $dsn = $c['dsn'] ?? ('mysql:host=' . ($c['db_host'] ?? 'localhost') . ';dbname=' . $c['db_name'] . ';charset=utf8mb4');
  $pdo = new PDO($dsn, $c['db_user'] ?? null, $c['db_pass'] ?? null, [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION, PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC]);
  $mysql = $pdo->getAttribute(PDO::ATTR_DRIVER_NAME) === 'mysql';
  $eng = $mysql ? ' ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_bin' : '';
  $txt = $mysql ? 'LONGTEXT' : 'TEXT';
  $auto = $mysql ? 'BIGINT AUTO_INCREMENT PRIMARY KEY' : 'INTEGER PRIMARY KEY AUTOINCREMENT';
  $pdo->exec("CREATE TABLE IF NOT EXISTS sp_kv (k VARCHAR(191) NOT NULL PRIMARY KEY, v $txt NOT NULL, exp BIGINT NULL)$eng");
  $pdo->exec("CREATE TABLE IF NOT EXISTS sp_set (k VARCHAR(191) NOT NULL, m VARCHAR(191) NOT NULL, PRIMARY KEY (k, m))$eng");
  $pdo->exec("CREATE TABLE IF NOT EXISTS sp_list (id $auto, k VARCHAR(191) NOT NULL, v $txt NOT NULL)$eng");
  try { $pdo->exec('CREATE INDEX sp_list_k ON sp_list (k, id)'); } catch (Throwable $e) {}
  if (random_int(1, 200) === 1) $pdo->prepare('DELETE FROM sp_kv WHERE exp IS NOT NULL AND exp < ?')->execute([time()]);
  return $pdo;
}

// ---- klíč–hodnota ----
function kv_get(string $k): ?string {
  $s = db()->prepare('SELECT v, exp FROM sp_kv WHERE k = ?'); $s->execute([$k]); $r = $s->fetch();
  if (!$r) return null;
  if ($r['exp'] !== null && (int)$r['exp'] < time()) { kv_del($k); return null; }
  return $r['v'];
}
function kv_set(string $k, string $v, ?int $ttl = null): void {
  $exp = $ttl ? time() + $ttl : null; $pdo = db();
  if ($pdo->getAttribute(PDO::ATTR_DRIVER_NAME) === 'mysql') $pdo->prepare('INSERT INTO sp_kv (k, v, exp) VALUES (?, ?, ?) ON DUPLICATE KEY UPDATE v = VALUES(v), exp = VALUES(exp)')->execute([$k, $v, $exp]);
  else $pdo->prepare('INSERT OR REPLACE INTO sp_kv (k, v, exp) VALUES (?, ?, ?)')->execute([$k, $v, $exp]);
}
function kv_del(string $k): void { db()->prepare('DELETE FROM sp_kv WHERE k = ?')->execute([$k]); }
function getJ(string $k) { $v = kv_get($k); if ($v === null) return null; $d = json_decode($v, true); return $d === null ? null : $d; }
function setJ(string $k, $v, ?int $ttl = null): void { kv_set($k, json_encode($v, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES), $ttl); }
// počítadlo pro omezení pokusů (INCR + EXPIRE)
function kv_incr(string $k, int $win): int {
  $pdo = db(); $pdo->beginTransaction();
  try {
    $s = $pdo->prepare('SELECT v, exp FROM sp_kv WHERE k = ?' . ($pdo->getAttribute(PDO::ATTR_DRIVER_NAME) === 'mysql' ? ' FOR UPDATE' : '')); $s->execute([$k]); $r = $s->fetch();
    if (!$r || ($r['exp'] !== null && (int)$r['exp'] < time())) { $n = 1; $exp = time() + $win; } else { $n = (int)$r['v'] + 1; $exp = $r['exp'] === null ? null : (int)$r['exp']; }
    $pdo->prepare('DELETE FROM sp_kv WHERE k = ?')->execute([$k]);
    $pdo->prepare('INSERT INTO sp_kv (k, v, exp) VALUES (?, ?, ?)')->execute([$k, (string)$n, $exp]);
    $pdo->commit(); return $n;
  } catch (Throwable $e) { $pdo->rollBack(); throw $e; }
}
function limited(string $key, int $max, int $win): bool { return kv_incr('rl:' . $key, $win) > $max; }
function kv_keys(string $prefix, int $max = 500): array {
  $s = db()->prepare('SELECT k FROM sp_kv WHERE k LIKE ? AND (exp IS NULL OR exp >= ?) LIMIT ' . (int)$max);
  $s->execute([str_replace(['%', '_'], ['\\%', '\\_'], $prefix) . '%', time()]);
  return array_column($s->fetchAll(), 'k');
}

// ---- množiny ----
function set_add(string $k, string $m): void {
  $pdo = db(); $ins = $pdo->getAttribute(PDO::ATTR_DRIVER_NAME) === 'mysql' ? 'INSERT IGNORE' : 'INSERT OR IGNORE';
  $pdo->prepare("$ins INTO sp_set (k, m) VALUES (?, ?)")->execute([$k, $m]);
}
function set_rem(string $k, string $m): void { db()->prepare('DELETE FROM sp_set WHERE k = ? AND m = ?')->execute([$k, $m]); }
function set_members(string $k): array { $s = db()->prepare('SELECT m FROM sp_set WHERE k = ?'); $s->execute([$k]); return array_column($s->fetchAll(), 'm'); }
function set_card(string $k): int { $s = db()->prepare('SELECT COUNT(*) c FROM sp_set WHERE k = ?'); $s->execute([$k]); return (int)$s->fetch()['c']; }
function set_del(string $k): void { db()->prepare('DELETE FROM sp_set WHERE k = ?')->execute([$k]); }

// ---- seznamy (nejnovější první, drží jen posledních N) ----
function list_push(string $k, $v, int $keep = 10): void {
  $pdo = db();
  $pdo->prepare('INSERT INTO sp_list (k, v) VALUES (?, ?)')->execute([$k, json_encode($v, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES)]);
  $s = $pdo->prepare('SELECT id FROM sp_list WHERE k = ? ORDER BY id DESC LIMIT 1 OFFSET ' . max(0, $keep - 1)); $s->execute([$k]); $r = $s->fetch();
  if ($r) $pdo->prepare('DELETE FROM sp_list WHERE k = ? AND id < ?')->execute([$k, $r['id']]);
}
function list_range(string $k, int $n = 10): array {
  $s = db()->prepare('SELECT v FROM sp_list WHERE k = ? ORDER BY id DESC LIMIT ' . (int)$n); $s->execute([$k]);
  $out = []; foreach ($s->fetchAll() as $r) { $d = json_decode($r['v'], true); if ($d !== null) $out[] = $d; } return $out;
}
function list_len(string $k): int { $s = db()->prepare('SELECT COUNT(*) c FROM sp_list WHERE k = ?'); $s->execute([$k]); return (int)$s->fetch()['c']; }
function list_del(string $k): void { db()->prepare('DELETE FROM sp_list WHERE k = ?')->execute([$k]); }

// ---- HTTP ----
function send(int $code, $obj): void {
  http_response_code($code);
  echo json_encode($obj, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
  exit;
}
function json_head(): void {
  header('Cache-Control: no-store');
  header('Content-Type: application/json; charset=utf-8');
  header('X-Content-Type-Options: nosniff');
}
function read_body(int $max): array {
  $raw = file_get_contents('php://input', false, null, 0, $max + 1);
  if ($raw === false || $raw === '') return [];
  if (strlen($raw) > $max) send(413, ['error' => 'Data jsou moc velká.']);
  $d = json_decode($raw, true);
  if (!is_array($d)) send(400, ['error' => 'json']);
  return $d;
}
function client_ip(): string { return (string)($_SERVER['REMOTE_ADDR'] ?? 'x'); }
function now_ms(): int { return (int)floor(microtime(true) * 1000); }
function rnd(int $n): string { return bin2hex(random_bytes($n)); }
// stejné jako Node crypto.scryptSync(pw, salt, 32) – N=16384, r=8, p=1, sůl jako text
function hash_pw(string $pw, string $salt): string {
  if (strlen($salt) === 32 && function_exists('sodium_crypto_pwhash_scryptsalsa208sha256'))
    return bin2hex(sodium_crypto_pwhash_scryptsalsa208sha256(32, $pw, $salt, 524288, 64 * 1024 * 1024));
  return bin2hex(scrypt_pure($pw, $salt));
}
// záložní scrypt v čistém PHP (kdyby hostitel neměl sodium) – N=16384, r=8, p=1, 32 bajtů
function scrypt_pure(string $pw, string $salt): string {
  $N = 16384; $r = 8; $B = hash_pbkdf2('sha256', $pw, $salt, 1, 128 * $r, true);
  $X = array_values(unpack('V*', $B)); $len = 32 * $r; $V = [];
  for ($i = 0; $i < $N; $i++) { $V[$i] = $X; $X = blockmix($X, $r); }
  for ($i = 0; $i < $N; $i++) { $j = $X[(2 * $r - 1) * 16] & ($N - 1); $T = $V[$j]; for ($k = 0; $k < $len; $k++) $X[$k] ^= $T[$k]; $X = blockmix($X, $r); }
  return hash_pbkdf2('sha256', $pw, pack('V*', ...$X), 1, 32, true);
}
function blockmix(array $B, int $r): array {
  $X = array_slice($B, (2 * $r - 1) * 16, 16); $Y = [];
  for ($i = 0; $i < 2 * $r; $i++) { for ($k = 0; $k < 16; $k++) $X[$k] ^= $B[$i * 16 + $k]; $X = salsa8($X); $Y[$i] = $X; }
  $out = []; for ($i = 0; $i < $r; $i++) array_push($out, ...$Y[2 * $i]); for ($i = 0; $i < $r; $i++) array_push($out, ...$Y[2 * $i + 1]); return $out;
}
function salsa8(array $B): array {
  $x = $B; $R = fn($a, $b) => ((($a << $b) | ($a >> (32 - $b))) & 0xffffffff);
  for ($i = 0; $i < 8; $i += 2) {
    $x[4] ^= $R(($x[0] + $x[12]) & 0xffffffff, 7); $x[8] ^= $R(($x[4] + $x[0]) & 0xffffffff, 9); $x[12] ^= $R(($x[8] + $x[4]) & 0xffffffff, 13); $x[0] ^= $R(($x[12] + $x[8]) & 0xffffffff, 18);
    $x[9] ^= $R(($x[5] + $x[1]) & 0xffffffff, 7); $x[13] ^= $R(($x[9] + $x[5]) & 0xffffffff, 9); $x[1] ^= $R(($x[13] + $x[9]) & 0xffffffff, 13); $x[5] ^= $R(($x[1] + $x[13]) & 0xffffffff, 18);
    $x[14] ^= $R(($x[10] + $x[6]) & 0xffffffff, 7); $x[2] ^= $R(($x[14] + $x[10]) & 0xffffffff, 9); $x[6] ^= $R(($x[2] + $x[14]) & 0xffffffff, 13); $x[10] ^= $R(($x[6] + $x[2]) & 0xffffffff, 18);
    $x[3] ^= $R(($x[15] + $x[11]) & 0xffffffff, 7); $x[7] ^= $R(($x[3] + $x[15]) & 0xffffffff, 9); $x[11] ^= $R(($x[7] + $x[3]) & 0xffffffff, 13); $x[15] ^= $R(($x[11] + $x[7]) & 0xffffffff, 18);
    $x[1] ^= $R(($x[0] + $x[3]) & 0xffffffff, 7); $x[2] ^= $R(($x[1] + $x[0]) & 0xffffffff, 9); $x[3] ^= $R(($x[2] + $x[1]) & 0xffffffff, 13); $x[0] ^= $R(($x[3] + $x[2]) & 0xffffffff, 18);
    $x[6] ^= $R(($x[5] + $x[4]) & 0xffffffff, 7); $x[7] ^= $R(($x[6] + $x[5]) & 0xffffffff, 9); $x[4] ^= $R(($x[7] + $x[6]) & 0xffffffff, 13); $x[5] ^= $R(($x[4] + $x[7]) & 0xffffffff, 18);
    $x[11] ^= $R(($x[10] + $x[9]) & 0xffffffff, 7); $x[8] ^= $R(($x[11] + $x[10]) & 0xffffffff, 9); $x[9] ^= $R(($x[8] + $x[11]) & 0xffffffff, 13); $x[10] ^= $R(($x[9] + $x[8]) & 0xffffffff, 18);
    $x[12] ^= $R(($x[15] + $x[14]) & 0xffffffff, 7); $x[13] ^= $R(($x[12] + $x[15]) & 0xffffffff, 9); $x[14] ^= $R(($x[13] + $x[12]) & 0xffffffff, 13); $x[15] ^= $R(($x[14] + $x[13]) & 0xffffffff, 18);
  }
  for ($i = 0; $i < 16; $i++) $x[$i] = ($x[$i] + $B[$i]) & 0xffffffff; return $x;
}
function same(string $a, string $b): bool { return hash_equals($a, $b); }
function clean($s, int $n = 80): string { return mb_substr(trim((string)($s ?? '')), 0, $n); }
