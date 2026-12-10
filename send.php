<?php
/**
 * EZ FIX — lead form handler.
 *
 * POST fields: name, phone, zip, appliance, brand, symptom, website (honeypot).
 * Sends a plain-text notification to LEAD_TO and appends a copy of every
 * accepted lead to a log file in the system temp dir (survives file deploys).
 *
 * Returns JSON for fetch() callers, a small HTML page for no-JS submits.
 */

declare(strict_types=1);

const LEAD_TO   = 'ezfixpro@gmail.com';
const LEAD_FROM = 'no-reply@ezfixpro.net';
const MAX_PER_IP_PER_HOUR = 5;
const MAX_TOTAL_PER_HOUR  = 40;

$isAjax = isset($_SERVER['HTTP_X_REQUESTED_WITH'])
    && strtolower((string) $_SERVER['HTTP_X_REQUESTED_WITH']) === 'xmlhttprequest';

// CORS preflight from the GitHub Pages preview must be answered with the
// allow headers too, and a preflight never carries X-Requested-With.
if (($_SERVER['REQUEST_METHOD'] ?? '') === 'OPTIONS') {
    $isAjax = true;
}

if ($isAjax) {
    header('Content-Type: application/json; charset=utf-8');
    header('Access-Control-Allow-Origin: *');
    header('Access-Control-Allow-Methods: POST, OPTIONS');
    header('Access-Control-Allow-Headers: Content-Type, X-Requested-With');
}

if (($_SERVER['REQUEST_METHOD'] ?? '') === 'OPTIONS') {
    http_response_code(204);
    exit;
}

/** Reply: JSON when called by fetch(), a plain page otherwise. */
function respond(bool $ok, string $message, bool $isAjax): void
{
    if ($isAjax) {
        echo json_encode(['ok' => $ok, 'message' => $message], JSON_UNESCAPED_UNICODE);
        exit;
    }
    http_response_code($ok ? 200 : 400);
    $safe = htmlspecialchars($message, ENT_QUOTES, 'UTF-8');
    echo '<!doctype html><html lang="en"><meta charset="utf-8">'
        . '<meta name="viewport" content="width=device-width,initial-scale=1">'
        . '<title>EZ FIX — service request</title>'
        . '<style>body{font:16px/1.6 system-ui,sans-serif;margin:0;padding:48px 24px;'
        . 'background:#f4f1e8;color:#15171b}main{max-width:560px;margin:0 auto}'
        . 'a{color:#c2410c}</style>'
        . '<main><h1>' . ($ok ? 'Request received' : 'Request not sent') . '</h1>'
        . '<p>' . $safe . '</p><p><a href="/">Back to the site</a></p></main></html>';
    exit;
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    header('Allow: POST');
    respond(false, 'This endpoint accepts form submissions only.', $isAjax);
}

if (!empty($_POST['website'])) {          // honeypot hit: pretend success
    respond(true, 'Thank you.', $isAjax);
}

/** Single-line field, CR/LF stripped so nothing can be injected into headers. */
function field(string $key, int $max = 200): string
{
    $value = isset($_POST[$key]) ? (string) $_POST[$key] : '';
    $value = str_replace(["\r", "\n", "%0a", "%0d"], ' ', $value);
    $value = trim(preg_replace('/\s+/u', ' ', $value) ?? $value);
    if (function_exists('mb_substr')) {
        $value = mb_substr($value, 0, $max, 'UTF-8');
    } else {
        $value = substr($value, 0, $max);
    }
    return $value;
}

$name      = field('name', 80);
$phoneRaw  = field('phone', 40);
$zip       = field('zip', 10);
$appliance = field('appliance', 60);
$brand     = field('brand', 60);
$symptom   = field('symptom', 900);
$phone     = preg_replace('/\D+/', '', $phoneRaw) ?? '';

$errors = [];
if (mb_strlen($name) < 2 && strlen($name) < 2) {
    $errors[] = 'name';
}
if (!(strlen($phone) === 10 || (strlen($phone) === 11 && $phone[0] === '1'))) {
    $errors[] = 'phone';
}
if (!preg_match('/^\d{5}$/', $zip)) {
    $errors[] = 'zip';
}
if ($appliance === '') {
    $errors[] = 'appliance';
}
if ($errors) {
    respond(false, 'Please check these fields: ' . implode(', ', $errors) . '.', $isAjax);
}

/* ---- rate limit: 5 leads per IP per hour, 40 per hour site-wide ---------- */
$ip   = (string) ($_SERVER['REMOTE_ADDR'] ?? 'unknown');
$tmp  = sys_get_temp_dir();
$key  = $tmp . '/ezfix-lead-' . md5($ip) . '-' . date('YmdH');
$hits = is_file($key) ? (int) file_get_contents($key) : 0;
$all  = $tmp . '/ezfix-lead-total-' . date('YmdH');
$tot  = is_file($all) ? (int) file_get_contents($all) : 0;
if ($hits >= MAX_PER_IP_PER_HOUR || $tot >= MAX_TOTAL_PER_HOUR) {
    respond(false, 'Too many requests from this connection. Please call (404) 918-7021.', $isAjax);
}
@file_put_contents($key, (string) ($hits + 1));
@file_put_contents($all, (string) ($tot + 1));

/* ---- compose the notification ------------------------------------------- */
$pretty = $phone;
if (strlen($phone) === 10) {
    $pretty = sprintf('(%s) %s-%s', substr($phone, 0, 3), substr($phone, 3, 3), substr($phone, 6));
}

$subject = 'EZFIX lead: ' . ($appliance !== '' ? $appliance : 'service call')
    . ' in ' . $zip . ' — ' . $name;
if (function_exists('mb_encode_mimeheader') && preg_match('/[^\x20-\x7E]/', $subject)) {
    $subject = mb_encode_mimeheader($subject, 'UTF-8', 'B');
}

$body = "New service request from ezfixpro.net\n"
    . str_repeat('-', 42) . "\n"
    . "Name:      $name\n"
    . "Phone:     $pretty\n"
    . "ZIP:       $zip\n"
    . "Appliance: " . ($appliance !== '' ? $appliance : '(not chosen)') . "\n"
    . "Brand:     " . ($brand !== '' ? $brand : '(not chosen)') . "\n"
    . "Details:   " . ($symptom !== '' ? $symptom : '(none)') . "\n"
    . str_repeat('-', 42) . "\n"
    . 'Received:  ' . date('Y-m-d H:i:s T') . "\n"
    . "Page:      " . substr(field('page', 300), 0, 300) . "\n"
    . "IP:        $ip\n";

$headers = 'From: EZ FIX Website <' . LEAD_FROM . ">\r\n"
    . 'Reply-To: ' . LEAD_FROM . "\r\n"
    . "MIME-Version: 1.0\r\n"
    . "Content-Type: text/plain; charset=UTF-8\r\n"
    . "Content-Transfer-Encoding: 8bit\r\n"
    . 'X-Mailer: EZ FIX lead form';

$sent = @mail(LEAD_TO, $subject, $body, $headers, '-f' . LEAD_FROM);

@file_put_contents(
    $tmp . '/ezfix-leads.log',
    date('c') . ' ' . ($sent ? 'SENT' : 'FAIL') . ' ' . $ip . ' ' . json_encode(
        ['name' => $name, 'phone' => $pretty, 'zip' => $zip, 'appliance' => $appliance,
         'brand' => $brand, 'symptom' => $symptom],
        JSON_UNESCAPED_UNICODE
    ) . "\n",
    FILE_APPEND
);

if (!$sent) {
    respond(false, 'We could not send the request. Please call (404) 918-7021.', $isAjax);
}

respond(true, 'Thanks, ' . $name . '. We will call you back shortly — usually within the hour during business hours.', $isAjax);
