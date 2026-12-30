# Vanilla JavaScript & Browser Security Reference

Synthesizes Semgrep JS rules, Anthropic `security-guidance` DOM patterns, and OWASP client-side hardening.

## 1. Forbidden DOM & Code Execution Sinks
Never pass API responses, URL parameters, `localStorage`, or user input into:
- `element.innerHTML = ...`
- `element.outerHTML = ...`
- `element.insertAdjacentHTML(...)`
- `document.write(...)` / `document.writeln(...)`
- `eval(...)`, `new Function(...)`, `setTimeout("string", ...)`, `setInterval("string", ...)`
- `location.href = userUrl`, `window.open(userUrl)` without protocol allowlist

**Safe defaults:**
- Use `element.textContent` for text rendering.
- Construct elements with `document.createElement(...)`, set attributes explicitly, and mount with `replaceChildren(...)` or `append(...)`.
- If rich HTML is ever strictly unavoidable, sanitize with DOMPurify (`DOMPurify.sanitize(html)`).

## 2. URL & Media Source Validation (Prevent `javascript:` / Open Redirect / Exfiltration)
Even when data comes from your own API, validate URLs before assigning to `video.src`, `img.src`, `a.href`, or `fetch(uploadUrl)`:

```javascript
// SECURE: validate protocol and allowed hostnames before setting media src or uploading
function isAllowedHttpsUrl(rawUrl, allowedHosts) {
  try {
    const u = new URL(rawUrl, window.location.origin);
    if (u.protocol !== 'https:') return false;
    return allowedHosts.some(
      host => u.hostname === host || u.hostname.endsWith('.' + host)
    );
  } catch {
    return false;
  }
}

// Example for playback URL:
if (isAllowedHttpsUrl(x.playback, ['videodelivery.net', 'cloudflarestream.com'])) {
  v.src = x.playback;
}

// Example for direct upload URL:
if (!isAllowedHttpsUrl(d.url, ['upload.videodelivery.net', 'cloudflarestream.com'])) {
  throw new Error('آدرس آپلود نامعتبر است');
}
```

## 3. Safe `fetch()` & Response Handling
- Always check `r.headers.get('content-type')` or safely handle non-JSON error bodies (`500`/`502` HTML from cPanel/Apache) so `r.json()` doesn't throw opaque parse errors.
- Send CSRF tokens via custom header (`X-CSRF-Token`) with `credentials: 'same-origin'`.
- Never store `admin_token` or long-lived secrets in `localStorage`, `sessionStorage`, query strings, or client-side JS bundles.

## 4. External Resources, Inline Scripts & CSP Compatibility
- Keep JS in external `.js` files (like `app.js` with `defer`) and styles in external `.css` files (`style.css`) so strict CSP (`script-src 'self'; style-src 'self'`) works without `'unsafe-inline'`.
- Any third-party CDN script MUST include Subresource Integrity:
  `<script src="https://..." integrity="sha384-..." crossorigin="anonymous"></script>`
- Avoid inline event handlers (`onclick="..."`, `onerror="..."`). Always use `addEventListener`.

## 5. Prototype Pollution & Object Safety
- Never recursively merge untrusted JSON objects into target objects without rejecting `__proto__`, `constructor`, and `prototype` keys.
- Use `Object.create(null)` or `Map` for user-keyed lookup dictionaries.
