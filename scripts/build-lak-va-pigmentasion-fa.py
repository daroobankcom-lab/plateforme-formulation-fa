#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
scripts/build-lak-va-pigmentasion-fa.py
سازندهٔ کتاب «لک و هیپرپیگمانتاسیون» — از Markdown به PDF (A4، RTL) و HTML.

چرا Typst؟
  موتور چیدمانی است که شکل‌دهی عربی/فارسی و الگوریتم دوجهته (bidi) را درست
  انجام می‌دهد، شکل SVG را مستقیم می‌کشد و فهرست مطالب را با شمارهٔ صفحهٔ واقعی
  و نشانک (outline) می‌سازد. جایگزین سبک و قابل بازتولید برای Chromium.

پیش‌نیاز
  pip install typst pymupdf
  فونت‌های Vazirmatn (OFL) در content/livres/lak-va-pigmentasion-fa/fonts

نمونه
  python3 scripts/build-lak-va-pigmentasion-fa.py --stats
  python3 scripts/build-lak-va-pigmentasion-fa.py --html
  python3 scripts/build-lak-va-pigmentasion-fa.py --pdf --out qa/lak-va-pigmentasion-fa-qa.pdf
  python3 scripts/build-lak-va-pigmentasion-fa.py --pdf --out lak-va-pigmentasion-fa.pdf
"""

from __future__ import annotations

import argparse
import html as html_mod
import json
import re
from dataclasses import dataclass, field
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
LIVRE = RACINE / "content" / "livres" / "lak-va-pigmentasion-fa"
BUILD = LIVRE / "build"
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
DIRECTIVE = re.compile(r"^<!--\s*(.*?)\s*-->\s*$")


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
            width = 0.9
            if " =" in src:
                src, w = src.rsplit(" =", 1)
                width = float(w.strip()) / 100.0
                src = src.strip()
            cap = ""
            if i + 1 < n and re.match(r"^\*(شکل|عکس|نمودار)", lines[i + 1].strip()):
                cap = re.sub(r"^\*|\*$", "", lines[i + 1].strip())
                i += 1
            blocks.append(Block(kind="figure", src=src, alt=alt, caption=cap,
                                meta={"width": width}))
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

        if re.match(r"^([۰-۹0-9]+)[.)]\s+", stripped):
            close_para()
            items = []
            while i < n:
                mm = re.match(r"^([۰-۹0-9]+)[.)]\s+(.*)$", lines[i].strip())
                if not mm:
                    break
                items.append(mm.group(2))
                i += 1
            blocks.append(Block(kind="ol", items=items))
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
    s = typst_escape(s)
    s = re.sub("\x00(\\d+)\x00", lambda m: tokens[int(m.group(1))], s)
    # خطوطی که با «=» آغاز می‌شوند نباید عنوان تلقی شوند
    s = re.sub(r"(?m)^(=)", r"\\=", s)
    return s


def html_inline(s: str) -> str:
    s = html_mod.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s, flags=re.S)
    s = re.sub(r"(?<![\*\w])\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", s)
    return s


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
    meta = meta_override or json.loads((LIVRE / "meta.json").read_text(encoding="utf-8"))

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


def typst_blocks(blocks: list[Block]) -> list[str]:
    out: list[str] = []
    for b in blocks:
        if b.kind == "p":
            out.append(typst_inline(b.text))
        elif b.kind in ("h2", "h3", "h4"):
            lvl = int(b.kind[1]) + 1
            out.append(f"{'=' * lvl} {typst_inline(b.text)}")
        elif b.kind == "ul":
            out.append("\n".join(f"- {typst_inline(x)}" for x in b.items))
        elif b.kind == "ol":
            out.append("\n".join(f"+ {typst_inline(x)}" for x in b.items))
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
            w = int(round(b.meta.get("width", 0.9) * 100))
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
    return out


PREAMBULE = f"""// ═══════ ساخته‌شده به‌دست scripts/build-lak-va-pigmentasion-fa.py — ویرایش دستی نکنید ═══════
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
  title: "{{TITRE}}",
  author: "{{AUTEUR}}",
  keywords: ("هیپرپیگمانتاسیون", "ملاسما", "ملانین", "محافظت نوری", "فرمولاسیون", "روشن‌کننده"),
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
    return f"""#set page(margin: 0pt, header: none, footer: none, numbering: none)
#image("/{cov}", width: 100%)
#pagebreak()
"""


def page_titre(meta: dict) -> str:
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
  #text(size: 9pt, fill: luma(118))[{meta.get('edition', '')} · نسخهٔ دیجیتال]
]
#pagebreak()
"""


def page_imprint(meta: dict) -> str:
    lignes = [
        "تمامی حقوق مادی و معنوی این اثر متعلق به نویسنده است. بازتولید، توزیع یا انتشار بخشی از این کتاب، به هر شکل و با هر رسانه، بدون اجازهٔ کتبی نویسنده مجاز نیست.",
        "این کتاب مرجعی آموزشی در حوزهٔ فرمولاسیون محصولات آرایشی و بهداشتی و آگاهی‌بخشی عمومی است. محتوای آن جایگزین معاینه، تشخیص یا تجویز پزشک نیست. هر ضایعهٔ رنگدانه‌ای مشکوک، تغییرشکل‌یافته یا همراه با نشانه‌های هشدار باید توسط پزشک متخصص پوست ارزیابی شود.",
        "فرمول‌های این کتاب برای آموزش اصول طراحی تدوین شده‌اند. عرضهٔ تجاری هر فرمول، پیش از هر چیز به ارزیابی ایمنی، آزمون پایداری، آزمون میکروبی، ارزیابی سازگاری پوستی و انطباق با مقررات بازار هدف نیاز دارد؛ هیچ فرمولی در این کتاب «محصول آمادهٔ فروش» معرفی نمی‌شود.",
        "جدول‌های درصد و سقف مصرف، چارچوب طراحی‌اند و مجوز مصرف نیستند. سقف مجاز هر ماده را همیشه از مرجع مقرراتی بازار هدف خود بگیرید. منابع این کتاب در بخش «منابع» با تفکیک شواهد انسانی از مطالعات آزمایشگاهی آمده است.",
    ]
    corps = "\n\n".join(lignes)
    return f"""#set page(margin: (top: 3.4cm, bottom: 3.0cm, x: 3.4cm), header: none, footer: none, numbering: none)
#v(6mm)
#line(length: 20mm, stroke: 1.5pt + accent)
#v(6mm)
#text(size: 14pt, weight: "bold")[{meta['titre']}]
#v(2mm)
#text(size: 9.2pt, fill: luma(95))[{meta.get('sousTitre', '')}]
#v(1.5mm)
#text(size: 9.8pt)[{meta.get('auteur', '')}]
#v(1.5mm)
#text(size: 8.6pt, fill: luma(118))[{meta.get('edition', '')} · {meta.get('annee', '')}]
#v(9mm)
#set text(size: 8.8pt)
#set par(leading: 0.74em, spacing: 0.58em, justify: true)
{corps}
#v(10mm)
#line(length: 100%, stroke: 0.4pt + softline)
#v(2.5mm)
#text(size: 8pt, fill: luma(120))[شناسنامهٔ کتاب و شمارهٔ استاندارد بین‌المللی (ISBN) تنها پس از تخصیص رسمی توسط ناشر درج می‌شود؛ در این نسخه هیچ شمارهٔ جایگزینی درج نشده است.]
#pagebreak()
"""


def page_auteur(meta: dict, ch: Chapitre | None) -> str:
    photo = meta.get("photoAuteur", "")
    corps = ""
    if ch is not None:
        corps = "\n\n".join(typst_blocks([b for b in ch.blocks
                                          if b.kind in ("p", "ul", "ol", "quote")]))
    img = f'#image("/{photo}", width: 32mm)' if photo and (LIVRE / photo).exists() else ""
    return f"""#set page(margin: (top: 3.4cm, bottom: 3.0cm, x: 3.4cm), header: none, footer: none, numbering: none)
#grid(columns: (1fr, auto), gutter: 10mm, align: (right + horizon, horizon))[
  #text(size: 8.2pt, fill: accent, tracking: 0.8pt)[دربارهٔ نویسنده]
  #v(4mm)
  #text(size: 15.5pt, weight: "bold")[{meta.get('auteur', '')}]
  #v(2.5mm)
  #text(size: 9.4pt, fill: luma(95))[{meta.get('auteurTitre', '')}]
  #v(3mm)
  #line(length: 24mm, stroke: 1.1pt + accent)
  #v(4.5mm)
  #set text(size: 9.4pt)
  #set par(leading: 0.8em, spacing: 0.62em)
  {corps}
][
  #v(4mm)
  {img}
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
            entrees.append(f'  ("part", [{typst_inline(c.part)}], ""),')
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
      #e.at(1)
    ]
  }} else {{
    block(above: 1.3pt, below: 1.3pt, grid(
      columns: (auto, 1fr, 1.05cm),
      align: horizon,
      gutter: 5pt,
      text(size: 9.6pt)[#e.at(1)],
      box(width: 100%, height: 0.9em, align(horizon, line(length: 100%, stroke: (thickness: 0.55pt, dash: "loosely-dotted", paint: luma(168))))),
      context text(size: 9.6pt, fill: luma(78))[#fa-num(counter(page).at(label(e.at(2))).first())],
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
    pre = (PREAMBULE.replace("{{TITRE}}", meta["titre"])
           .replace("{{AUTEUR}}", meta.get("auteur", "")))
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
        parts.extend(typst_blocks(c.blocks))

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
                out.append("<ol>" + "".join(f"<li>{html_inline(x)}</li>" for x in b.items) + "</ol>")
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
                       f'{photo_html}<p class="au-name">{auteur}</p>'
                       f'<p class="au-role">{html_mod.escape(meta.get("auteurTitre", ""))}</p>'
                       f'{render_blocks(auteur_ch.blocks)}</section>')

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
<link rel="stylesheet" href="livre-style.css" />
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
    ap.add_argument("--stats", action="store_true")
    args = ap.parse_args()

    meta, chapitres, front = charger()

    if args.stats:
        print(json.dumps(stats(meta, chapitres, front), ensure_ascii=False, indent=2))

    if args.html:
        doc = render_html(meta, chapitres, front)
        (LIVRE / "livre.html").write_text(doc, encoding="utf-8")
        print(f"✓ livre.html ({len(doc):,} بایت)")

    if args.pdf:
        BUILD.mkdir(parents=True, exist_ok=True)
        typ = build_typst(meta, chapitres, front)
        tp = BUILD / "livre.typ"
        tp.write_text(typ, encoding="utf-8")
        out = (LIVRE / (args.out or "build/lak-va-pigmentasion-fa.pdf")).resolve()
        out.parent.mkdir(parents=True, exist_ok=True)
        warns = compile_typst(tp, out)
        print(f"✓ PDF: {out} ({out.stat().st_size / 1024 / 1024:.2f} MB)")
        if warns:
            print(f"⚠ {len(warns)} هشدار چیدمان")
            for w in warns[:25]:
                print("   -", w)


if __name__ == "__main__":
    main()
