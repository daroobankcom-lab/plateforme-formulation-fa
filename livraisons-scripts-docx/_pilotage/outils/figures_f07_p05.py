#!/usr/bin/env python3
"""Figures pour la Formation 07, partie 05 (deux sérums peptidiques : calculs et procédés)."""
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


# ------------------------------------------------- 1. deux briefs -> décisions
fig, ax = plt.subplots(figsize=(7.8, 3.6))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("Deux briefs, deux jeux de décisions", color=FORET, fontweight="bold")
cols = [("Sérum A · fermeté", ["peau mature", "pH 5,2", "peptide cationique 0,50 %", "HEC, texture fluide"], MINT),
        ("Sérum B · barrière", ["peau sensible", "pH 5,6", "peptide anionique 0,40 %\n+ niacinamide 3 %", "xanthane, texture riche"], "#F6E7C8")]
for i, (t, lignes, col) in enumerate(cols):
    x0 = 3 + i * 49
    ax.add_patch(mpatches.FancyBboxPatch((x0, 26), 45, 56, boxstyle="round,pad=0.6",
                                         fc=col, ec=FORET, lw=1.1))
    ax.text(x0 + 22.5, 72, t, ha="center", fontsize=9.8, color=FORET, fontweight="bold")
    for j, l in enumerate(lignes):
        ax.text(x0 + 22.5, 60 - j * 10, l, ha="center", fontsize=7.8, color="#14524A")
ax.text(50, 14, "Cinq décisions ne sont pas dans le brief : dose, pH, conservateur, emballage, durée de vie.",
        ha="center", fontsize=8.2, color=ROUGE, style="italic")
save(fig, "f07p5-deux-briefs")


# ------------------------------------------------- 2. matière active vs matière première
fig, ax = plt.subplots(figsize=(7.4, 3.4))
etiquettes = ["Sérum A\n(90 % de teneur)", "Sérum B\n(95 % de teneur)"]
ma = [0.50, 0.40]; mp = [0.556, 0.421]
x = np.arange(2); w = 0.32
ax.bar(x - w / 2, ma, w, color=FORET, label="matière active visée (%)")
ax.bar(x + w / 2, mp, w, color=SAFRAN, label="matière première à peser (%)")
for xi, a, b in zip(x, ma, mp):
    ax.text(xi - w / 2, a + 0.012, f"{a:.2f}", ha="center", fontsize=8.4, color=FORET)
    ax.text(xi + w / 2, b + 0.012, f"{b:.3f}", ha="center", fontsize=8.4, color="#8a5a12")
ax.set_xticks(x); ax.set_xticklabels(etiquettes, fontsize=8.4)
ax.set_ylabel("% dans le produit fini"); ax.set_ylim(0, 0.68)
ax.set_title("Ce qu'on pèse n'est pas ce qu'on vise", color=FORET, fontweight="bold")
ax.legend(fontsize=7.6, frameon=False, loc="upper right")
ax.grid(axis="y", alpha=0.25, lw=0.6)
ax.text(0.02, 0.05, "matière première = matière active ÷ teneur", transform=ax.transAxes,
        ha="left", fontsize=8, color=ROUGE, style="italic")
save(fig, "f07p5-matiere-active")


# ------------------------------------------------- 3. composition comparée
fig, ax = plt.subplots(figsize=(7.6, 3.5))
parts = ["eau", "humectants", "actif", "gélifiant", "tampon", "conservateur"]
A = [89.39, 8.00, 1.56, 0.35, 0.70, 1.00]
B = [87.53, 7.00, 3.42, 0.25, 0.70, 0.90]
cols = [FORET, SAFRAN, ROUGE, BLEU, GRIS, "#6B8E7B"]
for ligne, (nom, vals) in enumerate([("Sérum A", A), ("Sérum B", B)]):
    left = 0.0
    for v, c, lab in zip(vals, cols, parts):
        ax.barh(1 - ligne, v, left=left, height=0.42, color=c, edgecolor="white", lw=0.8)
        if v > 2:
            ax.text(left + v / 2, 1 - ligne, lab, ha="center", va="center",
                    fontsize=7.2, color="white")
        left += v
ax.set_yticks([1, 0]); ax.set_yticklabels(["Sérum A", "Sérum B"], fontsize=9)
ax.set_xlim(0, 100); ax.set_xlabel("part de la formule (%)")
ax.set_title("Deux formules, deux équilibres", color=FORET, fontweight="bold")
ax.text(50, -0.62, "L'eau domine les deux formules ; l'actif et le gélifiant font la différence.",
        ha="center", fontsize=8, color=GRIS, style="italic")
save(fig, "f07p5-composition")


# ------------------------------------------------- 4. procédé en sept étapes
fig, ax = plt.subplots(figsize=(7.8, 3.4))
etapes = ["phase\naqueuse", "dispersion", "hydratation\n90 min", "sels et\ntampon", "pH", "peptide", "conservateur\net contrôle"]
durees = [5, 10, 90, 10, 15, 5, 15]
cum = np.cumsum([0] + durees)
total = cum[-1]
for i, (e, d) in enumerate(zip(etapes, durees)):
    x0 = cum[i] / total * 100
    w = d / total * 100
    col = MINT if i % 2 == 0 else "#F6E7C8"
    ax.add_patch(mpatches.FancyBboxPatch((x0 + 0.3, 45), max(w - 0.6, 3), 22,
                                         boxstyle="round,pad=0.3", fc=col, ec=FORET, lw=0.9))
    ax.text(x0 + w / 2, 56, f"{d}′", ha="center", fontsize=7.8, color=FORET, fontweight="bold")
    yy = 33 if i % 2 == 0 else 20
    ax.text(x0 + w / 2, yy, e, ha="center", fontsize=6.6, color="#14524A", va="top")
    ax.plot([x0 + w / 2, x0 + w / 2], [44.5, yy + 2.5], color=GRIS, lw=0.6)
ax.set_xlim(0, 100); ax.set_ylim(6, 85); ax.axis("off")
ax.set_title("Sérum A : 150 minutes, dont 90 d'hydratation", color=FORET, fontweight="bold")
ax.text(50, 10, "Le temps d'hydratation n'est pas négociable : c'est lui qui donne la viscosité.",
        ha="center", fontsize=8.2, color=ROUGE, style="italic")
save(fig, "f07p5-procede")


# ------------------------------------------------- 5. tampon citrate
fig, ax = plt.subplots(figsize=(7.4, 3.5))
rapport = np.logspace(-1, 2, 300)
ph = 4.76 + np.log10(rapport)
ax.plot(rapport, ph, color=FORET, lw=2.4)
ax.axhline(5.2, color=ROUGE, ls=":", lw=1.4)
ax.axhline(5.6, color=SAFRAN, ls="--", lw=1.4)
ax.plot([1.96], [5.09], "o", color=BLEU, ms=7)
ax.annotate("sérum A\nrapport 1,96 · pH 5,09", xy=(1.96, 5.09), xytext=(3.2, 4.35),
            fontsize=7.8, color=BLEU, arrowprops=dict(arrowstyle="->", color=BLEU, lw=1.1))
ax.plot([6.3], [5.56], "o", color=SAFRAN, ms=7)
ax.annotate("sérum B\nrapport 6,3 · pH 5,56", xy=(6.3, 5.56), xytext=(9, 6.05),
            fontsize=7.8, color="#8a5a12", arrowprops=dict(arrowstyle="->", color=SAFRAN, lw=1.1))
ax.set_xscale("log"); ax.set_xlim(0.1, 100); ax.set_ylim(3.8, 6.6)
ax.set_xlabel("rapport base / acide (échelle log)")
ax.set_ylabel("pH (pKa = 4,76)")
ax.set_title("Un tampon se calcule avant de se mesurer", color=FORET, fontweight="bold")
ax.grid(alpha=0.25, lw=0.6)
save(fig, "f07p5-tampon")


# ------------------------------------------------- 6. coût matière
fig, ax = plt.subplots(figsize=(7.4, 3.4))
postes = ["actif", "humectants", "gélifiant", "tampon", "conservateur", "apaisant"]
A = [5.04, 1.50, 0.21, 0.11, 0.75, 1.25]
B = [4.95, 1.15, 0.25, 0.11, 0.68, 0.30]
bottomA = np.cumsum([0] + A[:-1]); bottomB = np.cumsum([0] + B[:-1])
cols = [FORET, SAFRAN, GRIS, BLEU, ROUGE, "#6B8E7B"]
for i, (a, b, c) in enumerate(zip(A, B, cols)):
    ax.bar(0, a, bottom=bottomA[i], color=c, width=0.45, edgecolor="white")
    ax.bar(1, b, bottom=bottomB[i], color=c, width=0.45, edgecolor="white")
    if a > 0.6:
        ax.text(0, bottomA[i] + a / 2, f"{a:.2f}", ha="center", va="center", color="white", fontsize=7.6)
    if b > 0.6:
        ax.text(1, bottomB[i] + b / 2, f"{b:.2f}", ha="center", va="center", color="white", fontsize=7.6)
ax.set_xticks([0, 1]); ax.set_xticklabels(["Sérum A\n8,86 €/5 kg", "Sérum B\n7,44 €/5 kg"], fontsize=8.6)
ax.set_ylabel("€ pour 5 kg"); ax.set_ylim(0, 10)
ax.set_title("Le peptide porte le coût, l'emballage portera le reste", color=FORET, fontweight="bold")
ax.grid(axis="y", alpha=0.25, lw=0.6)
ax.text(1.45, 9.3, "prix pédagogiques", ha="right", fontsize=7, color=GRIS, style="italic")
save(fig, "f07p5-cout")


# ------------------------------------------------- 7. bilan de matière
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.0, 3.3))
ax1.barh([1, 0], [5000, 4885], color=[FORET, SAFRAN], height=0.45)
ax1.set_yticks([1, 0]); ax1.set_yticklabels(["bain théorique", "produit utile"], fontsize=8)
ax1.set_xlim(0, 5600); ax1.set_xlabel("grammes")
ax1.text(5000, 1, "  5 000 g", va="center", fontsize=8.2, color=FORET)
ax1.text(4885, 0, "  4 885 g (97,7 %)", va="center", fontsize=8.2, color="#8a5a12")
ax1.set_title("Masse : 115 g de pertes", fontsize=8.4, color=FORET, fontweight="bold")
ax1.grid(axis="x", alpha=0.25, lw=0.6)
ax1.text(2500, 0.5, "−75 résidu · −25 prélèvements · −15 filtration", fontsize=6.9,
         color=ROUGE, ha="center", va="center", style="italic")

fl = ["flacons\nremplis", "contrôle\nqualité", "flacons\nlibérés"]
ax2.bar(0, 159, color=SAFRAN, width=0.55)
ax2.bar(1, 12, color=ROUGE, width=0.55, alpha=0.8)
ax2.bar(2, 147, color=BLEU, width=0.55)
ax2.text(0, 163, "159", ha="center", fontsize=8.4)
ax2.text(1, 16, "−12", ha="center", fontsize=8.4, color=ROUGE)
ax2.text(2, 151, "147", ha="center", fontsize=8.4, color=BLEU)
ax2.set_xticks(range(3)); ax2.set_xticklabels(fl, fontsize=6.8)
ax2.set_ylim(0, 185); ax2.set_ylabel("flacons de 30,6 g")
ax2.set_title("Flacons : 159 → 147 vendables", fontsize=8.4, color=FORET, fontweight="bold")
ax2.grid(axis="y", alpha=0.25, lw=0.6)
ax2.text(1, 100, "≈ 8 %\nde perte", ha="center", fontsize=7, color=GRIS, style="italic")
save(fig, "f07p5-bilan-matiere")
