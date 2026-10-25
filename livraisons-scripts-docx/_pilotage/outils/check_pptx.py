#!/usr/bin/env python3
"""Contrôle géométrique d'un PPTX : détecte les débordements de texte probables."""
import sys
from pptx import Presentation
from pptx.util import Emu

EMU_PT = 12700
def build(path, marge=0.92):
    prs = Presentation(path)
    W = prs.slide_width; H = prs.slide_height
    alertes = []
    for i, sl in enumerate(prs.slides, 1):
        for sh in sl.shapes:
            if not sh.has_text_frame: continue
            tf = sh.text_frame
            if not tf.text.strip(): continue
            largeur_pt = sh.width / EMU_PT * marge
            total = 0.0
            for p in tf.paragraphs:
                txt = "".join(r.text for r in p.runs)
                if not txt: continue
                taille = max((r.font.size.pt for r in p.runs if r.font.size), default=18)
                # largeur moyenne d'un caractère ≈ 0.50 × corps pour une serif
                cpl = max(1, int(largeur_pt / (taille * 0.50)))
                lignes = max(1, -(-len(txt) // cpl))
                interligne = p.line_spacing or 1.0
                total += lignes * taille * 1.2 * interligne
                total += (p.space_after.pt if p.space_after else 0)
            hauteur_dispo = sh.height / EMU_PT * 0.95
            bas = (sh.top + sh.height) / EMU_PT
            if total > hauteur_dispo * 1.02:
                alertes.append((i, "débordement", int(total), int(hauteur_dispo),
                                tf.text[:60].replace("\n", " ")))
            if bas > H / EMU_PT - 1.5 and sh.top / EMU_PT > 40:
                alertes.append((i, "trop bas", int(bas), int(H / EMU_PT), tf.text[:50]))
    return alertes

if __name__ == "__main__":
    a = build(sys.argv[1])
    if not a:
        print("Aucun débordement détecté.")
    for x in a:
        print(f"  diapo {x[0]:2d} · {x[1]:12s} besoin {x[2]:4d} pt / dispo {x[3]:4d} pt · « {x[4]} »")
    print(f"\n{len(a)} alerte(s)")
