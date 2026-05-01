#!/usr/bin/env python3
"""Generate multi-size favicon.ico from a square mark."""
from PIL import Image, ImageDraw, ImageFont
import glob

SIZES = [16, 32, 48, 180]
BG = (5, 5, 7)
GREEN = (0, 255, 136)
RED = (255, 59, 59)


def find_font(size):
    for p in glob.glob("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"):
        try:
            return ImageFont.truetype(p, size)
        except Exception:
            continue
    return ImageFont.load_default()


def render(size: int) -> Image.Image:
    img = Image.new("RGBA", (size, size), BG + (255,))
    d = ImageDraw.Draw(img)
    # Bracket-S monogram: [S] in green
    pad = max(1, size // 8)
    fsize = max(10, int(size * 0.7))
    f = find_font(fsize)
    text = "S"
    bb = d.textbbox((0, 0), text, font=f)
    tw = bb[2] - bb[0]
    th = bb[3] - bb[1]
    tx = (size - tw) // 2 - bb[0]
    ty = (size - th) // 2 - bb[1]
    d.text((tx, ty), text, font=f, fill=GREEN)
    # Top-right alert dot
    if size >= 24:
        r = max(1, size // 12)
        d.ellipse([size - r * 2 - pad, pad, size - pad, pad + r * 2], fill=RED)
    return img


imgs = [render(s) for s in SIZES]
imgs[0].save(
    "/home/sprit/sentry-pro-landing/favicon.ico",
    format="ICO",
    sizes=[(s, s) for s in SIZES[:3]],
)
imgs[3].save("/home/sprit/sentry-pro-landing/apple-touch-icon.png", "PNG", optimize=True)
imgs[1].save("/home/sprit/sentry-pro-landing/favicon-32.png", "PNG", optimize=True)
print("saved favicon.ico + apple-touch-icon.png + favicon-32.png")
