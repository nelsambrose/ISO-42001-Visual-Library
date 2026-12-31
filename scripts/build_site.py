"""Assemble the public website into _site/.

GitHub Pages currently publishes the whole repository. This script copies only
the files the website needs, so maintenance notes and raw Markdown stay off the
published site. Existing page URLs, the sitemap and the Google verification file
keep the same paths.
"""
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "_site"

ROOT_FILES = [
    "index.html",
    "404.html",
    "favicon.svg",
    "sitemap.xml",
    "robots.txt",
    "llms.txt",
    "search-index.js",
    "google8905d2884f092bf4.html",
    "LICENSE.md",
    ".nojekyll",
]
ROOT_DIRS = ["fonts", "topics"]
CARD_SUFFIXES = {".png", ".jpg", ".jpeg", ".webp", ".svg", ".gif"}


def copy_file(src, dest):
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dest)


def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    for name in ROOT_FILES:
        src = ROOT / name
        if not src.exists():
            raise SystemExit(f"Missing website file: {name}")
        copy_file(src, OUT / name)
    for name in ROOT_DIRS:
        src = ROOT / name
        if not src.exists():
            raise SystemExit(f"Missing website folder: {name}")
        shutil.copytree(src, OUT / name)
    cards = ROOT / "cards"
    for path in cards.rglob("*"):
        if path.is_file() and path.suffix.lower() in CARD_SUFFIXES:
            copy_file(path, OUT / path.relative_to(ROOT))
    return OUT


if __name__ == "__main__":
    site = build()
    print(f"Built website in {site.relative_to(ROOT)}")
