#!/usr/bin/env python3
"""Couvertures de la collection : une famille, une couleur par livre.

Le rendu suit la maquette de la famille : fond profond, voile dégradé sur une
photo de laboratoire, filet doré, bloc titre en haut à droite, pastille de
mention en bas. Les textes persans passent par `insert_htmlbox` (moteur RTL +
Vazirmatn du dépôt), ce qui donne des ligatures et des chiffres corrects.

Usage :
    python3 scripts/couverture/famille.py <slug> [--out chemin.jpg]
    python3 scripts/couverture/famille.py --all
"""
from __future__ import annotations

import argparse
import hashlib
import json
import random
import re
from pathlib import Path

import pymupdf

REPO = Path(__file__).resolve().parents[2]
FONTS = REPO / "public/fonts"

W, H = 1240, 1754

# Palette par clé `couleur` du catalogue : (fond profond, accent, encre)
PALETTES = {
    "laiton": ("#3b2f1a", "#c9a227", "#f6efdd"),
    "encre": ("#16233a", "#8fb3d9", "#eef3fa"),
    "argile": ("#4a3527", "#d2a679", "#fbf3ea"),
    "pin": ("#14301f", "#a8c686", "#eef4e8"),
    "sauge": ("#1e3229", "#9dc4ac", "#eef4ee"),
    "prune": ("#2b1a2e", "#c19bd0", "#f5ecf7"),
}
DEFAULT_PALETTE = "encre"

# Repère de série et mentions
SERIES = "مجموعهٔ فرمولاسیون و بهداشت"
SERIES_SUB = "مرجع فارسی فرمولاسیون، ایمنی و کنترل کیفیت"
BADGE = "نسخهٔ بازبینی‌شدهٔ ۲۰۲۶"
AUTHOR = "دکتر آریا مرادخانی"
AUTHOR_SUB = "داروساز، متخصص لوازم آرایشی و بهداشتی"
FOOT_RIGHT = "فرمولاسیون و بهداشت · ۲۰۲۶"
FOOT_LEFT = "شرح آموزشی؛ ساخته و آزمون نشده — برای مصرف یا فروش تأیید نشده"

# Sujet de la bande photo : le nom du fichier est le filtre
PREFERRED = ("labo", "laboratoire", "laboratory", "banc", "etabli", "materiel",
             "verrerie", "microscope", "balance", "burette", "flacon", "tubes")
BANNED = ("portrait", "auteur", "author", "face", "chehre", "selfie", "person",
          "visage", "homme", "femme", "mains", "hand")

CSS_TXT = """
@font-face{font-family:V;src:url(vazirmatn-400.ttf);font-weight:400}
@font-face{font-family:V;src:url(vazirmatn-800.ttf);font-weight:800}
*{font-family:V;margin:0;padding:0}
"""


def esc(s: str) -> str:
    return (s or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def pick_photo(root: Path, seed: str) -> Path | None:
    """Choisit une photo de laboratoire : paysage, jamais un portrait."""
    cands: list[tuple[float, Path]] = []
    for p in sorted(root.glob("images/photos/*.jpg")):
        name = p.stem.lower()
        if any(b in name for b in BANNED):
            continue
        try:
            pix = pymupdf.Pixmap(str(p))
        except Exception:
            continue
        if not pix.width or not pix.height:
            continue
        ratio = pix.width / pix.height
        if ratio < 1.2:          # portrait ou carré : exclu
            continue
        score = ratio
        if any(k in name for k in PREFERRED):
            score += 2.5
        cands.append((score, p))
    if not cands:
        return None
    cands.sort(key=lambda x: -x[0])
    # choix stable : hachage du slug
    h = int(hashlib.md5(seed.encode()).hexdigest(), 16)
    top = cands[:3] if len(cands) >= 3 else cands
    return top[h % len(top)][1]


def draw_cover(slug: str, meta: dict, out: Path) -> Path:
    fond, accent, ink = PALETTES.get(meta.get("couleur", DEFAULT_PALETTE), PALETTES[DEFAULT_PALETTE])
    root = REPO / "content/livres" / slug
    doc = pymupdf.open()
    page = doc.new_page(width=W, height=H)

    # ---- fond ---------------------------------------------------------
    page.draw_rect(page.rect, color=None, fill=_rgb(fond))
    # arcs décoratifs
    shape = page.new_shape()
    for i in range(7):
        r = 780 + i * 92
        shape.draw_circle(pymupdf.Point(W - 120, 210), r)
        shape.finish(color=_rgb(accent), width=0.9)
    shape.commit()

    # ---- bande photo (bas) -------------------------------------------
    photo = pick_photo(root, slug)
    band_y = 980
    if photo:
        # cadrage « cover » : on découpe la photo au bon rapport, sans l'écraser
        band_h = H - band_y
        pix = pymupdf.Pixmap(str(photo))
        target = W / band_h
        ratio = pix.width / pix.height
        if ratio > target:                      # trop large : on rogne à gauche/droite
            new_w = int(pix.height * target)
            x0 = (pix.width - new_w) // 2
            clip = pymupdf.IRect(x0, 0, x0 + new_w, pix.height)
        else:                                   # trop haut : on rogne haut/bas
            new_h = int(pix.width / target)
            y0 = (pix.height - new_h) // 2
            clip = pymupdf.IRect(0, y0, pix.width, y0 + new_h)
        from PIL import Image
        img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        img = img.crop((clip.x0, clip.y0, clip.x1, clip.y1))
        img = img.resize((W, band_h), Image.LANCZOS)
        tmp = Path("/tmp") / f"_cov_{slug}.png"
        img.save(tmp)
        band = pymupdf.Rect(0, band_y, W, H)
        page.insert_image(band, filename=str(tmp))
        try:
            tmp.unlink()
        except OSError:
            pass
        # voile dégradé : pixmap RGBA posé par-dessus la photo (vraie transparence)
        from PIL import Image as _Image
        band_h = H - band_y
        veil = _Image.new("RGBA", (W, band_h))
        px = veil.load()
        fr, fg, fb = _rgb(fond)
        for yy in range(band_h):
            a = int(255 * (0.06 + 0.78 * (yy / max(1, band_h - 1))))
            col = (int(fr * 255), int(fg * 255), int(fb * 255), a)
            for xx in range(0, W, 4):          # colonnes espacées : recopiées ensuite
                px[xx, yy] = col
        for xx in range(W):
            src = min(xx - xx % 4, W - 4)
            for yy in range(band_h):
                px[xx, yy] = px[src, yy]
        tmp_veil = Path("/tmp") / f"_veil_{slug}.png"
        veil.save(tmp_veil)
        page.insert_image(pymupdf.Rect(0, band_y, W, H), filename=str(tmp_veil), overlay=True)
        try:
            tmp_veil.unlink()
        except OSError:
            pass
    page.draw_rect(pymupdf.Rect(0, band_y - 2.4, W, band_y), color=None,
                   fill=_rgb(accent), overlay=True)

    # ---- textes -------------------------------------------------------
    archive = pymupdf.Archive(str(FONTS))

    page.insert_htmlbox(pymupdf.Rect(92, 78, 760, 210),
                        f'<div style="font-size:26px;font-weight:800;color:{accent};direction:rtl">{SERIES}</div>'
                        f'<div style="font-size:19px;color:{ink};opacity:0.72;direction:rtl;margin-top:10px">{SERIES_SUB}</div>',
                        css=CSS_TXT, archive=archive, scale_low=0.6)

    page.insert_htmlbox(pymupdf.Rect(92, 96, W - 92, 150),
                        f'<div style="font-size:18px;color:{ink};opacity:0.85;background:{accent};'
                        f'direction:rtl;text-align:center;padding:7px 0">{BADGE}</div>',
                        css=CSS_TXT, archive=archive, scale_low=0.6) if False else None

    # règles horizontales
    page.draw_rect(pymupdf.Rect(92, 216, W - 92, 218), color=None, fill=_rgb(accent))
    page.draw_rect(pymupdf.Rect(92, 222, W - 92, 223), color=None, fill=_rgb(ink))

    titre = meta.get("titre", slug)
    sous = meta.get("sousTitre", "")
    page.insert_htmlbox(
        pymupdf.Rect(92, 244, W - 92, 250),
        f'<div style="font-size:20px;color:{accent};direction:rtl">{esc("مرجع تخصصی · کنترل کیفیت")}</div>',
        css=CSS_TXT, archive=archive, scale_low=0.6)

    page.insert_htmlbox(
        pymupdf.Rect(92, 300, W - 92, 660),
        f'<div style="font-size:74px;font-weight:800;line-height:1.30;color:{ink};direction:rtl;text-align:right">{esc(titre)}</div>',
        css=CSS_TXT, archive=archive, scale_low=0.6)

    page.insert_htmlbox(
        pymupdf.Rect(92, 690, W - 92, 880),
        f'<div style="font-size:30px;line-height:1.78;color:{ink};opacity:0.86;direction:rtl;text-align:right">{esc(sous)}</div>',
        css=CSS_TXT, archive=archive, scale_low=0.6)

    page.draw_rect(pymupdf.Rect(92, 894, W - 92, 896), color=None, fill=_rgb(accent))
    page.insert_htmlbox(
        pymupdf.Rect(92, 906, W - 92, 972),
        f'<div style="font-size:34px;font-weight:800;color:{ink};direction:rtl;text-align:right">{AUTHOR}</div>'
        f'<div style="font-size:20px;color:{ink};opacity:0.72;direction:rtl;text-align:right;margin-top:6px">{AUTHOR_SUB}</div>',
        css=CSS_TXT, archive=archive, scale_low=0.6)

    # pied de page
    page.insert_htmlbox(pymupdf.Rect(92, H - 78, 600, H - 34),
                        f'<div style="font-size:17px;color:{ink};opacity:0.80;direction:rtl">{FOOT_LEFT}</div>',
                        css=CSS_TXT, archive=archive, scale_low=0.6)
    page.insert_htmlbox(pymupdf.Rect(W - 520, H - 78, W - 92, H - 34),
                        f'<div style="font-size:18px;color:{ink};opacity:0.88;direction:rtl;text-align:left">{FOOT_RIGHT}</div>',
                        css=CSS_TXT, archive=archive, scale_low=0.6)

    out.parent.mkdir(parents=True, exist_ok=True)
    if out.suffix.lower() in (".jpg", ".jpeg"):
        page.get_pixmap(dpi=150).save(str(out), jpg_quality=92)
    elif out.suffix.lower() == ".png":
        page.get_pixmap(dpi=150).save(str(out))
    else:
        doc.save(str(out))
    doc.close()
    return out


def _rgb(hexcolor: str) -> tuple[float, float, float]:
    h = hexcolor.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def _blend(rgb, alpha: float):
    """Mélange la couleur du fond avec du noir translucide (voile)."""
    return tuple(max(0.0, c * (1 - alpha)) for c in rgb)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("slug", nargs="?")
    ap.add_argument("--out")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--only-written", action="store_true")
    args = ap.parse_args()

    books = json.loads((REPO / "data/books.json").read_text(encoding="utf-8"))
    by_slug = {b["slug"]: b for b in books}
    written = {"atr-odkolon-fa", "formulation-cosmetique-fa", "kerm-powder-pooshesh-fa",
               "krem-dor-cheshm-fa", "krem-shab-fa", "saboon-sard-sonati-fa",
               "zad-aftab-spf-fa", "zed-cherook-peptide-fa", "krem-giahi-khaneghi-fa"}

    if args.all or args.only_written:
        targets = sorted(written) if args.only_written else sorted(by_slug)
        if args.only_written:
            targets = [s for s in sorted(written) if (REPO / "content/livres" / s / "chapitres").exists()]
        for slug in targets:
            out = REPO / "content/livres" / slug / "images/couverture" / f"couverture-{slug}.jpg"
            try:
                draw_cover(slug, by_slug.get(slug, {}), out)
                print(f"{slug}: {out}")
            except Exception as exc:  # noqa: BLE001
                print(f"{slug}: ECHEC {exc}")
        return

    if not args.slug:
        ap.error("slug ou --only-written requis")
    out = Path(args.out) if args.out else (
        REPO / "content/livres" / args.slug / "images/couverture" / f"couverture-{args.slug}.jpg")
    p = draw_cover(args.slug, by_slug.get(args.slug, {}), out)
    print(p)


if __name__ == "__main__":
    main()
