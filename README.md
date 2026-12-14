# Vibress docs

Official documentation and onboarding · التوثيق الرسمي وأدلة البدء

**Status:** Foundation draft; no independently released artifact.

Own user-facing navigation, translation and versioned guides; Core remains authoritative for runtime contracts.

Read [English getting started](en/getting-started.md), [دليل البدء بالعربية](ar/getting-started.md), or browse the [imported reference guides](guides/README.md).

## Ecosystem

- [Core](https://github.com/vibress/vibress) — authoritative implementation and release assets.
- [Core releases](https://github.com/vibress/vibress/releases) — select an explicitly supported version.
- [Core self-hosting](https://github.com/vibress/vibress/blob/main/docs/deployment/SELF_HOSTING.md)
- [Security reporting](SECURITY.md) · [Contributing](CONTRIBUTING.md)

No download URL, package name, install command or compatibility claim is advertised as available until the corresponding artifact has been authorized and verified. This repository foundation does not authorize publication.

## بالعربية

التوثيق الرسمي وأدلة البدء. هذا المستودع في مرحلة التأسيس؛ لا يمثل إصدارًا متاحًا للتثبيت. المصدر الأساسي للتنفيذ والإصدارات هو مستودع Core.

## License

Proposed MIT license: see [LICENSE.proposed](LICENSE.proposed). Adoption and publication require the repository owner's decision.

## Documentation site preview

Build with Python 3.11+ (standard library only):

```sh
python3 -B scripts/build_site.py /tmp/vibress-docs-preview
python3 -m http.server 8000 --bind 127.0.0.1 --directory /tmp/vibress-docs-preview
```

Open `http://127.0.0.1:8000/`. Choose English or Arabic. The build requires a fresh output directory; only its generated HTML and local assets are intended for preview hosting. The existing Markdown onboarding guides remain available. The site content lives in `site/content/en.json` and `site/content/ar.json`, with matching page identifiers. Search covers titles and summaries locally; all navigation remains available without JavaScript. The versions page links to released tagged documentation without presenting this preview as a released version.

Validation:

```sh
python3 -B -m unittest discover -s tests -p test_site.py -v
node --check site/assets/search.js
node --test tests/test_search.cjs
# Optional browser QA after installing Playwright and its browsers:
python3 -B tests/test_browser.py --browser chromium
```

Repeat optional browser QA with Firefox and WebKit. No production deployment workflow or publish authorization is included. Preview pages explicitly request no indexing. Review the versioned release instructions, public visibility, licensing and hosting before launch.

## Continuous integration

`Documentation checks` runs on pull requests targeting `main`, pushes to `main`
and the initial documentation feature branch, and manual dispatch. Static checks
validate the generated output and search. Three isolated Playwright jobs exercise
Chromium, Firefox and WebKit. The workflow has read-only repository permissions,
no deployment job, and retains a preview artifact for seven days. Preview artifacts
are subject to repository access controls; they are not a published website.
