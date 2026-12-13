"""Check the two public reading paths and publication URLs before deployment."""
import json
import os
import re
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from build import ROOT, OUT, MODELS, KIND, CTA, slug


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.targets = []
        self.canonical = None

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if attr.get('rel') == 'canonical':
            self.canonical = attr['href']
        elif tag in ('a', 'link', 'script'):
            target = attr.get('href') or attr.get('src')
            if target:
                self.targets.append(target)


readme = (ROOT/'README.md').read_text()
manifest = (OUT/'llms.txt').read_text()
urls = [e.text for e in ET.parse(OUT/'sitemap.xml').iterfind('.//{*}loc')]
base = os.getenv('SITE_URL',urls[0]).rstrip('/')+'/'
expected = {slug(m) for m in MODELS}
assert {p.stem for p in (ROOT/'models').glob('*.md')} == expected
pages = expected | {'index'} | {'task-'+k for k in KIND}
assert {p.stem for p in OUT.glob('*.html')} == pages
assert len(urls) == len(pages) == len(set(urls))
assert base+'sitemap.xml' in (OUT/'robots.txt').read_text()
assert len({m['trial'] for m in MODELS}) == len(MODELS)
for p in [ROOT/'README.md', *(ROOT/'models').glob('*.md')]:
    text = p.read_text()
    assert CTA in text, p
    for path in re.findall(r'\]\(([^)#]+)', text):
        if not path.startswith('https://'):
            assert (p.parent/path).is_file(), (p,path)

links = {}
for stem in pages:
    file = stem+'.html'
    source = (OUT/file).read_text()
    parser = Links()
    parser.feed(source)
    address = base if stem=='index' else base+file
    assert address == parser.canonical and address in urls, file
    doc = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>',source)[1])
    assert doc['url']==address and doc['description'], file
    assert CTA in parser.targets, file
    links[stem] = parser.targets
    for target in parser.targets:
        if not target.startswith('https://'):
            assert (OUT/target).is_file(), (file,target)
for m in MODELS:
    stem=slug(m)
    assert any(f'models/{stem}.md)' in row and CTA in row for row in readme.splitlines()), stem
    assert f"`{m['id']}`" in (ROOT/'models'/(stem+'.md')).read_text(), stem
    assert stem+'.html' in links['index'] and stem+'.html' in links['task-'+m['category']], stem
    assert base+stem+'.html)' in manifest, stem
print(f'OK: {len(MODELS)} model links and referrals, {len(pages)} indexed pages, Markdown, structured data and internal links')
