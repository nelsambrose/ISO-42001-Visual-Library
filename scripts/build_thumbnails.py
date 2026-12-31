"""Add 300px-wide WebP previews beside the existing 600px gallery thumbnails.

This script writes only to cards/thumbnails/w300/. It does not modify the
original PNG cards or the existing 600px WebP files.
"""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "cards" / "thumbnails"
OUT = SOURCE / "w300"


def build():
    OUT.mkdir(exist_ok=True)
    written = 0
    for src in sorted(SOURCE.glob("*.webp")):
        image = Image.open(src).convert("RGB")
        width = 300
        height = max(1, round(image.height * width / image.width))
        preview = image.resize((width, height), Image.LANCZOS)
        preview.save(OUT / src.name, "WEBP", quality=78, method=6)
        written += 1
    return written


if __name__ == "__main__":
    print(f"Wrote {build()} thumbnails to {OUT.relative_to(ROOT)}")
