"""Optional real-browser QA. Requires Playwright and an installed browser."""
import argparse
import functools
import http.server
import tempfile
import threading
from pathlib import Path
from playwright.sync_api import sync_playwright
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from build_site import build


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--browser', choices=('chromium','firefox','webkit'), default='chromium')
    parser.add_argument('--executable-path')
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp); output = root / 'docs'; build(output)
        server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(http.server.SimpleHTTPRequestHandler, directory=root))
        worker = threading.Thread(target=server.serve_forever, daemon=True); worker.start()
        url = f'http://127.0.0.1:{server.server_port}/docs/'
        count = 0
        try:
            with sync_playwright() as p:
                kwargs = {'executable_path': args.executable_path} if args.executable_path else {}
                browser = getattr(p, args.browser).launch(**kwargs)
                for lang, query, result in [('en','backup','Backups, updates and recovery'),('ar','النسخ','النسخ الاحتياطي والترقية والاستعادة')]:
                    for width in (320, 768, 1440):
                        for scheme in ('light','dark'):
                            page = browser.new_page(viewport={'width':width,'height':900}, color_scheme=scheme)
                            errors = []; page.on('pageerror', lambda exc: errors.append(str(exc)))
                            response = page.goto(url+lang+'/getting-started.html'); assert response.status == 200
                            assert page.locator('html').get_attribute('dir') == ('rtl' if lang=='ar' else 'ltr')
                            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
                            page.keyboard.press('Tab'); assert page.locator('.skip').evaluate('(e) => e === document.activeElement')
                            page.keyboard.press('Enter'); assert page.locator('#content').evaluate('(e) => e === document.activeElement')
                            page.locator('#query').fill(query)
                            assert page.locator('#results').get_by_role('link',name=result).is_visible()
                            page.locator('#query').fill('no-such-document-012345'); assert page.locator('#results').is_hidden(); assert page.locator('#search-status').inner_text()
                            page.locator('#query').fill(''); assert page.locator('#search-status').inner_text()==''
                            page.locator('html').evaluate('(e) => e.style.fontSize="200%"'); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
                            page.locator('a[hreflang]').click(); assert page.locator('html').get_attribute('lang') != lang
                            assert not errors, errors
                            page.close(); count+=1
                context = browser.new_context(java_script_enabled=False)
                page = context.new_page(); page.goto(url+'ar/getting-started.html')
                assert page.locator('[data-search]').is_hidden(); page.locator('nav a[href="installation.html"]').click(); assert page.locator('h1').inner_text()=='تثبيت Vibress'
                count+=1; context.close(); browser.close()
        finally:
            server.shutdown(); server.server_close(); worker.join()
        print(f'{args.browser}: {count} browser scenarios passed')

if __name__=='__main__': main()
