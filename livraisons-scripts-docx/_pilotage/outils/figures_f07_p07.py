#!/usr/bin/env python3
"""Figures pour la Formation 07, partie 07 (atelier BPL). Valeurs = exemples pédagogiques du texte."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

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


# ---------------------------------------------- 1. flux du lot, huit étapes
fig, ax = plt.subplots(figsize=(7.8, 3.9))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("Un lot, huit étapes, une même traçabilité", color=FORET, fontweight="bold")
etapes = ["1 Commande", "2 Réception", "3 Préparation", "4 Pesée",
          "5 Fabrication", "6 Prélèvement", "7 Analyse", "8 Archivage"]
preuves = ["fiche fournisseur", "fiche de réception", "fiche de lot", "cahier + fiche",
           "procès-verbal", "registre", "données brutes", "index d'archive"]
for i, (e, p) in enumerate(zip(etapes, preuves)):
    row, col = divmod(i, 4)
    x0 = 3 + col * 24.5
    y0 = 58 if row == 0 else 14
    ax.add_patch(mpatches.FancyBboxPatch((x0, y0), 21, 26, boxstyle="round,pad=0.5",
                                         fc=MINT if row == 0 else "#F6E7C8", ec=FORET, lw=1))
    ax.text(x0 + 10.5, y0 + 17, e, ha="center", va="center", fontsize=7.6, color=FORET, fontweight="bold")
    ax.text(x0 + 10.5, y0 + 7, p, ha="center", va="center", fontsize=6.9, color="#333333")
for i in range(7):
    if i == 3:
        continue  # saut de ligne entre les deux rangées
    row, col = divmod(i, 4)
    x1 = 3 + col * 24.5 + 21
    x2 = 3 + (col + 1) * 24.5
    y = 71 if row == 0 else 27
    ax.annotate("", xy=(x2 - 0.5, y), xytext=(x1 + 0.5, y),
                arrowprops=dict(arrowstyle="->", color=GRIS, lw=1))
ax.annotate("", xy=(13.5, 41.5), xytext=(87, 57.5),
            arrowprops=dict(arrowstyle="->", color=GRIS, lw=1))
ax.text(50, 3, "Chaque étape laisse une preuve ; sans preuve, l'étape n'a pas eu lieu.",
        ha="center", fontsize=7.8, color="#333333")
save(fig, "f07p7-flux-lot")

# ---------------------------------------------- 2. dérive du pH, cycle de contrôle
fig, ax = plt.subplots(figsize=(7.4, 3.6))
semaines = ["S1", "S2", "S3", "S4"]
valeurs = [4.01, 4.02, 4.03, 4.05]
ax.axhspan(3.95, 4.05, color="#E7F1EA", label="tolérance du contrôle (± 0,05)")
ax.axhline(4.00, color=FORET, lw=0.9, ls="--", label="cible 4,00")
ax.plot(semaines, valeurs, "o-", color=BLEU, lw=1.6, ms=5, label="valeur de contrôle")
for s, v in zip(semaines, valeurs):
    ax.annotate(f"{v:.2f}".replace(".", ","), (s, v), textcoords="offset points",
                xytext=(0, 7), ha="center", fontsize=8)
ax.axhline(4.20, color=ROUGE, lw=1.1, label="limite haute du plan (4,0 ± 0,2)")
ax.scatter(["lot P1"], [4.25], marker="X", s=60, color=ROUGE, zorder=5, label="lot P1 à pH 4,25")
ax.set_ylim(3.85, 4.32)
ax.set_xlim(-0.5, 4.5)
ax.set_ylabel("pH")
ax.set_title("Quatre contrôles dans la tolérance : la dérive se voit sur la série", color=FORET, fontweight="bold")
ax.legend(fontsize=7, loc="upper left", frameon=False)
ax.grid(axis="y", color="#DDDDDD", lw=0.5)
ax.text(0.5, -0.20, "Données pédagogiques : chaque point est dans la tolérance, la série monte.",
        transform=ax.transAxes, ha="center", fontsize=7.4, color="#333333")
save(fig, "f07p7-derive-ph")

# ---------------------------------------------- 3. tolérance de pesée autour d'une cible
fig, ax = plt.subplots(figsize=(7.2, 3.2))
cible = 9.0; tol = 0.1
ax.axvspan(cible - tol, cible + tol, color="#E7F1EA", label="rétention : 9,0 ± 0,1 g")
ax.axvline(cible, color=FORET, lw=1, ls="--")
exemples = [(8.95, "accepté", FORET), (9.05, "accepté", FORET), (9.25, "refusé : refaire", ROUGE)]
for i, (m, lab, col) in enumerate(exemples):
    ax.scatter([m], [0.5 + i * 0.0], s=70, color=col, zorder=5)
    ax.annotate(f"{m:.2f} g — {lab}".replace(".", ","), (m, 0.5), textcoords="offset points",
                xytext=(0, 12 + (i % 2) * 10), ha="center", fontsize=7.8, color=col)
ax.set_xlim(8.7, 9.4); ax.set_ylim(0, 1)
ax.set_yticks([])
ax.set_xlabel("masse pesée (g), ingrédient de 1 à 10 g")
ax.set_title("Une pesée de conservateur : la rétention décide, pas l'œil", color=FORET, fontweight="bold")
ax.legend(fontsize=7.5, loc="upper right", frameon=False)
ax.text(0.5, -0.36, "Exemple pédagogique : la rétention est fixée par la procédure du laboratoire.",
        transform=ax.transAxes, ha="center", fontsize=7.4, color="#333333")
save(fig, "f07p7-tolerance-pesee")
print("3 figures écrites dans", OUT)
