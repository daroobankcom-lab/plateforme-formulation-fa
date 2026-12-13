#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
content/livres/grooming-mardane-fa/build.py
سازندهٔ کتاب «مراقبت و آراستگی مردانه» — از Markdown به PDF (A4، RTL) و HTML.

چرا Typst؟
  موتور چیدمانی است که شکل‌دهی عربی/فارسی و الگوریتم دوجهته (bidi) را درست
  انجام می‌دهد، شکل SVG را مستقیم می‌کشد و فهرست مطالب را با شمارهٔ صفحهٔ واقعی،
  پیوند داخلی و نشانک (outline) می‌سازد. جایگزین سبک و قابل بازتولید برای Chromium.

پیش‌نیاز
  python3 -m pip install -r content/livres/grooming-mardane-fa/requirements-build.txt
  فونت‌های Vazirmatn (OFL) و تاریخ ثابت ویرایش در meta-candidate.json نگهداری می‌شوند.

ایمنی نسخهٔ نامزد
  به‌طور پیش‌فرض، meta-candidate.json خوانده می‌شود؛ PDF و Typst به qa-build/
  و HTML به livre-candidate.html نوشته می‌شوند. فایل رسمی meta.json، PDF رسمی
  و livre.html عمداً بازنویسی نمی‌شوند. برای ساخت قابل انتشار باید ابتدا QA و
  تصویب نسخه انجام شود و سپس artefact آزموده‌شده جداگانه همگام‌سازی شود.

نمونه
  python3 content/livres/grooming-mardane-fa/build.py --stats
  python3 content/livres/grooming-mardane-fa/build.py --html --pdf
  python3 content/livres/grooming-mardane-fa/build.py --pdf --out /tmp/grooming-mardane-fa-qa.pdf
"""

from __future__ import annotations

import argparse
import html as html_mod
import json
import re
from datetime import date
from dataclasses import dataclass, field
from pathlib import Path

RACINE = Path(__file__).resolve().parents[3]
LIVRE = RACINE / "content" / "livres" / "grooming-mardane-fa"
QA_BUILD = LIVRE / "qa-build"
CANDIDATE_META = QA_BUILD / "meta-candidate.json"
CANDIDATE_HTML = LIVRE / "livre-candidate.html"
CANDIDATE_PDF = QA_BUILD / "grooming-mardane-fa-candidate.pdf"
CANDIDATE_TYP = QA_BUILD / "candidate.typ"
FONTS = LIVRE / "fonts"

ENCRE = "#1b2f28"
ACCENT = "#8a5a12"
SABLE = "#f7f4ec"
TRAIT = "#d8d2c4"
VERT = "#14332b"

MARGE = "(top: 2.15cm, bottom: 2.0cm, x: 2.05cm)"


# ═══════════════════════ ۱. تحلیل Markdown ═══════════════════════


@dataclass
class Block:
    kind: str
    text: str = ""
    items: list[str] = field(default_factory=list)
    rows: list[list[str]] = field(default_factory=list)
    head: list[str] = field(default_factory=list)
    widths: list[float] = field(default_factory=list)
    src: str = ""
    alt: str = ""
    caption: str = ""
    meta: dict = field(default_factory=dict)


INLINE_BOLD = re.compile(r"\*\*(.+?)\*\*", re.S)
INLINE_EM = re.compile(r"(?<![\*\w])\*([^*\n]+)\*(?!\*)")
INLINE_CODE = re.compile(r"`([^`]+)`")
IMG_LINE = re.compile(r"^!\[([^\]]*)\]\(([^)]+)\)\s*$")
INLINE_LINK = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")
DIRECTIVE = re.compile(r"^<!--\s*(.*?)\s*-->\s*$")
PERSIAN_DIGITS = str.maketrans("۰۱۲۳۴۵۶۷۸۹", "0123456789")


def parse_list_number(value: str) -> int:
    return int(value.translate(PERSIAN_DIGITS))


def _split_pipe(row: str) -> list[str]:
    row = row.strip()
    if row.startswith("|"):
        row = row[1:]
    if row.endswith("|"):
        row = row[:-1]
    return [c.strip() for c in row.split("|")]


def parse_markdown(md: str) -> list[Block]:
    lines = md.replace("\r\n", "\n").split("\n")
    blocks: list[Block] = []
    i, n = 0, len(lines)
    caption_en_attente: Block | None = None
    para: list[str] = []

    def close_para():
        nonlocal para
        txt = " ".join(x.strip() for x in para).strip()
        if txt:
            blocks.append(Block(kind="p", text=txt))
        para = []

    while i < n:
        stripped = lines[i].strip()

        m = DIRECTIVE.match(stripped)
        if m:
            close_para()
            payload = m.group(1).strip()
            if payload.startswith("part:"):
                p = [x.strip() for x in payload[5:].split("|")]
                blocks.append(Block(kind="part", text=p[0],
                                    meta={"sub": p[1] if len(p) > 1 else "",
                                          "line": p[2] if len(p) > 2 else ""}))
            elif payload.startswith("table:"):
                cap, _, w = payload[6:].partition(";;")
                widths = [float(x) for x in w.replace("،", ",").split(",") if x.strip()]
                caption_en_attente = Block(kind="caption", text=cap.strip(),
                                           meta={"widths": widths})
            elif payload == "pagebreak":
                blocks.append(Block(kind="pb"))
            elif payload.startswith("raw:"):
                blocks.append(Block(kind="raw", text=payload[4:]))
            i += 1
            continue

        if not stripped:
            close_para()
            i += 1
            continue

        m = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if m:
            close_para()
            blocks.append(Block(kind=f"h{len(m.group(1))}", text=m.group(2).strip()))
            i += 1
            continue

        m = IMG_LINE.match(stripped)
        if m:
            close_para()
            alt, src = m.group(1), m.group(2)
            width, explicit_width = 0.9, False
            if " =" in src:
                src, w = src.rsplit(" =", 1)
                width = float(w.strip()) / 100.0
                explicit_width = True
                src = src.strip()
            cap = ""
            if i + 1 < n and re.match(r"^\*(شکل|عکس|نمودار)", lines[i + 1].strip()):
                cap = re.sub(r"^\*|\*$", "", lines[i + 1].strip())
                i += 1
            blocks.append(Block(kind="figure", src=src, alt=alt, caption=cap,
                                meta={"width": width, "explicit_width": explicit_width}))
            i += 1
            continue

        if stripped.startswith("|"):
            close_para()
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                cells = _split_pipe(lines[i])
                if not re.match(r"^:?-{2,}:?$", (cells[0] or "").strip()):
                    rows.append(cells)
                i += 1
            cap, widths = "", []
            if caption_en_attente is not None:
                cap = caption_en_attente.text
                widths = caption_en_attente.meta.get("widths", [])
                caption_en_attente = None
            blocks.append(Block(kind="table", head=rows[0], rows=rows[1:],
                                caption=cap, widths=widths))
            continue

        if re.match(r"^[-*]\s+", stripped):
            close_para()
            items = []
            while i < n and re.match(r"^[-*]\s+", lines[i].strip()):
                items.append(re.sub(r"^[-*]\s+", "", lines[i].strip()))
                i += 1
            blocks.append(Block(kind="ul", items=items))
            continue

        m = re.match(r"^([۰-۹0-9]+)[.)]\s+", stripped)
        if m:
            close_para()
            items, numbers = [], []
            while i < n:
                current = lines[i].strip()
                mm = re.match(r"^([۰-۹0-9]+)[.)]\s+(.*)$", current)
                if mm:
                    numbers.append(parse_list_number(mm.group(1)))
                    items.append(mm.group(2))
                    i += 1
                    continue
                if (not current and i + 1 < n
                        and re.match(r"^([۰-۹0-9]+)[.)]\s+", lines[i + 1].strip())):
                    i += 1
                    continue
                break
            blocks.append(Block(kind="ol", items=items, meta={"numbers": numbers}))
            continue

        if stripped.startswith(">"):
            close_para()
            quote = []
            while i < n and lines[i].strip().startswith(">"):
                quote.append(re.sub(r"^>\s?", "", lines[i].strip()))
                i += 1
            blocks.append(Block(kind="quote", text="\n".join(quote)))
            continue

        if re.match(r"^-{3,}$", stripped):
            close_para()
            blocks.append(Block(kind="hr"))
            i += 1
            continue

        para.append(stripped)
        i += 1

    close_para()
    return blocks


# ═══════════════════════ ۲. ابزارهای درون‌خطی ═══════════════════════

TYPST_ESCAPE = {
    "\\": r"\\", "#": r"\#", "$": r"\$", "*": r"\*", "_": r"\_", "`": r"\`",
    "<": r"\<", ">": r"\>", "@": r"\@", "[": r"\[", "]": r"\]", "~": r"\~",
}


def typst_escape(s: str) -> str:
    return "".join(TYPST_ESCAPE.get(ch, ch) for ch in s)


def typst_inline(s: str) -> str:
    tokens: list[str] = []

    def stash(txt: str) -> str:
        tokens.append(txt)
        return f"\x00{len(tokens) - 1}\x00"

    s = INLINE_CODE.sub(lambda m: stash("*" + typst_escape(m.group(1)) + "*"), s)
    s = INLINE_BOLD.sub(lambda m: stash("#strong[" + typst_inline(m.group(1)) + "]"), s)
    s = INLINE_EM.sub(lambda m: stash("#emph[" + typst_inline(m.group(1)) + "]"), s)
    s = INLINE_LINK.sub(
        lambda m: stash(f"#link({json.dumps(m.group(2), ensure_ascii=False)})["
                        + typst_inline(m.group(1)) + "]"),
        s,
    )
    s = typst_escape(s)
    s = re.sub("\x00(\\d+)\x00", lambda m: tokens[int(m.group(1))], s)
    # خطوطی که با «=» آغاز می‌شوند نباید عنوان تلقی شوند
    s = re.sub(r"(?m)^(=)", r"\\=", s)
    return s


def html_inline(s: str) -> str:
    tokens: list[str] = []

    def stash(txt: str) -> str:
        tokens.append(txt)
        return f"\x00{len(tokens) - 1}\x00"

    s = INLINE_CODE.sub(
        lambda m: stash("<code>" + html_mod.escape(m.group(1), quote=False) + "</code>"), s
    )
    s = INLINE_BOLD.sub(lambda m: stash("<strong>" + html_inline(m.group(1)) + "</strong>"), s)
    s = INLINE_EM.sub(lambda m: stash("<em>" + html_inline(m.group(1)) + "</em>"), s)
    s = INLINE_LINK.sub(
        lambda m: stash('<a href="' + html_mod.escape(m.group(2), quote=True)
                        + '" rel="noopener noreferrer">'
                        + html_inline(m.group(1)) + "</a>"),
        s,
    )
    s = html_mod.escape(s, quote=False)
    return re.sub("\x00(\\d+)\x00", lambda m: tokens[int(m.group(1))], s)


def strip_md(s: str) -> str:
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s, flags=re.S)
    s = re.sub(r"(?<![\*\w])\*([^*\n]+)\*(?!\*)", r"\1", s)
    s = re.sub(r"`([^`]+)`", r"\1", s)
    return s


# ═══════════════════════ ۳. بارگذاری ═══════════════════════


@dataclass
class Chapitre:
    fichier: str
    titre: str
    blocks: list[Block]
    part: str | None = None


def charger(meta_override: dict | None = None):
    if meta_override is not None:
        meta = meta_override
    else:
        # Never silently fall back to the published metadata: it points at the
        # superseded chapter set. Require the isolated candidate manifest.
        if not CANDIDATE_META.is_file():
            raise FileNotFoundError(
                f"Candidate metadata not found: {CANDIDATE_META}. "
                "Pass --meta explicitly for a different, reviewed edition."
            )
        meta = json.loads(CANDIDATE_META.read_text(encoding="utf-8"))

    def load(rel: str, part: str | None = None) -> Chapitre:
        md = (LIVRE / rel).read_text(encoding="utf-8").strip()
        lines = md.split("\n")
        titre = re.sub(r"^#\s+", "", lines[0]).strip()
        return Chapitre(rel, titre, parse_markdown("\n".join(lines[1:])), part)

    front = [load(rel) for rel in meta.get("frontMatterFiles", [])]
    chapitres: list[Chapitre] = []
    for pd in meta.get("parts", []):
        for rel in pd.get("chapitres", []):
            chapitres.append(load(rel, pd.get("titre")))
    for rel in meta.get("chapitres", []):
        chapitres.append(load(rel))
    return meta, chapitres, front


# ═══════════════════════ ۴. تولید Typst ═══════════════════════


def typst_table(head: list[str], rows: list[list[str]], widths: list[float]) -> str:
    ncol = len(head)
    cols = ("(" + ", ".join(f"{w}fr" for w in widths) + ",)" if widths and len(widths) == ncol
            else f"({','.join(['1fr'] * ncol)},)")
    head_cells = ", ".join(f"[#strong[{typst_inline(c)}]]" for c in head)
    body = []
    for r in rows:
        r = (r + [""] * ncol)[:ncol]
        body.append(", ".join(f"[{typst_inline(c)}]" for c in r))
    sep = ",\n  "
    corps = sep.join(body)
    return f"""#table(
  columns: {cols},
  inset: (x: 5pt, y: 4.4pt),
  align: (right,),
  stroke: (x: 0.35pt + luma(206), y: 0.35pt + luma(212)),
  fill: (x, y) => if y == 0 {{ rgb("#eef1ec") }} else if calc.odd(y) {{ rgb("#fbfaf6") }} else {{ white }},
  table.header({head_cells}),
  {corps},
)"""


def typst_blocks(blocks: list[Block], *, bibliography: bool = False) -> list[str]:
    out: list[str] = []
    i = 0
    while i < len(blocks):
        b = blocks[i]
        # Keep the final chapter-summary heading and its paragraph together.
        # Without this, a 1–2-line tail can be stranded on a nearly empty page.
        if (b.kind == "h2" and b.text.strip() == "جمع‌بندی فصل"
                and i + 1 < len(blocks) and blocks[i + 1].kind == "p"):
            summary = typst_inline(blocks[i + 1].text)
            out.append(
                "#block(breakable: false)[\n"
                "  #show heading.where(level: 3): it => block(width: 100%, above: 2pt, below: 2pt)[\n"
                '    #set text(size: 12.2pt, weight: "bold", fill: accent)\n'
                "    #it.body\n"
                "  ]\n"
                "  #set text(size: 11.6pt)\n"
                "  #set par(leading: 1.12em, spacing: 0.3em)\n"
                f"  #heading(level: 3)[{typst_inline(b.text)}]\n\n"
                f"  {summary}\n"
                "]"
            )
            i += 2
            continue
        if b.kind == "p":
            out.append(typst_inline(b.text))
        elif b.kind in ("h2", "h3", "h4"):
            lvl = int(b.kind[1]) + 1
            out.append(f"{'=' * lvl} {typst_inline(b.text)}")
        elif b.kind == "ul":
            out.append("\n".join(f"- {typst_inline(x)}" for x in b.items))
        elif b.kind == "ol":
            numbers = b.meta.get("numbers") or list(range(1, len(b.items) + 1))
            if len(numbers) == len(b.items) and numbers and all(
                    numbers[j] == numbers[0] + j for j in range(len(numbers))):
                if bibliography:
                    items = ",\n    ".join(
                        f"[#block(breakable: false)[{typst_inline(item)}]]"
                        for item in b.items
                    )
                    out.append(
                        "#block(width: 100%)[\n"
                        "  #set text(size: 10.2pt)\n"
                        "  #set par(leading: 1.3em, spacing: 0.35em, justify: false)\n"
                        f"  #enum(start: {numbers[0]},\n    {items}\n  )\n"
                        "]"
                    )
                else:
                    items = ", ".join(f"[{typst_inline(x)}]" for x in b.items)
                    out.append(f"#enum(start: {numbers[0]}, {items})")
            elif bibliography:
                out.extend(f"#enum(start: {number}, [#block(breakable: false)[{typst_inline(item)}]])"
                           for number, item in zip(numbers, b.items))
            else:
                out.extend(f"#enum(start: {number}, [{typst_inline(item)}])"
                           for number, item in zip(numbers, b.items))
        elif b.kind == "quote":
            inner = typst_inline(" ".join(x.strip() for x in b.text.split("\n") if x.strip()))
            out.append(f"#encadre[{inner}]")
        elif b.kind == "table":
            if b.caption:
                out.append(f"#legende[{typst_inline(b.caption)}]")
            out.append(typst_table(b.head, b.rows, b.widths))
            out.append("#v(7pt)")
        elif b.kind == "figure":
            src = b.src.replace("../", "")
            width = b.meta.get("width", 0.9)
            if src.lower().endswith(".svg") and not b.meta.get("explicit_width"):
                width = max(width, 1.15)
            w = int(round(width * 100))
            cap = typst_inline(b.caption) if b.caption else ""
            out.append(f'#figure(image("/{src}", width: {w}%), caption: [{cap}], '
                       f"numbering: none, gap: 3pt)\n#v(4pt)")
        elif b.kind == "hr":
            out.append("#v(3pt)\n#line(length: 26%, stroke: 0.5pt + luma(175))\n#v(3pt)")
        elif b.kind == "caption":
            out.append(f"#legende[{typst_inline(b.text)}]")
        elif b.kind == "pb":
            out.append("#pagebreak()")
        elif b.kind == "raw":
            out.append(b.text)
        i += 1
    return out


PREAMBULE = f"""// ═══════ ساخته‌شده از محتوای مراقبت و آراستگی مردانه — ویرایش دستی نکنید ═══════
#let accent = rgb("{ACCENT}")
#let ink = rgb("{ENCRE}")
#let sand = rgb("{SABLE}")
#let softline = rgb("{TRAIT}")
#let deep = rgb("{VERT}")

#let fa-num(n) = {{
  let d = ("۰", "۱", "۲", "۳", "۴", "۵", "۶", "۷", "۸", "۹")
  str(n).clusters().map(c => {{
    let p = "0123456789".position(c)
    if p == none {{ c }} else {{ d.at(p) }}
  }}).join()
}}

#set document(
  title: "__TITRE__",
  author: "__AUTEUR__",
  date: __DATE_EDITION__,
  keywords: ("پوست", "اصلاح", "ریش", "مو", "محافظت نوری", "فرمولاسیون آرایشی"),
)

#set text(font: ("Vazirmatn",), size: 13.4pt, lang: "fa", dir: rtl, fill: ink, hyphenate: false)
#set par(justify: false, leading: 2.26em, spacing: 1.6em, first-line-indent: 0em, linebreaks: "optimized")

#let en-tete = context {{
  let p = here().page()
  let hs = query(heading.where(level: 2)).filter(h => h.location().page() <= p)
  if p > 4 and hs.len() > 0 {{
    set text(size: 7.4pt, fill: luma(118))
    block(width: 100%, above: 0pt, below: 0pt)[
      #align(right)[#hs.last().body]
      #v(-3pt)
      #line(length: 100%, stroke: 0.3pt + luma(200))
    ]
  }}
}}
#let pied = context {{
  set text(size: 8pt, fill: luma(112))
  align(center)[#counter(page).display()]
}}

#set page(
  paper: "a4",
  margin: {MARGE},
  numbering: n => fa-num(n),
  header: en-tete,
  footer: pied,
)

// ── عنوان‌ها ──
#show heading.where(level: 1): it => block(width: 100%, above: 84mm, below: 4mm, {{
  align(center)[
    #set text(size: 8.6pt, fill: accent, tracking: 1.4pt)
    بخش
    #v(5mm)
    #set text(size: 20pt, weight: "bold", fill: deep, tracking: -0.2pt)
    #it.body
    #v(5mm)
    #line(length: 24mm, stroke: 1.3pt + accent)
  ]
}})
#show heading.where(level: 2): it => block(width: 100%, above: 0pt, below: 14pt, {{
  set par(leading: 0.52em, spacing: 0.5em)
  v(4pt)
  line(length: 30pt, stroke: 2.6pt + accent)
  v(6pt)
  set text(size: 19.5pt, weight: "bold", fill: ink)
  it.body
  v(6pt)
  line(length: 100%, stroke: 0.5pt + softline)
}})
#show heading.where(level: 3): it => block(width: 100%, above: 15pt, below: 5pt, {{
  set text(size: 13.6pt, weight: "bold", fill: accent)
  set par(leading: 0.5em)
  it.body
}})
#show heading.where(level: 4): it => block(width: 100%, above: 11pt, below: 4pt, {{
  set text(size: 11.8pt, weight: "bold", fill: ink)
  it.body
}})

#set list(indent: 0.9em, spacing: 0.5em, marker: text(fill: accent)[•])
#set enum(indent: 0.9em, spacing: 0.5em, numbering: (..n) => fa-num(n.pos().first()) + ".")
#set table(inset: 4.4pt)
#set figure.caption(separator: none)
#show figure.caption: it => block(width: 88%, above: 2pt, below: 9pt, {{
  set text(size: 8.7pt, fill: luma(88))
  set par(justify: true, leading: 0.62em)
  align(right, it.body)
}})
#show figure: set block(breakable: false)

#let encadre(body) = block(
  width: 100%, fill: sand, stroke: (right: 2.2pt + accent), radius: 1.5pt,
  inset: (x: 11pt, y: 8.5pt), above: 9pt, below: 11pt, breakable: true,
)[
  #set text(size: 9.9pt)
  #set par(leading: 0.82em)
  #body
]

#let legende(body) = block(width: 100%, above: 9pt, below: 4pt, breakable: false)[
  #set text(size: 9pt, weight: "bold", fill: deep)
  #set par(leading: 0.55em)
  #body
]
"""


def page_couverture(meta: dict) -> str:
    cov = meta.get("couverture", "images/couverture/couverture.jpg")
    return f"""#page(paper: "a4", margin: 0pt, fill: rgb("#183d32"), header: none, footer: none, numbering: none)[
  #align(center + horizon)[#image("/{cov}", height: 297mm)]
]
#pagebreak()
"""


def page_titre(meta: dict) -> str:
    edition = meta.get("edition", "").strip()
    if not edition:
        edition = "نسخهٔ دیجیتال"
    elif "نسخهٔ دیجیتال" not in edition:
        edition += " · نسخهٔ دیجیتال"
    return f"""#set page(margin: (top: 0cm, bottom: 0cm, x: 2.05cm), header: none, footer: none, numbering: none)
#v(42mm)
#align(center)[
  #text(size: 8.6pt, fill: accent, tracking: 0.8pt)[{meta.get('collection', '')}]
  #v(16mm)
  #text(size: 28pt, weight: "bold", fill: deep)[{meta['titre']}]
  #v(7mm)
  #line(length: 38mm, stroke: 1.3pt + accent)
  #v(7mm)
  #text(size: 12pt, fill: luma(72))[{meta.get('sousTitre', '')}]
  #v(34mm)
  #text(size: 13.5pt, weight: "bold")[{meta.get('auteur', '')}]
  #v(2.5mm)
  #text(size: 9.4pt, fill: luma(95))[{meta.get('auteurTitre', '')}]
  #v(30mm)
  #text(size: 9pt, fill: luma(118))[{edition}]
]
#pagebreak()
"""


def page_imprint(meta: dict) -> str:
    lignes = [
        "این اثر آموزشی در حوزهٔ پوست، مو و فرمولاسیون محصولات آرایشی است و جایگزین معاینه، تشخیص یا درمان پزشکی نیست. نشانه‌های پایدار، دردناک، چرکی یا ناگهانی باید توسط متخصص ارزیابی شوند.",
        "هشت فرمول کارگاهی این کتاب پیشنهادی و آزمون‌نشده‌اند. جمع ۱۰۰ درصدی فقط درستی محاسبهٔ جرمی را نشان می‌دهد؛ ایمنی، پایداری، کارایی نگهدارنده، تحمل‌پذیری انسانی و انطباق قانونی را ثابت نمی‌کند.",
        "پیش از عرضهٔ هر محصول باید مشخصات مواد، ارزیابی ایمنی، پایداری، سازگاری بسته‌بندی، کیفیت میکروبی و ادعاها در بازار هدف بررسی شوند. درصدها مجوز مصرف یا فروش نیستند.",
        "قوانین و استانداردها تغییر می‌کنند. تاریخ نگارش این نسخه ۱۲ دسامبر ۲۰۲۶ است؛ نسخهٔ جاری منابع رسمی باید پیش از استفادهٔ تجاری دوباره بررسی شود.",
    ]
    corps = "\n\n".join(lignes)
    return f"""#set page(margin: (top: 3.4cm, bottom: 3.0cm, x: 3.4cm), header: none, footer: none, numbering: none)
#v(6mm)
#line(length: 20mm, stroke: 1.5pt + accent)
#v(6mm)
#text(size: 14pt, weight: "bold")[{meta['titre']}]
#v(2mm)
#text(size: 9.2pt, fill: luma(95))[نسخهٔ علمی و آموزشی]
#v(1.5mm)
#text(size: 9.8pt)[{meta.get('auteur', '')}]
#v(8mm)
#set text(size: 9.2pt)
#set par(leading: 0.82em, spacing: 0.66em, justify: true)
{corps}
#pagebreak()
"""


def page_auteur(meta: dict, ch: Chapitre | None) -> str:
    photo = meta.get("photoAuteur", "")
    corps = ""
    if ch is not None:
        corps = "\n\n".join(typst_blocks([b for b in ch.blocks
                                          if b.kind in ("p", "ul", "ol", "quote")]))
    img = f'#image("/{photo}", width: 49mm)' if photo and (LIVRE / photo).exists() else ""
    return f"""#set page(margin: (top: 3.4cm, bottom: 3.0cm, x: 3.4cm), header: none, footer: none, numbering: none)
#v(12mm)
#align(center)[
  #text(size: 8.2pt, fill: accent, tracking: 0.8pt)[دربارهٔ نویسنده]
  #v(12mm)
  {img}
  #v(12mm)
  #set text(size: 14pt, weight: "bold")
  #set par(leading: 1.0em, spacing: 0.5em, justify: false)
  {corps}
]
#pagebreak()
"""


def page_sommaire(meta: dict, chapitres: list[Chapitre], front: list[Chapitre]) -> str:
    entrees = []
    for j, c in enumerate(front):
        if c.fichier == meta.get("pageAuteurFichier"):
            continue
        entrees.append(f'  ("ch", [{typst_inline(c.titre)}], "front-{j}"),')
    part_vue = None
    for i, c in enumerate(chapitres):
        if c.part and c.part != part_vue:
            part_vue = c.part
            entrees.append(f'  ("part", [{typst_inline(c.part)}], "part-{i}"),')
        entrees.append(f'  ("ch", [{typst_inline(c.titre)}], "ch-{i}"),')
    liste = "\n".join(entrees)
    return f"""#set page(margin: (top: 3.4cm, bottom: 3.0cm, x: 3.4cm), header: none, footer: pied, numbering: n => fa-num(n))
#block(width: 100%, above: 0pt, below: 16pt)[
  #line(length: 30pt, stroke: 2.6pt + accent)
  #v(6pt)
  #set text(size: 18pt, weight: "bold")
  فهرست مطالب
  #v(7pt)
  #line(length: 100%, stroke: 0.5pt + softline)
]
#let entrees = (
{liste}
)
#for e in entrees {{
  if e.at(0) == "part" {{
    block(above: 8.5pt, below: 2.5pt)[
      #set text(size: 10.2pt, weight: "bold", fill: accent)
      #link(label(e.at(2)))[#e.at(1)]
    ]
  }} else {{
    block(above: 1.3pt, below: 1.3pt, grid(
      columns: (auto, 1fr, 1.05cm),
      align: horizon,
      gutter: 5pt,
      link(label(e.at(2)))[#text(size: 9.6pt, fill: ink)[#e.at(1)]],
      box(width: 100%, height: 0.9em, align(horizon, line(length: 100%, stroke: (thickness: 0.55pt, dash: "loosely-dotted", paint: luma(168))))),
      context link(label(e.at(2)))[#text(size: 9.6pt, fill: luma(78))[#fa-num(counter(page).at(label(e.at(2))).first())]],
    ))
  }}
}}
#pagebreak()
#set page(margin: (top: 3.4cm, bottom: 3.0cm, x: 3.4cm), header: en-tete, footer: pied, numbering: n => fa-num(n))
"""



REGLAGES = """#set text(size: 13.4pt, fill: ink, hyphenate: false, lang: "fa", dir: rtl)
#set par(justify: false, leading: 2.26em, spacing: 1.6em, first-line-indent: 0em, linebreaks: "optimized")
#set list(indent: 1.1em, spacing: 0.55em)
#set enum(indent: 1.1em, spacing: 0.55em)"""


def build_typst(meta: dict, chapitres: list[Chapitre], front: list[Chapitre]) -> str:
    date_edition = meta.get("dateEdition")
    typst_date = "none"
    if date_edition:
        try:
            parsed_date = date.fromisoformat(date_edition)
        except ValueError as exc:
            raise ValueError("meta.dateEdition must use ISO format YYYY-MM-DD") from exc
        typst_date = (
            f"datetime(year: {parsed_date.year}, month: {parsed_date.month}, "
            f"day: {parsed_date.day})"
        )
    pre = (PREAMBULE.replace("__TITRE__", meta["titre"])
           .replace("__AUTEUR__", meta.get("auteur", ""))
           .replace("__DATE_EDITION__", typst_date))
    parts = [pre, page_couverture(meta), page_titre(meta), page_imprint(meta)]

    auteur_ch = next((c for c in front if c.fichier == meta.get("pageAuteurFichier")), None)
    if auteur_ch:
        parts.append(page_auteur(meta, auteur_ch))

    parts.append("#set page(margin: (top: 3.4cm, bottom: 3.0cm, x: 3.4cm), "
                 "header: none, footer: pied, numbering: n => fa-num(n))")
    parts.append(REGLAGES)

    for j, c in enumerate(front):
        if c is auteur_ch:
            continue
        parts.append(f"#heading(level: 2)[{typst_inline(c.titre)}] <front-{j}>")
        parts.extend(typst_blocks(c.blocks))
        parts.append("#pagebreak()")

    parts.append(page_sommaire(meta, chapitres, front))
    parts.append(REGLAGES)

    part_courant = None
    for i, c in enumerate(chapitres):
        if c.part and c.part != part_courant:
            part_courant = c.part
            pd = next((p for p in meta.get("parts", []) if p.get("titre") == c.part), {})
            parts.append("#set page(header: none, footer: none, numbering: none)")
            parts.append(f"#heading(level: 1)[{typst_inline(c.part)}] <part-{i}>")
            extra = []
            if pd.get("sousTitre"):
                extra.append('#align(center)[#text(size: 10.4pt, fill: luma(80))['
                             + typst_inline(pd["sousTitre"]) + ']]')
            if pd.get("ligne"):
                extra.append('#align(center)[#v(6mm)#text(size: 8.4pt, fill: luma(125))['
                             + typst_inline(pd["ligne"]) + ']]')
            if extra:
                parts.append("\n".join(extra))
            parts.append("#pagebreak()")
            parts.append("#set page(header: en-tete, footer: pied, numbering: n => fa-num(n))")
        parts.append("#pagebreak(weak: true)")
        parts.append(REGLAGES)
        parts.append(f"#heading(level: 2)[{typst_inline(c.titre)}] <ch-{i}>")
        bibliography = c.titre == "منابع و استانداردهای مورد استفاده"
        if bibliography:
            parts.append("#set text(size: 10.2pt)")
            parts.append('#set par(leading: 1.3em, spacing: 0.45em, justify: false, linebreaks: "optimized")')
        parts.extend(typst_blocks(c.blocks, bibliography=bibliography))

    return "\n\n".join(parts)


def compile_typst(typ_path: Path, pdf_path: Path) -> list[str]:
    import typst

    result = typst.compile_with_warnings(str(typ_path), output=None, root=str(LIVRE),
                                         font_paths=[str(FONTS)])
    data, warns = result
    pdf_path.write_bytes(data)
    return [str(w) for w in warns]


# ═══════════════════════ ۵. تولید HTML ═══════════════════════


def render_html(meta: dict, chapitres: list[Chapitre], front: list[Chapitre]) -> str:
    auteur = html_mod.escape(meta.get("auteur", ""))

    def anchor(txt: str, idx: int) -> str:
        clean = re.sub(r"[^\w\u0600-\u06ff\- ]", "", txt).strip().replace(" ", "-")
        return f"c{idx}-{clean}"[:90]

    def render_blocks(blocks: list[Block]) -> str:
        out = []
        for b in blocks:
            if b.kind == "p":
                out.append(f"<p>{html_inline(b.text)}</p>")
            elif b.kind in ("h2", "h3", "h4"):
                out.append(f"<{b.kind}>{html_inline(b.text)}</{b.kind}>")
            elif b.kind == "ul":
                out.append("<ul>" + "".join(f"<li>{html_inline(x)}</li>" for x in b.items) + "</ul>")
            elif b.kind == "ol":
                numbers = b.meta.get("numbers") or list(range(1, len(b.items) + 1))
                start = numbers[0] if numbers else 1
                items = "".join(
                    (f'<li value="{number}">' if number != start + i else "<li>")
                    + html_inline(item) + "</li>"
                    for i, (number, item) in enumerate(zip(numbers, b.items))
                )
                out.append(f'<ol start="{start}">{items}</ol>')
            elif b.kind == "quote":
                inner = f'<p>{html_inline(" ".join(x.strip() for x in b.text.split(chr(10)) if x.strip()))}</p>'
                out.append(f'<blockquote class="encadre">{inner}</blockquote>')
            elif b.kind == "table":
                if b.caption:
                    out.append(f'<p class="legende">{html_inline(b.caption)}</p>')
                head = "".join(f"<th>{html_inline(c)}</th>" for c in b.head)
                body = "".join("<tr>" + "".join(f"<td>{html_inline(c)}</td>" for c in r) + "</tr>"
                               for r in b.rows)
                out.append(f'<div class="table-scroll"><table><thead><tr>{head}</tr></thead>'
                           f"<tbody>{body}</tbody></table></div>")
            elif b.kind == "figure":
                src = b.src.replace("../", "")
                cap = f"<figcaption>{html_inline(b.caption)}</figcaption>" if b.caption else ""
                out.append(f'<figure class="illustration"><img alt="{html_mod.escape(b.alt)}" '
                           f'src="{html_mod.escape(src)}" loading="lazy" />{cap}</figure>')
            elif b.kind == "hr":
                out.append("<hr />")
            elif b.kind == "caption":
                out.append(f'<p class="legende">{html_inline(b.text)}</p>')
        return "\n".join(out)

    auteur_ch = next((c for c in front if c.fichier == meta.get("pageAuteurFichier")), None)
    photo = meta.get("photoAuteur", "")
    photo_html = (f'<img alt="تصویر نویسنده" src="{html_mod.escape(photo)}" />'
                  if photo and (LIVRE / photo).exists() else "")

    toc = []
    for i, c in enumerate(chapitres):
        nouveau = c.part and (i == 0 or chapitres[i - 1].part != c.part)
        if nouveau:
            toc.append(f'<li class="toc-part">{html_mod.escape(c.part)}</li>')
        toc.append(f'<li><a href="#{anchor(c.titre, i)}">{html_mod.escape(c.titre)}</a></li>')

    corps, part_courant = [], None
    for i, c in enumerate(chapitres):
        if c.part and c.part != part_courant:
            part_courant = c.part
            pd = next((p for p in meta.get("parts", []) if p.get("titre") == c.part), {})
            corps.append('<section class="page-partie"><p class="pa-label">بخش</p>'
                         f'<h1>{html_mod.escape(c.part)}</h1>'
                         f'<p class="pa-sub">{html_mod.escape(pd.get("sousTitre", ""))}</p></section>')
        corps.append(f'<section class="chapter" id="{anchor(c.titre, i)}">'
                     f"<h1>{html_mod.escape(c.titre)}</h1>\n{render_blocks(c.blocks)}</section>")

    front_html = "".join(
        f'<section class="chapter"><h1>{html_mod.escape(c.titre)}</h1>{render_blocks(c.blocks)}</section>'
        for c in front if c is not auteur_ch)

    auteur_html = ""
    if auteur_ch:
        auteur_html = ('<section class="page-auteur"><h2>دربارهٔ نویسنده</h2>'
                       f'{photo_html}{render_blocks(auteur_ch.blocks)}</section>')

    return f"""<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html_mod.escape(meta['titre'])}</title>
<meta name="description" content="{html_mod.escape(meta.get('sousTitre', ''))}" />
<meta name="author" content="{auteur}" />
<meta property="og:type" content="book" />
<meta property="og:title" content="{html_mod.escape(meta['titre'])}" />
<meta property="og:description" content="{html_mod.escape(meta.get('sousTitre', ''))}" />
<meta property="og:image" content="{html_mod.escape(meta.get('couverture', ''))}" />
<meta name="robots" content="index, follow" />
<style>
@font-face{{font-family:Vazirmatn;src:url("fonts/Vazirmatn-Regular.ttf") format("truetype");font-weight:400}}
@font-face{{font-family:Vazirmatn;src:url("fonts/Vazirmatn-Bold.ttf") format("truetype");font-weight:700}}
*{{box-sizing:border-box}}html{{font-size:11pt}}body{{margin:0;color:#1b2f28;font-family:Vazirmatn,Tahoma,sans-serif;line-height:1.9;direction:rtl;text-align:justify}}
section{{max-width:190mm;margin:0 auto;padding:18mm 20mm}}h1,h2,h3,h4{{line-height:1.45;color:#173d32;break-after:avoid}}h1{{font-size:22pt}}h2{{font-size:17pt}}h3{{font-size:13.5pt;color:#8a5a12}}h4{{font-size:11pt}}p{{margin:0 0 1em}}table{{border-collapse:collapse;width:100%;font-size:9pt;line-height:1.55;margin:1em 0;break-inside:auto}}thead{{display:table-header-group}}tr{{break-inside:avoid}}th,td{{border:1px solid #d7d9d2;padding:5px 7px;vertical-align:top}}th{{background:#eef1ec}}ul,ol{{padding-inline-start:1.4em}}.table-scroll{{overflow-x:auto}}.illustration{{text-align:center;margin:18px auto;break-inside:avoid}}.illustration img{{max-width:100%;max-height:180mm;object-fit:contain}}.illustration figcaption,.legende{{font-size:9pt;color:#555;text-align:right}}.encadre{{border-right:3px solid #8a5a12;background:#f7f4ec;padding:12px 14px}}.couverture{{width:210mm;height:297mm;max-width:none;margin:0 auto;padding:0;position:relative;overflow:hidden;background:#183d32;break-after:page}}.couverture img{{display:block;height:297mm;width:auto;max-width:100%;margin:0 auto;object-fit:contain}}.couverture h1,.couverture .sous,.couverture .auteur{{display:none}}.page-titre,.page-auteur{{min-height:250mm;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;break-after:page}}.page-titre .sous{{max-width:150mm}}.page-auteur img{{width:49mm;height:auto;border-radius:2px;margin:0 auto 18px}}.page-auteur p{{max-width:145mm}}.toc{{break-after:page}}.toc ol{{list-style:none;padding:0}}.toc li{{margin:.2em 0}}.toc a{{color:inherit;text-decoration:none}}.chapter{{break-before:page}}.chapter h1{{border-bottom:1px solid #d8d2c4;padding-bottom:8px}}.page-partie{{display:none}}@page{{size:A4;margin:20mm 18mm 22mm}}@media print{{.couverture{{page:cover}}@page cover{{size:A4;margin:0}}.chapter{{break-before:page}}.table-scroll{{overflow:visible}}}}
</style>
</head>
<body>
<section class="couverture">
  <img alt="جلد کتاب {html_mod.escape(meta['titre'])}" src="{html_mod.escape(meta.get('couverture', ''))}" />
  <h1>{html_mod.escape(meta['titre'])}</h1>
  <p class="sous">{html_mod.escape(meta.get('sousTitre', ''))}</p>
  <p class="auteur">{auteur}</p>
</section>
<section class="page-titre">
  <h1>{html_mod.escape(meta['titre'])}</h1>
  <p class="sous">{html_mod.escape(meta.get('sousTitre', ''))}</p>
  <p class="auteur">{auteur}</p>
  <p class="auteur-titre">{html_mod.escape(meta.get('auteurTitre', ''))}</p>
  <p class="edition">{html_mod.escape(meta.get('edition', ''))}</p>
</section>
{auteur_html}
{front_html}
<section class="toc">
  <h1>فهرست مطالب</h1>
  <ol>
    {''.join(toc)}
  </ol>
</section>
{''.join(corps)}
</body>
</html>
"""


# ═══════════════════════ ۶. اجرا ═══════════════════════


def stats(meta, chapitres, front) -> dict:
    mots = tableaux = figures = 0
    for c in chapitres + front:
        for b in c.blocks:
            if b.kind in ("p", "quote"):
                mots += len(strip_md(b.text).split())
            elif b.kind in ("ul", "ol"):
                mots += sum(len(strip_md(x).split()) for x in b.items)
            elif b.kind == "table":
                tableaux += 1
                mots += sum(len(strip_md(x).split()) for r in [b.head] + b.rows for x in r)
            elif b.kind == "figure":
                figures += 1
    return {"chapitres": len(chapitres), "frontMatter": len(front),
            "mots": mots, "tableaux": tableaux, "figures": figures}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--html", action="store_true")
    ap.add_argument("--pdf", action="store_true")
    ap.add_argument("--out", default=None)
    ap.add_argument("--html-out", default=None)
    ap.add_argument("--typ-out", default=None)
    ap.add_argument("--meta", default=None)
    ap.add_argument("--stats", action="store_true")
    args = ap.parse_args()

    meta_override = json.loads(Path(args.meta).read_text(encoding="utf-8")) if args.meta else None
    meta, chapitres, front = charger(meta_override)

    if args.stats:
        print(json.dumps(stats(meta, chapitres, front), ensure_ascii=False, indent=2))

    if args.html:
        doc = render_html(meta, chapitres, front)
        html_out = Path(args.html_out).resolve() if args.html_out else CANDIDATE_HTML
        html_out.parent.mkdir(parents=True, exist_ok=True)
        html_out.write_text(doc, encoding="utf-8")
        print(f"✓ HTML: {html_out} ({len(doc.encode('utf-8')):,} بایت UTF-8)")

    if args.pdf:
        QA_BUILD.mkdir(parents=True, exist_ok=True)
        typ = build_typst(meta, chapitres, front)
        tp = Path(args.typ_out).resolve() if args.typ_out else CANDIDATE_TYP
        tp.parent.mkdir(parents=True, exist_ok=True)
        tp.write_text(typ, encoding="utf-8")
        out = Path(args.out) if args.out else CANDIDATE_PDF
        if not out.is_absolute():
            out = LIVRE / out
        out = out.resolve()
        out.parent.mkdir(parents=True, exist_ok=True)
        warns = compile_typst(tp, out)
        print(f"✓ PDF: {out} ({out.stat().st_size / 1024 / 1024:.2f} MB)")
        if warns:
            print(f"⚠ {len(warns)} هشدار چیدمان")
            for w in warns[:25]:
                print("   -", w)


if __name__ == "__main__":
    main()
