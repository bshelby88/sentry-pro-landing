#!/usr/bin/env python3
"""Sentry Pro cover image — 1280x720, terminal/scanner aesthetic."""
from PIL import Image, ImageDraw, ImageFont
import glob

W, H = 1280, 720
BG = (5, 5, 7)
PANEL = (15, 18, 23)
TXT = (216, 224, 232)
GREEN = (0, 255, 136)
RED = (255, 59, 59)
AMBER = (255, 179, 71)
MUTED = (107, 120, 136)
LINE = (28, 33, 41)


def find_font(paths, size):
    for p in paths:
        for path in glob.glob(p):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                continue
    return ImageFont.load_default()


mono_b = ["/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"]
mono_r = ["/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"]

f_brand = find_font(mono_b, 22)
f_h1 = find_font(mono_b, 64)
f_h1_alert = find_font(mono_b, 64)
f_term = find_font(mono_r, 18)
f_term_b = find_font(mono_b, 18)
f_badge = find_font(mono_b, 16)
f_url = find_font(mono_r, 18)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# Scanline overlay
for y in range(0, H, 3):
    d.line([(0, y), (W, y)], fill=(0, 8, 4))

# Top brand bar
d.rectangle([0, 0, W, 56], fill=PANEL)
d.line([(0, 56), (W, 56)], fill=LINE, width=1)
d.text((48, 18), "SENTRY", font=f_brand, fill=TXT)
d.text((48 + 95, 18), "//", font=f_brand, fill=GREEN)
d.text((48 + 95 + 26, 18), "PRO", font=f_brand, fill=TXT)

# Status indicator right side
status_x = W - 220
d.ellipse([status_x, 24, status_x + 10, 34], fill=GREEN)
d.text((status_x + 20, 18), "SCANNER ONLINE", font=f_badge, fill=MUTED)

# Eyebrow
d.text((80, 120), "// v1.0  ·  founding rate  ·  $6/mo", font=f_badge, fill=GREEN)

# Headline (split across 3 lines)
y = 160
d.text((80, y), "your email is on", font=f_h1, fill=TXT)
y += 76
d.text((80, y), "lists you've", font=f_h1, fill=TXT)
y += 76
# "never heard of" in alert red
d.text((80, y), "never heard of.", font=f_h1, fill=RED)

# Terminal panel bottom
panel_x, panel_y = 80, 480
panel_w, panel_h = W - 160, 180
d.rectangle([panel_x, panel_y, panel_x + panel_w, panel_y + panel_h], fill=PANEL, outline=GREEN, width=1)

# terminal title bar
d.rectangle([panel_x, panel_y, panel_x + panel_w, panel_y + 28], fill=(0, 0, 0))
for i, color in enumerate([(60, 60, 60), (60, 60, 60), (60, 60, 60)]):
    d.ellipse([panel_x + 12 + i * 18, panel_y + 9, panel_x + 22 + i * 18, panel_y + 19], fill=color)
d.text((panel_x + panel_w - 220, panel_y + 6), "sentry@pro: ~/scan", font=f_badge, fill=MUTED)

# terminal content
tx = panel_x + 22
ty = panel_y + 44
d.text((tx, ty), "$ ", font=f_term_b, fill=GREEN)
d.text((tx + 22, ty), "sentry scan you@example.com", font=f_term, fill=TXT)
ty += 28
d.text((tx, ty), "[!] ", font=f_term_b, fill=RED)
d.text((tx + 44, ty), "found in: Collection #1 (2019), LinkedIn (2021), MyFitnessPal (2018)", font=f_term, fill=TXT)
ty += 28
d.text((tx, ty), "[~] ", font=f_term_b, fill=AMBER)
d.text((tx + 44, ty), "found in: 11 other breaches", font=f_term, fill=TXT)
ty += 28
d.text((tx, ty), "[ok] ", font=f_term_b, fill=GREEN)
d.text((tx + 56, ty), "alert dispatched -> @you on Telegram", font=f_term, fill=TXT)

# bottom URL
d.text((80, H - 40), "sentry-pro-landing.vercel.app", font=f_url, fill=GREEN)
d.text((W - 280, H - 40), "Telegram-native breach watchdog", font=f_url, fill=MUTED)

img.save("/home/sprit/sentry-pro-landing/og.png", "PNG", optimize=True)
print("saved og.png")
