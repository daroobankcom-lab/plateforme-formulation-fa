#!/usr/bin/env python3
"""Logical-order, HarfBuzz-shaped Persian text layout for ReportLab.

Why this module exists
----------------------
Browser PDF printing emits many Persian strings in visual order, and several
high-level PDF libraries produce broken Persian ToUnicode maps. Here HarfBuzz
shapes each resolved bidi run, glyphs keep their visual coordinates, but the
PDF text-showing operators are emitted in logical order. A custom ToUnicode map
translates Arabic presentation forms back to logical Persian without applying
NFKC to scientific sub/superscripts. Join controls get a one-glyph ActualText
span because MuPDF otherwise drops zero-width default-ignorable glyphs.
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from functools import lru_cache
from html import unescape
from pathlib import Path
import re
import unicodedata
from typing import Iterable, Sequence

import bidi.algorithm as bidi_alg
from fontTools.ttLib import TTFont as FTFont
from reportlab.lib.colors import Color, HexColor
from reportlab.pdfbase import pdfmetrics
import reportlab.pdfbase.ttfonts as rl_ttfonts
from reportlab.pdfbase.ttfonts import TTFont as RLFont
import uharfbuzz as hb

ROOT = Path(__file__).resolve().parents[2]
FONT_DIR = ROOT / "content/livres/piling-asidi-fa/production/fonts"
FONT_PATHS = {
    "regular": FONT_DIR / "AcidBookFA-Regular.ttf",
    "bold": FONT_DIR / "AcidBookFA-Bold.ttf",
}
PDF_FONT_NAMES = {"regular": "AcidBookFA", "bold": "AcidBookFA-Bold"}
FA_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
EN_DIGITS = str.maketrans("۰۱۲۳۴۵۶۷۸۹", "0123456789")
JOINERS = {0x200C, 0x200D}
PUA_LOGICAL: dict[int, str] = {}


def fa_num(value: int | str) -> str:
    return str(value).translate(FA_DIGITS)


def _logical_unicode(cp: int) -> str:
    if cp in PUA_LOGICAL:
        return PUA_LOGICAL[cp]
    ch = chr(cp)
    # Persian ezafe on heh is composed by HarfBuzz to U+06C0 / its forms.
    # Preserve the source spelling ه + hamza-above for search and copy.
    if cp == 0x06C0:
        return "هٔ"
    if 0xFB50 <= cp <= 0xFEFF or cp == 0x0670:
        value = unicodedata.normalize("NFKC", ch)
        return "هٔ" if value == "ۀ" else value
    return ch


def _make_logical_cmap(fontname: str, subset: Sequence[int]) -> str:
    lines = [
        "/CIDInit /ProcSet findresource begin", "12 dict begin", "begincmap",
        "/CIDSystemInfo", f"<< /Registry ({fontname})", f"/Ordering ({fontname})",
        "/Supplement 0", ">> def", f"/CMapName /{fontname} def", "/CMapType 2 def",
        "1 begincodespacerange", f"<00> <{len(subset) - 1:02X}>", "endcodespacerange",
    ]
    entries = list(enumerate(subset))
    for offset in range(0, len(entries), 100):
        chunk = entries[offset:offset + 100]
        lines.append(f"{len(chunk)} beginbfchar")
        for code, cp in chunk:
            dst = _logical_unicode(cp).encode("utf-16-be").hex().upper()
            lines.append(f"<{code:02X}> <{dst}>")
        lines.append("endbfchar")
    lines += ["endcmap", "CMapName currentdict /CMap defineresource pop", "end", "end"]
    return "\n".join(lines)


# Install once before any ReportLab font subset is finalized.
rl_ttfonts.makeToUnicodeCMap = _make_logical_cmap


@dataclass(frozen=True)
class Style:
    bold: bool = False
    italic: bool = False
    code: bool = False
    direction: str | None = None  # explicit Unicode direction: 'L' or 'R'
    link: str = ""
    color: str = ""


@dataclass(frozen=True)
class InlineRun:
    text: str
    style: Style = Style()
    atomic: bool = False
    url_breaks: bool = False


@dataclass(frozen=True)
class CharSpec:
    ch: str
    style: Style


@dataclass
class Unit:
    chars: list[CharSpec]
    space_before: bool = False
    # True when this unit is lexically glued to its predecessor (URL fragment,
    # hard-split long token, or adjacent inline-Markdown runs without a space).
    glue_before: bool = False


@dataclass
class GlyphPlacement:
    cp: int
    x: float
    y: float
    advance: float
    logical_index: int
    visual_index: int
    sequence: int
    style: Style
    original: str


@dataclass
class LineLayout:
    raw_text: str
    glyphs: list[GlyphPlacement]
    width: float
    natural_width: float
    space_count: int
    extra_per_space: float
    # Whether joining this wrapped line to its predecessor requires the source
    # space consumed by the line break. False denotes a split URL/long token.
    break_before_space: bool = False
    # Logical source text with inline-code spans blanked; used by citation QA so
    # mathematical notation such as d[3,2] is never mistaken for references.
    citation_text: str = ""


# Automatic LTR protection for unmarked scientific prose. Backtick code and
# explicit <span dir="ltr"> regions are protected by the inline parser itself.
_AUTO_PATTERNS = [
    # ISO dates must not reorder their hyphen-separated numeric fields in RTL prose.
    re.compile(r"(?<![\w])\d{4}-\d{2}-\d{2}(?![\w])"),
    # Parenthesized Latin names, including their paired parentheses.
    re.compile(r"\([A-Za-z][^()\u0600-\u06FF]*\)"),
    # Temperatures need an explicit LTR embedding; otherwise U+00B0 becomes RTL.
    re.compile(r"(?<![\w])(?:\d+(?:[.,]\d+)?|[۰-۹]+(?:[٫.,][۰-۹]+)?)\s*°[CF]\b"),
    # Equations/expressions containing an explicit operator.
    re.compile(
        r"[A-Za-zα-ωΑ-Ωµ][A-Za-z0-9α-ωΑ-Ωµ₀-₉ₐₑₒₜ⁺⁻]*"
        r"(?:\s*(?:=|→|⇌|\+|×|−)\s*[A-Za-z0-9α-ωΑ-Ωµ₀-₉ₐₑₒₜ⁺⁻\[\]\(\)\./^+\-−]+)+"
    ),
    # A run of Greek/mathematical tokens such as «α β °C × →».
    re.compile(
        r"(?<![\w\u0600-\u06FF])[α-ωΑ-Ω°µ×→⇌±≈≤≥][A-Za-z0-9α-ωΑ-Ω°µ×→⇌±≈≤≥⁺⁻₀-₉ₐₜ]*"
        r"(?:\s+[A-Za-zα-ωΑ-Ω°µ×→⇌±≈≤≥⁺⁻₀-₉ₐₜ]+)+"
    ),
]
_CITATION_NUM = r"[0-9۰-۹]+"
_CITATION_RANGE_SEP = r"(?:\s+(?:تا|to)\s+|\s*[–-]\s*)"
_CITATION_ITEM = rf"(?:{_CITATION_NUM}{_CITATION_RANGE_SEP}{_CITATION_NUM}|{_CITATION_NUM})"
_CITATION_RE = re.compile(
    rf"\[({_CITATION_ITEM}(?:\s*[,،;؛]\s*{_CITATION_ITEM})*)\]"
)


def mask_non_citations(text: str) -> str:
    """Blank Markdown links, code spans and autolinks before citation scanning."""
    for pattern in (r"\[[^\]]+\]\([^)]+\)", r"`[^`]*`", r"<https?://[^>]+>"):
        text = re.sub(pattern, lambda match: " " * len(match.group(0)), text)
    return text


def citation_numbers(token: str) -> list[int]:
    """Expand one validated citation token, including inclusive ranges.

    Only printed endpoints become PDF/HTML links; this helper is for coverage
    audits, where ``[۹، ۱۲ تا ۱۶]`` cites 9 and every integer from 12 to 16.
    """
    match = _CITATION_RE.fullmatch(token)
    if not match:
        raise ValueError(f"Invalid citation token: {token!r}")
    numbers: list[int] = []
    for item in re.split(r"\s*[,،;؛]\s*", match.group(1)):
        if re.fullmatch(_CITATION_NUM, item):
            numbers.append(int(item.translate(EN_DIGITS)))
            continue
        bounds = re.split(_CITATION_RANGE_SEP, item)
        if len(bounds) != 2:
            raise ValueError(f"Invalid citation range: {item!r}")
        start, stop = (int(value.translate(EN_DIGITS)) for value in bounds)
        if stop < start:
            raise ValueError(f"Descending citation range: {item!r}")
        numbers.extend(range(start, stop + 1))
    return numbers


def _merge_citation_units(units: Sequence[Unit]) -> list[Unit]:
    """Keep each bracketed citation on one line while retaining endpoint links.

    The citation parser emits separate runs for brackets, separators and linked
    numbers. A PDF ``Unit`` can hold per-character styles, so merging the whole
    validated token makes line breaking atomic without flattening those links.
    """
    merged: list[Unit] = []
    index = 0
    while index < len(units):
        first = units[index]
        if "".join(spec.ch for spec in first.chars) != "[":
            merged.append(first)
            index += 1
            continue
        chars: list[CharSpec] = []
        logical: list[str] = []
        closing = None
        for cursor in range(index, min(len(units), index + 65)):
            unit = units[cursor]
            if cursor > index and unit.space_before:
                chars.append(CharSpec(" ", Style()))
                logical.append(" ")
            text = "".join(spec.ch for spec in unit.chars)
            chars.extend(unit.chars)
            logical.append(text)
            if text == "]":
                closing = cursor
                break
        if closing is not None:
            token = "".join(logical)
            has_ref = any(spec.style.link.startswith("ref-") for spec in chars)
            if has_ref and _CITATION_RE.fullmatch(token):
                merged.append(Unit(chars, first.space_before, first.glue_before))
                index = closing + 1
                continue
        merged.append(first)
        index += 1
    return merged


_INLINE_TOKEN_RE = re.compile(
    r"(<span\s+dir=[\"'](?:ltr|rtl)[\"']>.*?</span>)"
    r"|(<span\b[^>]*>.*?</span>)"
    r"|(<https?://[^>]+>)"
    r"|(\*\*.*?\*\*|__.*?__)"
    r"|(`[^`]*`)"
    r"|(\*[^*\n]+\*|_[^_\n]+_)"
    r"|(\[[^\]]+\]\([^)]+\))"
    r"|(<br\s*/?>)"
    r"|(<[^>]+>)",
    re.IGNORECASE | re.DOTALL,
)
_LINK_MD_RE = re.compile(r"^\[([^\]]+)\]\(([^)\s]+)(?:\s+['\"].*['\"])?\)$")


def _auto_protect(text: str, style: Style) -> list[InlineRun]:
    if not text:
        return []
    matches: list[tuple[int, int]] = []
    for pattern in _AUTO_PATTERNS:
        matches.extend((m.start(), m.end()) for m in pattern.finditer(text))
    if not matches:
        return [InlineRun(text, style)]
    # Prefer the longest match at the same start and discard nested overlaps.
    matches.sort(key=lambda pair: (pair[0], -(pair[1] - pair[0])))
    selected: list[tuple[int, int]] = []
    end = -1
    for start, stop in matches:
        if start >= end:
            selected.append((start, stop))
            end = stop
    out: list[InlineRun] = []
    cursor = 0
    for start, stop in selected:
        if start > cursor:
            out.append(InlineRun(text[cursor:start], style))
        out.append(InlineRun(text[start:stop], replace(style, direction="L"), atomic=True))
        cursor = stop
    if cursor < len(text):
        out.append(InlineRun(text[cursor:], style))
    return out


def _plain_with_citations(text: str, style: Style) -> list[InlineRun]:
    out: list[InlineRun] = []
    cursor = 0
    for match in _CITATION_RE.finditer(text):
        if match.start() > cursor:
            out.extend(_auto_protect(text[cursor:match.start()], style))
        token = match.group(0)
        # Keep brackets/separators in the surrounding RTL run; link each number.
        pos = 0
        for num_match in re.finditer(r"[0-9۰-۹]+", token):
            if num_match.start() > pos:
                out.extend(_auto_protect(token[pos:num_match.start()], style))
            number = num_match.group(0)
            ref = int(number.translate(EN_DIGITS))
            out.append(InlineRun(number, replace(style, link=f"ref-{ref}")))
            pos = num_match.end()
        if pos < len(token):
            out.extend(_auto_protect(token[pos:], style))
        cursor = match.end()
    if cursor < len(text):
        out.extend(_auto_protect(text[cursor:], style))
    return out


def parse_inline(text: str, style: Style = Style()) -> list[InlineRun]:
    """Parse the small, controlled inline-Markdown subset used by the book."""
    text = unescape(text)
    out: list[InlineRun] = []
    cursor = 0
    for match in _INLINE_TOKEN_RE.finditer(text):
        if match.start() > cursor:
            out.extend(_plain_with_citations(text[cursor:match.start()], style))
        token = match.group(0)
        if token.lower().startswith("<span"):
            direction_match = re.search(r"dir=[\"'](ltr|rtl)[\"']", token, re.I)
            inner = re.sub(r"^<span\b[^>]*>|</span>$", "", token, flags=re.I | re.S)
            child_style = style
            if direction_match:
                child_style = replace(style, direction="L" if direction_match.group(1).lower() == "ltr" else "R")
            for child in parse_inline(inner, child_style):
                # Explicit LTR regions may wrap at spaces; automatic expressions stay atomic.
                out.append(replace(child, atomic=child.atomic and child.style.code))
        elif token.startswith("<http"):
            url = token[1:-1]
            out.append(InlineRun(url, replace(style, direction="L", link=url, color="#1E5B50"),
                                 atomic=False, url_breaks=True))
        elif token.startswith("`"):
            out.append(InlineRun(token[1:-1], replace(style, code=True, direction="L"), atomic=True))
        elif token.startswith(("**", "__")):
            out.extend(parse_inline(token[2:-2], replace(style, bold=True)))
        elif token.startswith(("*", "_")):
            out.extend(parse_inline(token[1:-1], replace(style, italic=True)))
        elif (link_match := _LINK_MD_RE.match(token)):
            label, url = link_match.groups()
            out.extend(parse_inline(label, replace(style, link=url, color="#1E5B50")))
        elif token.lower().startswith("<br"):
            out.append(InlineRun(" ", style))
        # Other HTML tags are formatting-only in this corpus and are omitted.
        cursor = match.end()
    if cursor < len(text):
        out.extend(_plain_with_citations(text[cursor:], style))
    return [run for run in out if run.text]


def plain_text(runs: Iterable[InlineRun]) -> str:
    return "".join(run.text for run in runs)


def logical_wrapped_text(lines: Sequence[LineLayout]) -> str:
    """Recover exact logical paragraph text, including only real source spaces."""
    if not lines:
        return ""
    return lines[0].raw_text + "".join(
        (" " if line.break_before_space else "") + line.raw_text
        for line in lines[1:]
    )


def normalized_space(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def inline_to_html(text: str, *, citations: bool = True) -> str:
    """HTML counterpart of :func:`parse_inline`, preserving logical source order."""
    from html import escape

    def render(runs: Sequence[InlineRun]) -> str:
        pieces: list[str] = []
        for run in runs:
            value = escape(run.text, quote=False)
            style = run.style
            if style.code:
                value = f'<code dir="ltr">{value}</code>'
            else:
                if style.bold:
                    value = f"<strong>{value}</strong>"
                if style.italic:
                    value = f"<em>{value}</em>"
                if style.direction:
                    direction = "ltr" if style.direction == "L" else "rtl"
                    css = "sci" if direction == "ltr" else ""
                    value = f'<span dir="{direction}" class="{css}">{value}</span>'
            if style.link:
                href = f"#{style.link}" if style.link.startswith(("ref-", "ch", "sec-")) else escape(style.link, quote=True)
                rel = ' rel="noopener noreferrer"' if href.startswith("http") else ""
                value = f'<a href="{escape(href, quote=True)}"{rel}>{value}</a>'
            pieces.append(value)
        return "".join(pieces)

    if citations:
        return render(parse_inline(text))
    return escape(text, quote=False)


class ShapingEngine:
    def __init__(self) -> None:
        for key, path in FONT_PATHS.items():
            if not path.exists():
                raise FileNotFoundError(f"Run font_pipeline.py first: {path}")
            if PDF_FONT_NAMES[key] not in pdfmetrics.getRegisteredFontNames():
                pdfmetrics.registerFont(RLFont(PDF_FONT_NAMES[key], str(path)))
        self._fonts: dict[str, tuple[hb.Font, int]] = {}
        self._reverse: dict[str, dict[int, int]] = {}
        self._glyph_names: dict[str, dict[int, str]] = {}
        for key, path in FONT_PATHS.items():
            blob = hb.Blob.from_file_path(str(path))
            face = hb.Face(blob)
            font = hb.Font(face)
            font.scale = (face.upem, face.upem)
            self._fonts[key] = (font, face.upem)
            tt = FTFont(path)
            reverse: dict[int, int] = {}
            # Prefer Arabic presentation forms for shaped glyphs; ordinary cmap
            # entries remain the choice for Latin and isolated Arabic letters.
            for cp, glyph_name in sorted(tt.getBestCmap().items()):
                gid = tt.getGlyphID(glyph_name)
                if gid not in reverse or 0xFB50 <= cp <= 0xFEFF:
                    reverse[gid] = cp
            self._reverse[key] = reverse
            self._glyph_names[key] = {i: n for i, n in enumerate(tt.getGlyphOrder())}

    @lru_cache(maxsize=65536)
    def _shape_run(self, font_key: str, direction: str, script: str, text: str) -> tuple:
        font, upem = self._fonts[font_key]
        buf = hb.Buffer()
        buf.add_str(text)
        buf.direction = direction
        buf.script = script
        buf.language = "fa" if script == "Arab" else "en"
        buf.cluster_level = hb.BufferClusterLevel.MONOTONE_CHARACTERS
        # Vazirmatn contextual alternates include unencoded swash forms. Standard
        # init/medi/fina/rlig/ligatures give a complete, stable Unicode glyph map.
        hb.shape(font, buf, {"calt": False})
        return tuple(
            (info.codepoint, info.cluster, pos.x_advance, pos.x_offset, pos.y_offset)
            for info, pos in zip(buf.glyph_infos, buf.glyph_positions)
        )

    @staticmethod
    def _prepare_bidi(chars: Sequence[CharSpec], base_dir: str) -> tuple[str, list[dict]]:
        parts: list[str] = []
        owners: list[CharSpec | None] = []
        open_direction: str | None = None
        for spec in chars:
            wanted = spec.style.direction
            if wanted != open_direction:
                if open_direction is not None:
                    parts.append("\u202c")
                    owners.append(None)
                if wanted is not None:
                    parts.append("\u202a" if wanted == "L" else "\u202b")
                    owners.append(None)
                open_direction = wanted
            parts.append(spec.ch)
            owners.append(spec)
        if open_direction is not None:
            parts.append("\u202c")
            owners.append(None)
        logical_controls = "".join(parts)
        original_chars = list(logical_controls)
        # python-bidi applies UAX#9 X9 removal to BN joiners. Shape engines need
        # them, so temporarily represent them by retained strong-R RLM markers.
        bidi_text = logical_controls.replace("\u200c", "\u200f").replace("\u200d", "\u200f")
        storage = bidi_alg.get_empty_storage()
        storage["base_level"] = 1 if base_dir == "R" else 0
        storage["base_dir"] = base_dir
        bidi_alg.get_embedding_levels(bidi_text, storage, False)
        for index, record in enumerate(storage["chars"]):
            record["idx"] = index
            record["owner"] = owners[index]
            record["orig_char"] = original_chars[index]
        for step in (
            bidi_alg.explicit_embed_and_overrides,
            bidi_alg.resolve_weak_types,
            bidi_alg.resolve_neutral_types,
            bidi_alg.resolve_implicit_levels,
            bidi_alg.reorder_resolved_levels,
            bidi_alg.apply_mirroring,
        ):
            step(storage, False)
        return "".join(spec.ch for spec in chars), storage["chars"]

    def layout(self, chars: Sequence[CharSpec], size: float, *, base_dir: str = "R",
               justify_to: float | None = None, max_space_stretch: float = 0.42) -> LineLayout:
        if not chars:
            return LineLayout("", [], 0.0, 0.0, 0, 0.0)
        raw_text, visual_chars = self._prepare_bidi(chars, base_dir)
        runs: list[list[dict]] = []
        run_key = None
        for record in visual_chars:
            owner: CharSpec = record["owner"]
            key = (record["level"], owner.style.bold, owner.style.code)
            if key != run_key:
                runs.append([record])
                run_key = key
            else:
                runs[-1].append(record)

        glyphs: list[GlyphPlacement] = []
        pen = 0.0
        visual_index = 0
        sequence = 0
        for run in runs:
            logical_run = sorted(run, key=lambda item: item["idx"])
            level = logical_run[0]["level"]
            direction = "rtl" if level % 2 else "ltr"
            text = "".join(
                item["orig_char"] if ord(item["orig_char"]) in JOINERS else item["ch"]
                for item in logical_run
            )
            has_arabic = any("\u0600" <= c <= "\u06FF" or "\uFB50" <= c <= "\uFEFF" for c in text)
            script = "Arab" if has_arabic else "Latn"
            font_key = "bold" if logical_run[0]["owner"].style.bold else "regular"
            _, upem = self._fonts[font_key]
            shaped = self._shape_run(font_key, direction, script, text)
            # Determine each cluster's full source substring for PUA fallback maps.
            cluster_positions = sorted({info_cluster for _, info_cluster, *_ in shaped})
            next_cluster = {value: (cluster_positions[i + 1] if i + 1 < len(cluster_positions) else len(text))
                            for i, value in enumerate(cluster_positions)}
            for gid, cluster, x_advance, x_offset, y_offset in shaped:
                owner_record = logical_run[cluster]
                owner: CharSpec = owner_record["owner"]
                original = owner_record["orig_char"]
                orig_cp = ord(original)
                if orig_cp in JOINERS or orig_cp in (0x200E, 0x200F):
                    cp = orig_cp
                else:
                    if gid not in self._reverse[font_key]:
                        raise RuntimeError(f"Unmapped HarfBuzz glyph {gid} "
                                           f"{self._glyph_names[font_key].get(gid)} in {text!r}")
                    cp = self._reverse[font_key][gid]
                    if 0xE000 <= cp <= 0xF8FF:
                        PUA_LOGICAL[cp] = text[cluster:next_cluster[cluster]]
                advance = x_advance * size / upem
                glyphs.append(GlyphPlacement(
                    cp=cp,
                    x=pen + x_offset * size / upem,
                    y=y_offset * size / upem,
                    advance=advance,
                    logical_index=owner_record["idx"],
                    visual_index=visual_index,
                    sequence=sequence,
                    style=owner.style,
                    original=original,
                ))
                pen += advance
                visual_index += 1
                sequence += 1

        natural_width = pen
        space_glyphs = [g for g in glyphs if g.original == " " and not g.style.code]
        extra = 0.0
        if justify_to is not None and space_glyphs and natural_width < justify_to:
            extra = min((justify_to - natural_width) / len(space_glyphs), size * max_space_stretch)
        if extra > 0.01:
            shift = 0.0
            for glyph in sorted(glyphs, key=lambda item: item.visual_index):
                glyph.x += shift
                if glyph.original == " " and not glyph.style.code:
                    glyph.advance += extra
                    shift += extra
        citation_text = "".join(" " if spec.style.code else spec.ch for spec in chars)
        return LineLayout(raw_text, glyphs, natural_width + extra * len(space_glyphs),
                          natural_width, len(space_glyphs), extra, citation_text=citation_text)

    def measure_chars(self, chars: Sequence[CharSpec], size: float, base_dir: str = "R") -> float:
        return self.layout(chars, size, base_dir=base_dir).width

    @lru_cache(maxsize=65536)
    def _cached_unit_width(self, key: tuple, size: float, base_dir: str) -> float:
        chars = [CharSpec(ch, style) for ch, style in key]
        return self.measure_chars(chars, size, base_dir)

    def unit_width(self, unit: Unit, size: float, base_dir: str = "R") -> float:
        key = tuple((c.ch, c.style) for c in unit.chars)
        return self._cached_unit_width(key, size, base_dir)

    def space_width(self, size: float, bold: bool = False) -> float:
        _, upem = self._fonts["bold" if bold else "regular"]
        shaped = self._shape_run("bold" if bold else "regular", "ltr", "Latn", " ")
        return sum(item[2] for item in shaped) * size / upem

    def wrap_runs(self, runs: Sequence[InlineRun], width: float, size: float, *,
                  base_dir: str = "R", justify: bool = True, balance: bool = True) -> list[LineLayout]:
        units = self._tokenize(runs)
        space_width = self.space_width(size)
        expanded: list[Unit] = []
        for unit in units:
            if self.unit_width(unit, size, base_dir) <= width + 0.05:
                expanded.append(unit)
            else:
                expanded.extend(self._split_long_unit(unit, width, size, base_dir))

        lines: list[list[Unit]] = []
        current: list[Unit] = []
        current_width = 0.0
        for original_unit in expanded:
            unit = Unit(list(original_unit.chars), original_unit.space_before,
                        original_unit.glue_before)
            separator = space_width if current and unit.space_before else 0.0
            unit_width = self.unit_width(unit, size, base_dir)
            if current and current_width + separator + unit_width > width + 0.05:
                unit.space_before = False
                lines.append(current)
                current = [unit]
                current_width = unit_width
            else:
                if not current:
                    unit.space_before = False
                current.append(unit)
                current_width += separator + unit_width
        if current:
            lines.append(current)

        # Avoid a one-word runt at the end of ordinary prose. Do not pull a
        # fragment out of a URL or a glued scientific expression.
        if balance and len(lines) > 1 and len(lines[-1]) <= 2 and len(lines[-2]) >= 5:
            previous, last = lines[-2], lines[-1]
            if (not previous[-1].glue_before and not last[0].glue_before
                    and all(not c.style.link.startswith("http") for c in previous[-1].chars)):
                old_first = last[0]
                old_first.space_before = True
                while len(last) < 3 and len(previous) > 3 and not previous[-1].glue_before:
                    moved = previous.pop()
                    moved.space_before = True
                    last.insert(0, moved)

        laid_out: list[LineLayout] = []
        for index, line_units in enumerate(lines):
            chars = self._flatten_units(line_units)
            line_base = self._line_base(chars, base_dir)
            justify_width = width if justify and index < len(lines) - 1 and len(line_units) > 2 else None
            line = self.layout(chars, size, base_dir=line_base, justify_to=justify_width)
            line.break_before_space = bool(index and not line_units[0].glue_before)
            laid_out.append(line)
        return laid_out

    def wrap_text(self, text: str, width: float, size: float, *, base_dir: str = "R",
                  bold: bool = False, justify: bool = True, balance: bool = True) -> list[LineLayout]:
        return self.wrap_runs(parse_inline(text, Style(bold=bold)), width, size, base_dir=base_dir,
                              justify=justify, balance=balance)

    @staticmethod
    def _line_base(chars: Sequence[CharSpec], fallback: str) -> str:
        has_rtl = any("\u0600" <= c.ch <= "\u06FF" and not c.ch.isdigit() for c in chars)
        if not has_rtl and any(c.ch.isalpha() for c in chars):
            return "L"
        return fallback

    @staticmethod
    def _flatten_units(units: Sequence[Unit]) -> list[CharSpec]:
        chars: list[CharSpec] = []
        for index, unit in enumerate(units):
            if index and unit.space_before:
                previous_direction = units[index - 1].chars[-1].style.direction
                next_direction = unit.chars[0].style.direction
                direction = "L" if previous_direction == next_direction == "L" else None
                chars.append(CharSpec(" ", Style(direction=direction)))
            chars.extend(unit.chars)
        return chars

    @staticmethod
    def _tokenize(runs: Sequence[InlineRun]) -> list[Unit]:
        units: list[Unit] = []
        pending_space = False

        def add(chars: list[CharSpec], *, glue: bool = False) -> None:
            nonlocal pending_space
            if not chars:
                return
            has_previous = bool(units)
            glued_to_previous = has_previous and (glue or not pending_space)
            units.append(Unit(chars,
                              space_before=has_previous and pending_space and not glue,
                              glue_before=glued_to_previous))
            pending_space = False

        for run in runs:
            if run.atomic:
                add([CharSpec(ch, run.style) for ch in run.text])
                continue
            if run.url_breaks:
                # Keep scheme + authority together: a line ending in bare
                # «https://» is hard to read and copy. Path/query delimiters
                # remain valid break opportunities without adding a hyphen.
                authority = re.match(r"^[A-Za-z][A-Za-z0-9+.-]*://[^/]+/?", run.text)
                if authority:
                    pieces = [authority.group(0)]
                    rest = run.text[authority.end():]
                    pieces.extend(re.findall(r"[^/_\-?&=.,]+[/_\-?&=.,]?|[/_\-?&=.,]+", rest))
                else:
                    pieces = re.findall(r"[^/_\-?&=.,]+[/_\-?&=.,]?|[/_\-?&=.,]+", run.text)
                for index, piece in enumerate(pieces):
                    add([CharSpec(ch, run.style) for ch in piece], glue=index > 0)
                continue
            for part in re.findall(r"\s+|\S+", run.text):
                if part.isspace():
                    pending_space = True
                else:
                    add([CharSpec(ch, run.style) for ch in part])
        return _merge_citation_units(units)

    def _split_long_unit(self, unit: Unit, width: float, size: float, base_dir: str) -> list[Unit]:
        pieces: list[Unit] = []
        current: list[CharSpec] = []
        for spec in unit.chars:
            candidate = current + [spec]
            if current and self.measure_chars(candidate, size, base_dir) > width:
                pieces.append(Unit(current,
                                   space_before=unit.space_before if not pieces else False,
                                   glue_before=unit.glue_before if not pieces else True))
                current = [spec]
            else:
                current = candidate
        if current:
            pieces.append(Unit(current,
                               space_before=unit.space_before if not pieces else False,
                               glue_before=unit.glue_before if not pieces else True))
        return pieces

    def draw_line(self, canvas, line: LineLayout, x: float, y: float, box_width: float,
                  size: float, *, align: str = "right", color: str = "#1D2D28",
                  record_links: bool = True) -> None:
        if align == "right":
            start = x + box_width - line.width
        elif align == "center":
            start = x + (box_width - line.width) / 2
        else:
            start = x
        default_color = HexColor(color) if isinstance(color, str) else color
        active_color = None
        for glyph in sorted(line.glyphs, key=lambda item: (item.logical_index, item.sequence)):
            font_name = PDF_FONT_NAMES["bold" if glyph.style.bold else "regular"]
            fill = HexColor(glyph.style.color) if glyph.style.color else default_color
            if fill != active_color:
                canvas.setFillColor(fill)
                active_color = fill
            canvas.setFont(font_name, size)
            px = start + glyph.x
            py = y + glyph.y
            if glyph.cp in JOINERS:
                canvas._code.append(f"/Span << /ActualText <FEFF{glyph.cp:04X}> >> BDC")
                canvas.drawString(px, py, chr(glyph.cp))
                canvas._code.append("EMC")
            else:
                canvas.drawString(px, py, chr(glyph.cp))

        if record_links:
            self._draw_links(canvas, line, start, y, size)

    @staticmethod
    def _draw_links(canvas, line: LineLayout, start: float, y: float, size: float) -> None:
        by_link: dict[str, list[GlyphPlacement]] = {}
        for glyph in line.glyphs:
            if glyph.style.link:
                by_link.setdefault(glyph.style.link, []).append(glyph)
        for link, glyphs in by_link.items():
            # A citation's digits are contiguous; long URLs may share one href.
            x0 = min(start + g.x for g in glyphs)
            x1 = max(start + g.x + max(g.advance, size * 0.08) for g in glyphs)
            rect = (x0, y - size * 0.28, x1, y + size * 1.03)
            if link.startswith(("http://", "https://")):
                canvas.linkURL(link, rect, relative=0, thickness=0)
            else:
                canvas.linkRect("", link, rect, relative=0, thickness=0)


_ENGINE: ShapingEngine | None = None


def get_engine() -> ShapingEngine:
    global _ENGINE
    if _ENGINE is None:
        _ENGINE = ShapingEngine()
    return _ENGINE
