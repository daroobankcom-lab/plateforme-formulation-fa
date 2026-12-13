#!/usr/bin/env python3
"""Build the embedded Persian + scientific-symbol fonts used by the book.

Vazirmatn supplies Arabic-script glyphs and OpenType shaping/positioning.
DejaVu Sans supplies Latin, Greek, sub/superscripts, arrows and mathematics.
The merge is deliberate: switching PDF font resources inside a Persian word or
bidi line fragments text extraction. One composite font per weight avoids that.

The generated font is renamed «AcidBookFA» and distributed with both upstream
licences. HarfBuzz uses the same TTF as ReportLab, so glyph IDs and metrics match.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import tempfile

from fontTools import subset
from fontTools.merge import Merger
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[2]
PRODUCTION = ROOT / "content/livres/piling-asidi-fa/production"
FONT_DIR = PRODUCTION / "fonts"
SOURCE_DIR = FONT_DIR / "source"
DEJAVU_DIR = Path("/usr/share/fonts/truetype/dejavu")


def _subset(src: Path, dst: Path, codepoints: set[int], *, layout: bool) -> None:
    font = TTFont(src)
    options = subset.Options()
    options.name_IDs = ["*"]
    options.name_legacy = True
    options.name_languages = ["*"]
    options.notdef_outline = True
    options.recalc_timestamp = False
    options.layout_features = ["*"] if layout else []
    subsetter = subset.Subsetter(options=options)
    subsetter.populate(unicodes=codepoints)
    subsetter.subset(font)
    if not layout:
        for tag in ("GSUB", "GPOS", "GDEF", "MATH", "kern"):
            if tag in font:
                del font[tag]
    font.save(dst)


def _rename(font: TTFont, family: str, subfamily: str) -> None:
    full = f"{family} {subfamily}"
    postscript = f"{family}-{subfamily}".replace(" ", "")
    unique = f"AcidBookFA-2026-{subfamily}"
    replacements = {1: family, 2: subfamily, 3: unique, 4: full, 6: postscript,
                    16: family, 17: subfamily}
    name_table = font["name"]
    for record in list(name_table.names):
        if record.nameID in replacements:
            value = replacements[record.nameID]
            record.string = value.encode(record.getEncoding(), errors="replace")


def _add_pua_cmap(font: TTFont) -> dict[int, int]:
    """Give any otherwise unencoded glyph a stable PUA input code.

    With ``calt=False`` all Persian glyphs used by this edition already have
    standard presentation-form mappings. The PUA safety net prevents a missing
    glyph if a future text change exercises another OpenType alternate.
    """
    reverse = {font.getGlyphID(name) for name in font.getBestCmap().values()}
    next_cp = 0xE000
    used = set(font.getBestCmap())
    added: dict[int, int] = {}
    cmap_tables = [t for t in font["cmap"].tables if t.isUnicode()]
    for gid, glyph_name in enumerate(font.getGlyphOrder()):
        if gid in reverse or gid == 0:
            continue
        while next_cp in used:
            next_cp += 1
        if next_cp > 0xF8FF:
            raise RuntimeError("PUA exhausted while building composite font")
        for table in cmap_tables:
            table.cmap[next_cp] = glyph_name
        added[gid] = next_cp
        used.add(next_cp)
        next_cp += 1
    return added


def build_weight(weight: str) -> Path:
    vazir_src = SOURCE_DIR / f"Vazirmatn-{weight}.ttf"
    dejavu_src = DEJAVU_DIR / ("DejaVuSans-Bold.ttf" if weight == "Bold" else "DejaVuSans.ttf")
    if not vazir_src.exists() or not dejavu_src.exists():
        raise FileNotFoundError(f"Missing font input: {vazir_src} or {dejavu_src}")

    # Arabic, Persian digits/punctuation, join controls and all presentation forms.
    vazir_chars = (
        set(range(0x0600, 0x0700))
        | set(range(0xFB50, 0xFEFF))
        | {0x200C, 0x200D, 0x200E, 0x200F, 0x061C, 0x00A0}
    )
    # Latin/Greek, currency, superscripts/subscripts, arrows, math and line art.
    dejavu_chars = (
        set(range(0x0020, 0x3000))
        | set(range(0x2100, 0x2300))
        | set(range(0x2500, 0x2700))
        | {0xFEFF}
    ) - vazir_chars

    output = FONT_DIR / f"AcidBookFA-{weight}.ttf"
    with tempfile.TemporaryDirectory(prefix="acidbook-font-") as tmp:
        tmp_path = Path(tmp)
        vpath, dpath, merged_path = (tmp_path / n for n in ("v.ttf", "d.ttf", "m.ttf"))
        _subset(vazir_src, vpath, vazir_chars, layout=True)
        _subset(dejavu_src, dpath, dejavu_chars, layout=False)
        font = Merger().merge([str(vpath), str(dpath)])
        # DejaVu's MATH table refers to pre-merge glyph IDs; PDF text does not use it.
        if "MATH" in font:
            del font["MATH"]
        _rename(font, "AcidBookFA", weight)
        added = _add_pua_cmap(font)
        font.save(merged_path)
        # Verify that ReportLab and HarfBuzz see a valid, deterministic TTF.
        checked = TTFont(merged_path)
        assert "GSUB" in checked and "GPOS" in checked
        assert checked.getBestCmap()[ord("پ")] != checked.getBestCmap()[ord("p")]
        checked.save(output)
    print(f"Built {output.relative_to(ROOT)} ({output.stat().st_size:,} bytes; "
          f"{len(added)} PUA fallback glyphs)")
    return output


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="only verify generated fonts")
    args = parser.parse_args()
    if args.check:
        for weight in ("Regular", "Bold"):
            path = FONT_DIR / f"AcidBookFA-{weight}.ttf"
            font = TTFont(path)
            assert "GSUB" in font and "GPOS" in font and len(font.getBestCmap()) > 3000
            print(f"OK {path.name}: {len(font.getBestCmap())} cmap entries")
        return
    FONT_DIR.mkdir(parents=True, exist_ok=True)
    build_weight("Regular")
    build_weight("Bold")


if __name__ == "__main__":
    main()
