"""產生社群分享縮圖 assets/og-image.png（1200×630）。

執行：py -3.14 tools/og_image.py（需要 Pillow；字型使用 Windows 內建微軟正黑體）
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
W, H = 1200, 630
FONT_BOLD = r'C:\Windows\Fonts\msjhbd.ttc'
FONT = r'C:\Windows\Fonts\msjh.ttc'


def rounded(im, radius):
    mask = Image.new('L', im.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, *im.size), radius=radius, fill=255)
    out = Image.new('RGBA', im.size)
    out.paste(im, (0, 0), mask)
    return out


def cover(path, size):
    im = Image.open(path).convert('RGB')
    tw, th = size
    scale = max(tw / im.width, th / im.height)
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    x, y = (im.width - tw) // 2, (im.height - th) // 2
    return im.crop((x, y, x + tw, y + th))


def main():
    bg = Image.new('RGB', (W, H))
    top, bottom = (245, 251, 246), (226, 241, 233)
    for y in range(H):
        t = y / H
        ImageDraw.Draw(bg).line([(0, y), (W, y)], fill=tuple(round(a + (b - a) * t) for a, b in zip(top, bottom)))
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    g = ImageDraw.Draw(glow)
    g.ellipse((760, -260, 1400, 380), fill=(120, 196, 228, 80))
    g.ellipse((-200, 380, 300, 880), fill=(130, 206, 156, 90))
    bg = Image.alpha_composite(bg.convert('RGBA'), glow.filter(ImageFilter.GaussianBlur(60)))

    photos = ROOT / 'assets' / 'photos' / 'official'
    big = rounded(cover(photos / 'paving-plaza.webp', (330, 420)), 26)
    small1 = rounded(cover(photos / 'campus-road.webp', (200, 202)), 18)
    small2 = rounded(cover(photos / 'campus-river.webp', (200, 202)), 18)
    shadow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    s = ImageDraw.Draw(shadow)
    for x, y, w, h in [(630, 110, 330, 420), (976, 110, 200, 202), (976, 328, 200, 202)]:
        s.rounded_rectangle((x, y + 14, x + w, y + h + 14), radius=24, fill=(24, 58, 44, 70))
    bg = Image.alpha_composite(bg, shadow.filter(ImageFilter.GaussianBlur(18)))
    bg.paste(big, (630, 110), big)
    bg.paste(small1, (976, 110), small1)
    bg.paste(small2, (976, 328), small2)

    d = ImageDraw.Draw(bg)
    logo = Image.open(ROOT / 'assets' / 'logo-sigma.png').convert('RGBA')
    logo = logo.resize((round(logo.width * 56 / logo.height), 56), Image.LANCZOS)
    bg.alpha_composite(logo, (70, 100))
    d.line([(70 + logo.width + 18, 106), (70 + logo.width + 18, 150)], fill=(211, 228, 217), width=2)
    d.text((70 + logo.width + 36, 112), '新格控股', font=ImageFont.truetype(FONT, 26), fill=(85, 112, 100))
    d.text((70, 214), '讓資源循環，', font=ImageFont.truetype(FONT_BOLD, 66), fill=(24, 58, 44))
    d.text((70, 300), '熔鑄綠色明天。', font=ImageFont.truetype(FONT_BOLD, 66), fill=(47, 158, 95))
    d.text((72, 410), '再生鋁合金・鋁液直供・鋅合金', font=ImageFont.truetype(FONT, 28), fill=(54, 86, 74))
    d.text((72, 470), 'RECYCLING FOR A BETTER TOMORROW', font=ImageFont.truetype(FONT_BOLD, 20), fill=(29, 122, 69))
    bg.convert('RGB').save(ROOT / 'assets' / 'og-image.png', optimize=True)
    print('assets/og-image.png')


if __name__ == '__main__':
    main()
