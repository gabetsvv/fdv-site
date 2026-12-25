<?php
ini_set('display_errors', '0');
header('Content-Type: application/json');
header('Cache-Control: no-store');
function reply($status, $result) {
    http_response_code($status);
    echo json_encode($result);
    exit;
}
$dir = dirname(__DIR__) . '/.fdv-private';
$config = $dir . '/telegram.json';
if ($_SERVER['REQUEST_METHOD'] === 'GET') reply(200, ['service'=>'fdv-callback']);
if (!hash_equals('80682637adc191d81267a50e0990a4d7bcef08a42bf5eadeca8cd5689a27e41a', hash('sha256', $_SERVER['HTTP_X_FDV_SETUP'] ?? ''))) reply(403, []);
if (!is_dir($dir) && !@mkdir($dir, 0700)) reply(500,['error'=>'directory']);
if (!function_exists('curl_init')) reply(500,['error'=>'curl']);
if (isset($_GET['check'])) reply(200,['ready'=>is_writable($dir),'installed'=>file_exists($config)]);
$data=json_decode(file_get_contents('php://input'),true);
if (empty($data['token']) || empty($data['chat_id'])) reply(400,[]);
umask(0077);
$f=@fopen($config,'x');
if (!$f) reply(409,[]);
$json=json_encode($data);
if (fwrite($f,$json)!==strlen($json)) reply(500,[]);
fclose($f);
reply(200,['installed'=>true]);
