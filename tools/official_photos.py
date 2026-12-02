"""處理新格官網公司照片：去除相框、裁切、轉為 WebP。

來源：tools/official_src/（自 www.sigma-hldg.com 下載的原圖）
設定：tools/official_photos.json
輸出：assets/photos/official/<key>.webp，並把實際尺寸寫回 official_photos.json 的 size 欄位。
執行：py -3.14 tools/official_photos.py（需要 Pillow：py -3.14 -m pip install pillow）
官網原圖多為小尺寸縮圖，這裡不放大，只在原尺寸範圍內輸出。
"""
from pathlib import Path
import json

from PIL import Image, ImageEnhance

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'tools' / 'official_src'
OUT = ROOT / 'assets' / 'photos' / 'official'
META = ROOT / 'tools' / 'official_photos.json'
MAX_W = 1200


def trim(im):
    """去除官網縮圖外圍的白色相框（上、左）與灰色陰影（右、下）。"""
    g = im.convert('L')
    w, h = g.size
    px = g.load()

    def col_min(x, y0, y1):
        return min(px[x, y] for y in range(y0, y1))

    def row_min(y, x0, x1):
        return min(px[x, y] for x in range(x0, x1))

    # 相框：上、左為白邊（≤ 14 px）；右、下為白邊加漸層陰影（≤ 22 px）。
    # 限制寬度，避免把接近純白的天空當成相框裁掉。
    left, top, right, bottom = 0, 0, w - 1, h - 1
    my0, my1, mx0, mx1 = h // 5, h - h // 5, w // 5, w - w // 5
    while left < 14 and col_min(left, my0, my1) > 240:
        left += 1
    while top < 14 and row_min(top, mx0, mx1) > 240:
        top += 1
    while right > w - 23 and col_min(right, my0, my1) > 170:
        right -= 1
    while bottom > h - 23 and row_min(bottom, mx0, mx1) > 170:
        bottom -= 1
    inset = 1
    return im.crop((left + inset, top + inset, right - inset + 1, bottom - inset + 1))


def main():
    meta = json.loads(META.read_text(encoding='utf-8'))
    OUT.mkdir(parents=True, exist_ok=True)
    for f in OUT.glob('*.webp'):
        f.unlink()
    for key, info in meta.items():
        if key.startswith('_'):
            continue
        im = Image.open(SRC / info['file']).convert('RGB')
        if 'box' in info:
            im = im.crop(tuple(info['box']))
        if info.get('trim'):
            im = trim(im)
        if im.width > MAX_W:
            im = im.resize((MAX_W, round(im.height * MAX_W / im.width)), Image.LANCZOS)
        im = ImageEnhance.Brightness(im).enhance(1.03)
        im.save(OUT / f'{key}.webp', 'WEBP', quality=88, method=6)
        info['size'] = [im.width, im.height]
        print(f'{key:16} {im.width}x{im.height}')
    META.write_text(json.dumps(meta, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
