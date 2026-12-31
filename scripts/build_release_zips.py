"""Build the two release ZIP files for ISO 42001 Visual Library 1.0.

Writes:
  dist/iso-42001-visual-library-1.0-current-cards.zip
  dist/iso-42001-visual-library-1.0-clause-and-annex-a.zip
"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"

CURRENT_GLOBS = [
    "cards/professional/*.png",
    "cards/professional/simple/*.png",
    "cards/funny/*.png",
    "cards/funny/simple/*.png",
    "cards/annex-a/overview/*.png",
    "cards/annex-a/domain/professional/*.png",
    "cards/annex-a/domain/funny/*.png",
    "cards/annex-a/control/professional/*.png",
    "cards/annex-a/control/funny/*.png",
    "cards/audit/professional/*.png",
    "cards/audit/funny/*.png",
    "cards/ai-principles/professional/*.png",
    "cards/ai-principles/funny/*.png",
]
CLAUSE_ANNEX_GLOBS = [
    "cards/professional/iso-42001-clause-*.png",
    "cards/professional/simple/*.png",
    "cards/funny/iso-42001-clause-*.png",
    "cards/funny/simple/*.png",
    "cards/annex-a/overview/*.png",
    "cards/annex-a/domain/professional/*.png",
    "cards/annex-a/domain/funny/*.png",
    "cards/annex-a/control/professional/*.png",
    "cards/annex-a/control/funny/*.png",
]


def collect(patterns):
    files = []
    for pattern in patterns:
        files.extend(sorted(ROOT.glob(pattern)))
    unique = []
    seen = set()
    for path in files:
        if path not in seen:
            unique.append(path)
            seen.add(path)
    return unique


def write_zip(name, files):
    DIST.mkdir(exist_ok=True)
    target = DIST / name
    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in files:
            archive.write(path, path.relative_to(ROOT).as_posix())
        licence = ROOT / "LICENSE.md"
        archive.write(licence, "LICENSE.md")
    return target, len(files)


def build():
    current = collect(CURRENT_GLOBS)
    clause_annex = collect(CLAUSE_ANNEX_GLOBS)
    if len(current) != 80:
        raise SystemExit(f"Expected 80 current cards, found {len(current)}")
    if not clause_annex:
        raise SystemExit("No Clause or Annex A cards found")
    current_zip = write_zip("iso-42001-visual-library-1.0-current-cards.zip", current)
    clause_zip = write_zip("iso-42001-visual-library-1.0-clause-and-annex-a.zip", clause_annex)
    return current_zip, clause_zip


if __name__ == "__main__":
    (current_path, current_count), (clause_path, clause_count) = build()
    print(f"{current_path.name}: {current_count} cards, {current_path.stat().st_size} bytes")
    print(f"{clause_path.name}: {clause_count} cards, {clause_path.stat().st_size} bytes")
