---
paths:
  - "**/*.js"
  - "**/*.mjs"
  - "**/*.html"
---
# Mandatory Client-Side JavaScript & DOM Security Rules

- **Zero DOM XSS:** Never pass untrusted or API-sourced data to `innerHTML`, `outerHTML`, `insertAdjacentHTML`, `document.write`, `eval`, `new Function`, or string-argument `setTimeout`/`setInterval`. Use `textContent` and `document.createElement`.
- **URL Allowlisting:** Before assigning any URL to `href`, `src`, `action`, `poster`, or calling `fetch(dynamicUrl)`, parse with `new URL(...)` and verify `protocol === 'https:'` (or safe relative path) and expected hostname allowlist. Block `javascript:` and `data:`.
- **CSP & External Assets:** Avoid inline scripts/event handlers (`onclick=`). Require `integrity="sha384-..."` and `crossorigin="anonymous"` on any external CDN `<script>` or `<link>`.
- **Secrets & Error Handling:** Never store admin tokens or API keys in `localStorage`, `sessionStorage`, or frontend bundles. Safely handle non-JSON error responses from `fetch()`.
