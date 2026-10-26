#!/usr/bin/env python3
"""Figures complémentaires pour F05 Partie 01 (occlusion, gravimétrie)."""
import os, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt, matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
import numpy as np

OUT = "/home/user/plateforme-formulation-fa/livraisons-scripts-docx/presentations/assets/figures"
FORET = "#1D5648"; SAFRAN = "#D99A2B"; GRIS = "#7C8A82"; MINT = "#EAF0EC"; ROUGE = "#A6432F"
plt.rcParams.update({"font.size": 9, "axes.titlesize": 10, "axes.labelsize": 9,
                     "figure.dpi": 200, "savefig.dpi": 200})

def save(fig, name):
    fig.tight_layout(); fig.savefig(os.path.join(OUT, name + ".png"), facecolor="white")
    fig.savefig(os.path.join(OUT, name + ".svg"), facecolor="white"); plt.close(fig)

# occlusion : trois films
fig, ax = plt.subplots(figsize=(8.0, 3.8))
ax.set_xlim(0, 10); ax.set_ylim(0, 6); ax.axis("off")
ax.set_title("Occlure, c'est retarder l'eau", color=FORET, fontweight="bold")
for i, (nom, ep, coul, note) in enumerate([("peau nue", 0.0, "#D9C3A5", "évaporation libre"),
                                          ("crème", 0.35, SAFRAN, "film fin, discontinu"),
                                          ("baume", 0.8, FORET, "film épais, continu")]):
    x = 0.8 + i * 3.1
    ax.add_patch(mpatches.Rectangle((x, 0.8), 2.4, 1.2, fc="#E9D3B6", ec="#B79B77"))
    ax.text(x + 1.2, 1.4, "peau", ha="center", fontsize=7.6, color="#6B563C")
    if ep:
        ax.add_patch(mpatches.Rectangle((x, 2.0), 2.4, ep * 1.4, fc=coul, ec="none", alpha=0.85))
    for k in range(3):
        ax.annotate("", xy=(x + 0.5 + k * 0.7, 3.6 + ep * 1.4), xytext=(x + 0.5 + k * 0.7, 2.4),
                    arrowprops=dict(arrowstyle="-|>", color=GRIS, lw=1.0))
    ax.text(x + 1.2, 5.3, nom, ha="center", fontsize=9.5, color=FORET, fontweight="bold")
    ax.text(x + 1.2, 0.3, note, ha="center", fontsize=7.6, color=GRIS)
save(fig, "f05-occlusion-trois-films")

# perte relative selon dose
fig, ax = plt.subplots(figsize=(7.2, 3.8))
dose = np.array([0, 1, 2, 4, 8])
perte = np.array([100, 72, 48, 34, 29])
ax.plot(dose, perte, "o-", color=FORET, lw=2, ms=7)
for d, p in zip(dose, perte):
    ax.annotate(f"{p} %", (d, p), textcoords="offset points", xytext=(0, 9), ha="center", fontsize=8.6, color="#14332A")
ax.set_xlabel("dose déposée (mg/cm²)"); ax.set_ylabel("perte relative (% du témoin)")
ax.set_ylim(0, 115); ax.set_xlim(-0.5, 9)
ax.set_title("Cinq doses, cinq réponses : la marge se joue au début", color=FORET, fontweight="bold")
ax.grid(color="#E3EAE6"); ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)
save(fig, "f05-dose-perte")

# seuil de la balance
fig, ax = plt.subplots(figsize=(7.4, 3.4))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("Ce que la balance peut voir", color=FORET, fontweight="bold")
ax.add_patch(FancyBboxPatch((6, 46), 40, 30, boxstyle="round,pad=0.6,rounding_size=1.2", fc=MINT, ec=FORET, lw=1.2))
ax.text(26, 68, "seuil 0,1 mg", ha="center", fontsize=9.5, color=FORET, fontweight="bold")
ax.text(26, 56, "soit 4,4 g/m²/h\npour une cellule de 10 cm²", ha="center", fontsize=8.4, color="#14332A")
ax.add_patch(FancyBboxPatch((52, 46), 42, 30, boxstyle="round,pad=0.6,rounding_size=1.2", fc="#FBF6EA", ec=SAFRAN, lw=1.2))
ax.text(73, 68, "mesure utile", ha="center", fontsize=9.5, color="#7A5310", fontweight="bold")
ax.text(73, 56, "au-dessus du seuil,\nle signal n'est pas du bruit", ha="center", fontsize=8.4, color="#3C2C0A")
ax.text(50, 28, "Toute perte mesurée sous le seuil est indistinguable de la dérive de l'instrument.",
        ha="center", fontsize=8.4, color=ROUGE, style="italic")
ax.text(50, 14, "Écrire le seuil dans le rapport fait partie de la mesure.", ha="center", fontsize=8.4, color=GRIS)
save(fig, "f05-seuil-balance")
print("figures p01 ok")
