# cPanel & Apache Hardening Reference

Most generic agent security skills assume Docker/Kubernetes/Next.js and miss shared-hosting cPanel realities. Apply these controls to every cPanel PHP/JS deployment.

## 1. Mandatory Directory & Permission Architecture

```text
/home/<CPANEL_USER>/
├── reels-private/              # chmod 750 (OUTSIDE public_html — NEVER web-accessible)
│   ├── config.php              # chmod 600 (real secrets; NEVER commit to git)
│   ├── reels.sqlite            # chmod 660 (SQLite DB; plus -wal / -shm files)
│   └── error.log               # chmod 640 (private PHP error log)
└── public_html/
    └── reels/                  # chmod 755 (web-accessible root)
        ├── .htaccess           # chmod 644 (hardening rules & security headers)
        ├── index.php           # chmod 644
        ├── api.php             # chmod 644
        ├── app.js              # chmod 644
        └── style.css           # chmod 644
```

**Critical rules:**
- `config.sample.php` contains ONLY non-functional placeholders and is never copied with real secrets into `public_html/`.
- Verify relative path traversal to `reels-private/` uses fixed `dirname(__DIR__, N)` (never user input) and check `is_file()` before `require`.
- Never place `.sqlite`, `.db`, `.env`, `.log`, `.bak`, or `.zip` deployment archives inside `public_html/`.

## 2. Apache `.htaccess` Hardening Rules (cPanel Shared Hosting)

Always verify that `mod_headers` and `AllowOverride FileInfo` are active on the host; wrap `Header` directives in `<IfModule mod_headers.c>` so Apache does not throw 500 errors if a module differs.

Key directives:
1. **Disable Directory Listing & Server Signature:** `Options -Indexes`
2. **Block Dotfiles, Backups, SQLite, Logs & Config Leaks:** Deny access to `.env`, `.git`, `.sqlite`, `.bak`, `.sql`, `config.php`, `README*.md`.
3. **Pass `Authorization` Header to PHP-FPM / CGI:** On many cPanel servers, Apache strips `HTTP_AUTHORIZATION` unless explicitly forwarded via `SetEnvIf` / `RewriteRule`.
4. **Enforce Modern Security Headers (`Header always set` so error responses 4xx/5xx are also covered):**
   - `X-Content-Type-Options "nosniff"`
   - `X-Frame-Options "DENY"`
   - `Referrer-Policy "strict-origin-when-cross-origin"` (or `"same-origin"` for API)
   - `Permissions-Policy "camera=(), microphone=(), geolocation=()"`
   - `X-XSS-Protection "0"` (**NEVER** use `1; mode=block` — deprecated by OWASP!)
   - `Content-Security-Policy` tailored to the app's exact media/upload origins (e.g., `videodelivery.net`, `cloudflarestream.com`).
5. **Disable PHP Error Display in Production:** Set `php_flag display_errors Off` (or in cPanel MultiPHP INI Editor / `.user.ini` when running PHP-FPM, since `php_flag` in `.htaccess` causes HTTP 500 under PHP-FPM!).

> **cPanel PHP-FPM Gotcha:** Do NOT put `php_flag` or `php_value` directly in `.htaccess` without `<IfModule mod_php.c>`, because modern cPanel accounts typically run PHP-FPM/EA-PHP CGI where bare `php_flag` causes a 500 Internal Server Error. Put PHP INI directives in `.user.ini` or cPanel MultiPHP INI Editor instead.

## 3. Ready-to-Use `.user.ini` for cPanel PHP-FPM
```ini
display_errors = Off
display_startup_errors = Off
log_errors = On
expose_php = Off
session.cookie_httponly = 1
session.cookie_secure = 1
session.cookie_samesite = Strict
session.use_strict_mode = 1
```
