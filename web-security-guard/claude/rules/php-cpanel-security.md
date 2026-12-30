---
paths:
  - "**/*.php"
  - "**/.htaccess"
  - "**/.user.ini"
---
# Mandatory Vanilla PHP & cPanel/Apache Security Rules

- **Inputs & Dangerous Sinks:** Allowlist-validate `$_GET`, `$_POST`, `$_REQUEST`, `$_COOKIE`, `$_SERVER`, and `php://input` (always cap read bytes). Forbid `eval()`, `extract()`, `unserialize()`, dynamic `include`/`require`, and shell functions (`exec`, `shell_exec`, `system`, `passthru`, `proc_open`).
- **SQL & Concurrency:** Use `PDO::prepare` with `PDO::ATTR_EMULATE_PREPARES => false` and `PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION`. Wrap rate-limit / quota check-and-increment logic in SQLite `BEGIN IMMEDIATE` transactions to prevent TOCTOU bypasses.
- **Auth, Sessions & Comparisons:** Use `===`, strict `in_array(..., true)`, and `hash_equals()` for tokens/CSRF. Reject empty or placeholder secrets (`SET_*`, `GENERATE_*`). Harden sessions (`use_strict_mode=1`, `httponly`, `secure`, `samesite=Strict`). Rate-limit admin endpoints and check both `HTTP_AUTHORIZATION` and `REDIRECT_HTTP_AUTHORIZATION`.
- **Outbound cURL / SSRF:** Pin `https://` allowlisted hosts, enforce `CURLOPT_CONNECTTIMEOUT`, `CURLOPT_TIMEOUT`, `CURLOPT_SSL_VERIFYPEER => true`, `CURLOPT_SSL_VERIFYHOST => 2`, `CURLOPT_PROTOCOLS => CURLPROTO_HTTPS`, and `CURLOPT_FOLLOWLOCATION => false`.
- **Output & Errors:** Return generic errors to clients (`display_errors = Off`); never leak stack traces or paths. Use `htmlspecialchars($v, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8')` for HTML and `header('Content-Type: application/json; charset=utf-8')` + `X-Content-Type-Options: nosniff` for JSON.
- **cPanel `.htaccess`:** Use `Options -Indexes`, block dotfiles/backups/`.sqlite`/`.env`, use `Header always set` inside `<IfModule mod_headers.c>`, set `X-XSS-Protection "0"` (never `1; mode=block`), and avoid bare `php_flag` (breaks PHP-FPM).
