# Mandatory Web Security Policy (PHP / JS / API / cPanel)

Apply these rules on **every** code edit, feature change, or config update—even if security is not mentioned in the user's prompt:

1. **Trust Boundaries & Secrets:** Keep `reels/` (or `public_html/`) strictly public and `reels-private/` outside webroot. Never write real tokens, passwords, or `config.php` into public folders, sample configs, or git. Fail closed if placeholder secrets (`SET_*`, `GENERATE_*`) remain.
2. **Proactive Security on Every Diff:** Prevent OWASP Top 10:2025 vulnerabilities in every change—parameterized `PDO` queries, `===` & `hash_equals()`, hardened PHP sessions + CSRF, bounded `php://input` JSON reads, atomic SQLite rate limits (`BEGIN IMMEDIATE`), strict TLS + timeouts on `curl`, UTF-8 `htmlspecialchars()`, safe DOM APIs (`textContent`, never `innerHTML`), and HTTPS host allowlisting on URLs.
3. **cPanel / Apache Hardening:** Maintain `.htaccess` (`Options -Indexes`, dotfile/backup blocking, modern headers, `X-XSS-Protection: 0` — never `1; mode=block`) and put PHP-FPM settings in `.user.ini` rather than bare `php_flag`.
4. **Deep Reference:** Consult the `web-security-guard` skill (`SKILL.md` and its `references/`) before modifying auth, uploads, cURL, SQL, `.htaccess`, or preparing a release.
