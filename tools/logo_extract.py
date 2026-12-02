"""從新格官網首頁橫幅（tools/official_src/indexlogo.jpg）擷取 SIGMA 標誌並去除白底。

輸出：assets/logo-sigma.png（透明背景）
執行：py -3.14 tools/logo_extract.py（需要 Pillow）
"""
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent


def main():
    im = Image.open(ROOT / 'tools' / 'official_src' / 'indexlogo.jpg').convert('RGB')
    region = im.crop((0, 0, 336, 64))  # 標誌下方 y≈67 起為橫幅的藍色橫條
    px = region.load()
    w, h = region.size
    # 標誌為橘色與藍色，背景為白色：以「與白色的距離」決定不透明度
    cols, rows = [], []
    out = Image.new('RGBA', (w, h))
    op = out.load()
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y]
            dist = 255 * 3 - (r + g + b)
            sat = max(r, g, b) - min(r, g, b)
            a = max(0, min(255, int((max(dist / 3, sat) - 18) * 3.2)))
            if a:
                op[x, y] = (r, g, b, a)
                if a > 120:
                    cols.append(x); rows.append(y)
    box = (max(min(cols) - 2, 0), max(min(rows) - 2, 0), min(max(cols) + 3, w), min(max(rows) + 3, h))
    logo = out.crop(box)
    logo.save(ROOT / 'assets' / 'logo-sigma.png', optimize=True)
    print('assets/logo-sigma.png', logo.size)

    # 分頁圖示：取標誌第一個字母「S」，置中於 64×64 白底圓角方塊
    alpha = logo.getchannel('A')
    x = 0
    while x < logo.width and alpha.crop((x, 0, x + 1, logo.height)).getextrema()[1] > 60:
        x += 1
    while x < logo.width and alpha.crop((x, 0, x + 1, logo.height)).getextrema()[1] <= 60:
        x += 1
    s = logo.crop((0, 0, x, logo.height))
    s = s.crop(s.getbbox())
    scale = 48 / max(s.size)
    s = s.resize((round(s.width * scale), round(s.height * scale)), Image.LANCZOS)
    icon = Image.new('RGBA', (64, 64), (0, 0, 0, 0))
    ImageDraw.Draw(icon).rounded_rectangle((0, 0, 63, 63), radius=14, fill=(255, 255, 255, 255))
    icon.alpha_composite(s, ((64 - s.width) // 2, (64 - s.height) // 2))
    icon.save(ROOT / 'assets' / 'favicon.png', optimize=True)
    print('assets/favicon.png')


if __name__ == '__main__':
    main()
