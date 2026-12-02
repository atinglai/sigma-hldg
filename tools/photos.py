"""Photo helpers.

Two sources:
- PHOTOS: licensed stock imagery (tools/photos.json), not SIGMA facilities; files from tools/photo_grade.mjs.
- OFFICIAL: company photos from www.sigma-hldg.com (tools/official_photos.json); files from tools/official_photos.py.
"""
from html import escape
from pathlib import Path
import json

_here = Path(__file__).parent
PHOTOS = {k: v for k, v in json.loads((_here / 'photos.json').read_text(encoding='utf-8')).items() if not k.startswith('_')}
OFFICIAL = {k: v for k, v in json.loads((_here / 'official_photos.json').read_text(encoding='utf-8')).items() if not k.startswith('_')}
NOTE = '產業示意照片，非新格實拍'
OFFICIAL_URL = 'https://www.sigma-hldg.com/'


def _load(eager):
    return 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'


def img(p, key, alt=None, eager=False, sizes='(max-width: 980px) 92vw, 600px', cls=''):
    """Stock photo, 4:3 card crop."""
    srcset = ', '.join(f"{p.asset(f'assets/photos/{key}-card-{s}.webp')} {s}w" for s in (640, 1200))
    alt_text = f'{PHOTOS[key]["title"]}，{NOTE}' if alt is None else alt
    cls_attr = f' class="{cls}"' if cls else ''
    return (f'<img{cls_attr} src="{p.asset(f"assets/photos/{key}-card-1200.webp")}" srcset="{srcset}" sizes="{sizes}" '
            f'width="1200" height="900" alt="{escape(alt_text, quote=True)}" {_load(eager)} decoding="async">')


def figure(p, key, cls='', eager=False, sizes='(max-width: 980px) 92vw, 600px'):
    return (f'<figure class="stock-photo {cls}">{img(p, key, eager=eager, sizes=sizes)}'
            f'<figcaption>{escape(PHOTOS[key]["title"])}｜{NOTE}</figcaption></figure>')


def hero_art(p, key, cls=''):
    """Framed photo beside a page title: stock key or official key."""
    if key in OFFICIAL:
        return (f'<figure class="hero-art {cls}">{official_img(p, key, alt="", eager=True)}'
                f'<figcaption>{escape(OFFICIAL[key]["title"])}</figcaption></figure>')
    return (f'<figure class="hero-art {cls}">{img(p, key, eager=True, sizes="(max-width: 980px) 92vw, 520px")}'
            f'<figcaption>{escape(PHOTOS[key]["title"])}｜{NOTE}</figcaption></figure>')


def official_img(p, key, alt=None, eager=False, cls=''):
    info = OFFICIAL[key]
    w, h = info['size']
    cls_attr = f' class="{cls}"' if cls else ''
    return (f'<img{cls_attr} src="{p.asset(f"assets/photos/official/{key}.webp")}" width="{w}" height="{h}" '
            f'alt="{escape(info["title"] if alt is None else alt, quote=True)}" {_load(eager)} decoding="async">')


def official_figure(p, key, cls=''):
    return (f'<figure class="photo {cls}">{official_img(p, key, alt="")}'
            f'<figcaption>{escape(OFFICIAL[key]["title"])}</figcaption></figure>')


def gallery(p, keys, cls=''):
    items = ''.join(f'<li><figure>{official_img(p, k, alt="")}<figcaption>{escape(OFFICIAL[k]["title"])}</figcaption></figure></li>'
                    for k in keys)
    return f'<ul class="gallery {cls}">{items}</ul>'


def mosaic(p, keys, cls='', eager=True):
    items = ''.join(f'<figure>{official_img(p, k, alt="", eager=eager and n == 0)}<figcaption>{escape(OFFICIAL[k]["title"])}</figcaption></figure>'
                    for n, k in enumerate(keys))
    return f'<div class="mosaic {cls}">{items}</div>'
