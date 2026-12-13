"""Check the two public reading paths and publication URLs before deployment."""
import json
from editions import ENGLISH
from recipes import TUTORIALS, TOPIC, SAMPLES, LIVE, referral
import re
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from html import escape
from practice import TOPICS, CASE_TOOLS
from build import ROOT, OUT, MODELS, KIND, CTA, slug, SITE_URL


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
base = SITE_URL.read_text().strip() if SITE_URL.exists() else ''
assert (OUT/'.nojekyll').is_file()
expected = {slug(m) for m in MODELS}
assert {p.stem for p in (ROOT/'models').glob('*.md')} == expected
assert sorted(set(LIVE)-{m['id'] for m in MODELS}) == json.loads((ROOT/'data/pending.json').read_text())
assert len(TUTORIALS)==len({k for k,*_ in TUTORIALS})
for k,title,ids,_,steps in TUTORIALS:
    assert set(ids)<=expected and len(steps)==3 and title in readme and 'guide-'+k+'.html' in manifest
pages = expected | set(CASE_TOOLS) | {'practice'} | {'guide-'+k for k,*_ in TUTORIALS} | {'index'} | {'task-'+k for k in KIND}
pages.update('en-'+k for k in ENGLISH)
pages.add('observations')
assert {p.stem for p in OUT.glob('*.html')} == pages
if base:
    urls = [e.text for e in ET.parse(OUT/'sitemap.xml').iterfind('.//{*}loc')]
    assert len(urls) == len(pages) == len(set(urls))
    assert base+'sitemap.xml' in (OUT/'robots.txt').read_text()
else:
    assert not (OUT/'sitemap.xml').exists()
    assert 'Sitemap:' not in (OUT/'robots.txt').read_text()
assert len({m['trial'] for m in MODELS}) == len(MODELS)
for p in [ROOT/'README.md', *(ROOT/'tutorials').glob('*.md'), *(ROOT/'models').glob('*.md')]:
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
    if base:
        assert address == parser.canonical and address in urls, file
    else:
        assert not parser.canonical and 'localhost' not in source, file
    doc = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>',source)[1])
    assert doc.get('url')==(address if base else None) and doc['description'], file
    assert any(t.startswith(CTA) for t in parser.targets), file
    links[stem] = parser.targets
    for target in parser.targets:
        if not target.startswith('https://'):
            assert (OUT/target).is_file(), (file,target)
for key, (title, lead, sample, steps) in ENGLISH.items():
    assert 'en-'+key+'.html' in links['guide-'+key] and 'guide-'+key+'.html' in links['en-'+key]
    assert title in (ROOT/'README.en.md').read_text() and referral(key,'tutorial-en-web') in links['en-'+key]
    for lang in ('en-', 'guide-'):
        source = (OUT/(lang+key+'.html')).read_text()
        assert not base or all('hreflang="'+code+'"' in source for code in ('en','zh-CN'))
published = json.loads((OUT/'tutorials.json').read_text())['items']
assert len(published) == len(TUTORIALS) == len({t['title'] for t in published})
assert len(set(SAMPLES.values())) == len(SAMPLES)
for item in published:
    key = item['id']
    stem = 'guide-' + key
    md = (ROOT/'tutorials'/(key+'.md')).read_text()
    html = (OUT/(stem+'.html')).read_text()
    assert item['topic'] == TOPIC[key] and item['url'] == base+stem+'.html', key
    assert stem+'.html' in links['index'] and f'(tutorials/{key}.md)' in readme, key
    assert referral(key, 'tutorial-web') in links[stem] and referral(key, 'tutorial') in md, key
    for mid in item['models']:
        assert stem+'.html' in links[mid] and mid+'.html' in links[stem], key
        assert f'../tutorials/{key}.md' in (ROOT/'models'/(mid+'.md')).read_text(), key
    for passage in [item['intro'], *item['steps'], *([SAMPLES[key]] if key in SAMPLES else [])]:
        assert passage.strip() and passage in md and escape(passage) in html, key
    assert item['sample'] == SAMPLES.get(key), key
print(f'OK: {len(published)} tutorials with model backlinks, Markdown, web referrals and {len(SAMPLES)} distinct samples')

for m in MODELS:
    stem=slug(m)
    assert any(f'models/{stem}.md)' in row and CTA in row and m['summary'] in row for row in readme.splitlines()), stem
    assert f"`{m['id']}`" in (ROOT/'models'/(stem+'.md')).read_text(), stem
    assert referral(m['id'],'web') in links[stem]
    assert referral(m['id'],'markdown') in (ROOT/'models'/(stem+'.md')).read_text()
    assert referral(m['id'],'readme') in readme
    if m['id'] in LIVE:
        assert referral(m['id'],'web',True) in links[stem]
    assert stem+'.html' in links['index'] and stem+'.html' in links['task-'+m['category']], stem
    assert base+stem+'.html)' in manifest, stem
print(f'OK: {len(MODELS)} model links and referrals, {len(pages)} static pages, Markdown, structured data and internal links')

from resources import TOOLS
from recipes import cost

for tool in TOOLS:
    assert tool['url'] in readme and tool['url'] in links['index']
    assert set(tool['models']) <= expected
    assert 'guide-'+tool['tutorial'] in pages
for stem in pages:
    assert any(tool['url'] in links[stem] for tool in TOOLS), stem
for dataset in ['tools','tutorials','changes','pricing','capabilities','comparisons']:
    data = json.loads((OUT/(dataset+'.json')).read_text())
    assert data['snapshot'] and data['source'] and isinstance(data['items'], list)
prices = json.loads((OUT/'pricing.json').read_text())['items']
assert {m['id']:m['example_usd_10k'] for m in prices} == {m['id']:cost(LIVE[m['id']])[2] for m in MODELS if cost(LIVE.get(m['id'],{}))}

assert 'practice.html' in links['index'] and 'tutorials/practice.md' in readme
library = (ROOT/'tutorials/practice.md').read_text()
assert {t.category for t in TOPICS} == set(KIND)
assert {p.stem for p in (ROOT/'tutorials').glob('case-*.md')} == set(CASE_TOOLS)
for field in ['title', 'question', 'explanation']:
    assert len({getattr(c, field) for t in TOPICS for c in t.cases}) == len(CASE_TOOLS), field
for topic in TOPICS:
    assert topic.cases and topic.tools
    for case in topic.cases:
        stem = 'case-'+case.slug
        file = stem+'.html'
        assert file in links['practice'] and file in links['task-'+topic.category], file
        assert stem+'.md)' in library and base+file+')' in manifest, file
        assert referral(stem, 'case-web') in links[stem], file
        assert case.answer != case.distractor, file
        html = (OUT/file).read_text()
        md = (ROOT/'tutorials'/(stem+'.md')).read_text()
        for value in [case.question, case.answer, case.distractor, case.explanation]:
            assert value.strip() and escape(value) in html and value in md, file
print(f'OK: {len(TOPICS)} topics, {len(CASE_TOOLS)} distinct exercises with answers and explanations')
