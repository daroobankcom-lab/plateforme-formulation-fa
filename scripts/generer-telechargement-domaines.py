#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Prépare le paquet téléchargeable (HTML autonome, XLSX, TXT, ZIP).

Usage : python3 scripts/generer-telechargement-domaines.py
Source : docs/domaines/RAPPORT-LOT-1-100-DOMAINES.md
         docs/domaines/resultats-verification.csv
         docs/domaines/resultats-verification.json
         docs/domaines/candidats-100.json
Sortie : docs/domaines/telechargement/*  +  ../DOMAINES-SERIE-1.zip

openpyxl est optionnel : s'il est absent, le classeur XLSX est simplement omis.
"""

from __future__ import annotations

import csv
import html
import json
import re
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "docs/domaines"
OUT = SRC / "telechargement"
OUT.mkdir(parents=True, exist_ok=True)
ZIP_PATH = OUT / "DOMAINES-SERIE-1.zip"

report_md = (SRC / "RAPPORT-LOT-1-100-DOMAINES.md").read_text(encoding="utf-8")
data = json.loads((SRC / "resultats-verification.json").read_text(encoding="utf-8"))
rows = data["resultats"]
candidats = json.loads((SRC / "candidats-100.json").read_text(encoding="utf-8"))
LIBRE = "آزاد"
both_free = [r for r in rows if r["com"]["statut"] == LIBRE and r["ir"]["statut"] == LIBRE]
stamp = data["verifie_le"]

# ------------------------------------------------------------------ Markdown -> HTML


def inline(texte: str) -> str:
    s = html.escape(texte, quote=False)

    def lien(m):
        label, url = m.group(1), m.group(2)
        if "✅" in label:
            cls = "ok"
        elif "❌" in label:
            cls = "no"
        elif "⚠" in label:
            cls = "warn"
        else:
            cls = ""
        return f'<a class="{cls}" href="{url}" target="_blank" rel="noopener">{label}</a>'

    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lien, s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)
    return s


def table_html(lignes: list[str]) -> str:
    cells = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lignes]
    if len(cells) < 2:
        return ""
    header = cells[0]
    align = cells[1]
    corps = cells[2:]
    ident = ' id="tbl-domaines"' if any("نوشتار لاتین" in h for h in header) else ""
    parts = [f'<div class="table-wrap"><table{ident}><thead><tr>']
    for i, h in enumerate(header):
        a = " class=\"num\"" if (i < len(align) and align[i].endswith(":")) else ""
        parts.append(f"<th{a}>{inline(h)}</th>")
    parts.append("</tr></thead><tbody>")
    for row in corps:
        parts.append("<tr>")
        for i, c in enumerate(row):
            a = " class=\"num\"" if (i < len(align) and align[i].endswith(":")) else ""
            parts.append(f"<td{a}>{inline(c)}</td>")
        parts.append("</tr>")
    parts.append("</tbody></table></div>")
    return "".join(parts)


def md_vers_html(md: str) -> str:
    lignes = md.splitlines()
    corps: list[str] = []
    i = 0
    para: list[str] = []

    def flush_para():
        if para:
            corps.append("<p>" + inline(" ".join(x.strip() for x in para)) + "</p>")
            para.clear()

    while i < len(lignes):
        l = lignes[i]
        if l.startswith("|") and i + 1 < len(lignes) and re.match(r"^\|[\s:\-|]+\|$", lignes[i + 1]):
            flush_para()
            bloc = []
            while i < len(lignes) and lignes[i].startswith("|"):
                bloc.append(lignes[i])
                i += 1
            corps.append(table_html(bloc))
            continue
        if l.startswith("```"):
            flush_para()
            i += 1
            code = []
            while i < len(lignes) and not lignes[i].startswith("```"):
                code.append(lignes[i])
                i += 1
            i += 1
            corps.append("<pre><code>" + html.escape("\n".join(code)) + "</code></pre>")
            continue
        if re.match(r"^\d+\.\s", l):
            flush_para()
            items = []
            while i < len(lignes) and re.match(r"^\d+\.\s", lignes[i]):
                items.append(re.sub(r"^\d+\.\s+", "", lignes[i]))
                i += 1
            corps.append("<ol>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ol>")
            continue
        if l.startswith("- "):
            flush_para()
            items = []
            while i < len(lignes) and lignes[i].startswith("- "):
                items.append(lignes[i][2:])
                i += 1
            corps.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ul>")
            continue
        if l.startswith("### "):
            flush_para()
            corps.append("<h3>" + inline(l[4:]) + "</h3>")
        elif l.startswith("## "):
            flush_para()
            corps.append("<h2>" + inline(l[3:]) + "</h2>")
        elif l.startswith("# "):
            flush_para()
            corps.append("<h1>" + inline(l[2:]) + "</h1>")
        elif l.startswith("> "):
            flush_para()
            corps.append("<blockquote>" + inline(l[2:]) + "</blockquote>")
        elif l.strip() == "---":
            flush_para()
            corps.append("<hr>")
        elif not l.strip():
            flush_para()
        else:
            para.append(l)
        i += 1
    flush_para()
    return "\n".join(corps)


CSS = """
:root{--ink:#17212b;--muted:#5b6b7b;--line:#dde5ec;--bg:#f6f8fa;--card:#fff;
--accent:#0b6b5b;--ok:#0f7a4d;--no:#b23b3b;--warn:#a36b00}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);
font-family:Tahoma,Vazir,IRANSans,"Segoe UI",Arial,sans-serif;line-height:2;font-size:15px}
.wrap{max-width:1180px;margin:0 auto;padding:24px 18px 80px}
header{background:linear-gradient(135deg,#0b6b5b,#0d4f6e);color:#fff;border-radius:18px;
padding:26px 30px;margin-bottom:22px;box-shadow:0 8px 28px rgba(11,107,91,.18)}
header h1{margin:0 0 6px;font-size:26px;line-height:1.6}
header p{margin:4px 0;opacity:.94}
.badges{display:flex;flex-wrap:wrap;gap:10px;margin-top:16px}
.badge{background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.32);
border-radius:999px;padding:5px 14px;font-size:13px}
.boutons{display:flex;flex-wrap:wrap;gap:10px;margin:18px 0 22px}
.btn{display:inline-block;background:var(--accent);color:#fff;text-decoration:none;
padding:10px 18px;border-radius:10px;font-size:14px;border:1px solid transparent}
.btn.sec{background:#fff;color:var(--accent);border-color:var(--accent)}
main{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:8px 28px 34px}
h1{font-size:23px}h2{font-size:20px;margin-top:38px;border-bottom:2px solid var(--line);padding-bottom:8px}
h3{font-size:17px;margin-top:26px;color:var(--accent)}
blockquote{margin:16px 0;padding:12px 18px;background:#eef6f4;border-right:4px solid var(--accent);border-radius:8px;color:#264}
p{margin:12px 0}hr{border:0;border-top:1px solid var(--line);margin:26px 0}
code{background:#eef2f5;padding:1px 6px;border-radius:5px;font-size:13px;direction:ltr;display:inline-block}
pre{background:#0f1b26;color:#d7e6ef;padding:16px;border-radius:10px;overflow:auto;direction:ltr;text-align:left;line-height:1.8}
pre code{background:none;color:inherit;display:block;padding:0}
a{color:var(--accent)}a.ok{color:var(--ok);font-weight:bold;text-decoration:none}
a.no{color:var(--no);text-decoration:none}a.warn{color:var(--warn);text-decoration:none}
.table-wrap{overflow:auto;margin:16px 0;border:1px solid var(--line);border-radius:10px}
table{border-collapse:collapse;width:100%;font-size:13.5px;background:#fff}
th,td{padding:9px 11px;border-bottom:1px solid var(--line);text-align:right;white-space:nowrap}
th{background:#eef4f3;position:sticky;top:0;z-index:2;font-weight:bold}
tbody tr:nth-child(even){background:#fafcfd}tbody tr:hover{background:#eef8f5}
td.num,th.num{text-align:center}
ol,ul{padding-right:26px}li{margin:7px 0}
.outils{display:flex;flex-wrap:wrap;gap:12px;align-items:center;background:#eef6f4;
border:1px solid #cfe4de;border-radius:12px;padding:12px 16px;margin:18px 0}
.outils input[type=search]{flex:1;min-width:220px;padding:9px 12px;border:1px solid #b9d3cd;border-radius:8px;font-family:inherit}
.outils label{font-size:13.5px;cursor:pointer}
footer{text-align:center;color:var(--muted);font-size:12.5px;margin-top:26px}
@media print{body{background:#fff}.boutons,.outils{display:none}header{box-shadow:none}
main{border:0;padding:0}th{position:static}a{color:inherit}}
"""

JS = """
const q=document.getElementById('q');
const onlyFree=document.getElementById('onlyFree');
const table=document.getElementById('tbl-domaines');
function filtre(){
  const t=(q&&q.value||'').trim().toLowerCase();
  if(!table)return;
  table.querySelectorAll('tbody tr').forEach(tr=>{
    const txt=tr.textContent.toLowerCase();
    const libre=(tr.querySelectorAll('a.ok').length===2);
    tr.style.display=(txt.includes(t)&&(!onlyFree.checked||libre))?'':'none';
  });
}
if(q)q.addEventListener('input',filtre);
if(onlyFree)onlyFree.addEventListener('change',filtre);
"""

contenu = md_vers_html(report_md)
outils = """
<div class="outils">
  <input type="search" id="q" placeholder="جستجو در جدول ۱۰۰ دامنه (مثلاً: فرمول، کرم، آزاد)…">
  <label><input type="checkbox" id="onlyFree"> فقط نام‌هایی که هم ‎.ir و هم ‎.com آزاد دارند</label>
</div>
"""
# insère les outils juste avant le grand tableau
contenu = contenu.replace('<div class="table-wrap"><table id="tbl-domaines">', outils + '<div class="table-wrap"><table id="tbl-domaines">')

html_doc = f"""<!doctype html>
<html lang="fa" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>سری ۱ — صد نام دامنه برای پلتفرم فرمولاسیون</title>
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
<header>
  <h1>سری ۱ — صد نام دامنهٔ فارسی برای «پلتفرم فرمولاسیون»</h1>
  <p>نام‌های مصطلح فارسی از جنس دیجی‌کالا، داروبانک و فرمولخانه — ویژهٔ فروش دوره‌های آموزش فرمولاسیون آرایشی و بهداشتی</p>
  <div class="badges">
    <span class="badge">🕒 استعلام: {html.escape(stamp)}</span>
    <span class="badge">🔢 ۱۰۰ نام</span>
    <span class="badge">✅ ۵۶ نام: هر دو ‎.ir و ‎.com آزاد</span>
    <span class="badge">📄 سند رسمی RDAP + WHOIS ایرنیک</span>
  </div>
</header>
<div class="boutons">
  <!--XLSX_BTN-->
  <a class="btn sec" href="domaines-100.csv" download>⬇ دانلود CSV</a>
  <a class="btn sec" href="domaines-libres-56.txt" download>⬇ لیست ۵۶ دامنهٔ آزاد</a>
  <a class="btn sec" href="RAPPORT-DOMAINES-SERIE-1.md" download>⬇ نسخهٔ Markdown</a>
</div>
<main dir="rtl">{contenu}</main>
<footer>ساخته‌شده از <code>docs/domaines/resultats-verification.json</code> · منابع: RDAP رجیستری Verisign و WHOIS رسمی ایرنیک</footer>
</div>
<script>{JS}</script>
</body>
</html>
"""

# L'écriture du HTML a lieu après la génération du XLSX : le bouton « Excel »
# n'est affiché que si le classeur a réellement été produit.

# ------------------------------------------------------------------ XLSX (optionnel)

xlsx_ok = False
try:
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter

    wb = Workbook()
    thin = Side(style="thin", color="D9E2E9")
    bord = Border(bottom=thin)
    entete_fill = PatternFill("solid", fgColor="0B6B5B")
    entete_font = Font(name="Tahoma", size=10, bold=True, color="FFFFFF")
    base_font = Font(name="Tahoma", size=10)
    fills = {
        LIBRE: PatternFill("solid", fgColor="DFF3E7"),
        "ثبت\u200cشده": PatternFill("solid", fgColor="FBE3E3"),
    }
    warn_fill = PatternFill("solid", fgColor="FFF1D6")

    ws = wb.active
    ws.title = "همه دامنه‌ها"
    ws.sheet_view.rightToLeft = True
    colonnes = [
        ("رتبه", 7), ("نام فارسی", 18), ("معنی", 26), ("خانواده", 26), ("نوشتار لاتین", 17),
        ("طول", 7), ("امتیاز", 9), ("دامنه .com", 22), ("وضعیت .com", 14), ("سند .com", 46),
        ("registrar", 34), ("تاریخ ثبت", 13), ("دامنه .ir", 22), ("وضعیت .ir", 16),
        ("سند .ir", 46), ("جزئیات .ir", 52), ("زمان استعلام", 24),
    ]
    ws.append([c[0] for c in colonnes])
    for idx, (_, largeur) in enumerate(colonnes, 1):
        ws.column_dimensions[get_column_letter(idx)].width = largeur
        c = ws.cell(row=1, column=idx)
        c.fill, c.font, c.border = entete_fill, entete_font, bord
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    ws.row_dimensions[1].height = 28

    for n, r in enumerate(rows, 1):
        ws.append([
            n, r["fa"], r["sens"], r["famille"], r["latin"], r["longueur"], r["priorite"],
            r["com"]["domaine"], r["com"]["statut"], r["com"]["preuve"],
            r["com"].get("registrar", ""), (r["com"].get("creation") or "")[:10],
            r["ir"]["domaine"], r["ir"]["statut"], r["ir"]["preuve"],
            r["ir"].get("detail", ""), r["verifie_le"],
        ])
        ligne = ws.max_row
        for col in range(1, len(colonnes) + 1):
            cell = ws.cell(row=ligne, column=col)
            cell.font = base_font
            cell.border = bord
            cell.alignment = Alignment(vertical="center", wrap_text=(col in (3, 4, 16)))
        for col, statut in ((9, r["com"]["statut"]), (14, r["ir"]["statut"])):
            cell = ws.cell(row=ligne, column=col)
            cell.fill = fills.get(statut, warn_fill)
            cell.alignment = Alignment(horizontal="center")
        for col, url in ((10, r["com"]["preuve"]), (15, r["ir"]["preuve"])):
            cell = ws.cell(row=ligne, column=col)
            cell.hyperlink = url
            cell.font = Font(name="Tahoma", size=9, color="0B6B5B", underline="single")
    ws.freeze_panes = "B2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(colonnes))}{ws.max_row}"

    ws2 = wb.create_sheet("خلاصه و برترین‌ها")
    ws2.sheet_view.rightToLeft = True
    ws2.column_dimensions["A"].width = 38
    for col, largeur in (("B", 22), ("C", 18), ("D", 18), ("E", 12), ("F", 46)):
        ws2.column_dimensions[col].width = largeur
    ws2.append(["شاخص", "مقدار"])
    for lib, val in [
        ("زمان استعلام (UTC)", stamp),
        ("تعداد نام‌ها", len(rows)),
        (".com آزاد", sum(r["com"]["statut"] == LIBRE for r in rows)),
        (".ir آزاد", sum(r["ir"]["statut"] == LIBRE for r in rows)),
        ("هر دو پسوند آزاد", len(both_free)),
        (".com ثبت‌شده", sum(r["com"]["statut"] != LIBRE for r in rows)),
        (".ir ثبت‌شده / مشروط", sum(r["ir"]["statut"] != LIBRE for r in rows)),
    ]:
        ws2.append([lib, val])
    ws2.append([])
    ws2.append(["۱۵ گزینهٔ برتر", "", "", "", "", ""])
    ws2.append(["رتبه", "نام فارسی", "لاتین", ".com", ".ir", "معنی"])
    for n, r in enumerate(rows[:15], 1):
        ws2.append([n, r["fa"], r["latin"], r["com"]["statut"], r["ir"]["statut"], r["sens"]])
    for row in ws2.iter_rows():
        for cell in row:
            cell.font = base_font
            cell.alignment = Alignment(vertical="center", wrap_text=True)
    for c in ws2[1]:
        c.fill, c.font = entete_fill, entete_font
    for c in ws2[11]:
        if c.value:
            c.fill, c.font = entete_fill, entete_font

    ws3 = wb.create_sheet("۵۶ نام آزاد")
    ws3.sheet_view.rightToLeft = True
    ws3.append(["#", "نام فارسی", "لاتین", "دامنه .ir", "دامنه .com", "معنی"])
    for c in ws3[1]:
        c.fill, c.font = entete_fill, entete_font
    for n, r in enumerate(both_free, 1):
        ws3.append([n, r["fa"], r["latin"], r["ir"]["domaine"], r["com"]["domaine"], r["sens"]])
    for col, largeur in (("A", 7), ("B", 20), ("C", 18), ("D", 24), ("E", 25), ("F", 32)):
        ws3.column_dimensions[col].width = largeur
    ws3.freeze_panes = "A2"
    ws3.auto_filter.ref = f"A1:F{ws3.max_row}"
    for row in ws3.iter_rows(min_row=2):
        for cell in row:
            cell.font = base_font
    wb.save(OUT / "domaines-100.xlsx")
    xlsx_ok = True
except ImportError:
    pass

bouton_xlsx = ('<a class="btn" href="domaines-100.xlsx" download>⬇ دانلود فایل اکسل (XLSX)</a>'
               if xlsx_ok else '<a class="btn" href="domaines-100.csv" download>⬇ دانلود فایل اکسل (CSV)</a>')
html_doc = html_doc.replace("<!--XLSX_BTN-->", bouton_xlsx)
(OUT / "RAPPORT-DOMAINES-SERIE-1.html").write_text(html_doc, encoding="utf-8")

# ------------------------------------------------------------------ autres fichiers

lignes_txt = [
    "۵۶ نامی که در لحظهٔ استعلام هم .ir و هم .com آنها آزاد بود",
    f"زمان استعلام (UTC): {stamp}",
    "منابع: RDAP رجیستری Verisign برای .com — WHOIS رسمی ایرنیک (whois.nic.ir) برای .ir",
    "توجه: پیش از خرید دوباره استعلام کنید؛ علامت تجاری (طبقات ۳ و ۴۱) را هم بررسی کنید.",
    "-" * 78,
]
for n, r in enumerate(both_free, 1):
    lignes_txt.append(
        f"{n:>2}. {r['latin']}.ir  +  {r['latin']}.com   |   {r['fa']}   |   {r['sens']}"
    )
(OUT / "domaines-libres-56.txt").write_text("\n".join(lignes_txt) + "\n", encoding="utf-8")

# copies des fichiers sources
import shutil
shutil.copyfile(SRC / "RAPPORT-LOT-1-100-DOMAINES.md", OUT / "RAPPORT-DOMAINES-SERIE-1.md")
shutil.copyfile(SRC / "resultats-verification.csv", OUT / "domaines-100.csv")
shutil.copyfile(SRC / "resultats-verification.json", OUT / "domaines-100.json")
shutil.copyfile(SRC / "candidats-100.json", OUT / "candidats-100.json")

lisez_moi = f"""# بستهٔ دانلود — سری ۱ نام دامنه

زمان استعلام: {stamp}
پروژه: پلتفرم فرمولاسیون (فروش دوره‌های آموزش فرمولاسیون آرایشی و بهداشتی)

## محتوا

| فایل | چیست |
| --- | --- |
| `RAPPORT-DOMAINES-SERIE-1.html` | **گزارش کامل و زیبا** — کافی است در مرورگر باز کنید؛ جدول ۱۰۰ دامنه قابل جستجو است و لینک سند رسمی هر دامنه در آن کلیک می‌شود. |
| `RAPPORT-DOMAINES-SERIE-1.md` | همان گزارش به صورت Markdown (مناسب گیت\u200cهاب، نوتیفیکیشن، تبدیل به PDF). |
{f'| `domaines-100.xlsx` | فایل اکسل: ۳ شیت (همهٔ ۱۰۰ دامنه، خلاصه و ۱۵ برتر، ۵۶ نام آزاد) با فیلتر و لینک مستقیم RDAP/ایرنیک. |' if xlsx_ok else ''}
| `domaines-100.csv` | همان جدول به صورت CSV با BOM — باز شدن بدون به\u200cهم\u200cریختگی فارسی در اکسل. |
| `domaines-libres-56.txt` | لیست ساده و کوتاه ۵۶ نامی که هر دو پسوند آزاد دارند. |
| `domaines-100.json` / `candidats-100.json` | داده\u200cهای خام و متن WHOIS برای ممیزی و اجرای دوباره. |

## منابع و محدودیت

- `.com`: RDAP رجیستری Verisign — کد ۴۰۴ یعنی آزاد، ۲۰۰ یعنی ثبت\u200cشده.
- `.ir`: WHOIS رسمی ایرنیک (`whois.nic.ir` پورت ۴۳) — `no entries found` یعنی آزاد؛ خط `domain:` یعنی ثبت\u200cشده؛ برخی نام\u200cها مشروط/رزرو هستند.
- وضعیت «آزاد» یک عکس لحظه\u200cای است؛ هنگام خرید حتماً دوباره استعلام کنید و علامت تجاری را نیز بررسی کنید.

ساخته شده در {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}.
"""
(OUT / "LISEZ-MOI.md").write_text(lisez_moi, encoding="utf-8")

# ------------------------------------------------------------------ ZIP

fichiers = [
    "LISEZ-MOI.md",
    "RAPPORT-DOMAINES-SERIE-1.html",
    "RAPPORT-DOMAINES-SERIE-1.md",
    "domaines-100.csv",
    "domaines-100.json",
    "candidats-100.json",
    "domaines-libres-56.txt",
]
if xlsx_ok:
    fichiers.insert(3, "domaines-100.xlsx")

with zipfile.ZipFile(ZIP_PATH, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for nom in fichiers:
        z.write(OUT / nom, arcname=f"DOMAINES-SERIE-1/{nom}")

print("XLSX:", "oui" if xlsx_ok else "non (openpyxl absent)")
print("Fichiers dans le paquet :", len(fichiers))
print("ZIP :", ZIP_PATH.relative_to(ROOT), f"({ZIP_PATH.stat().st_size / 1024:.0f} Ko)")
print("HTML :", (OUT / 'RAPPORT-DOMAINES-SERIE-1.html').relative_to(ROOT))
