# Project Security Policy for Anthropic `security-guidance` Plugin

In addition to built-in JavaScript/HTML checks, enforce the following on every PHP, JS, and Apache config diff in this repository:
1. Block or flag dangerous PHP sinks (`eval`, `exec`, `shell_exec`, `system`, `passthru`, `proc_open`, `unserialize`, `extract`, dynamic `include`/`require`, unparameterized SQL).
2. Require `hash_equals` for token/CSRF checks, strict `===` comparisons, bounded `php://input` reads, hardened `session_set_cookie_params`, and explicit cURL timeouts + TLS verification.
3. Require atomic SQLite transactions (`BEGIN IMMEDIATE`) for rate limits and reject placeholder secrets (`SET_*`, `GENERATE_*`) fail-closed.
4. Require HTTPS hostname validation on dynamic JS media/upload URLs (`v.src`, `fetch(d.url)`).
5. Flag `X-XSS-Protection: 1; mode=block`, `Options +Indexes`, bare `php_flag` in `.htaccess`, or real secrets placed inside `public_html/` or `config.sample.php`.
