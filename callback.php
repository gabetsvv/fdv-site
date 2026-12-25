<?php
ini_set('display_errors', '0');
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
function reply($status, $result = ['ok'=>false]) {
    http_response_code($status);
    echo json_encode($result);
    exit;
}
if ($_SERVER['REQUEST_METHOD'] === 'GET') reply(200, ['service'=>'fdv-callback']);
if ($_SERVER['REQUEST_METHOD'] !== 'POST') reply(405);
if (!in_array($_SERVER['HTTP_ORIGIN'] ?? '', ['https://fdvcontainer.ru','https://www.fdvcontainer.ru'], true)) reply(403);
if (($_SERVER['CONTENT_LENGTH'] ?? 0) > 4096) reply(413);
$name = $_POST['name'] ?? '';
$phone = $_POST['phone'] ?? '';
if (!is_string($name) || !is_string($phone) ||
    ($_POST['personal_data_consent'] ?? '') !== 'on' || !empty($_POST['website'])) reply(422);
$name = trim($name);
$phone = trim($phone);
if (!preg_match("/^[\\p{L}][\\p{L}\\p{M} .’'-]{0,59}$/uD", $name) ||
    !preg_match('/^\+?[0-9 ()-]{7,25}$/D', $phone) ||
    !preg_match('/^[0-9]{7,15}$/D', preg_replace('/[^0-9]/','',$phone))) reply(422);

$dir = dirname(__DIR__) . '/.fdv-private';
$config = json_decode(@file_get_contents($dir . '/telegram.json'),true);
if (empty($config['token']) || empty($config['chat_id'])) reply(503);
// Keep only short-lived counters, without names or phone numbers.
$counter = fopen($dir . '/limits.json','c+');
if (!$counter || !flock($counter, LOCK_EX)) reply(503);
$now = time();
$limits = json_decode(stream_get_contents($counter),true) ?: [];
$limits = array_filter($limits, function($t) use ($now){ return $t > $now - 30; });
$key = hash_hmac('sha256', $_SERVER['REMOTE_ADDR'], $config['token']);
if (isset($limits[$key]) || count($limits)>=20) reply(429);
$limits[$key] = $now;
rewind($counter);
ftruncate($counter,0);
fwrite($counter,json_encode($limits));
fclose($counter);

date_default_timezone_set('Europe/Moscow');
$text = "🔔 Новая заявка с сайта FDV\n\n👤 Имя: $name\n📞 Телефон: $phone\n🕐 Время: ".date('d.m.Y, H:i')." МСК";
$ch = curl_init('https://api.telegram.org/bot'.$config['token'].'/sendMessage');
curl_setopt_array($ch, [
    CURLOPT_POST=>true, CURLOPT_RETURNTRANSFER=>true,
    CURLOPT_CONNECTTIMEOUT=>5, CURLOPT_TIMEOUT=>12,
    CURLOPT_POSTFIELDS=>http_build_query(['chat_id'=>$config['chat_id'],'text'=>$text])
]);
$result = json_decode(curl_exec($ch),true);
if (empty($result['ok'])) reply(502);
reply(200,['ok'=>true]);
