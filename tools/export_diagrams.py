#!/usr/bin/env python3
"""Export localized site SVGs and bilingual Profile PNGs from the six canonical SVGs."""
from pathlib import Path
import shutil
import subprocess
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
KEYS = ('overview', 'teleoperation', 'policy-learning', 'qspi', 'lingbot', 'simulation')
ET.register_namespace('', 'http://www.w3.org/2000/svg')

def main():
    diagrams = ROOT / 'assets/diagrams'
    profile = ROOT.parent / 'nnnn251111/assets/diagrams'
    for key in KEYS:
        source = diagrams / f'{key}.svg'
        for language, suffix in [('zh-CN', 'zh'), ('en', 'en')]:
            root = ET.parse(source).getroot()
            for child in list(root):
                lang = child.attrib.pop('data-lang', None)
                y = child.attrib.pop('data-single-y', None)
                if lang and lang != language:
                    root.remove(child)
                elif y:
                    child.set('y', y)
            title = root.find('{http://www.w3.org/2000/svg}title')
            title.text = f'{key} 技术路线' if language == 'zh-CN' else f'{key} technical route'
            ET.indent(root)
            output = diagrams / f'{key}.{suffix}.svg'
            output.write_text(ET.tostring(root, encoding='unicode') + '\n')
        png = source.with_suffix('.png')
        subprocess.run(['convert', '-font', '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',
                        '-background', 'white', str(source), str(png)], check=True)
        if profile.is_dir():
            shutil.copy2(source, profile / source.name)
            shutil.copy2(png, profile / png.name)
    print('Exported 12 localized SVGs and 6 bilingual PNGs; synchronized adjacent Profile assets when present.')

if __name__ == '__main__':
    main()
