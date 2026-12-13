#!/usr/bin/env python3
"""Deterministic block parser shared by the Persian PDF and HTML builders."""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
import re
from typing import Any

from persian_text import EN_DIGITS, fa_num, inline_to_html, plain_text, parse_inline


@dataclass
class Block:
    kind: str
    text: str = ""
    level: int = 0
    ident: str = ""
    items: list[dict[str, Any]] = field(default_factory=list)
    rows: list[list[str]] = field(default_factory=list)
    aligns: list[str] = field(default_factory=list)
    meta: dict[str, Any] = field(default_factory=dict)


@dataclass
class Chapter:
    path: Path
    number: str
    slug: str
    title: str
    blocks: list[Block]
    headings: list[Block]


_HEADING_RE = re.compile(r"^(#{1,4})\s+(.+?)\s*$")
_IMAGE_RE = re.compile(r"^!\[([^\]]*)\]\(([^)\s]+)(?:\s+['\"].*['\"])?\)$")
_EQUATION_RE = re.compile(r'^<div\s+class="equation([^"]*)"\s+dir="ltr">(.*?)</div>\s*$')
_UL_RE = re.compile(r"^\s*[-*+]\s+(.+)$")
_OL_RE = re.compile(r"^\s*([0-9]+|[۰-۹]+)[.)]\s+(.+)$")
_TABLE_SEP_RE = re.compile(r"^\s*:?-{3,}:?\s*$")


def _split_table_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|") and not stripped.endswith(r"\|"):
        stripped = stripped[:-1]
    cells: list[str] = []
    current: list[str] = []
    escaped = False
    in_code = False
    for char in stripped:
        if escaped:
            current.append(char)
            escaped = False
        elif char == "\\":
            escaped = True
        elif char == "`":
            in_code = not in_code
            current.append(char)
        elif char == "|" and not in_code:
            cells.append("".join(current).strip())
            current = []
        else:
            current.append(char)
    if escaped:
        current.append("\\")
    cells.append("".join(current).strip())
    return cells


def _starts_block(lines: list[str], index: int) -> bool:
    line = lines[index]
    stripped = line.strip()
    if not stripped:
        return True
    if (_HEADING_RE.match(line) or _IMAGE_RE.match(stripped) or _EQUATION_RE.match(stripped)
            or stripped.startswith(">") or _UL_RE.match(line) or _OL_RE.match(line)
            or stripped in {"---", "***", "___"}):
        return True
    if stripped.startswith("|") and index + 1 < len(lines):
        separators = _split_table_row(lines[index + 1]) if "|" in lines[index + 1] else []
        if separators and all(_TABLE_SEP_RE.match(cell) for cell in separators):
            return True
    return False


def parse_chapter(path: Path) -> Chapter:
    lines = path.read_text(encoding="utf-8").splitlines()
    number = path.name[:2]
    slug = path.stem[3:] if len(path.stem) > 3 else path.stem
    blocks: list[Block] = []
    counters = {1: 0, 2: 0, 3: 0, 4: 0}
    used_ids: set[str] = set()
    index = 0

    def unique_id(candidate: str) -> str:
        value = candidate
        suffix = 2
        while value in used_ids:
            value = f"{candidate}-{suffix}"
            suffix += 1
        used_ids.add(value)
        return value

    while index < len(lines):
        line = lines[index]
        stripped = line.strip()
        if not stripped:
            index += 1
            continue

        if heading_match := _HEADING_RE.match(line):
            level = len(heading_match.group(1))
            text = re.sub(r"\s+\{#[^}]+\}\s*$", "", heading_match.group(2)).strip()
            counters[level] += 1
            if level == 1:
                ident = unique_id(f"ch{number}")
            else:
                anchor = re.match(r"^([0-9۰-۹]+-[0-9۰-۹]+)\b", text)
                if anchor:
                    ident = unique_id("sec-" + anchor.group(1).translate(EN_DIGITS))
                else:
                    ident = unique_id(f"ch{number}-h{level}-{counters[level]}")
            blocks.append(Block("heading", text=text, level=level, ident=ident))
            index += 1
            continue

        if equation_match := _EQUATION_RE.match(stripped):
            blocks.append(Block("equation", text=equation_match.group(2),
                                meta={"classes": equation_match.group(1).strip()}))
            index += 1
            continue

        if image_match := _IMAGE_RE.match(stripped):
            alt, src = image_match.groups()
            target = (path.parent / src).resolve()
            ident = unique_id(f"fig-{target.stem}")
            blocks.append(Block("image", text=alt, ident=ident,
                                meta={"src": src, "path": target, "ident": ident}))
            index += 1
            continue

        if stripped.startswith(">"):
            quote_lines: list[str] = []
            while index < len(lines) and lines[index].lstrip().startswith(">"):
                quote_lines.append(re.sub(r"^\s*>\s?", "", lines[index]))
                index += 1
            paragraphs: list[str] = []
            current: list[str] = []
            for quote_line in quote_lines:
                if quote_line.strip():
                    current.append(quote_line.strip())
                elif current:
                    paragraphs.append(" ".join(current))
                    current = []
            if current:
                paragraphs.append(" ".join(current))
            warning = any(word in paragraphs[0] for word in ("هشدار", "ممنوع", "اورژانس", "وضعیت حقوقی"))
            blocks.append(Block("quote", items=[{"text": p} for p in paragraphs],
                                meta={"warning": warning}))
            continue

        if stripped.startswith("|") and index + 1 < len(lines) and "|" in lines[index + 1]:
            separators = _split_table_row(lines[index + 1])
            if separators and all(_TABLE_SEP_RE.match(cell) for cell in separators):
                header = _split_table_row(stripped)
                aligns = [
                    "center" if cell.startswith(":") and cell.endswith(":")
                    else "left" if cell.endswith(":")
                    else "right"
                    for cell in separators
                ]
                # Markdown's trailing colon denotes LTR/right-in-LTR alignment;
                # numeric columns are centered by the PDF table engine instead.
                rows = [header]
                index += 2
                while index < len(lines) and lines[index].strip().startswith("|"):
                    row = _split_table_row(lines[index])
                    if len(row) < len(header):
                        row += [""] * (len(header) - len(row))
                    rows.append(row[:len(header)])
                    index += 1
                blocks.append(Block("table", rows=rows, aligns=aligns))
                continue

        if _UL_RE.match(line) or _OL_RE.match(line):
            ordered = bool(_OL_RE.match(line))
            items: list[dict[str, Any]] = []
            pattern = _OL_RE if ordered else _UL_RE
            while index < len(lines):
                item_match = pattern.match(lines[index])
                if not item_match:
                    break
                if ordered:
                    marker, text = item_match.group(1), item_match.group(2)
                else:
                    marker, text = "•", item_match.group(1)
                task = None
                task_match = re.match(r"^\[([ xX])\]\s+(.*)$", text)
                if task_match:
                    task = task_match.group(1).lower() == "x"
                    text = task_match.group(2)
                ref_number = int(marker.translate(EN_DIGITS)) if ordered and number == "16" else None
                item: dict[str, Any] = {"marker": marker, "text": text, "extra": [], "task": task}
                if ref_number is not None:
                    item["ident"] = f"ref-{ref_number}"
                index += 1
                while index < len(lines) and re.match(r"^\s{2,}\S", lines[index]):
                    item["extra"].append(lines[index].strip())
                    index += 1
                items.append(item)
            blocks.append(Block("list", items=items, meta={"ordered": ordered}))
            continue

        if stripped in {"---", "***", "___"}:
            blocks.append(Block("rule"))
            index += 1
            continue

        paragraph = [stripped]
        index += 1
        while index < len(lines) and not _starts_block(lines, index):
            # An indented bibliography continuation is consumed by its list item;
            # any other single newline in prose is a space, as in Markdown.
            paragraph.append(lines[index].strip())
            index += 1
        blocks.append(Block("paragraph", text=" ".join(paragraph)))

    headings = [block for block in blocks if block.kind == "heading"]
    if not headings or headings[0].level != 1:
        raise ValueError(f"Chapter lacks an H1 title: {path}")
    title = plain_text(parse_inline(headings[0].text))
    return Chapter(path=path, number=number, slug=slug, title=title,
                   blocks=blocks, headings=headings)


def figure_short_title(text: str) -> str:
    """Return a concise navigation label without truncating the printed caption."""
    value = plain_text(parse_inline(text)).strip()
    short = re.split(r"[؛.]\s*", value, maxsplit=1)[0].strip()
    return short or value


def figure_entries(chapters: list[Chapter]) -> list[dict[str, str]]:
    """Scientific/photo figures in reading order, excluding the author portrait."""
    entries: list[dict[str, str]] = []
    for chapter in chapters:
        if chapter.number == "99":
            continue
        local = 0
        for block in chapter.blocks:
            if block.kind != "image":
                continue
            local += 1
            number = f"{fa_num(chapter.number)}‑{fa_num(local)}"
            entries.append({
                "ident": block.ident,
                "number": number,
                "label": f"شکل {number} — {figure_short_title(block.text)}",
                "caption": plain_text(parse_inline(block.text)),
                "chapter": chapter.number,
                "chapter_title": chapter.title,
            })
    return entries


def block_plain_text(block: Block) -> str:
    if block.kind in {"paragraph", "heading", "equation", "image"}:
        return plain_text(parse_inline(block.text))
    if block.kind in {"quote", "list"}:
        return "\n".join(
            "\n".join([plain_text(parse_inline(item["text"]))]
                      + [plain_text(parse_inline(extra)) for extra in item.get("extra", [])])
            for item in block.items
        )
    if block.kind == "table":
        return "\n".join(" | ".join(plain_text(parse_inline(cell)) for cell in row)
                         for row in block.rows)
    return ""


def block_to_html(block: Block) -> str:
    """Render one parsed block; used by the standalone logical-order HTML."""
    from html import escape

    if block.kind == "heading":
        level = block.level
        anchor = re.match(r"^([0-9۰-۹]+-[0-9۰-۹]+)\b", block.text)
        data = f' data-anchor="{anchor.group(1)}"' if anchor else ""
        return (f'<h{level} id="{block.ident}"{data}>'
                f'<span class="heading-text">{inline_to_html(block.text)}</span></h{level}>')
    if block.kind == "paragraph":
        return f"<p>{inline_to_html(block.text)}</p>"
    if block.kind == "equation":
        classes = "equation" + (" invalid-equation" if "invalid" in block.meta.get("classes", "") else "")
        invalid = '<span class="invalid-label" dir="rtl">رابطهٔ غیرمعتبر به‌عنوان قانون کمی</span>' if "invalid" in classes else ""
        return f'<div class="{classes}" dir="ltr">{inline_to_html(block.text)}{invalid}</div>'
    if block.kind == "quote":
        css = "callout warning" if block.meta.get("warning") else "callout"
        body = "".join(f"<p>{inline_to_html(item['text'])}</p>" for item in block.items)
        return f'<blockquote class="{css}">{body}</blockquote>'
    if block.kind == "list":
        tag = "ol" if block.meta.get("ordered") else "ul"
        if tag == "ol":
            css = ' class="book-ol" role="list"'
        elif any(item.get("task") is not None for item in block.items):
            css = ' class="checklist"'
        else:
            css = ""
        rendered = []
        for item in block.items:
            ident = f' id="{item["ident"]}"' if item.get("ident") else ""
            value = f' value="{int(item["marker"].translate(EN_DIGITS))}"' if tag == "ol" else ""
            prefix = ""
            if item.get("task") is not None:
                checked = " checked" if item["task"] else ""
                prefix = f'<input type="checkbox" disabled{checked} aria-label="مورد چک‌لیست"> '
            extra = "".join(f'<div class="item-extra">{inline_to_html(line)}</div>'
                            for line in item.get("extra", []))
            marker = f'<span class="persian-marker" aria-hidden="true">{escape(item["marker"])}.</span> ' if tag == "ol" else ""
            item_html = inline_to_html(item["text"])
            item_plain = plain_text(parse_inline(item["text"]))
            if re.search(r"[A-Za-z]", item_plain) and not re.search(r"[\u0600-\u06ff]", item_plain):
                # One block-level LTR wrapper prevents separately isolated scientific
                # runs from becoming competing layout items in RTL lists.
                item_html = f'<span class="ltr-item" dir="ltr">{item_html}</span>'
            rendered.append(f"<li{ident}{value}>{prefix}{marker}{item_html}{extra}</li>")
        return f"<{tag}{css}>" + "".join(rendered) + f"</{tag}>"
    if block.kind == "table":
        head = "".join(f"<th scope=\"col\">{inline_to_html(cell)}</th>" for cell in block.rows[0])
        body_rows = []
        for row in block.rows[1:]:
            cells = "".join(f"<td>{inline_to_html(cell)}</td>" for cell in row)
            body_rows.append(f"<tr>{cells}</tr>")
        return ('<div class="table-wrap" tabindex="0"><table><thead><tr>' + head
                + "</tr></thead><tbody>" + "".join(body_rows) + "</tbody></table></div>")
    if block.kind == "image":
        src = escape(block.meta["src"], quote=True)
        return (f'<figure><img src="{src}" alt="{escape(block.text, quote=True)}" loading="lazy">'
                f'<figcaption>{inline_to_html(block.text)}</figcaption></figure>')
    if block.kind == "rule":
        return "<hr>"
    raise ValueError(f"Unsupported block kind: {block.kind}")
