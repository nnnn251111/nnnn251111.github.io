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
                if tag=='video':
                    self.assertIn('data-hero-video',attrs)
                    self.assertIn('muted',attrs)
                    self.assertIn('playsinline',attrs)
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
        self.assertEqual(set(config),KEYS|{'hero'})
        for entry in config.values():
            for clip in entry.get('clips',[entry]):
                self.assertIsInstance(clip['src'],str)
                if not clip['src']:continue
                url=urlsplit(clip['src'])
                if url.scheme:self.assertEqual(url.scheme,'https')
                else:self.assertTrue((ROOT/unquote(url.path)).is_file(),clip['src'])
                if clip.get('poster'):self.assertTrue((ROOT/clip['poster']).is_file())
        expected={
            'teleoperation':['teleop-single','teleop-dual'],
            'policy-learning':['policy-towel','policy-act','policy-tea','policy-base-success','policy-rtc','policy-base-failure','policy-rtc-failure'],
            'qspi':['qspi-method','qspi-examples'],
            'lingbot':['lingbot-execution','lingbot-visualization']}
        for key,names in expected.items():
            self.assertEqual([Path(c['src']).stem for c in config[key]['clips']],names)
        self.assertEqual([c['start'] for c in config['hero']['chapters']],[0,8,16,24])
        self.assertEqual(config['simulation']['src'],'')
        self.assertEqual([c['title']['zh'] for c in config['policy-learning']['clips']][1:5], ['插试管尝试','长时序倒茶任务尝试','基础策略','π₀.₅ + RTC'])
        self.assertEqual([c['title']['zh'] for c in config['lingbot']['clips']], ['真机执行','同步深度展示'])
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

    def test_core_methods_and_source_coverage(self):
        html=(ROOT/'index.html').read_text()
        for term in ['Placo QP 约束 IK','动作表征对齐','终态锚定教师','逆向 episode 标签','几何／视频教师蒸馏','Panda TCP 标定']:
            self.assertIn(term,html)
        qspi=(ROOT/'assets/diagrams/qspi.svg').read_text()
        self.assertIn('终态锚定教师',qspi)
        self.assertIn('逆向 episode 标签',qspi)
        manifest=json.loads((ROOT/'production/edit_manifest.json').read_text())
        sources=[segment['file'] for export in manifest for segment in export['segments']]
        self.assertEqual(len(sources),20)
        self.assertEqual(len(set(sources)),20)
        self.assertEqual([s['file'] for m in manifest if m['key']=='qspi-examples' for s in m['segments']], [f'qspi-showcase/episode_{i}.mp4' for i in ['099','100','114','125','160']])
        self.assertNotIn('note', json.loads((ROOT/'assets/media.json').read_text())['qspi']['clips'][1])
        self.assertEqual([s['file'] for m in manifest if m['key'] in {'lingbot-execution','lingbot-visualization'} for s in m['segments']],
                         ['4/lingbot_真机部署_1.mp4','4/Lingbot_部署_1.mp4'])

    def test_no_fake_identity_or_analytics(self):
        html='\n'.join(p.read_text() for p in [ROOT/'index.html',*(ROOT/'projects').glob('*.html')])
        for name in ['Yifu Yuan','Yanjie Ze','Kishan Grewal','Yihao Liu','gtag(','google-analytics']:
            self.assertNotIn(name,html)
        self.assertIn('mailto:18896938258@163.com', html)
        for page in [ROOT/'index.html', *(ROOT/'projects').glob('*.html')]:
            self.assertIn('| Niu Tao</title>', page.read_text())

if __name__=='__main__':unittest.main(verbosity=2)
