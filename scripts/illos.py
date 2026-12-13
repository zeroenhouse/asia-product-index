"""Draw a simple container illustration for a product that has no free-license photo.

The shape comes from the product type (bottle, tube, jar, compact, palette, lip tint, pencil...).
It is a generic drawing with the brand name on the label, not a copy of the real package,
so every tile also carries the word "Illustration".
"""
import hashlib
from html import escape

JP = ["#c8102e", "#d9486b", "#b9475a", "#e07a5f", "#a23b56", "#cf6f8a", "#8c2f39", "#e5989b"]
KR = ["#1f4e9c", "#3a7bd5", "#2a9d8f", "#5e60ce", "#4a6fa5", "#48a9a6", "#7b8cde", "#264653"]

# (shape, keywords) in priority order: the first match decides the shape.
RULES = [
    ("jar", ["sleeping mask", "sleeping pack"]),
    ("sheet", ["sheet mask", "gummy", "mask pack", "pad"]),
    ("pencil", ["pencil", "brow", "liner"]),
    ("mascara", ["mascara"]),
    ("lip", ["lip", "tint", "gloss", "rouge", "balm stick"]),
    ("palette", ["palette", "shadow", "eye color", "eyeshadow"]),
    ("compact", ["cushion", "powder", "pact", "cheek", "blush", "highlight", "face color", "pudding pot", "concealer pot"]),
    ("spray", ["spray", "mist"]),
    ("tube", ["sunscreen", "sun cream", "sun serum", " uv", "uv ", "gel", "foam", "wash", "concealer", "primer", "peel"]),
    ("pump", ["shampoo", "treatment", "conditioner", "body", "foundation", "cleansing oil", "oil"]),
    ("jar", ["cream", "balm", "sleeping", "mask"]),
    ("dropper", ["serum", "ampoule", "essence oil", "capsule"]),
    ("bottle", []),
]


def shape_of(r):
    t = " " + (r.get("product_name_en", "") + " " + r.get("category", "")).lower() + " "
    for shape, kws in RULES:
        if any(k in t for k in kws):
            return shape
    return "bottle"


def _color(r):
    pal = JP if r["country"] == "JP" else KR
    h = int(hashlib.md5(r["id"].encode()).hexdigest(), 16)
    return pal[h % len(pal)]


def _label(x, y, w, brand, size=11):
    b = escape(brand.upper())
    fs = min(size, max(7, int(w / max(len(brand), 1) * 1.3)))
    return (f'<text x="{x + w / 2}" y="{y}" text-anchor="middle" font-family="Inter,Arial,sans-serif" '
            f'font-weight="700" font-size="{fs}" letter-spacing=".5" fill="#1a1d24">{b}</text>')


def svg(r):
    s, c, brand = shape_of(r), _color(r), r["brand"]
    g = []
    if s == "bottle":
        g += [f'<rect x="86" y="30" width="28" height="22" rx="4" fill="#2b2f38"/>',
              f'<rect x="66" y="50" width="68" height="122" rx="16" fill="{c}"/>',
              '<rect x="72" y="92" width="56" height="50" rx="4" fill="#fff"/>', _label(72, 121, 56, brand)]
    elif s == "dropper":
        g += [f'<ellipse cx="100" cy="34" rx="11" ry="14" fill="#2b2f38"/>',
              '<rect x="88" y="44" width="24" height="16" rx="3" fill="#c9ccd3"/>',
              f'<rect x="72" y="58" width="56" height="112" rx="12" fill="{c}"/>',
              '<rect x="77" y="96" width="46" height="46" rx="4" fill="#fff"/>', _label(77, 123, 46, brand, 10)]
    elif s == "pump":
        g += ['<rect x="96" y="24" width="8" height="18" fill="#2b2f38"/><rect x="96" y="24" width="30" height="7" rx="3" fill="#2b2f38"/>',
              '<rect x="86" y="40" width="28" height="14" rx="3" fill="#2b2f38"/>',
              f'<rect x="64" y="52" width="72" height="122" rx="14" fill="{c}"/>',
              '<rect x="70" y="94" width="60" height="50" rx="4" fill="#fff"/>', _label(70, 123, 60, brand)]
    elif s == "spray":
        g += ['<rect x="92" y="28" width="16" height="12" rx="2" fill="#2b2f38"/><rect x="106" y="31" width="10" height="4" fill="#2b2f38"/>',
              '<rect x="88" y="38" width="24" height="14" rx="3" fill="#c9ccd3"/>',
              f'<rect x="68" y="50" width="64" height="124" rx="14" fill="{c}"/>',
              '<rect x="74" y="94" width="52" height="48" rx="4" fill="#fff"/>', _label(74, 122, 52, brand)]
    elif s == "tube":
        g += [f'<path d="M70 30 H130 L124 140 H76 Z" fill="{c}"/>',
              '<rect x="68" y="24" width="64" height="8" rx="2" fill="#d8dbe1"/>',
              '<rect x="80" y="140" width="40" height="30" rx="5" fill="#2b2f38"/>',
              '<rect x="80" y="62" width="40" height="44" rx="4" fill="#fff"/>', _label(80, 88, 40, brand, 10)]
    elif s == "jar":
        g += ['<rect x="52" y="70" width="96" height="28" rx="8" fill="#2b2f38"/>',
              f'<rect x="56" y="96" width="88" height="66" rx="12" fill="{c}"/>',
              '<rect x="64" y="110" width="72" height="34" rx="4" fill="#fff"/>', _label(64, 131, 72, brand)]
    elif s == "compact":
        g += ['<ellipse cx="100" cy="146" rx="62" ry="16" fill="#00000014"/>',
              f'<circle cx="100" cy="100" r="58" fill="{c}"/>',
              '<circle cx="100" cy="100" r="46" fill="none" stroke="#ffffff88" stroke-width="2"/>',
              '<rect x="60" y="90" width="80" height="22" rx="4" fill="#fff"/>', _label(60, 105, 80, brand, 10)]
    elif s == "palette":
        pans = "".join(f'<rect x="{62 + (i % 3) * 26}" y="{78 + (i // 3) * 26}" width="20" height="20" rx="4" fill="{c}" opacity="{0.45 + 0.08 * i}"/>' for i in range(6))
        g += ['<rect x="50" y="60" width="100" height="96" rx="10" fill="#2b2f38"/>',
              '<rect x="56" y="70" width="88" height="58" rx="6" fill="#f3f3f3"/>', pans,
              '<rect x="56" y="134" width="88" height="16" rx="3" fill="#fff"/>', _label(56, 146, 88, brand, 9)]
    elif s == "lip":
        g += [f'<rect x="84" y="28" width="32" height="64" rx="6" fill="{c}"/>',
              '<rect x="80" y="90" width="40" height="84" rx="6" fill="#e9ebef" stroke="#c9ccd3"/>',
              f'<rect x="86" y="100" width="28" height="56" rx="4" fill="{c}" opacity=".55"/>',
              '<rect x="84" y="118" width="32" height="18" rx="2" fill="#fff"/>', _label(84, 131, 32, brand, 7)]
    elif s == "mascara":
        g += ['<rect x="86" y="26" width="28" height="56" rx="6" fill="#2b2f38"/>',
              f'<rect x="84" y="80" width="32" height="94" rx="8" fill="{c}"/>',
              '<rect x="86" y="112" width="28" height="20" rx="2" fill="#fff"/>', _label(86, 126, 28, brand, 7)]
    elif s == "pencil":
        g += [f'<g transform="rotate(-35 100 100)"><rect x="40" y="91" width="110" height="18" rx="3" fill="{c}"/>'
              '<path d="M150 91 L172 100 L150 109 Z" fill="#e8c8a0"/><path d="M164 97 L172 100 L164 103 Z" fill="#2b2f38"/>'
              '<rect x="28" y="91" width="14" height="18" rx="3" fill="#2b2f38"/>'
              f'<rect x="58" y="94" width="60" height="12" rx="2" fill="#fff"/>{_label(58, 103, 60, brand, 8)}</g>']
    elif s == "sheet":
        g += [f'<rect x="56" y="36" width="88" height="130" rx="6" fill="{c}"/>',
              '<path d="M56 50 H144" stroke="#ffffff66" stroke-width="2" stroke-dasharray="4 4"/>',
              '<rect x="64" y="84" width="72" height="44" rx="4" fill="#fff"/>', _label(64, 111, 72, brand)]
    body = "".join(g)
    return (f'<svg class="illo" viewBox="0 0 200 200" role="img" aria-label="Illustration of a {s} ({escape(brand)})" '
            f'xmlns="http://www.w3.org/2000/svg">{body}</svg>')
