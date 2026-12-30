---
name: web-security-guard
description: >
  Comprehensive web application security skill for Vanilla PHP, Vanilla JavaScript,
  REST/JSON APIs, SQLite/SQL backends, file/media uploads, and Apache/cPanel deployments.
  Combines OWASP Top 10:2025, ASVS 5.0, Semgrep proactive secure coding, PHP source-to-sink
  taint auditing, JS DOM hardening, Trail of Bits insecure-defaults & differential review,
  and anti-rationalization guardrails. Use proactively whenever writing, modifying,
  refactoring, configuring, or reviewing any web code (.php, .js, .html, .htaccess,
  config files, APIs, auth, uploads, or deployment scripts).
version: 1.0.0
license: MIT
---

# Web Security Guard (PHP / JS / API / cPanel)

## Core Mandate

Apply security-by-default on **every** code edit, feature addition, bug fix, or deployment change—not only when the user explicitly says "audit" or "security". For lightweight, framework-free stacks (such as Vanilla PHP + Vanilla JS on cPanel), there is no framework middleware, ORM, or template auto-escaper to rescue mistakes; every single sink must be guarded explicitly.

## Reference Routing (Progressive Disclosure)

Load only the reference file(s) relevant to the files being created or edited:

| Trigger / File Type | Reference File to Read |
| :--- | :--- |
| Any web feature design, auth, session, access control, headers, or compliance check | `references/owasp-2025-asvs5.md` |
| Any `.php` file, API endpoint, SQLite/SQL query, `curl`/HTTP client, session, rate limit | `references/php-sinks-and-patterns.md` |
| Any `.js` or `.html` file, DOM rendering, `fetch`, media playback, client upload | `references/js-dom-and-browser.md` |
| `.htaccess`, `config*.php`, deployment guide, public/private directory separation | `references/cpanel-apache-hardening.md` |
| Pre-deploy audit, git diff review, placeholder/default check, threat modeling | `references/audit-and-insecure-defaults.md` |
| Installing or auditing third-party agent skills or hooks | `references/supply-chain-skill-safety.md` |

---

## Mandatory 5-Step Workflow (On Every Change)

### Step 1: Identify Trust Boundaries & Attack Surface
Before editing, map:
- **Public vs. Private boundary** (e.g., `public_html/reels/` is untrusted web-accessible space; `reels-private/` is outside webroot for `config.php`, secrets, and SQLite DB).
- **Untrusted inputs**: `$_GET`, `$_POST`, `$_REQUEST`, `$_COOKIE`, `$_SERVER` headers (`HTTP_*`), `php://input`, file metadata (`name`, `type`, `size`), query params, and JSON responses from external APIs.
- **Privileged operations**: admin endpoints, direct-upload token minting, database mutations, outbound HTTP requests (`curl`), filesystem operations.

### Step 2: Apply Proactive Secure Coding While Writing
Follow the language-specific rules in `references/php-sinks-and-patterns.md` and `references/js-dom-and-browser.md`:
- **Never** trust client-supplied MIME types, file sizes, or forwarded IP headers (`X-Forwarded-For`) unless behind an explicitly configured trusted proxy.
- **Always** use parameterized SQL queries (`PDO::prepare`), strict comparisons (`===`), constant-time secret comparison (`hash_equals`), context-aware output encoding (`htmlspecialchars(..., ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8')`), and safe DOM APIs (`textContent`, `document.createElement`).
- **Always** fail closed: reject default/placeholder secrets (e.g., `SET_*`, `GENERATE_*`, empty strings), enforce explicit timeouts and TLS verification on outbound cURL, and wrap read-modify-write rate limits in atomic transactions (`BEGIN IMMEDIATE` in SQLite).

### Step 3: Differential & Source-to-Sink Trace
For every modified line, trace each untrusted source to every sink:
1. Does untrusted input reach SQL, shell execution, `include`/`require`, filesystem path, `unserialize`, `eval`, or `curl` URL?
2. Does untrusted data reach HTML, JS inline script, `innerHTML`, `href`/`src`, or HTTP response headers?
3. Are authentication, authorization, CSRF protection, body-size limits, and rate limits enforced **before** expensive operations or state changes?

### Step 4: Adversarial False-Positive Filter (4-Condition Gate)
When auditing or reporting vulnerabilities, only report a finding if **all 4 conditions** hold:
1. **Concrete source & sink**: Exact file path, line/function, and untrusted entry point are verified in actual code.
2. **No effective barrier**: Existing sanitization, parameterization, `hash_equals`, or framework/server controls do not neutralize the path.
3. **Realistic exploit path**: An attacker within the threat model can plausibly trigger it (devil's-advocate check: actively try to disprove your own finding first).
4. **Clear impact & actionable fix**: Explain the security impact (mapped to OWASP Top 10:2025 / ASVS 5.0) and provide minimal, drop-in remediated code.

### Step 5: Verify & Confirm
- Run syntax check (`php -l`) and static analysis (`semgrep scan` if installed) on every modified file.
- Verify no real secrets (`config.php`, `.env`, API tokens) were written into webroot, sample configs, logs, or git-tracked files.
- Confirm `.htaccess` and security headers remain intact and never emit deprecated `X-XSS-Protection: 1; mode=block` (use `0` or omit).

---

## Anti-Rationalization Guardrails

Do **not** skip security controls using any of these common rationalizations:

| Rationalization (Forbidden Excuse) | Required Reality & Action |
| :--- | :--- |
| "This is just a small 6-file script / MVP." | Small framework-free PHP/JS scripts are the #1 target for automated exploit bots on shared hosting. Apply full baseline hardening. |
| "It's only an internal or obscure admin endpoint." | Security by obscurity fails. Enforce strong non-default tokens, `hash_equals`, rate limiting, body-size caps, and HTTPS on every admin route. |
| "The frontend already validates file size/MIME/input." | Client-side validation is UX only. Attackers call `api.php` directly with `curl`. Re-validate strictly on the server. |
| "The user only asked for a quick UI or feature tweak." | Feature tweaks routinely introduce DOM XSS, broken auth, or missing CSRF. Always run Step 2–3 on every diff. |
| "Adding `X-XSS-Protection: 1; mode=block` is safer." | Deprecated and harmful in older browsers (can introduce XS-Leaks). OWASP recommends `X-XSS-Protection: 0` plus a strict `Content-Security-Policy`. |
| "I'll add rate limiting / timeouts / CSP later." | Deferred security is never added. Ship secure defaults immediately. |
| "SQLite doesn't need concurrency protection." | Concurrent requests hit read-then-write race conditions (e.g., bypassing daily rate limits). Use `BEGIN IMMEDIATE` transactions. |

---

## Output Format for Security Reviews

When asked for a security review or pre-deployment audit, structure output strictly as:
1. **Trust-Boundary Summary** (public vs. private assets and entry points).
2. **Confirmed Findings** sorted by severity (`Critical` -> `High` -> `Medium` -> `Low`), each with:
   - File & symbol location
   - OWASP 2025 / ASVS 5.0 reference
   - Concrete exploit scenario
   - Minimal, verified fix
3. **Hardening & Deployment Checklist** (`.htaccess`, file permissions `600`/`750`, PHP `display_errors=0`, secret rotation).
