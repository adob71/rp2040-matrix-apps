"""Draw docs/banner.png (1280x640), the GitHub social preview.

Usage:
    .venv/bin/python tools/make_banner.py
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FONT = ROOT / "fonts/mono_regular_3x5_blocked.ttf"
OUTPUT = ROOT / "docs/banner.png"
W, H = 1280, 640

img = Image.new("RGB", (W, H), "black")
draw = ImageDraw.Draw(img)


def centered(y, text, size, fill):
    # Sizes that are multiples of 6 keep the 3x5 pixels sharp; shrink until it fits.
    while True:
        font = ImageFont.truetype(str(FONT), size)
        left, top, right, bottom = draw.textbbox((0, 0), text, font=font)
        if right - left <= W - 160 or size <= 6:
            break
        size -= 6
    draw.text(((W - (right - left)) // 2 - left, y - top), text, font=font, fill=fill)


centered(220, "RP2040-Matrix Apps", 96, "white")
centered(380, "Little apps for a little LED matrix computer", 30, (150, 150, 150))
img.save(OUTPUT)
print(f"Wrote {OUTPUT.relative_to(ROOT)}")
