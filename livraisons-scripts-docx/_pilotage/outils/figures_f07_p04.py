#!/usr/bin/env python3
"""Figures pour la Formation 07, partie 04 (stabilité : pH, température, lumière, emballage)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

OUT = "/home/user/plateforme-formulation-fa/livraisons-scripts-docx/presentations/assets/figures"
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({"font.size": 9, "axes.titlesize": 10, "axes.labelsize": 9,
                     "figure.dpi": 200, "savefig.dpi": 200})
FORET = "#1D5648"; SAFRAN = "#D99A2B"; GRIS = "#7C8A82"; MINT = "#EAF0EC"
ROUGE = "#A6432F"; BLEU = "#2E5A8A"


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, name + ".png"), facecolor="white")
    fig.savefig(os.path.join(OUT, name + ".svg"), facecolor="white")
    plt.close(fig)


# ------------------------------------------------- 1. trois stabilités
fig, ax = plt.subplots(figsize=(7.8, 3.6))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("Trois stabilités, un seul produit", color=FORET, fontweight="bold")
cols = [MINT, "#F6E7C8", "#DDE8F0"]
data = [("Physique", "séparation, grains,\nviscosité dérivante", "visuel, rhéologie"),
        ("Chimique", "pH, couleur, odeur,\nperte d'actif", "pH, CIELAB, dosage"),
        ("Microbiologique", "trouble, gaz,\nnon-conformité", "ISO 11930, dénombrement")]
for i, (t, s, m) in enumerate(data):
    x0 = 2 + i * 32.5
    ax.add_patch(mpatches.FancyBboxPatch((x0, 40), 30, 38, boxstyle="round,pad=0.5",
                                         fc=cols[i], ec=FORET, lw=1.1))
    ax.text(x0 + 15, 68, t, ha="center", fontsize=9.6, color=FORET, fontweight="bold")
    ax.text(x0 + 15, 55, s, ha="center", fontsize=7.4, color="#14524A")
    ax.text(x0 + 15, 45, m, ha="center", fontsize=7.2, color=GRIS, style="italic")
ax.text(50, 27, "Un plan qui ne mesure qu'un niveau donne une fausse assurance.",
        ha="center", fontsize=8.6, color=ROUGE, style="italic")
ax.text(50, 13, "Question de tri : « quelle dérive, mesurée comment, sur quel lot ? »",
        ha="center", fontsize=8.2, color=FORET)
save(fig, "f07p4-trois-stabilites")


# ------------------------------------------------- 2. facteurs de vitesse
fig, ax = plt.subplots(figsize=(7.4, 3.5))
ea = [50, 80, 100]
f2540 = [2.6, 4.7, 6.9]
f2550 = [4.8, 12.1, 22.6]
f525 = [4.3, 10.2, 18.2]
x = np.arange(3); w = 0.26
ax.bar(x - w, f2540, w, color=FORET, label="25 → 40 °C")
ax.bar(x, f2550, w, color=SAFRAN, label="25 → 50 °C")
ax.bar(x + w, f525, w, color=GRIS, label="5 → 25 °C")
for xi, a, b, c in zip(x, f2540, f2550, f525):
    ax.text(xi - w, a + 0.4, f"×{a:g}", ha="center", fontsize=7.6, color=FORET)
    ax.text(xi, b + 0.4, f"×{b:g}", ha="center", fontsize=7.6, color="#8a5a12")
    ax.text(xi + w, c + 0.4, f"×{c:g}", ha="center", fontsize=7.6, color=GRIS)
ax.set_xticks(x); ax.set_xticklabels([f"Ea = {v} kJ/mol" for v in ea])
ax.set_ylabel("facteur de vitesse")
ax.set_ylim(0, 27)
ax.set_title("Trois énergies d'activation, trois vitesses de vieillissement", color=FORET,
             fontweight="bold")
ax.legend(fontsize=7.4, frameon=False, loc="upper left")
ax.grid(axis="y", alpha=0.25, lw=0.6)
ax.text(2.45, 1.0, "ordres de grandeur pédagogiques", ha="right", fontsize=7, color=GRIS,
        style="italic")
save(fig, "f07p4-facteurs-vitesse")


# ------------------------------------------------- 3. projection de durée
fig, ax = plt.subplots(figsize=(7.4, 3.6))
mois40 = np.linspace(0.5, 8, 100)
ax.plot(mois40, mois40 * 4.7, color=FORET, lw=2.4, label="Ea = 80 kJ/mol (×4,7)")
ax.plot(mois40, mois40 * 2.6, color=GRIS, lw=2.0, ls="--", label="Ea = 50 kJ/mol (×2,6)")
ax.plot(mois40, mois40 * 6.9, color=SAFRAN, lw=2.0, ls=":", label="Ea = 100 kJ/mol (×6,9)")
ax.plot([3], [3 * 4.7], "o", color=ROUGE, ms=7)
ax.annotate("3 mois à 40 °C\n≈ 14 mois à 25 °C", xy=(3, 14.1), xytext=(3.9, 17),
            fontsize=8, color=ROUGE,
            arrowprops=dict(arrowstyle="->", color=ROUGE, lw=1.2))
ax.set_xlabel("mois mesurés à 40 °C"); ax.set_ylabel("mois équivalents à 25 °C")
ax.set_xlim(0, 8); ax.set_ylim(0, 34)
ax.set_title("Projeter, pas promettre : une droite, pas une durée de vie", color=FORET,
             fontweight="bold")
ax.legend(fontsize=7.4, frameon=False, loc="upper left")
ax.grid(alpha=0.25, lw=0.6)
save(fig, "f07p4-projection")


# ------------------------------------------------- 4. fenêtre de pH par mécanisme
fig, ax = plt.subplots(figsize=(7.6, 3.6))
mecanismes = ["hydrolyse acide", "désamidation", "oxydation", "hydrolyse basique", "Maillard"]
zones = [(2.0, 4.0), (6.5, 9.0), (7.0, 9.0), (8.0, 10.0), (6.0, 8.0)]
for i, ((a, b), lab) in enumerate(zip(zones, mecanismes)):
    y = len(mecanismes) - 1 - i
    ax.barh(y, b - a, left=a, height=0.5, color=ROUGE, alpha=0.75)
    ax.text(b + 0.12, y, lab, va="center", fontsize=7.8, color="#5c2419")
ax.axvspan(4.5, 6.0, color=MINT, alpha=0.9, zorder=0)
ax.text(5.25, -0.42, "fenêtre utile 4,5 – 6,0", ha="center", fontsize=7.6, color=FORET)
ax.set_yticks([]); ax.set_xlim(2, 12.6); ax.set_ylim(-0.8, len(mecanismes) - 0.2)
ax.set_xlabel("pH")
ax.set_title("Chaque mécanisme a sa zone de risque : choisir un pH, c'est choisir un risque",
             color=FORET, fontweight="bold")
ax.grid(axis="x", alpha=0.25, lw=0.6)
ax.text(12.5, -0.7, "zones indicatives, à confirmer par mesure", ha="right", fontsize=7,
        color=GRIS, style="italic")
save(fig, "f07p4-fenetre-ph")


# ------------------------------------------------- 5. plan de stabilité
fig, ax = plt.subplots(figsize=(7.8, 3.6))
ax.set_xlim(0, 26); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("Quatre conditions, quatre usages", color=FORET, fontweight="bold")
lignes = [("5 °C · référence", 24, MINT), ("25 °C · durée de vie", 24, "#F6E7C8"),
          ("40 °C · accéléré", 12, "#DDE8F0"), ("50 °C · stress", 4, "#F2DEDB")]
for i, (lab, duree, col) in enumerate(lignes):
    y = 70 - i * 17
    ax.add_patch(mpatches.FancyBboxPatch((6, y - 4), duree, 9, boxstyle="round,pad=0.3",
                                         fc=col, ec=FORET, lw=1.0))
    ax.text(5.6, y, lab, ha="right", va="center", fontsize=8.2, color=FORET)
    for m in [0, 3, 6, 12, 24]:
        if m <= duree:
            ax.plot(6 + m, y, "|", color=FORET, ms=9, mew=1.4)
    ax.text(6 + duree + 0.5, y, f"{duree} mois" if duree > 4 else f"{duree} mois",
            va="center", fontsize=7.4, color=GRIS)
ax.text(13, 12, "Points de mesure : 0, 3, 6, 12, 24 mois — trois unités par point,",
        ha="center", fontsize=8, color=FORET)
ax.text(13, 5, "puis un essai dans l'emballage réellement vendu.", ha="center", fontsize=8,
        color=ROUGE, style="italic")
save(fig, "f07p4-plan-stabilite")


# ------------------------------------------------- 6. emballages
fig, ax = plt.subplots(figsize=(7.6, 3.4))
materiaux = ["verre ambré", "verre clair", "plastique opaque", "plastique transparent"]
scores = {"O₂": [3, 4, 3, 1], "H₂O": [4, 4, 3, 2], "lumière": [4, 1, 4, 1]}
x = np.arange(4); w = 0.26
for i, (k, v) in enumerate(scores.items()):
    ax.bar(x + (i - 1) * w, v, w, label=k,
           color=[FORET, SAFRAN, BLEU][i])
ax.set_xticks(x); ax.set_xticklabels(materiaux, fontsize=8)
ax.set_ylim(0, 5); ax.set_yticks([0, 1, 2, 3, 4])
ax.set_ylabel("protection (0–4)")
ax.set_title("Quatre emballages, trois barrières : aucune n'est parfaite partout",
             color=FORET, fontweight="bold")
ax.legend(fontsize=7.4, frameon=False, ncol=3, loc="upper center")
ax.grid(axis="y", alpha=0.25, lw=0.6)
ax.text(3.45, 0.25, "notation pédagogique", ha="right", fontsize=7, color=GRIS, style="italic")
save(fig, "f07p4-emballages")


# ------------------------------------------------- 7. coût relatif
fig, ax = plt.subplots(figsize=(7.4, 3.3))
situations = ["plan de stabilité\ncomplet", "reformulation\naprès échec",
              "déclassement\nd'un lot", "rappel\nde lot"]
bas = [1, 5, 10, 20]
haut = [1, 10, 20, 100]
y = np.arange(len(situations))
ax.barh(y, [h - b for h, b in zip(haut, bas)], left=bas, height=0.5, color=SAFRAN, alpha=0.85)
ax.plot(bas, y, "|", color=FORET, ms=12, mew=2)
ax.plot(haut, y, "|", color=ROUGE, ms=12, mew=2)
ax.set_xscale("log")
ax.set_yticks(y); ax.set_yticklabels(situations, fontsize=8)
ax.set_xlabel("coût relatif (échelle log)")
ax.set_xlim(0.8, 200)
ax.set_title("Un plan coûte 1 ; un rappel coûte 20 à 100", color=FORET, fontweight="bold")
for yi, b, h in zip(y, bas, haut):
    ax.text(h * 1.15, yi, (f"{b}" if b == h else f"{b} → {h}"), va="center", fontsize=8,
            color="#5c2419")
ax.grid(axis="x", alpha=0.25, lw=0.6)
save(fig, "f07p4-cout")
