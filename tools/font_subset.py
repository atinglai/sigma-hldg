"""重新產生自架的 Noto Sans TC 子集字型（只保留網站實際用到的字）。

開發用前置作業（不提交、非執行期相依）：
  py -3.14 -m pip install fonttools brotli
  下載 https://github.com/google/fonts/raw/main/ofl/notosanstc/NotoSansTC%5Bwght%5D.ttf
執行：py -3.14 tools/font_subset.py 路徑\\NotoSansTC.ttf
文案變更並執行 build.py 後都要重跑，否則新字會改用系統字型顯示。
授權：SIL OFL — assets/fonts/OFL-NotoSansTC.txt。
"""
from pathlib import Path
import json
import sys

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = Path(__file__).resolve().parent.parent


def main():
    source = sys.argv[1] if len(sys.argv) > 1 else 'NotoSansTC.ttf'
    files = json.loads((ROOT / 'tools' / 'generated.json').read_text(encoding='utf-8'))
    text = ''.join((ROOT / f).read_text(encoding='utf-8') for f in files if f.endswith('.html'))
    text += (ROOT / 'assets' / 'site.js').read_text(encoding='utf-8')
    chars = {c for c in text if ord(c) > 0x7f} | {chr(c) for c in range(0x20, 0x7f)}

    font = TTFont(source, lazy=False)
    options = subset.Options()
    options.flavor = 'woff2'
    options.layout_features = ['*']
    options.name_IDs = ['*']
    options.notdef_outline = True
    sub = subset.Subsetter(options)
    sub.populate(text=''.join(sorted(chars)))
    sub.subset(font)
    font = instancer.instantiateVariableFont(font, {'wght': (400, 800)})
    out = ROOT / 'assets' / 'fonts' / 'noto-tc-core.woff2'
    font.flavor = 'woff2'
    font.save(out)
    print(f'{out.name}: {out.stat().st_size} bytes, {len(chars)} characters')


if __name__ == '__main__':
    main()
