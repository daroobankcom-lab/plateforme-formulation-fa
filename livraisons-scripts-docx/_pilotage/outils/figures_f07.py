#!/usr/bin/env python3
"""Figures pour la Formation 07 (protéines, peptides, hydrolysats, barrières)."""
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


# ---------------------------------------------------------------- 1. quatre niveaux
fig, ax = plt.subplots(figsize=(7.6, 4.0))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("Quatre niveaux, quatre types de liens", color=FORET, fontweight="bold")
niveaux = [("Primaire", "séquence\nde résidus", "liaison peptidique", 2, 24, MINT),
           ("Secondaire", "hélice alpha\nfeuillet bêta", "liaisons H du squelette", 26, 48, "#F6E7C8"),
           ("Tertiaire", "repliement 3D", "chaînes latérales,\nS-S, hydrophobie", 50, 72, "#DDE8F0"),
           ("Quaternaire", "assemblage\nde sous-unités", "interfaces\nentre chaînes", 74, 96, "#F2DEDB")]
for titre, sous, lien, x0, x1, col in niveaux:
    ax.add_patch(mpatches.FancyBboxPatch((x0, 52), x1 - x0, 32, boxstyle="round,pad=0.5",
                                         fc=col, ec=FORET, lw=1.1))
    ax.text((x0 + x1) / 2, 75, titre, ha="center", fontsize=10, color=FORET, fontweight="bold")
    ax.text((x0 + x1) / 2, 62, sous, ha="center", fontsize=7.6, color="#14524A")
    ax.text((x0 + x1) / 2, 42, lien, ha="center", fontsize=7.0, color=GRIS, style="italic")
ax.annotate("", xy=(97, 30), xytext=(2, 30),
            arrowprops=dict(arrowstyle="-|>", color=SAFRAN, lw=1.6))
ax.text(50, 20, "La dénaturation détruit 2, 3 et 4 — jamais 1", ha="center",
        fontsize=8.6, color=ROUGE, style="italic")
ax.text(50, 8, "L'hydrolyse, elle, coupe la liaison peptidique : c'est le niveau 1 qui change",
        ha="center", fontsize=8.2, color=GRIS)
save(fig, "f07-quatre-niveaux")


# ---------------------------------------------------------------- 2. échelle des masses
fig, ax = plt.subplots(figsize=(7.6, 3.8))
ax.set_facecolor("white")
familles = [("Acide aminé\nlibre", 130, 130), ("Di-/tripeptide", 400, 400),
            ("Peptide\nsynthétique", 900, 900), ("Hydrolysat\ncourt", 1500, 1500),
            ("Hydrolysat\nmoyen", 3500, 3500), ("Protéine\nnative", 25000, 25000)]
for i, (nom, val, _) in enumerate(familles):
    col = [MINT, MINT, "#F6E7C8", "#F6E7C8", "#DDE8F0", "#F2DEDB"][i]
    ax.bar(i, val, color=col, edgecolor=FORET, lw=1.0, width=0.68)
    ax.text(i, val * 1.25, f"{val:,.0f}".replace(",", " "), ha="center", fontsize=7.4, color=FORET)
ax.set_yscale("log")
ax.set_ylim(50, 90000)
ax.set_xticks(range(len(familles)))
ax.set_xticklabels([f[0] for f in familles], fontsize=7.4)
ax.set_ylabel("Masse (Da, échelle log)")
ax.axhline(500, color=ROUGE, ls="--", lw=1.3)
ax.text(5.35, 560, "500 Da", color=ROUGE, fontsize=7.5, ha="right")
ax.set_title("Une même famille, une même promesse ? Les masses ne se recouvrent pas par hasard",
             color=FORET, fontweight="bold")
fig.text(0.5, 0.01, "Ordres de grandeur usuels : chaque fournisseur doit donner la masse de son lot, "
                    "avec la méthode et le type de moyenne.",
         ha="center", fontsize=7.4, color=GRIS)
save(fig, "f07-masses-peptides")


# ---------------------------------------------------------------- 3. Mn, Mw, Ip
fig, ax = plt.subplots(figsize=(7.6, 3.9))
masse = np.array([300, 900, 4000])
fraction = np.array([0.40, 0.40, 0.20])
larg = 190
for m, f, c in zip(masse, fraction, [MINT, SAFRAN, BLEU]):
    ax.bar(m, f, width=larg * (m / 800) ** 0.45, color=c, edgecolor=FORET, lw=0.9, alpha=0.9)
    ax.text(m, f + 0.012, f"{int(f*100)} % des molécules", ha="center", fontsize=7.4, color=FORET)
mn = float((masse * fraction).sum())
mw = float((masse * masse * fraction).sum() / mn)
ax.axvline(mn, color=ROUGE, lw=1.7)
ax.axvline(mw, color=FORET, lw=1.7, ls="--")
ax.set_xscale("log")
ax.set_xlim(200, 7000); ax.set_ylim(0, 0.52)
ax.set_xlabel("Masse (Da, échelle log)"); ax.set_ylabel("Fraction du nombre de molécules")
ax.text(mn * 1.06, 0.44, f"Mn ≈ {mn:,.0f} Da".replace(",", " "), color=ROUGE, fontsize=8.4, fontweight="bold")
ax.text(mw * 1.06, 0.36, f"Mw ≈ {mw:,.0f} Da".replace(",", " "), color=FORET, fontsize=8.4, fontweight="bold")
ax.text(mw * 1.06, 0.29, f"Ip = Mw/Mn ≈ {mw/mn:.2f}".replace(".", ","), color=GRIS, fontsize=8.0)
ax.set_title("Le même mélange, deux moyennes : 40 % / 40 % / 20 % aux masses 300, 900 et 4 000 Da",
             color=FORET, fontweight="bold")
ax.grid(axis="y", color="#E3E8E4", lw=0.6)
ax.set_axisbelow(True)
fig.text(0.5, 0.01, "Mn décrit le nombre de molécules ; Mw décrit la masse. C'est Mw qui pèse sur "
                    "la viscosité et la rétention, et Mn qui gonfle l'idée fausse d'un produit « léger ».",
         ha="center", fontsize=7.2, color=GRIS)
save(fig, "f07-mn-mw")


# ---------------------------------------------------------------- 4. trois voies cutanées
fig, ax = plt.subplots(figsize=(7.6, 4.1))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("Trois voies, une seule peau : ce qui entre ne dépend pas que de la taille",
             color=FORET, fontweight="bold")
couches = [("Stratum corneum\n10 à 20 µm", 72, 90, "#F6E7C8"),
           ("Épiderme viable", 52, 72, "#EAF0EC"),
           ("Derme", 26, 52, "#F2DEDB")]
for nom, y0, y1, col in couches:
    ax.add_patch(mpatches.Rectangle((4, y0), 92, y1 - y0, fc=col, ec=FORET, lw=0.9))
    ax.text(6, (y0 + y1) / 2, nom, va="center", fontsize=7.6, color=FORET)
# cornéocytes empilés
for i in range(9):
    for j in range(2):
        ax.add_patch(mpatches.Rectangle((22 + i * 8, 74 + j * 7), 7, 6, fc="white", ec=FORET, lw=0.6))
# voie transcellulaire
ax.annotate("", xy=(26, 74), xytext=(26, 92), arrowprops=dict(arrowstyle="-|>", color=SAFRAN, lw=1.6))
# voie intercellulaire (sinueuse)
xs = np.linspace(44, 44, 6); ys = np.array([92, 86, 82, 79, 76, 73])
ax.annotate("", xy=(44, 73), xytext=(44, 92), arrowprops=dict(arrowstyle="-|>", color=BLEU, lw=1.6))
# annexe (follicule)
ax.add_patch(mpatches.Rectangle((78, 30), 5, 62, fc="white", ec=ROUGE, lw=1.0))
ax.annotate("", xy=(80.5, 30), xytext=(80.5, 92), arrowprops=dict(arrowstyle="-|>", color=ROUGE, lw=1.8))
ax.text(26, 68, "transcellulaire", ha="center", fontsize=7.2, color="#8A6416")
ax.text(48, 68, "intercellulaire", ha="left", fontsize=7.2, color=BLEU)
ax.text(86, 60, "annexes", ha="left", fontsize=7.2, color=ROUGE)
ax.annotate("", xy=(86, 84), xytext=(78, 84), arrowprops=dict(arrowstyle="-", color=ROUGE, lw=0.8))
ax.text(50, 14, "Lipides intercellulaires : céramides, cholestérol, acides gras — la voie dominante pour un peptide lipophile",
        ha="center", fontsize=7.4, color=GRIS)
ax.text(50, 4, "La voie annexielle contourne le stratum corneum : c'est la porte des molécules plus grosses",
        ha="center", fontsize=7.4, color=ROUGE, style="italic")
save(fig, "f07-trois-voies")


# ---------------------------------------------------------------- 5. règle des 500 Da
fig, ax = plt.subplots(figsize=(7.6, 3.6))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("La règle des 500 Da : une probabilité, pas une frontière", color=FORET, fontweight="bold")
ax.add_patch(mpatches.Rectangle((5, 30), 45, 38, fc="#EAF0EC", ec=FORET, lw=1.0))
ax.add_patch(mpatches.Rectangle((50, 30), 45, 38, fc="#F2DEDB", ec=FORET, lw=1.0))
ax.text(27.5, 60, "Passage plausible", ha="center", fontsize=9.2, color=FORET, fontweight="bold")
ax.text(27.5, 49, "< 500 Da, plutôt neutre,\nplutôt lipophile", ha="center", fontsize=7.6, color="#14524A")
ax.text(72.5, 60, "Passage difficile", ha="center", fontsize=9.2, color=ROUGE, fontweight="bold")
ax.text(72.5, 49, "> 500 Da, chargé, très hydrophile :\nsauf exception documentée", ha="center",
        fontsize=7.6, color="#7A2E20")
ax.plot([50, 50], [24, 74], color=SAFRAN, lw=2.4)
ax.text(50, 78, "500 Da", ha="center", fontsize=9, color=SAFRAN, fontweight="bold")
ax.text(50, 16, "Trois mauvais usages : appliquer la règle à la masse moyenne d'un hydrolysat ; "
                "oublier la charge ; oublier la formule.", ha="center", fontsize=7.6, color=GRIS)
ax.text(50, 6, "Un mélange n'a pas une masse : il a une distribution.", ha="center",
        fontsize=8.2, color=ROUGE, style="italic")
save(fig, "f07-500-da")


# ---------------------------------------------------------------- 6. fibre capillaire
fig, ax = plt.subplots(figsize=(7.6, 4.0))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("La fibre : trois zones, trois comportements", color=FORET, fontweight="bold")
ax.add_patch(mpatches.Circle((50, 52), 34, fc="#F2DEDB", ec=FORET, lw=1.2))
ax.add_patch(mpatches.Circle((50, 52), 26, fc="#F6E7C8", ec=FORET, lw=1.0))
ax.add_patch(mpatches.Circle((50, 52), 9, fc="white", ec=GRIS, lw=0.9, ls="--"))
ax.text(50, 52, "médulla", ha="center", va="center", fontsize=7.2, color=GRIS)
ax.text(50, 66, "cortex", ha="center", fontsize=8.4, color="#8A6416", fontweight="bold")
ax.text(50, 84, "cuticule", ha="center", fontsize=8.4, color=FORET, fontweight="bold")
for k in range(18):
    a = np.linspace(0, 2 * np.pi, 18, endpoint=False)[k]
    ax.plot([50 + 26 * np.cos(a), 50 + 34 * np.cos(a)],
            [52 + 26 * np.sin(a), 52 + 34 * np.sin(a)], color=FORET, lw=0.7)
ax.text(6, 16, "Trois liens : disulfure (S-S), hydrogène, ionique", fontsize=7.8, color=FORET)
ax.text(6, 9, "La coloration permanente casse et reforme les S-S ; l'eau joue sur les liaisons H",
        fontsize=7.4, color=GRIS)
ax.text(94, 16, "Adsorption ≠ pénétration ≠ réparation", fontsize=7.8, color=ROUGE,
        ha="right", style="italic")
save(fig, "f07-fibre-capillaire")


# ---------------------------------------------------------------- 7. trois mécanismes
fig, axes = plt.subplots(1, 3, figsize=(7.8, 2.9))
titres = ["Dénaturation", "Hydrolyse", "Agrégation"]
sous = ["structure perdue,\nmasse intacte", "chaîne coupée,\nmasse qui baisse", "molécules collées,\nmasse apparente ↑"]
cols = [MINT, "#F6E7C8", "#F2DEDB"]
for ax, t, s, c in zip(axes, titres, sous, cols):
    ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
    ax.add_patch(mpatches.FancyBboxPatch((0.4, 0.4), 9.2, 9.2, boxstyle="round,pad=0.2",
                                         fc=c, ec=FORET, lw=1.0))
    ax.text(5, 8.3, t, ha="center", fontsize=9.0, color=FORET, fontweight="bold")
    ax.text(5, 1.9, s, ha="center", fontsize=7.0, color="#14524A")
for ax in axes[:1]:
    xs = np.linspace(1.4, 8.6, 12)
    ax.plot(xs, 5 + 1.6 * np.sin(xs * 1.3), color=SAFRAN, lw=1.8)
    ax.plot(xs, 4.2 + 0.9 * np.sin(xs * 0.9 + 1), color=GRIS, lw=1.2, ls="--")
    ax.text(5, 6.9, "hélices → pelote", ha="center", fontsize=6.8, color=GRIS)
xs = np.linspace(1.4, 8.6, 12)
axes[1].plot(xs[:5], np.full(5, 5.4), color=FORET, lw=2.0)
axes[1].plot(xs[6:], np.full(6, 4.6), color=FORET, lw=2.0)
axes[1].text(5, 6.6, "liaison coupée", ha="center", fontsize=6.8, color=ROUGE)
for dx, dy in [(-1.2, 0.8), (0.6, 1.1), (1.6, 0.3), (-0.4, 0.2)]:
    axes[2].add_patch(mpatches.Circle((5 + dx, 5 + dy), 0.55, fc=FORET, ec=FORET, lw=0.6, alpha=0.75))
axes[2].text(5, 6.9, "amas", ha="center", fontsize=6.8, color=ROUGE)
fig.suptitle("Trois mots voisins, trois mécanismes distincts", color=FORET,
             fontweight="bold", fontsize=10, y=1.02)
save(fig, "f07-trois-mecanismes")

print("figures F07 générées : quatre-niveaux, masses, mn-mw, trois-voies, 500-da, "
      "fibre-capillaire, trois-mecanismes")
