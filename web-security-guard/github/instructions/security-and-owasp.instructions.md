---
applyTo: "**/*.php,**/*.js,**/*.html,**/.htaccess"
---
# Web Security Guard (OWASP Top 10:2025 + ASVS 5.0 + cPanel)

Enforce these controls on every edit:
- **PHP:** Parameterized `PDO::prepare`, strict `===` and `hash_equals()`, bounded `php://input` JSON reads, hardened PHP sessions (`httponly`, `secure`, `samesite=Strict`, `use_strict_mode=1`), atomic SQLite `BEGIN IMMEDIATE` rate limits, rate-limited admin auth, fail-closed rejection of placeholder secrets, and cURL with explicit timeouts, `CURLPROTO_HTTPS`, and TLS verification enabled. No `eval`, `exec`, `unserialize`, `extract`, or dynamic `include`.
- **JavaScript / HTML:** Zero `innerHTML`/`outerHTML`/`insertAdjacentHTML`/`document.write`/`eval`. Use `textContent` and `document.createElement()`. Enforce HTTPS + hostname allowlisting on dynamic media/upload URLs. Require SRI on CDN scripts.
- **Apache / cPanel:** Keep secrets and SQLite outside `public_html/`. Enforce `Options -Indexes`, dotfile blocking, modern security headers (`CSP`, `nosniff`, `DENY`, `Referrer-Policy`, `X-XSS-Protection: 0` — never `1; mode=block`).
