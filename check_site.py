#!/usr/bin/env python3
"""Static-site contracts and relative-link checks; standard library only."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import json
import re
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent
KEYS = {'teleoperation','policy-learning','qspi','lingbot','simulation'}

class Page(HTMLParser):
    def __init__(self, text):
        super().__init__(); self.tags=[]; self.feed(text)
    def handle_starttag(self, tag, attrs): self.tags.append((tag,dict(attrs)))

class PortfolioTest(unittest.TestCase):
    def test_six_pages_and_navigation(self):
        pages = list(ROOT.glob('*.html'))+list((ROOT/'projects').glob('*.html'))
        self.assertEqual(len(pages),6)
        for path in pages:
            page=Page(path.read_text()); ids=[a['id'] for t,a in page.tags if 'id' in a]
            self.assertEqual(len(ids),len(set(ids)),path)
            self.assertEqual(sum(t=='h1' for t,a in page.tags),1,path)
            self.assertTrue(any(t=='html' and a.get('lang')=='en' for t,a in page.tags))
            for tag,attrs in page.tags:
                if tag=='img':
                    self.assertTrue(attrs.get('alt'),path)
                    self.assertIn('width',attrs);self.assertIn('height',attrs)
                if tag=='video': self.fail('Empty configuration must not ship broken static video players')
                for attribute in ('href','src'):
                    target=attrs.get(attribute)
                    if not target:continue
                    url=urlsplit(target)
                    if url.scheme or url.netloc:continue
                    destination=(path.parent/unquote(url.path)).resolve() if url.path else path
                    self.assertTrue(destination.is_file(),f'{path}: {target}')
                    if url.fragment and destination.suffix=='.html':
                        dest=Page(destination.read_text())
                        self.assertTrue(any(a.get('id')==url.fragment for t,a in dest.tags),target)
    def test_honest_media_slots(self):
        config=json.loads((ROOT/'assets/media.json').read_text())
        self.assertEqual(set(config),KEYS)
        self.assertTrue(all(entry['src']=='' for entry in config.values()))
        for path in [ROOT/'index.html',*(ROOT/'projects').glob('*.html')]:
            for tag,attrs in Page(path.read_text()).tags:
                if 'data-media' in attrs:
                    key=attrs['data-media'];self.assertIn(key,KEYS)
                    self.assertEqual(attrs['data-state'],'reserved' if key in {'lingbot','simulation'} else 'pending')
    def test_editable_diagrams_and_profile_assets(self):
        for key in KEYS|{'overview'}:
            svg=ROOT/f'assets/diagrams/{key}.svg';tree=ET.parse(svg)
            self.assertEqual(tree.getroot().tag,'{http://www.w3.org/2000/svg}svg')
            self.assertTrue(svg.with_suffix('.png').is_file())
        profile=ROOT.parent/'nnnn251111'
        if profile.exists():
            for link in re.findall(r'!\[[^\]]*\]\(([^)]+)\)',(profile/'README.md').read_text()):
                self.assertTrue((profile/link).is_file(),link)
    def test_no_fake_identity_or_analytics(self):
        html='\n'.join(p.read_text() for p in [ROOT/'index.html',*(ROOT/'projects').glob('*.html')])
        for name in ['Yifu Yuan','Yanjie Ze','Kishan Grewal','Yihao Liu','gtag(','google-analytics']:
            self.assertNotIn(name,html)
        self.assertIn('mailto:18896938258@163.com', html)
        for page in [ROOT/'index.html', *(ROOT/'projects').glob('*.html')]:
            self.assertIn('| Niu Tao</title>', page.read_text())

if __name__=='__main__':unittest.main(verbosity=2)
