# Static Deployment Readiness (`vibress/docs`)

> **Publication Status:** `RELEASE_PUBLICATION_FROZEN` — This document specifies static build outputs, recommended HTTP headers, and pre-launch checks. No public site deployment, custom-domain cutover, or CI publish workflow is active until explicit Project Owner authorization.

---

## 1. Deterministic Static Build

The documentation site is built with Python 3.11+ using only the Python standard library (zero network calls, zero third-party packages):

```sh
python3 -B scripts/build_site.py /tmp/vibress-docs-out
```

`build_site.py` requires a fresh (non-existent) target directory to avoid stale artifacts or accidental overwrites.

### Allowlisted Output Structure

```text
<output>/
├── index.html
├── assets/
│   ├── docs.css
│   └── search.js
├── en/
│   ├── getting-started.html
│   ├── installation.html
│   ├── operations.html
│   ├── upgrades.html
│   ├── developers.html
│   ├── guides.html
│   └── versions.html
└── ar/
    ├── getting-started.html
    ├── installation.html
    ├── operations.html
    ├── upgrades.html
    ├── developers.html
    ├── guides.html
    └── versions.html
```

- All pages are static HTML5 with local relative assets (`../assets/docs.css`, `../assets/search.js`).
- Arabic pages emit `lang="ar" dir="rtl"`; English pages emit `lang="en" dir="ltr"`.
- Preview builds emit `<meta name="robots" content="noindex,nofollow">` until public launch is explicitly authorized.

---

## 2. Recommended Static Host Headers

Configure the static host (e.g. Cloudflare Pages, NGINX, Caddy, or GitHub Pages behind CDN) with strict security headers and deterministic caching:

```text
/*
  Content-Security-Policy: default-src 'none'; style-src 'self'; script-src 'self'; img-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'
  X-Content-Type-Options: nosniff
  X-Frame-Options: DENY
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=()

/*.html
  Cache-Control: public, max-age=300, must-revalidate
  Content-Type: text/html; charset=utf-8

/assets/*
  Cache-Control: public, max-age=3600, must-revalidate
```

---

## 3. Pre-Launch Verification Checklist

Run all checks locally before authorizing public deployment:

```sh
TMPDIR=/private/tmp python3 -B -m unittest discover -s tests -v
node --check site/assets/search.js
node --test tests/test_search.cjs
python3 -B scripts/build_site.py /tmp/vibress-docs-verify && rm -rf /tmp/vibress-docs-verify
```

Optional cross-browser QA (requires Playwright):

```sh
python3 -B tests/test_browser.py --browser chromium
python3 -B tests/test_browser.py --browser firefox
python3 -B tests/test_browser.py --browser webkit
```

## 4. Cutover & Rollback Gate

- **Before Cutover:** Obtain explicit Project Owner authorization for public hosting, custom domain, indexing (`noindex,nofollow` removal), and licensing.
- **After Live Cutover:** Merge the companion Core DRAFT PR (`cutover/retire-core-public-docs`) to replace mirrored Core guides with `vibress/docs` pointers.
- **Rollback:** Revert the static host release to the previous immutable build artifact or re-enable Core guide mirrors if needed.
