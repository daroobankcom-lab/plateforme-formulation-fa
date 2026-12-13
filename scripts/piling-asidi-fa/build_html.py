#!/usr/bin/env python3
"""Build a single-file, logical-order Persian HTML edition.

The HTML embeds Vazirmatn, the cover and every figure. It uses the exact same
block parser and inline citation resolver as the searchable ReportLab edition.
"""
from __future__ import annotations

import argparse
import base64
from dataclasses import replace
from html import escape
import hashlib
import json
import mimetypes
from pathlib import Path
import re
from typing import Any

from book_config import (
    AUTHOR, AUTHOR_CREDENTIAL, COLLECTION, EDITION, EDITION_DATE_FA,
    EDITION_DATE_ISO, FORMULA_COUNT, HOW_TO_USE_INTRO, LEGAL_PARAGRAPHS,
    MAIN_CHAPTER_COUNT, READING_RULES, READING_TRACKS, SHORT_TITLE,
    SOURCE_COUNT, SUBTITLE, TITLE,
)
from book_markdown import (
    Block, Chapter, block_to_html, figure_entries, inline_to_html, parse_chapter,
)
from persian_text import fa_num
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
PRODUCTION = ROOT / "content/livres/piling-asidi-fa/production"
CHAPTER_DIR = PRODUCTION / "chapitres"
QA_DIR = PRODUCTION / "qa"


def chapter_paths() -> list[Path]:
    return sorted(CHAPTER_DIR.glob("[0-9][0-9]-*.md"))


def data_uri(path: Path) -> str:
    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def _group_label(number: str) -> str:
    if number == "00":
        return "دربارهٔ کتاب"
    if number.isdigit() and 1 <= int(number) <= 13:
        return "سیزده فصل اصلی"
    return {"14": "واژه‌نامه", "15": "پیوست‌ها", "16": "منابع", "99": "نویسنده"}.get(number, "بخش‌های کتاب")


def _render_block(block: Block, chapter: Chapter, index: int, figure_no: int) -> str:
    if block.kind == "image" and chapter.number != "99":
        prefix = f"شکل {fa_num(chapter.number)}‑{fa_num(figure_no)} — "
        block = replace(block, text=prefix + block.text)
    rendered = block_to_html(block)
    if block.kind == "image":
        # Replace only local book assets; external images are not part of this edition.
        src = block.meta["src"]
        target: Path = block.meta["path"]
        if not target.is_file():
            raise FileNotFoundError(target)
        with Image.open(target) as image:
            px_w, px_h = image.size
        rendered = rendered.replace(
            f'src="{escape(src, quote=True)}"',
            f'src="{data_uri(target)}" width="{px_w}" height="{px_h}"', 1,
        )
        if chapter.number == "99":
            rendered = rendered.replace("<figure>", f'<figure id="{block.ident}" class="author-figure">', 1)
            rendered = rendered.replace('loading="lazy"', 'loading="lazy" class="author-portrait"')
        else:
            rendered = rendered.replace(
                "<figure>", f'<figure id="{block.ident}" class="scientific-figure">', 1,
            )
    # Explicit block IDs make client-side search results deep-linkable.
    return f'<div class="book-block block-{block.kind}" id="b-{chapter.number}-{index}">{rendered}</div>'


def build_html(output: Path) -> dict[str, Any]:
    paths = chapter_paths()
    chapters = [parse_chapter(path) for path in paths]
    font_regular = data_uri(PRODUCTION / "fonts/source/Vazirmatn-Regular.ttf")
    font_bold = data_uri(PRODUCTION / "fonts/source/Vazirmatn-Bold.ttf")
    cover = data_uri(PRODUCTION / "images/couverture/couverture.jpg")

    toc_groups: list[str] = []
    toc_cards: list[str] = []
    article_parts: list[str] = []
    author_article = ""
    figure_total = 0
    block_total = 0
    anchor_ids = {"cover", "legal-note", "reading-guide", "contents", "figure-index"}
    grouped: list[tuple[str, list[Chapter]]] = []
    body_chapters = [chapter for chapter in chapters if chapter.number != "99"]
    author_chapter = next(chapter for chapter in chapters if chapter.number == "99")
    for chapter in body_chapters:
        label = _group_label(chapter.number)
        if not grouped or grouped[-1][0] != label:
            grouped.append((label, []))
        grouped[-1][1].append(chapter)

    for label, items in grouped:
        entries = []
        for chapter in items:
            h1 = chapter.headings[0]
            subheads = [h for h in chapter.headings
                        if h.level == 2 and h.text.strip() != "خلاصهٔ اجرایی فصل"]
            sub = "".join(
                f'<a href="#{h.ident}">{inline_to_html(h.text)}</a>' for h in subheads
            )
            entries.append(
                f'<details class="toc-group" data-chapter="{chapter.number}">'
                f'<summary>{inline_to_html(chapter.title)}'
                f'<span class="toc-count">{fa_num(len(subheads))} بخش</span></summary>'
                f'<div class="toc-sub"><a class="toc-chapter-start" href="#{h1.ident}">آغاز بخش</a>{sub}</div></details>'
            )
            card_meta = {
                "00": "مقدمه و قراردادهای کتاب", "14": "مرجع اصطلاحات",
                "15": "۱۲ پیوست عملیاتی", "16": f"{fa_num(SOURCE_COUNT)} سند و مقاله",
                "99": "زندگی‌نامهٔ علمی",
            }.get(chapter.number, f"فصل {fa_num(chapter.number)} · {fa_num(len(subheads))} بخش")
            toc_cards.append(
                f'<a class="toc-card" href="#{h1.ident}"><span>{escape(card_meta)}</span>'
                f'<strong>{inline_to_html(chapter.title)}</strong></a>'
            )
        toc_groups.append(f'<section class="toc-section"><h3>{escape(label)}</h3>{"".join(entries)}</section>')

    front_legal = "".join(f"<p>{inline_to_html(text)}</p>" for text in LEGAL_PARAGRAPHS)
    tracks = "".join(
        f"<tr><td><strong>{inline_to_html(name)}</strong></td><td>{inline_to_html(chs)}</td><td>{inline_to_html(note)}</td></tr>"
        for name, chs, note in READING_TRACKS
    )
    rules = "".join(f"<li>{inline_to_html(rule)}</li>" for rule in READING_RULES)

    def render_article(chapter: Chapter, previous_link: str, next_link: str) -> str:
        nonlocal figure_total, block_total
        local_figure = 0
        blocks = []
        for index, block in enumerate(chapter.blocks):
            if block.kind in {"heading", "image"}:
                if block.ident in anchor_ids:
                    raise ValueError(f"Duplicate anchor: {block.ident}")
                anchor_ids.add(block.ident)
            if block.kind == "list":
                for item in block.items:
                    if item.get("ident"):
                        if item["ident"] in anchor_ids:
                            raise ValueError(f"Duplicate anchor: {item['ident']}")
                        anchor_ids.add(item["ident"])
            if block.kind == "image" and chapter.number != "99":
                local_figure += 1
                figure_total += 1
            blocks.append(_render_block(block, chapter, index, local_figure))
            block_total += 1
        css = "chapter references" if chapter.number == "16" else "chapter"
        if chapter.number == "13":
            css += " workshop"
        if chapter.number == "99":
            css += " front-author"
        return (
            f'<section class="{css}" data-chapter="{chapter.number}" aria-label="{escape(chapter.title, quote=True)}">'
            + "\n".join(blocks)
            + f'<nav class="chapter-nav" aria-label="پیمایش بخش">{previous_link}{next_link}</nav></section>'
        )

    author_article = render_article(
        author_chapter,
        '<a class="chapter-nav-prev" href="#legal-note"><span>بخش قبلی</span><strong>یادداشت نسخه و ایمنی</strong></a>',
        '<a class="chapter-nav-next" href="#reading-guide"><span>بخش بعدی</span><strong>راهنمای استفاده از کتاب</strong></a>',
    )
    for chapter_index, chapter in enumerate(body_chapters):
        previous_link = (
            f'<a class="chapter-nav-prev" href="#{body_chapters[chapter_index - 1].headings[0].ident}">'
            f'<span>بخش قبلی</span><strong>{inline_to_html(body_chapters[chapter_index - 1].title)}</strong></a>'
            if chapter_index else
            '<a class="chapter-nav-prev" href="#figure-index"><span>بخش قبلی</span><strong>فهرست شکل‌ها و کارت‌های ممیزی</strong></a>'
        )
        next_link = (
            f'<a class="chapter-nav-next" href="#{body_chapters[chapter_index + 1].headings[0].ident}">'
            f'<span>بخش بعدی</span><strong>{inline_to_html(body_chapters[chapter_index + 1].title)}</strong></a>'
            if chapter_index + 1 < len(body_chapters) else '<span></span>'
        )
        article_parts.append(render_article(chapter, previous_link, next_link))

    figure_cards = "".join(
        f'<a class="figure-index-card" href="#{item["ident"]}">'
        f'<span>شکل {item["number"]} · فصل {fa_num(item["chapter"])}</span>'
        f'<strong>{inline_to_html(item["label"].split(" — ", 1)[1])}</strong></a>'
        for item in figure_entries(body_chapters)
    )

    css = CSS.replace("__FONT_REGULAR__", font_regular).replace("__FONT_BOLD__", font_bold)
    document = f'''<!doctype html>
<html lang="fa" dir="rtl" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<meta name="author" content="{escape(AUTHOR, quote=True)}">
<meta name="description" content="{escape(SUBTITLE, quote=True)}">
<meta name="date" content="{EDITION_DATE_ISO}">
<title>{escape(TITLE)} — {escape(AUTHOR)}</title>
<style>{css}</style>
</head>
<body>
<a class="skip-link" href="#book-content">رفتن به متن کتاب</a>
<div class="reading-progress" aria-hidden="true"><span id="progress-bar"></span></div>
<header class="topbar" id="topbar">
  <div class="topbar-start">
    <button class="icon-button" id="toc-open" type="button" aria-label="بازکردن فهرست" aria-controls="sidebar" aria-expanded="false">☰</button>
    <a class="brand" href="#cover"><span class="brand-mark">FA</span><span>{escape(SHORT_TITLE)}</span></a>
  </div>
  <div class="topbar-actions">
    <button class="tool-button" id="search-open" type="button" aria-label="جست‌وجو در کتاب"><span aria-hidden="true">⌕</span><span class="tool-label">جست‌وجو</span><kbd>/</kbd></button>
    <div class="font-controls" role="group" aria-label="اندازهٔ متن">
      <button type="button" data-font="down" aria-label="کوچک‌ترکردن متن">ا−</button>
      <button type="button" data-font="reset" aria-label="اندازهٔ پیش‌فرض متن">۱۰۰٪</button>
      <button type="button" data-font="up" aria-label="بزرگ‌ترکردن متن">ا+</button>
    </div>
    <button class="icon-button" id="theme-toggle" type="button" aria-label="تغییر حالت روشن و تاریک" aria-pressed="false">◐</button>
    <a class="pdf-link" href="piling-asidi-fa.pdf" download>PDF <span>↓</span></a>
  </div>
</header>
<div class="scrim" id="scrim" hidden></div>
<aside class="sidebar" id="sidebar" aria-label="فهرست کتاب" aria-hidden="true">
  <div class="sidebar-head"><strong>فهرست کتاب</strong><button class="icon-button" id="toc-close" type="button" aria-label="بستن فهرست">×</button></div>
  <div class="sidebar-quick"><a href="#legal-note">یادداشت ایمنی</a><a href="#ch99">دربارهٔ نویسنده</a><a href="#reading-guide">راهنمای خواندن</a><a href="#contents">فهرست کارت‌ها</a><a href="#figure-index">فهرست شکل‌ها</a></div>
  <nav id="toc-tree">{''.join(toc_groups)}</nav>
</aside>
<main id="book-content">
  <section class="cover-hero" id="cover">
    <div class="cover-copy">
      <p class="eyebrow">{escape(COLLECTION)}</p>
      <h1>{inline_to_html(TITLE)}</h1>
      <p class="subtitle">{inline_to_html(SUBTITLE)}</p>
      <div class="author-line"><a href="#ch99"><strong>{escape(AUTHOR)}</strong></a><span>{escape(AUTHOR_CREDENTIAL)}</span></div>
      <div class="edition-line">{escape(EDITION)} · تثبیت منابع: {escape(EDITION_DATE_FA)}</div>
      <div class="stats" aria-label="مشخصات کتاب">
        <div><strong>{fa_num(MAIN_CHAPTER_COUNT)}</strong><span>فصل اصلی</span></div>
        <div><strong>{fa_num(FORMULA_COUNT)}</strong><span>فرمول آموزشی</span></div>
        <div><strong>{fa_num(SOURCE_COUNT)}</strong><span>منبع مستند</span></div>
        <div><strong>{fa_num(figure_total)}</strong><span>شکل و کارت ممیزی</span></div>
      </div>
      <div class="hero-warning"><strong>هشدار وضعیت فرمول‌ها</strong><p>F1 تا F8 پیشنهادی و آزمایش‌نشده‌اند؛ استفاده روی انسان، آموزش ساخت خانگی و فروش پیش از اعتبارسنجی کامل مجاز نیست.</p></div>
      <a class="start-reading" href="#contents">آغاز خواندن <span aria-hidden="true">←</span></a>
    </div>
    <figure class="cover-art"><img src="{cover}" alt="جلد کتاب {escape(TITLE, quote=True)}" width="1600" height="2560"></figure>
  </section>

  <section class="front-section" id="legal-note">
    <p class="section-kicker">پیش از خواندن</p><h2>یادداشت نسخه، مسئولیت و ایمنی</h2>
    {front_legal}
    <div class="callout warning"><p><strong>تماس با چشم یک اورژانس است:</strong> بلافاصله شست‌وشوی پیوسته با آب یا سالین و ارزیابی فوری پزشکی؛ خنثی‌سازی خانگی ممنوع.</p></div>
  </section>

  {author_article}

  <section class="front-section" id="reading-guide">
    <p class="section-kicker">نقشهٔ خواندن</p><h2>راهنمای استفاده از کتاب</h2>
    <p>{inline_to_html(HOW_TO_USE_INTRO)}</p>
    <div class="table-wrap" tabindex="0" role="region" aria-label="مسیرهای پیشنهادی خواندن"><table><thead><tr><th scope="col">مسیر خواندن</th><th scope="col">فصل‌های پیشنهادی</th><th scope="col">تمرکز و مرز استفاده</th></tr></thead><tbody>{tracks}</tbody></table></div>
    <h3>چهار قاعده برای خواندن عددها و شواهد</h3><ul>{rules}</ul>
  </section>

  <section class="front-section contents-section" id="contents">
    <p class="section-kicker">ساختار نسخه</p><h2>فهرست کتاب</h2>
    <p>برای دسترسی به زیربخش‌ها، دکمهٔ «فهرست» در نوار بالا را باز کنید. عددهای داخل کروشه در سراسر متن به کتاب‌نامه پیوند دارند.</p>
    <div class="toc-cards">{''.join(toc_cards)}</div>
  </section>

  <section class="front-section" id="figure-index">
    <p class="section-kicker">راهنمای بصری</p><h2>فهرست شکل‌ها و کارت‌های ممیزی</h2>
    <p>هر کارت به شکل و کپشن کامل آن پیوند دارد؛ عنوان کوتاهِ فهرست جایگزین هشدار و دامنهٔ استنادِ کنار تصویر نیست.</p>
    <div class="figure-index-grid">{figure_cards}</div>
  </section>

  {''.join(article_parts)}
  <footer class="book-footer"><p>{escape(TITLE)} · {escape(AUTHOR)}</p><p>{escape(EDITION_DATE_FA)} · نسخهٔ HTML تک‌فایل با فونت و تصاویر داخلی</p><a href="#cover">بازگشت به آغاز ↑</a></footer>
</main>

<dialog class="search-dialog" id="search-dialog" aria-labelledby="search-title">
  <div class="search-head"><h2 id="search-title">جست‌وجو در متن کتاب</h2><button class="icon-button" id="search-close" type="button" aria-label="بستن جست‌وجو">×</button></div>
  <label class="search-field"><span class="sr-only">عبارت جست‌وجو</span><input id="search-input" type="search" inputmode="search" autocomplete="off" placeholder="مثلاً: ظرفیت بافری، سالیسیلیک، چلنج‌تست…"></label>
  <p class="search-hint" id="search-status">حداقل دو نویسه بنویسید. ی/ی، ک/ک و ارقام فارسی/لاتین یکسان جست‌وجو می‌شوند.</p>
  <div class="search-results" id="search-results" role="list"></div>
</dialog>
<button class="back-top" id="back-top" type="button" aria-label="بازگشت به بالای صفحه">↑</button>
<noscript><div class="noscript">متن کامل کتاب بدون جاوااسکریپت نیز خوانا است؛ جست‌وجو، فهرست کشویی و تنظیم اندازهٔ متن به جاوااسکریپت نیاز دارند.</div></noscript>
<script>{JS}</script>
</body>
</html>
'''
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(document, encoding="utf-8")
    QA_DIR.mkdir(parents=True, exist_ok=True)
    report = {
        "html": str(output.resolve().relative_to(ROOT)),
        "bytes": output.stat().st_size,
        "sha256": hashlib.sha256(output.read_bytes()).hexdigest(),
        "chapters": len(chapters),
        "main_chapters": MAIN_CHAPTER_COUNT,
        "formulas": FORMULA_COUNT,
        "sources": SOURCE_COUNT,
        "chapter_files": [path.name for path in paths],
        "corpus_whitespace_tokens": sum(len(path.read_text(encoding="utf-8").split()) for path in paths),
        "author_placement": "front-after-legal",
        "figure_index_entries": figure_total,
        "blocks": block_total,
        "unique_anchor_ids": len(anchor_ids),
        "figures": figure_total,
        "embedded_fonts": 2,
        "embedded_images": figure_total + 2,  # figures + cover + author portrait
        "standalone": True,
    }
    (QA_DIR / "html-build.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return report


CSS = r'''
@font-face{font-family:AcidWeb;src:url(__FONT_REGULAR__) format("truetype");font-weight:400;font-style:normal;font-display:swap}
@font-face{font-family:AcidWeb;src:url(__FONT_BOLD__) format("truetype");font-weight:700;font-style:normal;font-display:swap}
:root{--bg:#f6f2e9;--surface:#fffdf8;--surface-2:#eee8dc;--ink:#20342f;--muted:#66736e;--green:#174f43;--green-2:#246a5a;--brass:#ae8143;--line:#dcd4c5;--warning:#8d3527;--warning-bg:#fff0e8;--link:#176756;--shadow:0 18px 55px rgba(29,53,45,.10);--reader-size:18px;--topbar-h:64px;color-scheme:light}
html[data-theme="dark"]{--bg:#111b18;--surface:#182521;--surface-2:#22322c;--ink:#e8e6dc;--muted:#a7b4ae;--green:#8fc9b8;--green-2:#a4d8c8;--brass:#d6ae70;--line:#35483f;--warning:#ffb5a1;--warning-bg:#39231f;--link:#92d4c1;--shadow:0 18px 55px rgba(0,0,0,.28);color-scheme:dark}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:calc(var(--topbar-h) + 22px)}body{margin:0;background:var(--bg);color:var(--ink);font-family:AcidWeb,Tahoma,sans-serif;font-size:var(--reader-size);line-height:2.05;text-rendering:optimizeLegibility;-webkit-font-smoothing:antialiased}button,input{font:inherit}button,a{-webkit-tap-highlight-color:transparent}a{color:var(--link);text-decoration-thickness:1px;text-underline-offset:4px}a:hover{text-decoration-thickness:2px}img{max-width:100%;height:auto}strong{font-weight:700}::selection{background:#d8bd7d66}.sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}.skip-link{position:fixed;z-index:200;top:8px;right:8px;padding:8px 16px;background:var(--surface);border:2px solid var(--green);transform:translateY(-160%)}.skip-link:focus{transform:none}
.sci,code,.equation{direction:ltr;unicode-bidi:isolate}code{font-family:"DejaVu Sans Mono",Consolas,monospace;font-size:.82em;background:var(--surface-2);border:1px solid var(--line);border-radius:4px;padding:.05em .32em;overflow-wrap:anywhere}a[href^="#ref-"]{text-decoration-style:dotted;font-variant-numeric:tabular-nums}a[href^="http"]{overflow-wrap:anywhere;word-break:break-word}
.reading-progress{position:fixed;z-index:120;top:0;left:0;right:0;height:3px;background:transparent}.reading-progress span{display:block;width:0;height:100%;background:var(--brass);transition:width .1s linear}.topbar{position:sticky;z-index:100;top:0;height:var(--topbar-h);display:flex;align-items:center;justify-content:space-between;gap:16px;padding:0 clamp(14px,3vw,40px);background:color-mix(in srgb,var(--surface) 92%,transparent);border-bottom:1px solid var(--line);backdrop-filter:blur(16px)}.topbar-start,.topbar-actions{display:flex;align-items:center;gap:10px}.brand{display:flex;align-items:center;gap:10px;color:var(--ink);font-weight:700;text-decoration:none;white-space:nowrap}.brand-mark{display:grid;place-items:center;width:32px;height:32px;border:1px solid var(--brass);border-radius:50%;font:700 11px/1 sans-serif;color:var(--brass)}button,.pdf-link{cursor:pointer;color:var(--ink);background:transparent;border:1px solid var(--line);border-radius:8px;min-height:38px;text-decoration:none}.icon-button{display:inline-grid;place-items:center;width:38px;padding:0;font-size:21px}.tool-button{display:flex;align-items:center;gap:8px;padding:0 12px}.tool-button kbd{font:11px/1.5 sans-serif;border:1px solid var(--line);border-radius:4px;padding:0 5px;color:var(--muted)}button:hover,.pdf-link:hover{background:var(--surface-2);border-color:var(--brass)}button:focus-visible,a:focus-visible,input:focus-visible,summary:focus-visible,[tabindex]:focus-visible{outline:3px solid color-mix(in srgb,var(--brass) 65%,transparent);outline-offset:3px}.font-controls{display:flex;align-items:center;direction:rtl}.font-controls button{border-radius:0;margin-inline-start:-1px;padding:0 9px;font-size:13px;min-width:38px}.font-controls button:first-child{border-radius:0 8px 8px 0}.font-controls button:last-child{border-radius:8px 0 0 8px}.pdf-link{display:flex;align-items:center;gap:6px;padding:0 12px;font:700 12px/1 sans-serif}
main{width:min(960px,calc(100% - 36px));margin:0 auto}.cover-hero{min-height:calc(100vh - var(--topbar-h));display:grid;grid-template-columns:minmax(0,1fr) minmax(250px,350px);align-items:center;gap:clamp(28px,6vw,80px);padding:64px 0 80px}.eyebrow,.section-kicker{margin:0 0 12px;color:var(--brass);font-weight:700;font-size:.78em;letter-spacing:.01em}.cover-copy>h1{font-size:clamp(34px,5vw,58px);line-height:1.45;margin:0 0 20px;color:var(--green);letter-spacing:-.02em}.subtitle{font-size:1.06em;line-height:2;color:var(--muted);margin:0 0 26px;max-width:620px}.author-line{display:flex;flex-direction:column;gap:2px;padding-inline-start:16px;border-inline-start:3px solid var(--brass);margin:24px 0 12px}.author-line a{color:inherit;text-decoration:none}.author-line a:hover{text-decoration:underline}.author-line strong{font-size:1.08em}.author-line span,.edition-line{font-size:.78em;color:var(--muted)}.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:var(--line);border:1px solid var(--line);border-radius:12px;overflow:hidden;margin:30px 0 22px}.stats div{background:var(--surface);padding:16px 8px;text-align:center;display:flex;flex-direction:column}.stats strong{font-size:1.5em;line-height:1.3;color:var(--green)}.stats span{font-size:.68em;color:var(--muted)}.hero-warning{background:var(--warning-bg);color:var(--warning);border:1px solid color-mix(in srgb,var(--warning) 30%,transparent);border-radius:10px;padding:14px 18px;font-size:.82em;line-height:1.9}.hero-warning p{margin:4px 0 0}.start-reading{display:inline-flex;align-items:center;gap:14px;margin-top:26px;padding:10px 22px;border-radius:9px;background:var(--green);color:var(--surface);font-weight:700;text-decoration:none}html[data-theme="dark"] .start-reading{color:#10251f}.cover-art{margin:0;position:relative;transform:rotate(-1.3deg)}.cover-art:before{content:"";position:absolute;inset:12px -12px -12px 12px;border:1px solid var(--brass);border-radius:4px}.cover-art img{position:relative;display:block;width:100%;max-height:72vh;object-fit:contain;box-shadow:var(--shadow);border-radius:3px}
.front-section,.chapter{position:relative;padding:72px clamp(0px,3vw,28px);border-top:1px solid var(--line)}.front-section h2,.chapter h1{font-size:clamp(27px,4vw,40px);line-height:1.6;color:var(--green);margin:0 0 34px;letter-spacing:-.015em}.chapter>h1,.chapter>.block-heading:first-child h1{padding-bottom:24px;border-bottom:1px solid var(--line);position:relative}.chapter>h1:after,.chapter>.block-heading:first-child h1:after{content:"";position:absolute;bottom:-2px;right:0;width:88px;height:3px;background:var(--brass)}.chapter h2,.front-section h2{font-size:1.45em}.chapter h2{margin:64px 0 22px;padding-top:8px;line-height:1.7;color:var(--green);display:flex;align-items:baseline;gap:14px}.chapter h2:before{content:"";flex:0 0 5px;align-self:stretch;max-height:44px;background:var(--brass);border-radius:4px}.chapter h2>.heading-text{flex:1 1 auto;min-width:0;overflow-wrap:anywhere}.chapter h3,.front-section h3{font-size:1.12em;line-height:1.8;color:var(--green-2);margin:38px 0 14px}.chapter h4{font-size:1em;color:var(--green-2);margin:28px 0 10px}p{margin:0 0 20px;text-align:justify;text-justify:inter-word;orphans:3;widows:3}.book-block{position:relative}.book-block:target,.book-block:has(:target){scroll-margin-top:90px}:target{scroll-margin-top:calc(var(--topbar-h) + 26px)}li:target{background:color-mix(in srgb,var(--brass) 14%,transparent);border-radius:8px}
ul,ol{padding-inline-start:28px;margin:0 0 26px}li{margin:7px 0;padding-inline-start:4px;overflow-wrap:break-word}li::marker{color:var(--brass);font-weight:700}.book-ol{list-style:none;padding-inline-start:0;counter-reset:none}.book-ol>li{position:relative;padding-inline-start:0}.persian-marker{display:inline-block;min-width:2.2em;margin-inline-end:.2em;color:var(--brass);font-weight:700;font-variant-numeric:tabular-nums}.checklist{list-style:none;padding:0}.checklist li{display:flex;align-items:flex-start;gap:10px;padding:9px 12px;background:var(--surface);border:1px solid var(--line);border-radius:8px;margin:8px 0}.checklist input{margin-top:.65em;accent-color:var(--green);flex:none}.item-extra{font-size:.9em;color:var(--muted);margin-top:4px;line-height:1.85}.references .book-ol>li{display:grid;grid-template-columns:minmax(0,1fr) 2.7em;column-gap:.55em;direction:ltr;padding-inline-start:0}.references .book-ol>li>.persian-marker{grid-column:2;grid-row:1;direction:rtl;text-align:right;margin:0;min-width:0}.references .book-ol>li>.ltr-item{grid-column:1;grid-row:1;display:block;text-align:left;overflow-wrap:break-word}.references .item-extra{grid-column:1/-1;direction:rtl;text-align:right;padding:0;margin-top:5px}.references li:target{outline:2px solid var(--brass);outline-offset:5px}.references{--reader-size:16px}.references .chapter-nav{font-size:18px}
.callout{margin:30px 0;padding:22px 26px;background:var(--surface);border:1px solid var(--line);border-inline-start:5px solid var(--green);border-radius:10px;box-shadow:0 5px 20px rgba(30,50,40,.035)}.callout p:last-child{margin-bottom:0}.callout.warning{background:var(--warning-bg);color:var(--warning);border-color:color-mix(in srgb,var(--warning) 32%,transparent);border-inline-start-color:var(--warning)}.equation{position:relative;margin:30px 0;padding:24px 28px;text-align:center;white-space:normal;overflow-wrap:anywhere;background:var(--surface-2);border:1px solid var(--line);border-radius:10px;font-family:"DejaVu Sans",Arial,sans-serif;font-size:.94em;line-height:1.8}.invalid-equation{background:var(--warning-bg);border-color:color-mix(in srgb,var(--warning) 40%,transparent);color:var(--warning)}.invalid-label{display:block;direction:rtl;font-family:AcidWeb,sans-serif;font-size:.76em;margin-top:12px;padding-top:10px;border-top:1px solid currentColor}hr{border:0;border-top:1px solid var(--line);margin:48px 0}
.table-wrap{width:100%;overflow-x:auto;overscroll-behavior-inline:contain;margin:28px 0 36px;border:1px solid var(--line);border-radius:10px;background:var(--surface);scrollbar-color:var(--brass) var(--surface-2)}table{width:100%;border-collapse:collapse;font-size:.82em;line-height:1.85;min-width:540px}th,td{padding:13px 15px;text-align:right;vertical-align:top;border-bottom:1px solid var(--line)}th{background:color-mix(in srgb,var(--green) 9%,var(--surface));color:var(--green);font-weight:700;white-space:normal}tr:last-child td{border-bottom:0}tbody tr:nth-child(even){background:color-mix(in srgb,var(--surface-2) 45%,transparent)}td code{white-space:nowrap}.workshop table{font-size:.78em}
.scientific-figure{margin:38px 0 44px;padding:14px 14px 16px;background:var(--surface);border:1px solid var(--line);border-radius:12px;box-shadow:0 8px 28px rgba(30,50,40,.05);break-inside:avoid}.scientific-figure img{display:block;width:100%;border-radius:6px;background:#fffdf8}.scientific-figure figcaption{margin-top:12px;padding:0 8px;color:var(--muted);font-size:.78em;line-height:1.9;text-align:center}.author-figure{margin:24px 0 28px;padding:18px;background:var(--surface);border:1px solid var(--line);border-radius:14px;text-align:center}.author-figure figcaption{color:var(--muted);font-size:.8em;margin-top:10px}.author-portrait{display:block;width:min(240px,100%);height:auto;margin:10px auto 20px;border-radius:12px}.front-author{border-top:4px solid var(--brass)}.figure-index-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin-top:26px}.figure-index-card{display:flex;flex-direction:column;gap:6px;padding:16px 18px;border:1px solid var(--line);border-radius:10px;background:var(--surface);text-decoration:none;line-height:1.8}.figure-index-card:hover{border-color:var(--brass)}.figure-index-card span{font-size:.72em;color:var(--brass)}.figure-index-card strong{font-size:.84em;color:var(--ink)}.chapter-nav{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:64px;padding-top:28px;border-top:1px solid var(--line)}.chapter-nav a{display:flex;flex-direction:column;gap:5px;padding:16px 18px;border:1px solid var(--line);border-radius:10px;text-decoration:none;background:var(--surface);font-size:.78em}.chapter-nav a:hover{border-color:var(--brass)}.chapter-nav span{color:var(--muted);font-size:.85em}.chapter-nav-next{text-align:left}.toc-cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin-top:28px}.toc-card{display:flex;flex-direction:column;gap:5px;padding:18px 20px;border:1px solid var(--line);border-radius:10px;background:var(--surface);color:var(--ink);text-decoration:none;line-height:1.75}.toc-card:hover{border-color:var(--brass);transform:translateY(-1px)}.toc-card span{font-size:.72em;color:var(--brass)}.toc-card strong{font-size:.9em}.book-footer{text-align:center;padding:56px 20px 80px;color:var(--muted);font-size:.78em;border-top:1px solid var(--line)}.book-footer p{text-align:center;margin-bottom:4px}
.scrim{position:fixed;inset:0;z-index:109;background:rgba(8,20,16,.48);backdrop-filter:blur(2px)}.sidebar{position:fixed;z-index:110;top:0;bottom:0;right:0;width:min(410px,92vw);background:var(--surface);border-inline-start:1px solid var(--line);box-shadow:var(--shadow);transform:translateX(105%);transition:transform .22s ease;display:flex;flex-direction:column;font-size:15px;line-height:1.75}.sidebar.open{transform:none}.sidebar-head{height:var(--topbar-h);flex:none;display:flex;align-items:center;justify-content:space-between;padding:0 20px;border-bottom:1px solid var(--line)}.sidebar-quick{display:flex;flex-wrap:wrap;gap:6px;padding:14px 18px;border-bottom:1px solid var(--line)}.sidebar-quick a{font-size:12px;padding:4px 9px;border:1px solid var(--line);border-radius:20px;text-decoration:none}#toc-tree{overflow-y:auto;padding:10px 14px 40px}.toc-section h3{font-size:12px;color:var(--brass);margin:20px 8px 8px}.toc-group{border-bottom:1px solid var(--line)}.toc-group summary{cursor:pointer;list-style:none;padding:12px 8px;font-weight:700;color:var(--ink);display:flex;justify-content:space-between;gap:8px}.toc-group summary::-webkit-details-marker{display:none}.toc-group summary:after{content:"+";color:var(--brass);flex:none}.toc-group[open] summary:after{content:"−"}.toc-count{font-size:10px;color:var(--muted);font-weight:400;margin-inline-start:auto;white-space:nowrap;display:none}.toc-sub{display:flex;flex-direction:column;padding:0 12px 12px}.toc-sub a{padding:6px 10px;color:var(--muted);text-decoration:none;border-inline-start:1px solid var(--line);font-size:13px}.toc-sub a:hover,.toc-sub a.active{color:var(--green);border-inline-start-color:var(--brass);background:var(--surface-2)}.toc-sub .toc-chapter-start{font-weight:700;color:var(--green)}
.search-dialog{width:min(760px,calc(100% - 28px));max-height:min(760px,86vh);padding:0;border:1px solid var(--line);border-radius:14px;background:var(--surface);color:var(--ink);box-shadow:var(--shadow)}.search-dialog::backdrop{background:rgba(8,20,16,.58);backdrop-filter:blur(3px)}.search-head{display:flex;align-items:center;justify-content:space-between;padding:16px 22px;border-bottom:1px solid var(--line)}.search-head h2{margin:0;font-size:20px;color:var(--green)}.search-field{display:block;padding:18px 22px 8px}.search-field input{width:100%;padding:12px 16px;background:var(--bg);color:var(--ink);border:1px solid var(--line);border-radius:9px}.search-hint{font-size:12px;color:var(--muted);padding:0 22px;margin:6px 0 10px;text-align:right}.search-results{overflow-y:auto;max-height:52vh;padding:0 22px 22px}.search-result{display:block;padding:14px 4px;border-top:1px solid var(--line);color:var(--ink);text-decoration:none}.search-result:hover{background:var(--surface-2)}.search-result small{display:block;color:var(--brass);margin-bottom:4px}.search-result span{display:block;font-size:14px;line-height:1.9}.back-top{position:fixed;left:22px;bottom:22px;z-index:80;width:42px;height:42px;border-radius:50%;background:var(--surface);box-shadow:var(--shadow);opacity:0;pointer-events:none;transition:opacity .2s}.back-top.visible{opacity:1;pointer-events:auto}.noscript{position:fixed;bottom:0;left:0;right:0;background:var(--warning-bg);color:var(--warning);padding:10px;text-align:center;z-index:150}
@media(min-width:1320px){#toc-open{display:none}.sidebar{transform:none;width:330px;box-shadow:none}.sidebar.open~*{}body.toc-pinned .sidebar{transform:none}body.toc-pinned main{margin-right:360px;margin-left:36px;width:min(900px,calc(100% - 410px))}body.toc-pinned .scrim{display:none!important}.sidebar-head .icon-button{display:none}.sidebar{width:320px;transform:none}main{width:min(900px,calc(100% - 370px));margin-right:350px;margin-left:20px}.topbar{padding-right:350px}.scrim{display:none!important}.toc-count{display:inline}}
@media(max-width:820px){:root{--reader-size:17px;--topbar-h:58px}.tool-label,.tool-button kbd,.brand-mark{display:none}.topbar{gap:8px;padding:0 10px}.topbar-actions{gap:6px}.brand{font-size:14px}.font-controls button{min-width:32px;padding:0 6px}.pdf-link{padding:0 9px}main{width:min(100% - 26px,960px)}.cover-hero{grid-template-columns:1fr;gap:42px;padding:36px 8px 56px}.cover-art{grid-row:1;width:min(250px,70vw);margin:0 auto}.cover-art img{max-height:none}.cover-copy{text-align:center}.cover-copy>h1{font-size:34px}.author-line{border:0;padding:0}.stats{grid-template-columns:repeat(2,1fr)}.front-section,.chapter{padding:50px 4px}.chapter h2{font-size:1.28em;margin-top:48px}p{text-align:right}.toc-cards,.figure-index-grid{grid-template-columns:1fr}.chapter-nav{grid-template-columns:1fr}.chapter-nav-next{text-align:right}.callout{padding:18px}.table-wrap{border-radius:8px}th,td{padding:11px 12px}.scientific-figure{padding:8px;margin-inline:-4px}.scientific-figure figcaption{font-size:.75em}}
@media(max-width:440px){.brand span:last-child{display:none}.tool-button{padding:0 9px}.font-controls button[data-font="reset"]{display:none}.stats strong{font-size:1.3em}.book-ol>li{font-size:.96em}table{min-width:500px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*:before,*:after{transition:none!important}}
@page{size:A4;margin:18mm 16mm 20mm}
@media print{:root,html[data-theme="dark"]{--bg:#fff;--surface:#fff;--surface-2:#f4f1e9;--ink:#182b25;--muted:#505e58;--green:#174f43;--warning:#8d3527;--warning-bg:#fff0e8;--link:#174f43;--reader-size:10.5pt;color-scheme:light}body{background:#fff;line-height:1.9}.topbar,.reading-progress,.sidebar,.scrim,.search-dialog,.back-top,.chapter-nav,.start-reading,.noscript{display:none!important}main{width:100%;margin:0}.cover-hero{display:flex;min-height:250mm;page-break-after:always;padding:0;align-items:center}.cover-art{order:-1;width:105mm;margin:0 auto}.cover-copy{display:none}.front-section,.chapter{padding:0;border:0;page-break-before:always}.front-section h2,.chapter h1{font-size:22pt}.chapter h2{font-size:15pt;page-break-after:avoid}.chapter h3{font-size:12pt;page-break-after:avoid}p{font-size:10.5pt;orphans:3;widows:3}.table-wrap{overflow:visible;break-inside:auto}table{font-size:8.2pt;min-width:0}thead{display:table-header-group}tr{break-inside:avoid}.scientific-figure,.callout,.equation{box-shadow:none;break-inside:avoid}.scientific-figure img{max-height:155mm;object-fit:contain}a{color:inherit;text-decoration:none}.toc-cards{display:block}.toc-card{break-inside:avoid;margin-bottom:4mm}.book-footer{page-break-before:always}}
'''

JS = r'''
(() => {
  "use strict";
  const root = document.documentElement;
  const $ = (s) => document.querySelector(s);
  const $$ = (s) => [...document.querySelectorAll(s)];
  const store = { get(k){ try{return localStorage.getItem(k)}catch{return null} }, set(k,v){ try{localStorage.setItem(k,v)}catch{} } };
  const sidebar = $("#sidebar"), scrim = $("#scrim"), tocOpen = $("#toc-open");
  const wide = () => matchMedia("(min-width:1320px)").matches;
  let sidebarOpen = false;
  function setToc(open, focus = false){
    sidebarOpen = open;
    sidebar.classList.toggle("open", open);
    sidebar.setAttribute("aria-hidden", wide() ? "false" : String(!open));
    tocOpen.setAttribute("aria-expanded", String(open));
    scrim.hidden = wide() || !open;
    document.body.style.overflow = (!wide() && open) ? "hidden" : "";
    if (focus) (open ? $("#toc-close") : tocOpen).focus();
  }
  function syncTocMode(){
    if (wide()) {
      sidebarOpen = true;
      sidebar.classList.add("open");
      sidebar.setAttribute("aria-hidden","false");
      tocOpen.setAttribute("aria-expanded","true");
      scrim.hidden = true;
      document.body.style.overflow="";
    } else setToc(false);
  }
  tocOpen.addEventListener("click", () => setToc(!sidebarOpen, true));
  $("#toc-close").addEventListener("click", () => setToc(false, true));
  scrim.addEventListener("click", () => setToc(false));
  matchMedia("(min-width:1320px)").addEventListener("change", syncTocMode);
  syncTocMode();
  $$("#toc-tree a").forEach(a => a.addEventListener("click", () => { if(!wide()) setToc(false); }));

  const savedSize = Number(store.get("acid-font-step") || 0);
  let fontStep = Math.max(-2, Math.min(4, Number.isFinite(savedSize) ? savedSize : 0));
  function applyFont(){
    const base = innerWidth <= 820 ? 17 : 18;
    root.style.setProperty("--reader-size", `${base + fontStep}px`);
    $('[data-font="reset"]').textContent = `${100 + fontStep * 6}٪`.replace(/\d/g, d => "۰۱۲۳۴۵۶۷۸۹"[d]);
    store.set("acid-font-step", String(fontStep));
  }
  $$('[data-font]').forEach(btn => btn.addEventListener("click", () => {
    const action = btn.dataset.font;
    fontStep = action === "reset" ? 0 : Math.max(-2, Math.min(4, fontStep + (action === "up" ? 1 : -1)));
    applyFont();
  }));
  applyFont();

  const themeButton = $("#theme-toggle");
  function setTheme(theme){
    root.dataset.theme = theme;
    themeButton.setAttribute("aria-pressed", String(theme === "dark"));
    store.set("acid-theme", theme);
  }
  setTheme(store.get("acid-theme") || (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light"));
  themeButton.addEventListener("click", () => setTheme(root.dataset.theme === "dark" ? "light" : "dark"));

  const dialog = $("#search-dialog"), input = $("#search-input"), results = $("#search-results"), status = $("#search-status");
  const norm = (s) => s.toLocaleLowerCase("fa").replace(/[يى]/g,"ی").replace(/ك/g,"ک").replace(/[۰-۹]/g,d=>"۰۱۲۳۴۵۶۷۸۹".indexOf(d)).replace(/[\u200c\u200d]/g," ").replace(/\s+/g," ").trim();
  const chapterNames = new Map($$(".chapter").map(c => [c.dataset.chapter, c.querySelector("h1")?.textContent.trim() || "بخش"]));
  const index = $$(".book-block").map(el => ({ id:el.id, chapter:el.closest(".chapter")?.dataset.chapter || "", text:el.textContent.replace(/\s+/g," ").trim(), key:norm(el.textContent) })).filter(x => x.text.length > 2);
  let searchTimer;
  function openSearch(){ if(!dialog.open) dialog.showModal(); if(!wide()) setToc(false); setTimeout(()=>input.focus(),30); }
  $("#search-open").addEventListener("click", openSearch);
  $("#search-close").addEventListener("click", () => dialog.close());
  dialog.addEventListener("click", e => { if(e.target === dialog) dialog.close(); });
  input.addEventListener("input", () => { clearTimeout(searchTimer); searchTimer = setTimeout(runSearch, 120); });
  function runSearch(){
    const query = norm(input.value);
    results.replaceChildren();
    if(query.length < 2){ status.textContent = "حداقل دو نویسه بنویسید. ی/ي، ک/ك و ارقام فارسی/لاتین یکسان جست‌وجو می‌شوند."; return; }
    const terms = query.split(" ").filter(Boolean);
    const hits = [];
    for(const item of index){
      let score = 0;
      for(const term of terms){ const at = item.key.indexOf(term); if(at < 0){ score = -1; break; } score += at === 0 ? 3 : 1; }
      if(score >= 0){ hits.push({...item, score}); if(hits.length > 250) break; }
    }
    hits.sort((a,b)=>b.score-a.score);
    const shown = hits.slice(0,40);
    status.textContent = hits.length ? `${hits.length.toLocaleString("fa-IR")} نتیجه${hits.length>40?" — ۴۰ نتیجهٔ نخست نمایش داده می‌شود":""}` : "نتیجه‌ای پیدا نشد؛ واژهٔ کوتاه‌تر یا هم‌معنی دیگری را امتحان کنید.";
    const faDigits = s => String(s).replace(/\d/g,d=>"۰۱۲۳۴۵۶۷۸۹"[d]);
    for(const hit of shown){
      const a = document.createElement("a"); a.className="search-result"; a.href=`#${hit.id}`; a.setAttribute("role","listitem");
      const small = document.createElement("small"); small.textContent = chapterNames.get(hit.chapter) || `فصل ${faDigits(hit.chapter)}`;
      const span = document.createElement("span");
      const rawKey = norm(hit.text); let pos = rawKey.indexOf(terms[0]);
      // Normalization can change whitespace length; use a proportional, bounded snippet around the hit.
      const ratio = rawKey.length ? pos / rawKey.length : 0;
      const center = Math.max(0, Math.min(hit.text.length, Math.round(ratio * hit.text.length)));
      const start = Math.max(0, center - 75), end = Math.min(hit.text.length, center + 155);
      span.textContent = `${start?"…":""}${hit.text.slice(start,end).trim()}${end<hit.text.length?"…":""}`;
      a.append(small,span); a.addEventListener("click",()=>dialog.close()); results.append(a);
    }
  }

  const bar = $("#progress-bar"), backTop = $("#back-top");
  let ticking = false;
  function onScroll(){
    if(ticking) return; ticking = true;
    requestAnimationFrame(() => {
      const max = document.documentElement.scrollHeight - innerHeight;
      bar.style.width = `${max > 0 ? Math.min(100, scrollY / max * 100) : 0}%`;
      backTop.classList.toggle("visible", scrollY > innerHeight * 1.2);
      ticking = false;
    });
  }
  addEventListener("scroll", onScroll, {passive:true}); onScroll();
  backTop.addEventListener("click", () => scrollTo({top:0,behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth"}));
  addEventListener("resize", applyFont, {passive:true});
  document.addEventListener("keydown", e => {
    if(e.key === "/" && !/INPUT|TEXTAREA|SELECT/.test(document.activeElement?.tagName || "") && !e.ctrlKey && !e.metaKey){ e.preventDefault(); openSearch(); }
    if(e.key === "Escape" && sidebarOpen && !wide()) setToc(false,true);
  });

  const headings = $$(".chapter h2[id]");
  if("IntersectionObserver" in window){
    const visible = new Map();
    const observer = new IntersectionObserver(entries => {
      entries.forEach(entry => visible.set(entry.target.id, entry.isIntersecting ? entry.boundingClientRect.top : null));
      const current = [...visible.entries()].filter(([,v])=>v!==null).sort((a,b)=>Math.abs(a[1]-110)-Math.abs(b[1]-110))[0];
      if(!current){ $$("#toc-tree a.active").forEach(a=>a.classList.remove("active")); return; }
      $$("#toc-tree a.active").forEach(a=>a.classList.remove("active"));
      const link = $(`#toc-tree a[href="#${CSS.escape(current[0])}"]`);
      if(link){ link.classList.add("active"); const group = link.closest("details"); if(group && !group.open) group.open = true; }
    }, {rootMargin:"-80px 0px -72% 0px",threshold:[0,1]});
    headings.forEach(h=>observer.observe(h));
  }
  // Open the current chapter in the drawer when arriving through a deep link.
  function openTargetGroup(){
    const target = document.getElementById(decodeURIComponent(location.hash.slice(1)));
    const chapter = target?.closest(".chapter")?.dataset.chapter;
    if(chapter){ const group = $(`.toc-group[data-chapter="${chapter}"]`); if(group) group.open = true; }
  }
  addEventListener("hashchange", openTargetGroup); openTargetGroup();
})();
'''


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=PRODUCTION / "piling-asidi-fa.html")
    args = parser.parse_args()
    report = build_html(args.out)
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
