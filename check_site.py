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
            self.assertTrue(any(t=='html' and a.get('lang')=='zh-CN' for t,a in page.tags))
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
        for entry in config.values():
            self.assertIsInstance(entry['src'],str)
            if not entry['src']:continue
            url=urlsplit(entry['src'])
            if url.scheme:self.assertEqual(url.scheme,'https')
            else:self.assertTrue((ROOT/unquote(url.path)).is_file(),entry['src'])
        for path in [ROOT/'index.html',*(ROOT/'projects').glob('*.html')]:
            for tag,attrs in Page(path.read_text()).tags:
                if 'data-media' in attrs:
                    key=attrs['data-media'];self.assertIn(key,KEYS)
                    self.assertEqual(attrs['data-state'],'reserved' if key in {'lingbot','simulation'} else 'pending')
                    if key in {'lingbot','simulation'}:
                        self.assertRegex(path.read_text(), r'data-media="'+key+r'"[^>]*>.*?未完待续.*?To be continued')
    def test_editable_diagrams_and_profile_assets(self):
        for key in KEYS|{'overview'}:
            svg=ROOT/f'assets/diagrams/{key}.svg';tree=ET.parse(svg)
            self.assertEqual(tree.getroot().tag,'{http://www.w3.org/2000/svg}svg')
            self.assertTrue(svg.with_suffix('.png').is_file())
        profile=ROOT.parent/'nnnn251111'
        if profile.exists():
            for link in re.findall(r'!\[[^\]]*\]\(([^)]+)\)',(profile/'README.md').read_text()):
                self.assertTrue((profile/link).is_file(),link)
    def test_bilingual_resume_scope(self):
        pages=[ROOT/'index.html', *(ROOT/'projects').glob('*.html')]
        for path in pages:
            text=path.read_text()
            self.assertIn('lang="zh-CN" class="zh"', text)
            self.assertIn('lang="en" class="en"', text)
            self.assertNotIn('ACT &amp; π0.5: demonstrations', text)
        policy=(ROOT/'projects/policy-learning.html').read_text()
        for term in ['IL/VLA','Diffusion Policy','π family','9.4%','matched-observation offline']:
            self.assertIn(term, policy)
        tele=(ROOT/'projects/teleoperation.html').read_text()
        for term in ['24.24 ms','2.30°','Placo QP IK','DLS fallback','MIT']:
            self.assertIn(term, tele)
        for key in KEYS | {'overview'}:
            text=(ROOT/f'assets/diagrams/{key}.svg').read_text()
            self.assertRegex(text, '[\u4e00-\u9fff]')
        profile=ROOT.parent/'nnnn251111/README.md'
        if profile.exists():
            text=profile.read_text()
            for term in ['MotionBridge','PolicyFoundry','QSπ','GeoBridge','SimFoundry','未完待续 / To be continued','9.4%','24.24 ms']:
                self.assertIn(term,text)
        for path in pages:
            text=path.read_text()
            for private_detail in ['同济大学','苏州大学','18896938258 |','2025.09','GPA','宇树科技']:
                self.assertNotIn(private_detail,text)

    def test_language_switch_and_removed_content(self):
        for path in [ROOT/'index.html', *(ROOT/'projects').glob('*.html')]:
            text=path.read_text();page=Page(text)
            buttons=[a for t,a in page.tags if t=='button' and 'data-set-language' in a]
            self.assertEqual({a['data-set-language'] for a in buttons}, {'zh-CN','en'})
            self.assertTrue(any(t=='script' and a.get('src','').endswith('/language.js') for t,a in page.tags))
            self.assertNotIn('<figcaption',text)
            for deleted in ['Data and control define the policy','Perception should support action','Validate in stages','Solid blue boxes','交流与合作','CONTACT &amp; COLLABORATION']:
                self.assertNotIn(deleted,text)
        for key in KEYS | {'overview'}:
            for language in ['zh','en']:
                root=ET.parse(ROOT/f'assets/diagrams/{key}.{language}.svg').getroot()
                content=''.join(root.itertext())
                if language=='en':self.assertNotRegex(content, '[\u4e00-\u9fff]')
        overview=(ROOT/'assets/diagrams/overview.svg').read_text()
        self.assertIn('未来新兴路线的尝试',overview)
        self.assertNotIn('仿真与进一步实验',overview)
        profile=ROOT.parent/'nnnn251111/README.md'
        if profile.exists():self.assertNotIn('Working principles',profile.read_text())
        css=(ROOT/'assets/style.css').read_text()
        self.assertIn('html[lang="zh-CN"] [lang="en"]',css)
        self.assertIn('html[lang="en"] [lang="zh-CN"]',css)

    def test_no_fake_identity_or_analytics(self):
        html='\n'.join(p.read_text() for p in [ROOT/'index.html',*(ROOT/'projects').glob('*.html')])
        for name in ['Yifu Yuan','Yanjie Ze','Kishan Grewal','Yihao Liu','gtag(','google-analytics']:
            self.assertNotIn(name,html)
        self.assertIn('mailto:18896938258@163.com', html)
        for page in [ROOT/'index.html', *(ROOT/'projects').glob('*.html')]:
            self.assertIn('| Niu Tao</title>', page.read_text())

if __name__=='__main__':unittest.main(verbosity=2)
