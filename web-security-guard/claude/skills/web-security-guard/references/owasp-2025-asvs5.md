# OWASP Top 10:2025 & ASVS 5.0 Web Security Reference

## OWASP Top 10:2025 Checklist Mapped to Lightweight PHP/JS Apps

| Category (2025) | Core Requirement for Vanilla PHP/JS + cPanel |
| :--- | :--- |
| **A01: Broken Access Control** | Deny by default. Authenticate & authorize every state-changing or admin action server-side. Never derive file paths from user input (Path Traversal). Enforce CSRF tokens on cookie/session-authenticated POST/PUT/DELETE endpoints. |
| **A02: Security Misconfiguration** | `display_errors = 0`, `expose_php = Off`, `Options -Indexes` in `.htaccess`, block dotfiles and backup files, reject placeholder secrets, set modern security headers (`CSP`, `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy`, `X-XSS-Protection: 0`). |
| **A03: Software Supply Chain Failures** | Pin exact versions for any third-party CDN scripts and require Subresource Integrity (`integrity="sha384-..."` + `crossorigin="anonymous"`). Prefer zero external runtime scripts when possible. |
| **A04: Cryptographic Failures** | Enforce HTTPS (`HSTS` on production HTTPS domains), generate tokens with `random_bytes(32)`, compare secrets with `hash_equals()`, never disable TLS verification in cURL (`CURLOPT_SSL_VERIFYPEER => true`, `CURLOPT_SSL_VERIFYHOST => 2`). |
| **A05: Injection** | Parameterized queries via `PDO::prepare` with `PDO::ATTR_EMULATE_PREPARES => false`. Zero dynamic SQL interpolation. Context-aware output encoding in HTML (`htmlspecialchars` UTF-8) and safe DOM APIs (`textContent`) in JS. Never pass untrusted input to shell or `eval`. |
| **A06: Insecure Design** | Enforce business-logic limits server-side: rate limiting (including on admin/login endpoints), payload size limits (`php://input` read caps), pending-by-default moderation queues, atomic SQLite transactions for quotas. |
| **A07: Authentication Failures** | Harden PHP session cookies (`secure`, `httponly`, `samesite`, `use_strict_mode=1`). Use high-entropy random admin tokens (>= 32 bytes hex/base64), reject default placeholder tokens, rate-limit failed auth attempts, regenerate session ID on privilege elevation. |
| **A08: Software or Data Integrity Failures** | Validate JSON schemas and data types strictly (`is_array`, explicit key/type/length checks). Avoid `unserialize()` on untrusted input. Verify uploaded media metadata and enforce server-side upload constraints (size, duration, signed URLs if required). |
| **A09: Security Logging & Alerting Failures** | Log auth failures, rate-limit triggers, and server errors to a private log outside `public_html` (`error_log`), never to HTTP responses. Never log secrets, `Authorization` headers, or full session tokens. |
| **A10: Mishandling of Exceptional Conditions** | Fail closed on all exceptions (missing config, DB lock, upstream API error). Return generic Persian/localized error messages to clients (`500`/`502`), never stack traces, file paths, or SQL error strings. |

---

## OWASP ASVS 5.0 (May 2025) High-Priority Controls for This Stack

Use inline comments referencing ASVS where helpful during audits:

- **ASVS 1.2.1 – 1.2.3 (Context-Aware Output Encoding):** Encode outputs specifically for HTML body, HTML attributes, URL components (`rawurlencode`), or JSON (`json_encode` with `Content-Type: application/json; charset=utf-8` + `X-Content-Type-Options: nosniff`).
- **ASVS 2.2 (Input Validation):** Positive allowlist validation on length (`mb_strlen`), charset, numeric range, and enum/allowlist values before business logic.
- **ASVS 3.4 (Cookie & Session Security):** Configure `session_set_cookie_params` with `secure => true` (on HTTPS), `httponly => true`, `samesite => 'Strict'` (or `'Lax'` if cross-site GET navigation requires it), plus `ini_set('session.use_strict_mode', '1')`.
- **ASVS 3.5 (CSRF Defense):** Synchronizer token stored in session (`random_bytes(32)`), transmitted via custom header (`X-CSRF-Token`) and validated with `hash_equals()`. Never mint or mutate state on `GET`.
- **ASVS 4.1 (HTTP Security Headers):** Set `Content-Security-Policy`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `Cache-Control: no-store` on API/authenticated responses, and frame protections (`frame-ancestors 'none'` + `X-Frame-Options: DENY`).
- **ASVS 5.2 – 5.3 (File & Media Uploads):** Never store user-uploaded executables inside `public_html`. If delegating to external storage (e.g., Cloudflare Stream Direct Upload), enforce max size/duration in the server-signed upload request and restrict accepted MIME types to an explicit allowlist.
- **ASVS 13.2 (SSRF & Outbound Requests):** Allowlist outbound destinations (scheme `https` + fixed hostnames), enforce connect/total timeouts, restrict cURL protocols (`CURLPROTO_HTTPS`), and disable open redirects (`CURLOPT_FOLLOWLOCATION => false`) unless re-validating every hop.
