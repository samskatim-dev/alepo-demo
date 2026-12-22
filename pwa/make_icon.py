"""Draw the game launcher icon (no external assets). Usage: make_icon.py <size> <out.png>"""
import math, sys
from PIL import Image, ImageDraw, ImageFilter


def star(d, cx, cy, r, fill):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rad = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    d.polygon(pts, fill=fill)


def make(size):
    S = max(32, int(size))
    layer = Image.new('RGB', (S, S), (18, 15, 12))
    gd = ImageDraw.Draw(layer)
    for i in range(28, 0, -1):
        r = int(S * 0.62 * i / 28)
        t = i / 28
        k = (1 - t) ** 2
        c = (int(18 + 84 * k), int(15 + 62 * k), int(12 + 26 * k))
        gd.ellipse([S / 2 - r, S / 2 - r, S / 2 + r, S / 2 + r], fill=c)
    layer = layer.filter(ImageFilter.GaussianBlur(max(1, S * 0.03)))
    img = layer

    d = ImageDraw.Draw(img)
    m = S * 0.15
    top = m * 0.75
    h = S - top - m * 0.75
    cx, cy = S / 2, top + h * 0.5
    shield = [
        (cx, top),
        (S - m, top + h * 0.14),
        (S - m, top + h * 0.52),
        (cx, top + h),
        (m, top + h * 0.52),
        (m, top + h * 0.14),
    ]

    def scaled(f):
        return [(cx + (x - cx) * f, cy + (y - cy) * f) for x, y in shield]

    d.polygon(scaled(1.09), fill=(198, 152, 62))
    d.polygon(scaled(1.0), fill=(12, 66, 42))
    d.line(scaled(0.90) + [scaled(0.90)[0]], fill=(240, 212, 140), width=max(2, int(S * 0.012)))
    r = S * 0.095
    for k in (-1, 0, 1):
        star(d, cx + k * S * 0.185, cy - S * 0.03, r, (206, 42, 42))
    return img


if __name__ == '__main__':
    size = int(sys.argv[1])
    out = sys.argv[2]
    make(size).convert('RGB').save(out, optimize=True)
