# Vanilla PHP Security: Source-to-Sink Audit & Secure Patterns

Synthesizes `code-review-php`, Semgrep PHP security rules, and practical hardening for framework-free PHP 8 + PDO SQLite + cURL applications.

## 1. Untrusted Sources (Track Every One)
- `$_GET`, `$_POST`, `$_REQUEST`, `$_COOKIE`, `$_FILES`
- `$_SERVER['HTTP_*']`, `$_SERVER['REQUEST_URI']`, `$_SERVER['QUERY_STRING']`, `$_SERVER['PHP_SELF']`
- `file_get_contents('php://input')`
- Values returned from third-party APIs or database columns populated by users

## 2. Dangerous PHP Sinks (Eliminate or Strictly Guard)

| Sink Category | Dangerous Functions / Patterns | Required Rule |
| :--- | :--- | :--- |
| **Code Execution** | `eval()`, `assert()`, `create_function()`, `preg_replace` with `/e` | **Strictly forbidden.** |
| **OS Command Injection** | `exec()`, `shell_exec()`, `system()`, `passthru()`, `proc_open()`, `popen()`, backticks | **Forbidden** in web endpoints. If ever unavoidable, use fixed commands with `escapeshellarg()` and allowlisted args. |
| **Dynamic Inclusion / LFI** | `include`, `require`, `include_once`, `require_once` with dynamic paths | Only fixed constants or `__DIR__` literals; never concatenate user input. |
| **Object Injection** | `unserialize()`, `phar://` stream wrapper on user paths | **Forbidden.** Always use `json_decode($str, true, 512, JSON_THROW_ON_ERROR)`. |
| **Variable Overwriting** | `extract()`, `parse_str($x)` without output array, `$$var` | **Forbidden.** Read specific keys explicitly. |
| **Path Traversal** | `file_get_contents()`, `fopen()`, `unlink()`, `move_uploaded_file()` with user path | Normalize with `basename()` + strict regex allowlist + verify `realpath()` starts with allowed base directory. |
| **Type Juggling** | `==`, `!=`, `strcmp()`, `in_array($x, $arr)` without 3rd arg `true` | Always use `===`, `!==`, `in_array($x, $arr, true)`, and `hash_equals()` for secrets/tokens/CSRF. |

## 3. Secure vs. Insecure Patterns for Core Web Operations

### A. Reading JSON Bodies (Prevent Memory DoS & Invalid Payloads)
```php
// INSECURE: unbounded body read, silent fallback
$d = json_decode(file_get_contents('php://input'), true) ?: [];

// SECURE: strict byte cap, Content-Type check, explicit validation
function readJsonBody(int $maxBytes = 8192): array {
    $raw = file_get_contents('php://input', false, null, 0, $maxBytes + 1);
    if ($raw === false || strlen($raw) > $maxBytes) {
        reply(['error' => 'حجم درخواست بیش از حد مجاز است'], 413);
    }
    try {
        $data = json_decode($raw, true, 16, JSON_THROW_ON_ERROR);
    } catch (JsonException) {
        reply(['error' => 'ساختار JSON نامعتبر است'], 400);
    }
    if (!is_array($data)) {
        reply(['error' => 'داده ورودی نامعتبر است'], 400);
    }
    return $data;
}
```

### B. Hardened PHP Sessions & CSRF
```php
// SECURE: hardened session startup before issuing or verifying CSRF
function startSecureSession(): void {
    if (session_status() === PHP_SESSION_ACTIVE) {
        return;
    }
    ini_set('session.use_strict_mode', '1');
    ini_set('session.use_only_cookies', '1');
    $isHttps = (!empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off')
        || (($_SERVER['SERVER_PORT'] ?? null) === '443');
    session_set_cookie_params([
        'lifetime' => 0,
        'path' => '/',
        'secure' => $isHttps,
        'httponly' => true,
        'samesite' => 'Strict',
    ]);
    session_start();
}
```

### C. Outbound cURL (SSRF, Timeout & TLS Hardening)
Never call `curl_init()` without explicit TLS, protocol, redirect, and timeout options:
```php
// SECURE: pinned HTTPS endpoint, strict TLS, no redirects, explicit timeouts
$accountId = (string)($c['account_id'] ?? '');
if (!preg_match('/^[a-f0-9]{32}$/i', $accountId)) {
    throw new RuntimeException('Invalid account_id format');
}
$ch = curl_init('https://api.cloudflare.com/client/v4/accounts/' . $accountId . '/stream/direct_upload');
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_CONNECTTIMEOUT => 5,
    CURLOPT_TIMEOUT => 15,
    CURLOPT_FOLLOWLOCATION => false,
    CURLOPT_SSL_VERIFYPEER => true,
    CURLOPT_SSL_VERIFYHOST => 2,
    CURLOPT_PROTOCOLS => CURLPROTO_HTTPS,
    CURLOPT_HTTPHEADER => [
        'Authorization: Bearer ' . $c['api_token'],
        'Content-Type: application/json',
    ],
    CURLOPT_POSTFIELDS => json_encode($payload, JSON_THROW_ON_ERROR),
]);
```
If an endpoint ever accepts a user-supplied URL (avoid whenever possible):
1. Allow only `https://` scheme and an explicit domain allowlist.
2. Resolve DNS and reject private/loopback/link-local/metadata IP ranges (`127.0.0.0/8`, `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`, `169.254.169.254`, `::1`, `fc00::/7`, `fe80::/10`).
3. Pin the validated IP via `CURLOPT_RESOLVE` to prevent DNS rebinding (TOCTOU) and disable `CURLOPT_FOLLOWLOCATION`.

### D. Atomic Rate Limiting in SQLite (Prevent TOCTOU Race Conditions)
```php
// SECURE: BEGIN IMMEDIATE prevents concurrent requests from bypassing limits
function enforceRateLimit(PDO $pdo, string $key, int $max, int $period): void {
    $now = time();
    $pdo->exec('BEGIN IMMEDIATE');
    try {
        $q = $pdo->prepare('SELECT n, until FROM reel_limits WHERE k = ?');
        $q->execute([$key]);
        $row = $q->fetch(PDO::FETCH_ASSOC);

        if ($row && (int)$row['until'] > $now && (int)$row['n'] >= $max) {
            $pdo->exec('COMMIT');
            reply(['error' => 'سهمیه ارسال موقتاً تمام شده است.'], 429);
        }

        if (!$row || (int)$row['until'] <= $now) {
            $up = $pdo->prepare('INSERT OR REPLACE INTO reel_limits (k, n, until) VALUES (?, 1, ?)');
            $up->execute([$key, $now + $period]);
        } else {
            $up = $pdo->prepare('UPDATE reel_limits SET n = n + 1 WHERE k = ?');
            $up->execute([$key]);
        }
        $pdo->exec('COMMIT');
    } catch (Throwable $e) {
        if ($pdo->inTransaction()) {
            $pdo->exec('ROLLBACK');
        }
        throw $e;
    }
}
```
Also apply rate limiting to **admin authentication** (`action=admin`) so an attacker cannot brute-force `admin_token`!

### E. Admin Auth & Rejecting Placeholder Secrets (Fail-Closed)
```php
// SECURE: reject empty or placeholder tokens + Apache Authorization header compatibility
$adminToken = (string)($c['admin_token'] ?? '');
if (strlen($adminToken) < 32 || str_starts_with($adminToken, 'GENERATE_') || str_starts_with($adminToken, 'SET_')) {
    reply(['error' => 'پیکربندی امنیتی ناقص است'], 500);
}
$auth = $_SERVER['HTTP_AUTHORIZATION'] ?? $_SERVER['REDIRECT_HTTP_AUTHORIZATION'] ?? '';
if (!hash_equals('Bearer ' . $adminToken, $auth)) {
    reply(['error' => 'دسترسی غیرمجاز'], 403);
}
```

### F. PDO SQLite Best Practices
- Always set `PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION` and `PDO::ATTR_EMULATE_PREPARES => false`.
- Use `PRAGMA busy_timeout = 5000;` and `PRAGMA journal_mode = WAL;` (ensure `reels-private/` is writable by PHP and NOT web-accessible).
- Never allow `index.php` to execute `api.php` directly if `api.php` unconditionally terminates with `exit;`—separate shared helpers into a library file (e.g., `lib.php` in `reels-private/`) and keep `api.php` strictly as an HTTP endpoint.
