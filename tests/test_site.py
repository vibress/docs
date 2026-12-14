import importlib.util
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('build_site', ROOT / 'scripts/build_site.py')
site = importlib.util.module_from_spec(spec)
spec.loader.exec_module(site)


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.html = {}
        self.headings = 0
        self.ids = set()
        self.current = 0
        self.robots = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'html':
            self.html = a
        if tag == 'h1':
            self.headings += 1
        if 'id' in a:
            assert a['id'] not in self.ids
            self.ids.add(a['id'])
        if a.get('aria-current') == 'page':
            self.current += 1
        if tag == 'meta' and a.get('name') == 'robots':
            self.robots = a.get('content') == 'noindex,nofollow'
        for k in ('href', 'src'):
            if k in a:
                self.links.append(a[k])


class SiteTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.out = Path(self.temp.name) / 'site'
        site.build(self.out)

    def test_allowlisted_outputs(self):
        expected = {'index.html', 'assets/docs.css', 'assets/search.js'} | {f'{lang}/{slug}.html' for lang in site.LANGS for slug in site.SLUGS}
        self.assertEqual({str(p.relative_to(self.out)) for p in self.out.rglob('*') if p.is_file()}, expected)

    def test_all_local_links_and_fragments(self):
        for path in self.out.rglob('*.html'):
            p = PageParser(); p.feed(path.read_text())
            for link in p.links:
                if link.startswith('#'):
                    self.assertIn(link[1:], p.ids)
                elif not urlsplit(link).scheme:
                    self.assertTrue((path.parent / link).resolve().is_file(), (path, link))
                    self.assertTrue((path.parent / link).resolve().is_relative_to(self.out))

    def test_language_direction_and_landmarks(self):
        for lang in site.LANGS:
            for slug in site.SLUGS:
                p = PageParser(); p.feed((self.out / lang / f'{slug}.html').read_text())
                self.assertEqual(p.html, {'lang': lang, 'dir': 'rtl' if lang == 'ar' else 'ltr'})
                self.assertEqual(p.headings, 1)
                self.assertEqual(p.current, 1)
                self.assertIn('content', p.ids)
                self.assertIn('query', p.ids)
                self.assertTrue(p.robots)

    def test_escape_and_link_policy(self):
        self.assertEqual(site.esc('<script>"'), '&lt;script&gt;&quot;')
        for url in ('javascript:alert(1)', '../secret', '//evil.example/a', 'https://github.com.evil.example/vibress/a', 'https://github.com/vibress/a?token=x'):
            with self.assertRaises(ValueError):
                site.checked_url(url)

    def test_existing_output_is_preserved(self):
        marker = self.out / 'marker'
        marker.write_text('keep')
        with self.assertRaises(FileExistsError):
            site.build(self.out)
        self.assertEqual(marker.read_text(), 'keep')

    def test_preview_does_not_advertise_unreleased_commands(self):
        for p in self.out.rglob('*.html'):
            content = p.read_text()
            self.assertNotRegex(content, r'curl[^\n]{0,100}\|\s*(?:ba)?sh|npm install -g @vibress/cli|get\.vibress\.org|32eafda0')

    def test_imported_guides_inventory_and_exclusions(self):
        guides_root = ROOT / 'guides'
        for section in ('administration', 'deployment', 'developer', 'themes'):
            self.assertTrue(any((guides_root / section).rglob('*.md')), section)
        self.assertFalse((guides_root / 'deployment' / 'REPOSITORY_PROTECTION_POLICY.md').exists())
        self.assertIn('4805e2c98ee681e908768f4fb6d721466917ce01', (guides_root / 'README.md').read_text(encoding='utf-8'))
        self.assertNotIn('../../VIBRESS_THEME_DESIGNER_PACKAGE/', (guides_root / 'themes' / 'developer-guide.md').read_text(encoding='utf-8'))


if __name__ == '__main__':
    unittest.main()
