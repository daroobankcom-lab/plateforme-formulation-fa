#!/usr/bin/env python3
"""Figures SVG originales du livre « پوست چرب و آکنه » (libellés persans).

Règles de mise en page (contraintes du rendu `scripts/svg_figure.py`) :

  • le texte persan est posé dans une boîte (`rect` de hauteur > 12 px) qui sert
    de conteneur de mise en forme RTL ; il est aligné à droite de cette boîte ;
  • un élément texte ne doit tenir que sur UNE ligne : les libellés sont donc
    courts, et l'espacement vertical est calculé, jamais deviné ;
  • aucun rectangle décoratif ne doit recouvrir la zone d'ancrage d'un texte.

Le module construit chaque figure de haut en bas avec un curseur vertical, ce
qui exclut par construction les chevauchements de textes.
"""
from __future__ import annotations

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "content/livres/pust-charb-akne-fa/images/svg"

INK = "#1b2836"
NAVY = "#132a45"
TEAL = "#1a6b72"
TEAL_L = "#5d9fa4"
SILVER = "#8b9aa8"
PALE = "#eef3f6"
WHITE = "#ffffff"
RULE = "#c9d5dc"
SAND = "#e8e2d6"
ROSE = "#e6d3d3"
CLAY = "#a0705a"

W = 820.0
PAD = 58.0
INNER = W - 2 * PAD


# ------------------------------------------------------------------ primitives
def t(x, y, s, size=14, fill=INK, weight=None, anchor="start"):
    w = f' font-weight="{weight}"' if weight else ""
    return (f'<text direction="rtl" x="{x:.1f}" y="{y:.1f}" font-size="{size}" '
            f'fill="{fill}" text-anchor="{anchor}"{w}>{escape(s)}</text>')


def rect(x, y, w, h, fill, stroke=None, sw=1.0):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}"{s}/>'


def line(x1, y1, x2, y2, color=TEAL, sw=1.6, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{color}" stroke-width="{sw}"{d}/>')


def circle(cx, cy, r, fill, stroke=None, sw=1.0):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}"{s}/>'


def arrow_left(x1, y, x2, color=TEAL):
    head = f'{x2 + 8:.1f},{y - 4.6:.1f} {x2:.1f},{y:.1f} {x2 + 8:.1f},{y + 4.6:.1f}'
    return line(x1, y, x2 + 1, y, color, 1.5) + f'<polygon points="{head}" fill="{color}"/>'


def arrow_up(x, y1, y2, color=TEAL):
    head = f'{x - 4.6:.1f},{y2 + 8:.1f} {x:.1f},{y2:.1f} {x + 4.6:.1f},{y2 + 8:.1f}'
    return line(x, y1, x, y2 + 1, color, 1.5) + f'<polygon points="{head}" fill="{color}"/>'


class Fig:
    """Constructeur vertical : chaque bloc avance le curseur, sans recouvrement."""

    def __init__(self, title, subtitle=""):
        self.title = title
        self.subtitle = subtitle
        self.body: list[str] = []
        self.y = 52.0 if not subtitle else 52.0
        if subtitle:
            self.subtitle_y = 74.0
            self.y = 96.0
        else:
            self.subtitle_y = None
            self.y = 72.0

    # --- blocs ---------------------------------------------------------
    def note(self, text, accent=TEAL, fill=PALE, size=12.4, height=None):
        """Encadré d'une à trois lignes : découpe explicite, aucun retour implicite."""
        max_chars = int((INNER - 40) / (size * 0.545))
        words, lines, cur = text.split(), [], ""
        for w in words:
            trial = (cur + " " + w).strip()
            if len(trial) > max_chars and cur:
                lines.append(cur)
                cur = w
            else:
                cur = trial
        if cur:
            lines.append(cur)
        h = height or (24 + 22 * len(lines))
        self.body.append(rect(PAD, self.y, INNER, h, fill, RULE))
        self.body.append(rect(PAD + INNER - 4, self.y, 4, h, accent))
        y0 = self.y + h / 2 - (len(lines) - 1) * 11 + 3.5
        for i, ln in enumerate(lines):
            self.body.append(t(PAD + INNER - 16, y0 + i * 21, ln, size, INK))
        self.y += h + 14
        return h

    def box(self, x, y, w, h, title, lines, accent=TEAL, fill=WHITE,
            tsize=15, bsize=12.4, bstart=22, bstep=19):
        self.body.append(rect(x, y, w, h, fill, RULE))
        self.body.append(rect(x + w - 4, y, 4, h, accent))
        self.body.append(t(x + w - 16, y + 26, title, tsize, NAVY, 800))
        yy = y + 26 + bstart
        for ln in lines:
            self.body.append(t(x + w - 16, yy, ln, bsize, INK))
            yy += bstep

    def row(self, title, detail, note="", accent=TEAL, fill=WHITE, h=52,
            tsize=14.5, dsize=12.2, nsize=11.8):
        self.body.append(rect(PAD, self.y, INNER, h, fill, RULE))
        self.body.append(rect(PAD + INNER - 5, self.y, 5, h, accent))
        self.body.append(t(PAD + INNER - 18, self.y + 22, title, tsize, NAVY, 800))
        if detail:
            self.body.append(t(PAD + INNER - 18, self.y + 42, detail, dsize, INK))
        if note:
            self.body.append(t(PAD + 330, self.y + 33, note, nsize, accent, 800))
        self.y += h + 8

    def table(self, headers, widths, rows, h=46, header_h=34):
        """Tableau RTL : la première colonne est celle de DROITE."""
        total = sum(widths)
        assert abs(total - INNER) < 0.6, (total, INNER)
        self.body.append(rect(PAD, self.y, INNER, header_h, NAVY))
        right = PAD + INNER
        for head, w in zip(headers, widths):
            self.body.append(t(right - 12, self.y + header_h - 11, head, 12.8, WHITE, 800))
            right -= w
        self.y += header_h
        for i, row in enumerate(rows):
            fill = WHITE if i % 2 == 0 else "#f7f9fa"
            self.body.append(rect(PAD, self.y, INNER, h, fill, RULE))
            right = PAD + INNER
            for cell, w in zip(row, widths):
                self.body.append(t(right - 12, self.y + h / 2 + 4.5, cell, 11.8, INK))
                right -= w
            self.y += h

    def gap(self, h=14):
        self.y += h

    # --- sortie --------------------------------------------------------
    def save(self, name, foot=""):
        total = self.y + (30 if foot else 12)
        head = rect(0, 0, W, 52, NAVY)
        head += rect(W - 88, 16, 4, 20, "#7fc0c3")
        head += t(W - 22, 34, self.title, 20, WHITE, 800)
        if self.subtitle_y:
            head += t(W - 22, self.subtitle_y, self.subtitle, 13, SILVER)
        body = "".join(self.body)
        foot_html = t(W - 22, total - 12, foot, 11, SILVER) if foot else ""
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.0f}" height="{total:.0f}" '
               f'viewBox="0 0 {W:.0f} {total:.0f}" font-family="Vazirmatn, sans-serif">'
               f'<title>{escape(self.title)}</title>' + rect(0, 0, W, total, WHITE)
               + head + body + foot_html + "</svg>\n")
        (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")


def cards_row(fig, items, top, card_h=104, gap=10):
    """Range des cartes de gauche à droite (RTL : première carte à droite)."""
    n = len(items)
    cw = (INNER - gap * (n - 1)) / n
    for i, (title, lines, accent) in enumerate(items):
        x = PAD + (n - 1 - i) * (cw + gap)
        fig.box(x, top, cw, card_h, title, lines, accent)


# ------------------------------------------------------------------- figures
def f1_peau():
    f = Fig("ساختار لایه‌های پوست", "برش شماتیک: از لایهٔ شاخی تا هیپودرم")
    bands = [
        ("لایهٔ شاخی — سد نهایی", 30, "#e6eef1"),
        ("اپیدرم زنده — بازسازی و کراتینیزاسیون", 54, "#d7e5e8"),
        ("درم — کلاژن، عروق و پایهٔ فولیکول", 150, "#f1e8dc"),
        ("هیپودرم — بافت چربی و بالشتک", 56, "#f6efef"),
    ]
    y = f.y
    # dessin du follicule côté gauche, textes à droite : aucune collision
    for label, h, fill in bands:
        f.body.append(rect(PAD, y, INNER, h, fill))
        f.body.append(line(PAD, y + h, PAD + INNER, y + h, RULE, 0.7))
        f.body.append(t(PAD + INNER - 14, y + h / 2 + 5, label, 13.2, INK))
        y += h
    top = f.y
    fx = PAD + 150
    f.body.append(rect(fx - 12, top - 30, 24, 30 + 118, "#f7f2ea", "#c8b79c"))
    f.body.append(rect(fx - 4, top - 24, 8, 140, "#8d7355"))
    f.body.append(circle(fx + 76, top + 96, 26, "#e3d3b8", "#b49a77"))
    f.body.append(circle(fx + 50, top + 124, 18, "#e3d3b8", "#b49a77"))
    f.body.append(circle(fx + 100, top + 122, 16, "#e3d3b8", "#b49a77"))
    f.body.append(t(fx + 250, top + 168, "غدهٔ سباسه و کانال فولیکول", 11.8, "#8a7256"))
    f.body.append(circle(PAD + 250, top + 136, 16, "#dfe9ec", TEAL_L))
    f.body.append(t(PAD + 430, top + 176, "غدهٔ عرق اکرین", 11.4, TEAL))
    f.body.append(line(PAD + 40, top + 148, PAD + 200, top + 148, "#c58d8d", 2.6))
    f.body.append(t(PAD + 200, top + 172, "شبکهٔ عروقی", 11.4, "#a17070"))
    f.y = y + 22
    f.note("ضخامت اپیدرم روی صورت حدود ۰٫۱ میلی‌متر است؛ نازکی آن، دلیل تحمل پایین‌تر این ناحیه در برابر مواد فعال است.")
    f.save("sakhtar-layehaye-pust",
           "شکل شماتیک است؛ نسبت ضخامت‌ها واقعی نیست. واحد پیلوسباسه در فصل ۲ کامل می‌شود.")


def f2_pilosebase():
    f = Fig("واحد پیلوسباسه", "کانال مشترک مو و غدهٔ سباسه")
    top = f.y
    dh = 250
    f.body.append(rect(PAD, top, 360, dh, "#f7f1e9", RULE))
    f.body.append(rect(PAD, top, 360, 40, "#e6eef1"))
    f.body.append(t(PAD + 346, top + 26, "اپیدرم و دهانهٔ فولیکول", 12.4, INK))
    cx = PAD + 180
    f.body.append(rect(cx - 15, top + 40, 30, dh - 40, "#efe4d3", "#c8b79c"))
    f.body.append(rect(cx - 5, top + 8, 10, dh - 8, "#8d7355"))
    f.body.append(circle(cx + 70, top + 118, 28, "#e6d7bd", "#b49a77"))
    f.body.append(circle(cx + 46, top + 152, 20, "#e6d7bd", "#b49a77"))
    f.body.append(circle(cx + 94, top + 154, 17, "#e6d7bd", "#b49a77"))
    f.body.append(line(cx + 15, top + 104, cx + 56, top + 112, "#b49a77", 4))
    f.body.append(t(cx + 130, top + 226, "غدهٔ سباسه", 11.8, "#8a7256"))
    f.body.append(t(cx - 40, top + 226, "مجرای مشترک", 11.8, TEAL))
    # colonne de fiches à droite du dessin
    rx, rw = PAD + 378, INNER - 378
    f.box(rx, top, rw, 74, "غدهٔ سباسه", ["سبوسیت‌ها با پرشدن چربی، هولوكرین می‌ریزند."], "#b49a77", WHITE, 14.5, 11.8)
    f.box(rx, top + 82, rw, 74, "مجرای فولیکول", ["مسیر مشترک سبوم و کراتین؛ محل تشکیل کومدون."], TEAL, WHITE, 14.5, 11.8)
    f.box(rx, top + 164, rw, 88, "غلاف فولیکول", ["ادامهٔ اپیدرم است؛ هدف اصلی", "کراتینیزاسیون غیرطبیعی."], TEAL, WHITE, 14.5, 11.8, 24, 18)
    f.y = top + dh + 20
    f.note("دهانهٔ مشترک سه پیامد دارد: بسته‌شدن کراتینی، بستر بی‌هوازی برای C. acnes، و نشت سبوم به درم که پاسخ التهابی می‌سازد.")
    f.save("vahod-pilosebase", "طرح آموزشی؛ نه تصویر بافت‌شناختی واقعی.")


def f3_sebum():
    f = Fig("ترکیب تقریبی لیپیدهای سبوم", "سهم تقریبی هر خانوادهٔ لیپیدی")
    bar_y = f.y
    parts = [
        ("تری‌گلیسرید و اسید چرب آزاد", 57, "#1a6b72"),
        ("استرهای مومی", 26, "#5d9fa4"),
        ("اسکوالن", 12, "#9fc4c7"),
        ("کلسترول و استرهای آن", 3, "#c9b79a"),
        ("سایر", 2, "#b9c3cb"),
    ]
    x = PAD + INNER
    for label, pct, color in parts:
        w = INNER * pct / 100
        f.body.append(rect(x - w, bar_y, w, 42, color))
        if pct >= 10:
            f.body.append(t(x - 10, bar_y + 27, f"{pct}%", 14, WHITE, 800))
        x -= w
    f.y = bar_y + 62
    for label, pct, color in parts:
        f.body.append(rect(PAD, f.y, INNER, 34, WHITE, RULE))
        f.body.append(rect(PAD + INNER - 16, f.y + 10, 14, 14, color))
        f.body.append(t(PAD + INNER - 28, f.y + 22, f"{label}", 12.6, INK))
        f.body.append(t(PAD + 320, f.y + 22, f"حدود {pct}٪ وزن لیپید", 12.2, NAVY, 800))
        f.y += 38
    f.gap(10)
    f.note("سبوم غنی از تری‌گلیسرید است؛ لیپاز باکتری، اسیدهای چرب آزاد و التهاب می‌سازد. اسکوالن نیز مستعد اکسایش است.")
    f.save("tarkib-sebum", "مقادیر گردشده از داده‌های مرورها؛ بین افراد و نواحی بدن تغییر می‌کند.")


def f4_axe():
    f = Fig("محور تنظیم تولید سبوم", "از سیگنال هورمونی تا ترشح سبوم")
    steps = [("هورمون", "آندروژن، IGF-1"), ("گیرنده", "روی سبوسیت"),
             ("رونویسی", "فاکتورهای هسته‌ای"), ("لیپوژنز", "آنزیم‌های ساخت"),
             ("ترشح", "هولوكرین")]
    top = f.y
    n = len(steps)
    gap = 26
    cw = (INNER - gap * (n - 1)) / n
    for i, (title, sub) in enumerate(steps):
        x = PAD + (n - 1 - i) * (cw + gap)
        f.body.append(rect(x, top, cw, 96, WHITE, RULE))
        f.body.append(rect(x, top, cw, 4, TEAL))
        f.body.append(t(x + cw / 2, top + 38, title, 14.5, NAVY, 800, "middle"))
        f.body.append(t(x + cw / 2, top + 62, sub, 11.6, INK, None, "middle"))
        if i < n - 1:
            f.body.append(arrow_left(x - 1, top + 48, x - gap + 4))
    f.y = top + 118
    f.box(PAD, f.y, INNER / 2 - 6, 104, "چه چیزی سبوم را زیاد می‌کند",
          ["آندروژن و حساسیت گیرنده", "IGF-1 و انسولین بالا", "استرس مزمن", "گرما و رطوبت"], TEAL, WHITE, 14.5, 12, 22, 19)
    f.box(PAD + INNER / 2 + 6, f.y, INNER / 2 - 6, 104, "چه چیزی کم می‌کند",
          ["داروهای آنتی‌آندروژن", "ایزوترتینوئین (دارویی)", "نیاسین‌امید (اثر محدود)", "کنترل قند خون"], SILVER, WHITE, 14.5, 12, 22, 19)
    f.y += 118
    f.note("کاهش تولید سبوم با محصول آرایشی محدود و موقتی است؛ «چرب‌زدایی کامل» هدف واقع‌بینانه‌ای نیست.")
    f.save("mehvar-tanzim-sebum", "زنجیرهٔ مفهومی؛ هر پیکان یک گام تنظیمی است، نه یک رابطهٔ یک‌به‌یک.")


def f5_matris():
    f = Fig("ماتریس تفکیک وضعیت پوست", "محور افقی: ترشح سبوم · محور عمودی: آب لایهٔ شاخی")
    top = f.y
    cw = (INNER - 14) / 2
    ch = 104
    cells = [
        (0, "چرب و دهیدراته", ["براقی + کشیدگی", "پس از شست‌وشوی تند"], "#f4efe6", "#a8875a"),
        (1, "چرب و آبرسان‌کافی", ["براقی بدون کشیدگی", "تحمل نسبتاً خوب"], "#eaf2f3", TEAL),
        (2, "خشک و دهیدراته", ["کشیدگی و تحریک", "نه لزوماً کم‌سبوم"], "#f2eeee", "#a46f6f"),
        (3, "نرمال یا مختلط", ["ناحیهٔ T چرب", "گونه‌ها متعادل"], "#eef4ef", "#5f8a6e"),
    ]
    for idx, title, lines, fill, accent in cells:
        col, row = idx % 2, idx // 2
        x = PAD + (1 - col) * (cw + 14)
        y = top + row * (ch + 14)
        f.box(x, y, cw, ch, title, lines, accent, fill, 15.5, 12.4, 24, 20)
    f.y = top + 2 * ch + 28
    f.note("«چرب» و «دهیدراته» دو محور مستقل‌اند؛ پوست چرب می‌تواند دهیدراته باشد و شست‌وشوی قوی‌تر، مشکل را بدتر می‌کند.")
    f.save("matris-anva-pust", "چهار وضعیت بالینی-آرایشی؛ تشخیص بیماری پوستی همچنان با پزشک است.")


def f6_chahar():
    f = Fig("چهار ضلع پاتوفیزیولوژی آکنه", "مدل مفهومی؛ هر مداخله یک یا دو ضلع را هدف می‌گیرد")
    top = f.y
    n, gap = 2, 14
    cw = (INNER - gap) / n
    ch = 92
    items = [
        ("۱. افزایش سبوم", ["تولید بیشتر و تغییر ترکیب"], TEAL),
        ("۲. کراتینیزاسیون", ["بسته‌شدن مجرا و میکروکومدون"], TEAL_L),
        ("۳. Cutibacterium acnes", ["تکثیر در محیط بی‌هوازی فولیکول"], "#5f8a6e"),
        ("۴. التهاب", ["سیتوکین، نوتروفیل و ضایعه"], CLAY),
    ]
    for i, (title, lines, accent) in enumerate(items):
        col, row = i % 2, i // 2
        x = PAD + (1 - col) * (cw + gap)
        f.box(x, top + row * (ch + gap), cw, ch, title, lines, accent, WHITE, 15, 12.2, 26, 18)
    f.y = top + 2 * ch + gap + 22
    f.note("مداخلهٔ تک‌ضلعی پاسخ ناقص می‌دهد: لایه‌بردار و رتینوئید (ضلع ۲)، بنزوئیل پرکساید (۳ و ۴)، کنترل سبوم و رژیم (۱).")
    f.save("chahar-zaviye-akne", "وزن نسبی هر ضلع بین بیماران متفاوت است.")


def f7_seyr():
    f = Fig("از کومدون تا اسکار", "پنج گام احتمالی تکامل ضایعه")
    stages = [
        ("گام ۱ — میکروکومدون", "بسته‌شدن مجرا؛ با چشم دیده نمی‌شود", PALE, TEAL),
        ("گام ۲ — کومدون بسته", "سرسفید؛ برجستگی کوچک و بدون التهاب", PALE, TEAL),
        ("گام ۳ — کومدون باز", "سرسیاه؛ اکسایش ملانین و لیپید", PALE, TEAL),
        ("گام ۴ — پاپول و پوسچول", "التهاب و تجمع نوتروفیل", "#f6ece8", CLAY),
        ("گام ۵ — ندول و کیست", "نشت به درم؛ خطر اسکار", "#f4e6e6", "#a04f4f"),
    ]
    for title, detail, fill, accent in stages:
        f.row(title, detail, accent=accent, fill=fill, h=50)
    f.gap(8)
    f.box(PAD, f.y, INNER / 2 - 6, 92, "ضایعهٔ التهابی ≠ عفونت",
          ["پوسچول آکنه تجمع نوتروفیل است،", "نه عفونت پوستی."], TEAL, WHITE, 14.2, 12, 24, 18)
    f.box(PAD + INNER / 2 + 6, f.y, INNER / 2 - 6, 92, "خطر اسکار",
          ["هرچه التهاب عمیق‌تر و طولانی‌تر،", "خطر اسکار بیشتر."], "#a04f4f", WHITE, 14.2, 12, 24, 18)
    f.y += 106
    f.note("تبدیل کومدون به ضایعهٔ التهابی می‌تواند در چند روز رخ دهد؛ دلیل توصیه به شروع زودهنگام در آکنهٔ کومدونی همین است.")
    f.save("seyr-takamole-zabheh", "مسیر احتمالی است؛ همهٔ ضایعات این زنجیره را طی نمی‌کنند.")


def f8_shaddat():
    f = Fig("طبقه‌بندی شدت آکنه", "از خفیف تا کونگلوباتا و مسیر تصمیم")
    rows = [
        ("خفیف", "کومدون پراکنده · کمتر از ۲۰ ضایعهٔ التهابی", "مراقبت خانگی + مشورت داروساز", "#5f8a6e"),
        ("متوسط", "پاپول و پوسچول · ۲۰ تا ۵۰ ضایعه", "ارزیابی پزشک؛ درمان ترکیبی", "#a8875a"),
        ("شدید", "ندول و کیست · بیش از ۵۰ ضایعه", "ارجاع به متخصص پوست", "#b0704f"),
        ("بسیار شدید", "کونگلوباتا · ضایعات به‌هم‌پیوسته", "درمان تخصصی؛ خطر اسکار بالا", "#a04f4f"),
    ]
    for title, detail, action, accent in rows:
        f.row(title, detail, note=action, accent=accent, h=54)
    f.gap(10)
    f.note("شدت، انتخاب مسیر را تعیین می‌کند: آکنهٔ خفیف کومدونی با لایه‌بردار و رتینوئید بدون نسخه مدیریت‌شدنی است.")
    f.save("tabaghebandi-shaddat", "آستانه‌های شمارشی تقریبی‌اند؛ در مطالعات، معیارهای مختلفی به کار می‌رود.")


def f9_microbiome():
    f = Fig("میکروبیوم و Cutibacterium acnes", "تعادل همراه در برابر هم‌بستگی با آکنه")
    top = f.y
    cw = (INNER - 14) / 2
    ch = 176
    f.body.append(rect(PAD + cw + 14, top, cw, ch, "#eef4f2", RULE))
    f.body.append(t(PAD + cw + 14 + cw - 16, top + 28, "تعادل همراه", 14.5, "#3f6b52", 800))
    for i, s in enumerate(["C. acnes در تعادل", "استافیلوکوک همراه", "تنوع نسبی حفظ‌شده", "سد سالم و pH اسیدی"]):
        f.body.append(t(PAD + cw + 14 + cw - 16, top + 56 + i * 24, "• " + s, 12.2, INK))
    f.body.append(rect(PAD, top, cw, ch, "#f6ece8", RULE))
    f.body.append(t(PAD + cw - 16, top + 28, "هم‌بستگی با آکنه", 14.5, "#9a5f4f", 800))
    for i, s in enumerate(["غلبهٔ ریبوتایپ خاص", "بیوفیلم در فولیکول", "کاهش تنوع میکروبی", "فعال‌سازی ایمنی ذاتی"]):
        f.body.append(t(PAD + cw - 16, top + 56 + i * 24, "• " + s, 12.2, INK))
    f.y = top + ch + 20
    f.note("«حذف کامل باکتری» هدف درستی نیست؛ C. acnes در پوست سالم هم حضور دارد. هدف، کاهش فعالیت التهابی است.")
    f.save("mikrobiom-va-akne", "هم‌بستگی، علیت نیست؛ نقشهٔ میکروبیوم بین افراد تفاوت زیادی دارد.")


def f10_taghzie():
    f = Fig("مسیر تغذیه — انسولین — سبوم", "زنجیرهٔ فرضیه‌ای با شواهد درهم")
    steps = [
        ("کربوهیدرات تصفیه‌شده و قند", "بار گلیسمی بالا"),
        ("لبنیات کم‌چرب", "پاسخ انسولین‌تروپیک"),
        ("افزایش انسولین و IGF-1", "سیگنال رشد"),
        ("فعال‌سازی mTORC1", "مسیر متابولیک"),
        ("لیپوژنز در سبوسیت", "سنتز چربی"),
        ("افزایش سبوم و التهاب", "پیامد فرضی"),
    ]
    for i, (title, sub) in enumerate(steps):
        f.body.append(rect(PAD, f.y, INNER, 44, WHITE, RULE))
        f.body.append(rect(PAD, f.y, 5, 44, TEAL if i < 3 else CLAY))
        f.body.append(t(PAD + INNER - 16, f.y + 27, title, 13.4, NAVY, 800))
        f.body.append(t(PAD + 300, f.y + 27, sub, 11.8, TEAL if i < 3 else CLAY))
        if i < len(steps) - 1:
            f.body.append(arrow_up(PAD + 30, f.y + 46, f.y + 52, SILVER))
        f.y += 52
    f.gap(6)
    f.box(PAD, f.y, INNER / 2 - 6, 96, "سطح شواهد",
          ["کارآزمایی‌های کوچک با رژیم", "کم‌قند: کاهش متوسط شمار", "ضایعه، وابسته به پایبندی."], TEAL, WHITE, 14.2, 12, 24, 18)
    f.box(PAD + INNER / 2 + 6, f.y, INNER / 2 - 6, 96, "ترجمهٔ عملی",
          ["حذف کامل توصیه نمی‌شود؛", "تغییر تدریجی، ثبت هفتگی", "ضایعه، قطع تغییر بی‌اثر."], TEAL, WHITE, 14.2, 12, 24, 18)
    f.y += 108
    f.note("رژیم غذایی جایگزین درمان دارویی آکنهٔ متوسط تا شدید نیست؛ در اختلالات خوردن، محدودیت غذایی توصیه نمی‌شود.", CLAY, "#f6ece8")
    f.save("masir-taghzie-igf1", "شدت اثر، متوسط و فردی است.")


def f11_tafriq():
    f = Fig("تشخیص افتراقی ضایعات صورت", "پنج تشخیص شایع و نشانهٔ کلیدی هر یک")
    f.table(
        ["تشخیص", "نشانهٔ کلیدی", "ناحیهٔ شایع"],
        [180, INNER - 180 - 150, 150],
        [
            ("آکنه", "کومدون + ضایعهٔ التهابی", "صورت، سینه، پشت"),
            ("روزاسه", "قرمزی مرکزی و تلانژکتازی", "گونه‌ها و بینی"),
            ("فولیکولیت", "پاپول یک‌شکل فولیکولی", "ساق، ریش، پشت"),
            ("کراتوز پیلاریس", "برجستگی زبر فولیکولی", "بازوی خارجی، ران"),
            ("میلیا", "کیست سفید سخت بدون قرمزی", "اطراف چشم، گونه"),
        ], h=48)
    f.gap(12)
    f.note("اگر پاسخ به درمان استاندارد آکنه در ۸ تا ۱۲ هفته رخ نداد، تشخیص باید بازبینی شود؛ ادامهٔ درمان بدون بازبینی، خطای رایج است.", CLAY, "#f6ece8")
    f.save("tafriq-tashkhisi", "جدول آموزشی؛ تشخیص نهایی با معاینهٔ بالینی و در موارد لازم آزمایش است.")


def f12_keratolitik():
    f = Fig("مقایسهٔ لایه‌بردارها", "BHA، AHA و PHA: حلالیت، پنجرهٔ کاری و تحمل")
    top = f.y
    items = [
        ("BHA — سالیسیلیک اسید", ["لیپوفیل · نفوذ فولیکولی", "pH کاری ۳ تا ۴", "۱ تا ۲٪ در محصول", "کومدونولیتیک", "تحریک متوسط"], TEAL),
        ("AHA — گلیکولیک/لاکتیک", ["آبدوست · سطح اپیدرم", "pH کاری ۳٫۵ تا ۴", "۵ تا ۱۰٪", "بازسازی سطح", "حساسیت به آفتاب"], "#5f8a6e"),
        ("PHA — گلوکونولاکتون", ["مولکول بزرگ · نفوذ کند", "pH ۳٫۵ تا ۴", "۴ تا ۱۰٪", "تحمل بالاتر", "اثر کندتر"], SILVER),
    ]
    n, gap = 3, 10
    cw = (INNER - gap * 2) / n
    for i, (title, lines, accent) in enumerate(items):
        x = PAD + (n - 1 - i) * (cw + gap)
        f.body.append(rect(x, top, cw, 168, WHITE, RULE))
        f.body.append(rect(x, top, cw, 5, accent))
        f.body.append(t(x + cw - 12, top + 30, title, 13.2, NAVY, 800))
        for k, ln in enumerate(lines):
            f.body.append(t(x + cw - 12, top + 56 + k * 21, ln, 11.6, INK))
    f.y = top + 190
    f.box(PAD, f.y, INNER, 88, "منطق ترکیب",
          ["هر سه، کراتینوسیت سطحی را تحت تأثیر قرار می‌دهند؛ جمع کردن دو لایه‌بردار در یک نوبت، تحریک را جمع می‌کند نه اثر را.",
           "توالی ایمن: یک لایه‌بردار در هر نوبت، فاصلهٔ حداقل ۲۴ ساعت با رتینوئید، و آبرسان ترمیم‌کننده در همان روتین."],
          TEAL, PALE, 14.5, 12, 24, 20)
    f.y += 102
    f.note("اثربخشی به درصد اسید آزاد و pH بستگی دارد؛ افزایش pH برای «ملایم‌تر شدن»، اغلب اثر را از بین می‌برد.")
    f.save("moghaieseye-keratolitik", "بازهٔ درصد و pH، رویهٔ رایج فرمولاسیون است، نه الزام قانونی یکسان در همهٔ بازارها.")


def f13_niacinamide():
    f = Fig("مسیرهای نیاسین‌امید", "چهار سازوکار مطرح در پوست")
    top = f.y
    items = [
        ("کاهش انتقال ملانوزوم", ["کاهش لکهٔ پس از التهاب"], TEAL),
        ("افزایش سنتز سرامید", ["بهبود عملکرد سد"], TEAL_L),
        ("کاهش ترشح سبوم", ["اثر متوسط و وابسته به غلظت"], "#5f8a6e"),
        ("اثر ضدالتهابی", ["کاهش قرمزی و تحریک"], CLAY),
    ]
    cw = (INNER - 14) / 2
    for i, (title, lines, accent) in enumerate(items):
        col, row = i % 2, i // 2
        x = PAD + (1 - col) * (cw + 14)
        f.box(x, top + row * 96, cw, 86, title, lines, accent, WHITE, 14.5, 12, 24, 18)
    f.y = top + 2 * 96 + 10
    f.note("نیاسین‌امید در pH نزدیک خنثی پایدار است؛ در pH پایین و گرما می‌تواند به نیکوتینیک اسید هیدرولیز شود که قرمزی می‌سازد.")
    f.save("masirhaye-niacinamide", "اندازهٔ اثر هر مسیر یکسان نیست.")


def f14_retinoid():
    f = Fig("نردبان رتینوئیدها", "از استر ملایم تا ترتینوئین؛ تبدیل زیستی و تحریک")
    steps = [
        ("رتینیل استر", "ملایم‌ترین؛ تبدیل چندمرحله‌ای", "#eaf2f3"),
        ("رتینول", "دو مرحله اکسایش تا فعال", "#dcebee"),
        ("رتینال", "یک مرحله تا ترتینوئین", "#cfe3e7"),
        ("ترتینوئین", "مستقیم و قوی‌ترین؛ دارویی", "#c2dade"),
        ("آداپالن / تازاروتن", "مشتق سنتزی با پروفایل ویژه", "#f2e9dc"),
    ]
    left = 0.0
    for name, desc, fill in steps:
        h = 46
        x = PAD + left
        f.body.append(rect(x, f.y, INNER - left, h, fill, RULE))
        f.body.append(t(PAD + INNER - 16, f.y + 29, name, 14.2, NAVY, 800))
        f.body.append(t(PAD + 330, f.y + 29, desc, 11.8, INK))
        left += 16
        f.y += h + 6
    f.gap(8)
    f.box(PAD, f.y, INNER / 2 - 6, 96, "قدرت و تحریک، هم‌جهت‌اند",
          ["هرچه تبدیل کمتر، تحریک کمتر", "و اثر کندتر. افزایش غلظت", "معادل پرش به مشتق قوی‌تر نیست."], TEAL, WHITE, 14.2, 12, 24, 18)
    f.box(PAD + INNER / 2 + 6, f.y, INNER / 2 - 6, 96, "نکات فرمول",
          ["حساس به نور، گرما و اکسیژن؛", "بستهٔ بدون هوا، آنتی‌اکسیدان", "و افزودن در آخرین مرحلهٔ سرد."], "#a8875a", WHITE, 14.2, 12, 24, 18)
    f.y += 110
    f.note("رتینول و مشتقات آن در اتحادیهٔ اروپا سقف غلظت دارند (۰٫۳٪ معادل رتینول در محصولات صورت)؛ ترتینوئین داروست.", CLAY, "#f6ece8")
    f.save("nardebane-retinoid", "ترتیب بر پایهٔ تبدیل زیستی و پروفایل تحریک است.")


def f15_azelaic():
    f = Fig("آزلائیک اسید و بنزوئیل پرکساید", "دو سازوکار مکمل با پروفایل تحمل متفاوت")
    top = f.y
    cw = (INNER - 14) / 2
    ch = 168
    f.body.append(rect(PAD + cw + 14, top, cw, ch, WHITE, RULE))
    f.body.append(rect(PAD + cw + 14, top, cw, 5, TEAL))
    f.body.append(t(PAD + cw + 14 + cw - 16, top + 30, "آزلائیک اسید ۱۰ تا ۲۰٪", 13.6, NAVY, 800))
    for i, s in enumerate(["ضدباکتری باکتریواستاتیک", "کومدولیتیک ملایم", "مهار تیروزیناز و کاهش PIH", "سوزش گذرا در شروع"]):
        f.body.append(t(PAD + cw + 14 + cw - 16, top + 58 + i * 24, "• " + s, 11.8, INK))
    f.body.append(rect(PAD, top, cw, ch, WHITE, RULE))
    f.body.append(rect(PAD, top, cw, 5, CLAY))
    f.body.append(t(PAD + cw - 16, top + 30, "بنزوئیل پرکساید ۲٫۵ تا ۵٪", 13.6, NAVY, 800))
    for i, s in enumerate(["اکسیدان قوی و ضدباکتری", "کاهش مقاومت آنتی‌بیوتیکی", "کومدولیتیک و ضدالتهاب", "خشکی و حساسیت شایع"]):
        f.body.append(t(PAD + cw - 16, top + 58 + i * 24, "• " + s, 11.8, INK))
    f.y = top + ch + 20
    f.box(PAD, f.y, INNER, 84, "منطق ترکیب",
          ["سه سازوکار مکمل‌اند، اما در یک نوبت تحریک جمع می‌شود: BPO نقطه‌ای صبح، آزلائیک یا رتینوئید شب، با فاصلهٔ زمانی.",
           "در همهٔ موارد، آبرسان ترمیم‌کننده بخشی از روتین است، نه گزینهٔ اختیاری."], TEAL, PALE, 14.5, 12, 24, 20)
    f.y += 98
    f.note("BPO در تماس با پارچه و مو سفیدکنندگی می‌کند؛ مصرف هم‌زمان با رتینوئید در یک لایه، تحریک را به‌شدت بالا می‌برد.", CLAY, "#f6ece8")
    f.save("azelaic-va-bpo", "غلظت‌ها بازهٔ رایج محصولات است؛ وضعیت مقرراتی در بازارها متفاوت است.")


def f16_sad():
    f = Fig("سد لیپیدی پوست", "مدل آجر و ملات در لایهٔ شاخی")
    top = f.y
    band_h = 120
    f.body.append(rect(PAD, top, INNER, band_h, "#f7f2ea", RULE))
    for row in range(3):
        for col in range(6):
            x = PAD + INNER - 26 - col * 120 - (52 if row % 2 else 0)
            y = top + 12 + row * 33
            if x < PAD + 6:
                continue
            f.body.append(rect(x - 104, y, 104, 26, "#e3d6c2", "#c8b79c", 0.8))
    f.body.append(t(PAD + 250, top + band_h - 10, "کراتینوسیت‌های لایهٔ شاخی", 11.2, "#8a7256"))
    f.y = top + band_h + 16
    cw = (INNER - 20) / 3
    items = [
        ("سرامیدها", ["حدود نیمی از لیپید", "بین‌سلولی؛ چند خانواده"], TEAL),
        ("کلسترول", ["نقش ساختاری", "نسبت مولی مهم است"], "#a8875a"),
        ("اسیدهای چرب", ["زنجیرهٔ بلند", "برای نظم لایه‌ای"], SILVER),
    ]
    for i, (title, lines, accent) in enumerate(items):
        x = PAD + (2 - i) * (cw + 10)
        f.box(x, f.y, cw, 86, title, lines, accent, WHITE, 14.2, 11.8, 24, 18)
    f.y += 100
    f.note("پوست چرب هم می‌تواند سد آسیب‌دیده داشته باشد؛ شست‌وشوی قوی و اسید زیاد، پاسخ جبرانی سبوم را بیشتر می‌کند.")
    f.save("sad-lipidi-pust", "نسبت‌های مولی در منابع مختلف گزارش شده؛ شکل، شماتیک است.")


def f17_komedogenik():
    f = Fig("مقیاس کومدوژنیسیتی", "از صفر تا پنج؛ و آنچه مهم‌تر از این عدد است")
    top = f.y
    cells = [("۰", "بدون گزارش"), ("۱", "کمترین"), ("۲", "کم"), ("۳", "متوسط"), ("۴", "بالا"), ("۵", "بیشترین")]
    n, gap = 6, 8
    cw = (INNER - gap * (n - 1)) / n
    fills = ["#eef4f0", "#eaf2f0", "#f2f2ea", "#f5efe6", "#f6ece8", "#f4e6e6"]
    for i, (num, label) in enumerate(cells):
        x = PAD + (n - 1 - i) * (cw + gap)
        f.body.append(rect(x, top, cw, 92, fills[i], RULE))
        f.body.append(t(x + cw / 2, top + 42, num, 24, NAVY, 800, "middle"))
        f.body.append(t(x + cw / 2, top + 68, label, 11.2, INK, None, "middle"))
    f.y = top + 112
    f.box(PAD, f.y, INNER / 2 - 6, 96, "این عدد چه می‌گوید",
          ["آزمون روی گوش خرگوش؛ پیش‌بینی", "خام، نه حکم قطعی برای انسان.", "فرمول نهایی و پایه هم مهم‌اند."], TEAL, WHITE, 14.2, 12, 24, 18)
    f.box(PAD + INNER / 2 + 6, f.y, INNER / 2 - 6, 96, "چه چیزی مهم‌تر است",
          ["حساسیت فردی، انسداد مکانیکی", "(ماسک، آرایش غلیظ) و آسیب سد،", "نقشی بزرگ‌تر از یک عدد دارند."], "#a8875a", WHITE, 14.2, 12, 24, 18)
    f.y += 110
    f.note("به‌جای جست‌وجوی «صفر کومدوژنیک»، ترکیب را بخوانید: پایهٔ سبک، بدون روغن سنگین، با نگهدارندهٔ کافی.")
    f.save("miqyas-komedogenik", "مقیاس رایج ۰ تا ۵ بر پایهٔ آزمون‌های قدیمی؛ اعتبار پیش‌بینی‌کنندهٔ آن محدود است.")


def f18_farayand():
    f = Fig("مراحل ساخت یک فرمول", "هشت گام از توزین تا پرکردن")
    steps = [
        ("۱. توزین", "ترازوی کالیبره"),
        ("۲. فاز آبی", "پراکندگی ژل‌ساز"),
        ("۳. فاز چرب", "ذوب و یکنواخت‌سازی"),
        ("۴. امولسیون", "افزودن تدریجی"),
        ("۵. خنک‌سازی", "افزودن فعال حساس"),
        ("۶. تنظیم pH", "باز یا اسید رقیق"),
        ("۷. نگهدارنده", "پایین‌ترین دما"),
        ("۸. پرکردن", "بستهٔ نهایی"),
    ]
    top = f.y
    cw, gap, ch = (INNER - 3 * 12) / 4, 12, 84
    for i, (title, sub) in enumerate(steps):
        row, col = i // 4, i % 4
        x = PAD + (3 - col) * (cw + gap)
        y = top + row * (ch + 16)
        f.body.append(rect(x, y, cw, ch, WHITE, RULE))
        f.body.append(rect(x, y, cw, 4, TEAL if i < 4 else TEAL_L))
        f.body.append(t(x + cw - 12, y + 32, title, 12.8, NAVY, 800))
        f.body.append(t(x + cw - 12, y + 56, sub, 10.8, INK))
    f.y = top + 2 * (ch + 16) + 6
    f.note("افزودن فعال حساس (رتینول، ویتامین C، نگهدارندهٔ فرار) در دمای بالا، افت محتوا می‌دهد؛ pH پیش و پس از هر افزودن سنجیده شود.")
    f.save("farayand-sakht-formul", "توالی عمومی؛ ترتیب واقعی به نوع سامانه بستگی دارد.")


def f19_rotin():
    f = Fig("درخت تصمیم طراحی روتین", "سه پرسش برای انتخاب مسیر")
    qs = [
        ("پوست شما در پایان روز چگونه است؟", "براق در تمام صورت → چرب", "فقط ناحیهٔ T → مختلط"),
        ("پس از شست‌وشو چه حسی دارید؟", "کشیدگی یا سوزش → دهیدراته", "راحت → آبرسان کافی"),
        ("ضایعهٔ فعال دارید؟", "بله → لایه‌بردار/رتینوئید", "خیر → نگهدارنده و ضدآفتاب"),
    ]
    for i, (q, a1, a2) in enumerate(qs):
        f.body.append(rect(PAD, f.y, INNER, 62, PALE, RULE))
        f.body.append(rect(PAD + INNER - 5, f.y, 5, 62, TEAL))
        f.body.append(t(PAD + INNER - 18, f.y + 25, f"گام {i + 1}: {q}", 13.2, NAVY, 800))
        f.body.append(t(PAD + INNER - 18, f.y + 47, "← " + a1, 11.6, TEAL))
        f.body.append(t(PAD + 330, f.y + 47, "← " + a2, 11.6, SILVER))
        f.y += 70
    f.gap(4)
    f.box(PAD, f.y, INNER, 96, "خروجی مسیر",
          ["۱) شویندهٔ ملایم pH ۵ تا ۵٫۵ · ۲) لایه‌بردار یا رتینوئید شبانه با شروع تدریجی · ۳) آبرسان سبک حاوی سرامید",
           "۴) ضدآفتاب SPF ۳۰+ هر روز · ۵) بازبینی در ۸ هفته بر پایهٔ ثبت تغییرها، نه حس لحظه‌ای."], TEAL, PALE, 14.2, 11.8, 26, 20)
    f.y += 110
    f.note("این درخت ابزار آموزش است؛ در آکنهٔ متوسط تا شدید، ارزیابی پزشک مقدم بر انتخاب محصول است.", CLAY, "#f6ece8")
    f.save("tarahi-rotin", "برای آکنهٔ ندولوکیستیک، تصمیم درمانی با پزشک است.")


def f20_qc():
    f = Fig("کنترل کیفیت هر بچ", "مشخصه، روش و حد پذیرش")
    f.table(
        ["مشخصه", "روش", "حد پذیرش"],
        [160, INNER - 160 - 190, 190],
        [
            ("ظاهر و بو", "مشاهده در نور استاندارد", "بدون جدایش و رسوب"),
            ("pH", "pH-متر کالیبره، ۳ نقطه", "بازهٔ نسخهٔ فرمول"),
            ("قوام", "ویسکومتر یا آزمون پمپ", "محدودهٔ تعیین‌شده"),
            ("محتوا", "HPLC مادهٔ فعال", "۹۰ تا ۱۱۰٪ برچسب"),
            ("بار میکروبی", "روش استاندارد شمارش", "در حد مقرره"),
            ("کارآمدی نگهدارنده", "آزمون چالش میکروبی", "مطابق معیار آزمون"),
            ("بسته", "آزمون پمپ و سازگاری", "بدون گرفتگی و نشت"),
        ], h=42)
    f.gap(12)
    f.note("«آزمون انجام شد» بدون عدد، مدرک نیست؛ هر بچ برگهٔ کنترل با مقدار سنجیده‌شده، دستگاه، تاریخ و تصمیم پذیرش می‌خواهد.")
    f.save("kontrol-keyfiyat-bach", "فهرست، حداقل پیشنهادی است؛ روش‌های مرجع و حدود مقرراتی بازار هدف جایگزین آن نمی‌شود.")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("*.svg"):
        old.unlink()
    for fn in (f1_peau, f2_pilosebase, f3_sebum, f4_axe, f5_matris, f6_chahar, f7_seyr,
               f8_shaddat, f9_microbiome, f10_taghzie, f11_tafriq, f12_keratolitik,
               f13_niacinamide, f14_retinoid, f15_azelaic, f16_sad, f17_komedogenik,
               f18_farayand, f19_rotin, f20_qc):
        fn()
    print(f"{len(list(OUT.glob('*.svg')))} figures SVG dans {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
