# Pre-Deploy Audit, Insecure Defaults & Threat Modeling

Synthesizes `trailofbits/skills` (`insecure-defaults` & `differential-review`), `getsentry/skills` (`security-model`), and `cloudflare/security-audit-skill` (adversarial validation).

## 1. Insecure Defaults Audit Checklist (Fail-Open Detection)
Inspect every config, PHP file, and JS file for fail-open defaults:
- [ ] **Placeholder Secrets Accepted?** Does `api.php` work if `admin_token` is still `'GENERATE_LONG_RANDOM_SECRET'` or empty? (Must fail closed with HTTP 500.)
- [ ] **Wildcard CORS?** Is `Access-Control-Allow-Origin: *` combined with credentials or sensitive endpoints?
- [ ] **Debug/Error Leaks?** Are exception messages (`$e->getMessage()`), file paths, or `phpinfo()` exposed to clients?
- [ ] **Permissive Fallbacks?** Patterns like `$val = $config['secret'] ?? 'default'`, `CURLOPT_SSL_VERIFYPEER => false`, or `status = 'published'` by default instead of `'pending'`.
- [ ] **Missing Limits?** Unbounded `php://input` reads, unbounded SQL `SELECT` without `LIMIT`, missing rate limits on authentication/admin routes, missing cURL timeouts.
- [ ] **Entry-Point Collisions?** Does including a shared file (e.g., `require 'api.php'` inside `index.php`) prematurely execute routing or `exit;`?

## 2. Differential Security Review (Before Every Commit or ZIP Release)
When reviewing a diff (`git diff`):
1. Classify each changed file by risk tier:
   - **High:** `api.php`, `config*.php`, `.htaccess`, auth/CSRF/rate-limit/upload handlers.
   - **Medium:** `app.js`, `index.php`, SQL schema migrations.
   - **Low:** `style.css`, documentation.
2. Check whether any security invariant was weakened (removed `hash_equals`, relaxed allowlist, removed `htmlspecialchars`, added `innerHTML`).
3. Verify new endpoints inherit ALL existing controls (CSRF, rate limit, body cap, strict JSON headers, error boundary).

## 3. Adversarial Validation Protocol (Zero-Noise Reporting)
Before presenting any vulnerability finding, play the **Devil's Advocate**:
- Try to prove the finding is *not* exploitable (e.g., "Is this variable actually constrained to an integer earlier?", "Does `PDO::prepare` already neutralize this SQL input?", "Is this file outside `public_html`?").
- Drop speculative or low-confidence warnings (confidence < 8/10) unless clearly labeled as defense-in-depth hardening.

## 4. Living `SECURITY_MODEL.md` Template
For any growing site, keep a short `SECURITY_MODEL.md` documenting:
- **Assets to protect:** API tokens, admin token, SQLite database, Cloudflare Stream quota.
- **Trust boundaries:** Browser -> `public_html/reels/` -> `reels-private/` -> External API (`api.cloudflare.com`).
- **Attacker profiles:** Unauthenticated internet bot (quota abuse, XSS, SQLi, scanning `.env`/`.git`), malicious uploader (oversized/non-video payload, fake MIME, XSS in title/author), brute-force attacker targeting `action=admin`.
