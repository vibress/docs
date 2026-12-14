#!/usr/bin/env python3
"""Build allowlisted static documentation, without network access or dependencies."""
import argparse
import html
import json
import shutil
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
LANGS = ('en', 'ar')
SLUGS = ('getting-started', 'installation', 'operations', 'upgrades', 'developers', 'guides', 'versions')
COPY = {
    'en': dict(skip='Skip to content', brand='Vibress Docs', nav='Documentation', switch='العربية', search='Search documentation', empty='No matching pages', related='Related resources', preview='Documentation preview · Not a production release', version='Documentation versions', result='Matching pages'),
    'ar': dict(skip='انتقل إلى المحتوى', brand='توثيق Vibress', nav='التوثيق', switch='English', search='ابحث في التوثيق', empty='لا توجد صفحات مطابقة', related='موارد ذات صلة', preview='معاينة التوثيق · ليست إصدارًا إنتاجيًا', version='إصدارات التوثيق', result='الصفحات المطابقة'),
}

def esc(value):
    return html.escape(value, quote=True)


def checked_url(url):
    if url in {s + '.html' for s in SLUGS}:
        return url
    parsed = urlsplit(url)
    if parsed.scheme != 'https' or parsed.netloc != 'github.com' or not parsed.path.startswith('/vibress/') or parsed.query or parsed.fragment:
        raise ValueError(f'Unsupported documentation link: {url}')
    return url


def load_pages(lang):
    pages = json.loads((ROOT / 'site/content' / f'{lang}.json').read_text(encoding='utf-8'))
    if tuple(p['slug'] for p in pages) != SLUGS:
        raise ValueError(f'Invalid or unmatched page inventory for {lang}')
    for p in pages:
        if not p['title'].strip() or not p['summary'].strip() or not p['sections']:
            raise ValueError(f'Empty page: {lang}/{p["slug"]}')
        for section in p['sections']:
            if not section['title'].strip() or not section['paragraphs'] or not all(x.strip() for x in section['paragraphs']):
                raise ValueError('Empty section')
        for link in p['links']:
            checked_url(link['url'])
    return pages


def render(lang, page, pages):
    c = COPY[lang]
    other = 'ar' if lang == 'en' else 'en'
    direction = 'rtl' if lang == 'ar' else 'ltr'
    slug = page['slug']
    current = ' aria-current="page"'
    nav = ''.join(f'<li><a href="{p["slug"]}.html"{current if p["slug"] == slug else ""}>{esc(p["title"])}</a></li>' for p in pages)
    search = ''.join(f'<li><a href="{p["slug"]}.html">{esc(p["title"])}</a><p>{esc(p["summary"])}</p></li>' for p in pages)
    sections = ''.join(f'<section><h2>{esc(s["title"])}</h2>' + ''.join(f'<p>{esc(p)}</p>' for p in s['paragraphs']) + '</section>' for s in page['sections'])
    links = ''.join(f'<li><a href="{esc(checked_url(l["url"]))}">{esc(l["label"])}</a></li>' for l in page['links'])
    return f'''<!doctype html>
<html lang="{lang}" dir="{direction}">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex,nofollow"><meta name="description" content="{esc(page['summary'])}"><title>{esc(page['title'])} · Vibress Docs</title><link rel="stylesheet" href="../assets/docs.css"><script defer src="../assets/search.js"></script></head>
<body><a class="skip" href="#content">{esc(c['skip'])}</a>
<header><div class="header-inner"><a class="brand" href="getting-started.html">{esc(c['brand'])}</a><div class="header-links"><a href="versions.html">{esc(c['version'])}</a><a href="../{other}/{slug}.html" lang="{other}" hreflang="{other}">{esc(c['switch'])}</a></div></div></header>
<div class="layout"><aside><nav aria-label="{esc(c['nav'])}"><ul>{nav}</ul></nav></aside>
<main id="content" tabindex="-1"><p class="notice">{esc(c['preview'])}</p>
<section class="search" data-search hidden><label for="query">{esc(c['search'])}</label><input id="query" type="search" autocomplete="off" aria-controls="results"><p id="search-status" role="status" data-empty="{esc(c['empty'])}" data-result="{esc(c['result'])}"></p><ul id="results" hidden>{search}</ul></section>
<h1>{esc(page['title'])}</h1><p class="lead">{esc(page['summary'])}</p>{sections}<section><h2>{esc(c['related'])}</h2><ul>{links}</ul></section></main></div>
<footer><a href="https://github.com/vibress/vibress">Vibress Core</a> · <a href="https://github.com/vibress/vibress/releases">Releases / الإصدارات</a></footer></body></html>
'''


def build(output):
    # A fresh directory avoids stale pages and accidental deletion of caller files.
    output.mkdir(parents=True, exist_ok=False)
    assets = output / 'assets'
    assets.mkdir()
    for name in ('docs.css', 'search.js'):
        shutil.copyfile(ROOT / 'site/assets' / name, assets / name)
    for lang in LANGS:
        pages = load_pages(lang)
        directory = output / lang
        directory.mkdir()
        for page in pages:
            (directory / (page['slug'] + '.html')).write_text(render(lang, page, pages), encoding='utf-8')
    (output / 'index.html').write_text('''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Vibress Docs</title><link rel="stylesheet" href="assets/docs.css"></head><body><main class="welcome"><h1>Vibress Docs</h1><p>Documentation preview</p><p lang="ar" dir="rtl">معاينة التوثيق</p><p><a href="en/getting-started.html" hreflang="en">English</a></p><p><a href="ar/getting-started.html" lang="ar" hreflang="ar">العربية</a></p></main></body></html>
''', encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    build(parser.parse_args().output)
