"""Build the 1200x630 preview image shown when a topic page is shared.

Needs Pillow and the Inter font. Run it only when a topic title or its cards change:
python3 scripts/build_social_images.py [slug ...]
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

import build_topic_pages as pages

FONTS = Path("/usr/share/fonts/opentype/inter")
WIDTH, HEIGHT, MARGIN = 1200, 630, 48


def font(name, size):
    return ImageFont.truetype(str(FONTS / f"Inter-{name}.otf"), size)


def wrap(draw, text, face, width):
    lines, line = [], ""
    for word in text.split():
        trial = f"{line} {word}".strip()
        if draw.textlength(trial, font=face) > width and line:
            lines.append(line)
            line = word
        else:
            line = trial
    return lines + [line]


def build(slug, heading, cards):
    canvas = Image.new("RGB", (WIDTH, HEIGHT), "#0d1b2a")
    draw = ImageDraw.Draw(canvas)
    draw.rectangle((0, 0, 12, HEIGHT), fill="#f9a825")
    x = WIDTH - MARGIN
    for card in reversed(cards[:2]):
        image = Image.open(pages.ROOT / card["png"]).convert("RGB")
        height = HEIGHT - 2 * 36
        width = min(round(image.width * height / image.height), 372)
        image = image.resize((width, height), Image.LANCZOS)
        x -= width
        canvas.paste(image, (x, 36))
        x -= 18
    room = x - MARGIN - 10
    prefix, _, rest = heading.partition(": ")
    title = rest or heading
    for size in range(54, 26, -2):
        face = font("Bold", size)
        lines = wrap(draw, title, face, room)
        if len(lines) * size * 1.18 <= 330 and all(draw.textlength(line, font=face) <= room for line in lines):
            break
    y = 60
    if rest:
        small = font("SemiBold", 27)
        for line in wrap(draw, prefix, small, room):
            draw.text((MARGIN, y), line, font=small, fill="#f9a825")
            y += 36
        y += 14
    for line in lines:
        draw.text((MARGIN, y), line, font=face, fill="white")
        y += round(size * 1.18)
    draw.text((MARGIN, HEIGHT - 118), "Free visual guide", font=font("SemiBold", 25), fill="white")
    draw.text((MARGIN, HEIGHT - 82), "ISO 42001 Visual Library", font=font("Regular", 23), fill="#c9d1d9")
    canvas.save(pages.OUT / "social" / f"{slug}.jpg", quality=84, optimize=True, progressive=True)


if __name__ == "__main__":
    (pages.OUT / "social").mkdir(parents=True, exist_ok=True)
    cards = pages.gallery_cards()
    for _, slug, note, heading, _, _ in pages.PAGES:
        if len(sys.argv) == 1 or slug in sys.argv[1:]:
            build(slug, heading, cards[note] if note else cards["annex-overview"])
