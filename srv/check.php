<?php
// Portál školáka – oprava diktátu z fotky (Claude jako paní učitelka).
// API klíč Anthropicu je jen na serveru v souboru partak-ai.php MIMO public_html (zapisuje ho nasazení z GitHub secretu
// ANTHROPIC_API_KEY), nikdy v repozitáři ani v aplikaci:  <?php return ['anthropic_key' => 'sk-ant-…'];
declare(strict_types=1);
require __DIR__ . '/_lib.php';
json_head();

function ai_key(): string {
  foreach ([dirname(__DIR__, 2) . '/partak-ai.php', dirname(__DIR__, 3) . '/partak-ai.php'] as $p) if (is_file($p)) { $c = require $p; return is_array($c) ? (string)($c['anthropic_key'] ?? '') : ''; }
  $c = cfg(); if (!empty($c['anthropic_key'])) return (string)$c['anthropic_key'];
  return (string)(getenv('ANTHROPIC_API_KEY') ?: '');
}

try {
  if (($_SERVER['REQUEST_METHOD'] ?? 'GET') === 'GET') send(200, ['ai' => ai_key() !== '']);
  $key = ai_key();
  if ($key === '') send(503, ['error' => 'noai']);
  $b = read_body(450000);
  $img = (string)($b['img'] ?? ''); $sents = $b['sents'] ?? null; $id = (string)($b['id'] ?? '');
  if (!preg_match('#^data:image/jpeg;base64,([A-Za-z0-9+/=]+)$#', $img, $m) || strlen($img) > 420000) send(400, ['error' => 'img']);
  if (!is_array($sents) || count($sents) < 1 || count($sents) > 12) send(400, ['error' => 'sents']);
  $S = []; foreach ($sents as $s) { if (!is_string($s) || mb_strlen($s) > 200) send(400, ['error' => 'sents']); $S[] = trim($s); }
  if (!preg_match('/^[A-Za-z0-9]{6,24}$/', $id)) send(400, ['error' => 'id']);
  try { db(); $lim = limited('ai:ip:' . client_ip(), 25, 86400) || limited('ai:day', 80, 86400); } catch (Throwable $e) { $lim = false; }
  if ($lim) send(429, ['error' => 'limit']);

  $list = ''; foreach ($S as $i => $s) $list .= ($i + 1) . '. ' . $s . "\n";
  $prompt = "Jsi laskavá paní učitelka ve 3. třídě české základní školy. Na fotce je diktát, který dítě napsalo rukou psacím písmem na očíslované řádky.\n\n"
    . "Diktovaly se tyto věty:\n" . $list . "\n"
    . "Úkol:\n1. U každé věty přepiš PŘESNĚ to, co dítě napsalo (i s chybami, velkými písmeny a interpunkcí). Neopravuj při přepisu.\n"
    . "2. Porovnej se správnou větou a najdi každou chybu: špatné i/y, chybějící nebo navíc čárka či tečka, malé/velké písmeno, chybějící nebo navíc háček/čárka nad písmenem, vynechané, přidané nebo jiné slovo.\n"
    . "3. Každá chyba = jedna položka. Chybějící čárka nebo tečka je chyba. Když si u písmene nejsi jistá kvůli rukopisu, chybu NEPOČÍTEJ.\n"
    . "4. U každé chyby napiš krátké vysvětlení pro devítileté dítě (např. vyjmenované slovo, příbuzné slovo, shoda, velké písmeno na začátku věty).\n5. Přidej jednu pomůcku (tip) k nejdůležitější chybě – jednoduchý trik, jak si to dítě příště samo ověří (např. „Řekni si ten velký … – slyšíš na konci ý?“).\n\n"
    . "Odpověz POUZE platným JSON bez dalšího textu:\n"
    . '{"lines":[{"n":1,"written":"co dítě napsalo","correct":"správná věta","errors":[{"wrong":"slovo tak, jak ho dítě napsalo (s interpunkcí), nebo prázdné, když slovo chybí","right":"správný tvar","why":"krátké vysvětlení"}]}],"praise":"jedna povzbudivá věta pro dítě","tip":"jedna konkrétní pomůcka k nejdůležitější chybě (jak si to příště ověřit), max 2 krátké věty; prázdné, když nejsou chyby","unreadable":false}'
    . "\nKdyž fotka není diktát nebo je nečitelná, vrať {\"lines\":[],\"praise\":\"\",\"unreadable\":true}.";

  $req = ['model' => 'claude-sonnet-5-5', 'max_tokens' => 2500, 'messages' => [['role' => 'user', 'content' => [
    ['type' => 'image', 'source' => ['type' => 'base64', 'media_type' => 'image/jpeg', 'data' => $m[1]]],
    ['type' => 'text', 'text' => $prompt]]]]];
  $ch = curl_init(getenv('PARTAK_AI_URL') ?: 'https://api.anthropic.com/v1/messages');
  curl_setopt_array($ch, [CURLOPT_POST => true, CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 90,
    CURLOPT_HTTPHEADER => ['content-type: application/json', 'anthropic-version: 2023-06-01', 'x-api-key: ' . $key],
    CURLOPT_POSTFIELDS => json_encode($req, JSON_UNESCAPED_UNICODE)]);
  $raw = curl_exec($ch); $code = (int)curl_getinfo($ch, CURLINFO_HTTP_CODE); curl_close($ch);
  if ($raw === false || $code !== 200) { error_log('partak check: http ' . $code . ' ' . substr((string)$raw, 0, 300)); send(502, ['error' => 'ai']); }
  $j = json_decode((string)$raw, true); $txt = '';
  foreach (($j['content'] ?? []) as $c) if (($c['type'] ?? '') === 'text') $txt .= $c['text'];
  $a = strpos($txt, '{'); $z = strrpos($txt, '}');
  $r = ($a !== false && $z !== false) ? json_decode(substr($txt, $a, $z - $a + 1), true) : null;
  if (!is_array($r) || !isset($r['lines']) || !is_array($r['lines'])) send(502, ['error' => 'parse']);
  $lines = []; $n = 0;
  foreach (array_slice($r['lines'], 0, 12) as $L) {
    if (!is_array($L)) continue; $E = [];
    foreach (array_slice(is_array($L['errors'] ?? null) ? $L['errors'] : [], 0, 15) as $e) {
      if (!is_array($e)) continue;
      $E[] = ['wrong' => mb_substr((string)($e['wrong'] ?? ''), 0, 60), 'right' => mb_substr((string)($e['right'] ?? ''), 0, 60), 'why' => mb_substr((string)($e['why'] ?? ''), 0, 200)];
    }
    $n += count($E);
    $lines[] = ['n' => (int)($L['n'] ?? count($lines) + 1), 'written' => mb_substr((string)($L['written'] ?? ''), 0, 240), 'correct' => mb_substr((string)($L['correct'] ?? ''), 0, 240), 'errors' => $E];
  }
  send(200, ['ok' => true, 'lines' => $lines, 'n' => $n, 'praise' => mb_substr((string)($r['praise'] ?? ''), 0, 200), 'tip' => mb_substr((string)($r['tip'] ?? ''), 0, 260), 'unreadable' => !empty($r['unreadable'])]);
} catch (Throwable $e) {
  error_log('partak check: ' . $e->getMessage());
  send(500, ['error' => 'server']);
}
