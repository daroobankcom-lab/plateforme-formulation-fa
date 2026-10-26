#!/usr/bin/env python3
"""Figures pour la Formation 07, partie 02 (matières premières, dosages, compatibilité)."""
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


# ------------------------------------------------- 1. les 18 lignes en quatre blocs
fig, ax = plt.subplots(figsize=(7.6, 3.9))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("Une fiche technique : quatre blocs, dix-huit lignes", color=FORET, fontweight="bold")
blocs = [("Identité", "nom, nature, procédé,\nINCI, CAS", 2, 25, MINT),
         ("Matière", "matière sèche, matière active,\nmasse, distribution", 26, 51, "#F6E7C8"),
         ("Comportement", "charge, solubilité, pH,\nviscosité, conservateurs", 52, 76, "#DDE8F0"),
         ("Cadre", "sécurité, limites, statut,\nconservation, traçabilité", 77, 99, "#F2DEDB")]
for titre, sous, x0, x1, col in blocs:
    ax.add_patch(mpatches.FancyBboxPatch((x0, 46), x1 - x0, 34, boxstyle="round,pad=0.5",
                                         fc=col, ec=FORET, lw=1.1))
    ax.text((x0 + x1) / 2, 71, titre, ha="center", fontsize=9.6, color=FORET, fontweight="bold")
    ax.text((x0 + x1) / 2, 56, sous, ha="center", fontsize=7.2, color="#14524A")
ax.text(50, 34, "Un bloc manquant = un risque déplacé : le dosage, l'allégation ou le dossier",
        ha="center", fontsize=8.4, color=ROUGE, style="italic")
ax.text(50, 20, "Les fiches courtes parlent d'effet ; les fiches sérieuses donnent des chiffres, "
                "des méthodes et des limites.", ha="center", fontsize=8.0, color=GRIS)
ax.text(50, 8, "Question de tri : « quelle valeur, mesurée comment, sur quel lot ? »",
        ha="center", fontsize=8.2, color=FORET)
save(fig, "f07p2-fiche-18-lignes")


# ------------------------------------------------- 2. trois procédés et leur distribution
fig, axes = plt.subplots(1, 3, figsize=(7.8, 3.0))
titres = ["Acide", "Alcalin", "Enzymatique"]
sous = ["masses faibles,\nbeaucoup de monomères", "masses faibles,\ncouleur à surveiller",
        "distribution large,\npeptides conservés"]
cols = [MINT, "#F2DEDB", "#F6E7C8"]
rng = np.random.default_rng(7)
jeux = [rng.gamma(2.0, 120, 400), rng.gamma(2.2, 130, 400), rng.gamma(4.5, 260, 400)]
for ax, t, s, c, d in zip(axes, titres, sous, cols, jeux):
    ax.set_facecolor(c)
    ax.hist(np.log10(d), bins=14, color=FORET, alpha=0.75, edgecolor="white")
    ax.set_title(t, color=FORET, fontweight="bold", fontsize=9.6)
    ax.set_xlabel("log masse (Da)")
    ax.set_yticks([])
    ax.text(0.5, 0.86, s, transform=ax.transAxes, ha="center", fontsize=7.0, color="#14524A")
    ax.set_xlim(1.6, 4.2)
fig.suptitle("Trois procédés, trois distributions : le degré d'hydrolyse ne suffit pas à décrire un produit",
             color=FORET, fontweight="bold", fontsize=10, y=1.02)
save(fig, "f07p2-trois-procedes")


# ------------------------------------------------- 3. les trois niveaux de concentration
fig, ax = plt.subplots(figsize=(7.6, 3.7))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("Du fût au produit fini : trois niveaux, un seul compte juste", color=FORET,
             fontweight="bold")
etages = [("Produit commercial", "32,1 g pour 1 000 g\nsoit 3,21 %", 6, MINT),
          ("Matière sèche", "7,06 g\n(22 % de matière sèche)", 37, "#F6E7C8"),
          ("Matière active", "6,0 g\n(85 % de la matière sèche)", 68, "#DDE8F0")]
for titre, chiffre, x, col in etages:
    ax.add_patch(mpatches.FancyBboxPatch((x, 44), 26, 34, boxstyle="round,pad=0.5",
                                         fc=col, ec=FORET, lw=1.1))
    ax.text(x + 13, 72, titre, ha="center", fontsize=8.6, color=FORET, fontweight="bold")
    ax.text(x + 13, 56, chiffre, ha="center", fontsize=8.0, color="#14524A")
for x in (32.6, 63.6):
    ax.annotate("", xy=(x + 3.4, 61), xytext=(x - 0.4, 61),
                arrowprops=dict(arrowstyle="-|>", color=SAFRAN, lw=1.8))
ax.text(50, 34, "Objectif de la formule : 0,60 % de matière active", ha="center",
        fontsize=8.4, color=GRIS)
ax.text(50, 22, "Annoncer « 0,6 % de peptide » alors que le dosage est de 3,21 % de produit : "
                "l'erreur la plus fréquente du dossier.", ha="center", fontsize=7.8, color=ROUGE)
ax.text(50, 9, "Vérification : refaire le chemin inverse. Si le retour ne donne pas le chiffre de départ, "
               "une conversion a été oubliée.", ha="center", fontsize=7.6, color=FORET)
save(fig, "f07p2-trois-niveaux")


# ------------------------------------------------- 4. deux distributions, même moyenne
fig, ax = plt.subplots(figsize=(7.6, 3.6))
x = np.linspace(0, 6000, 600)
etroite = np.exp(-0.5 * ((x - 1500) / 180) ** 2)
large = 0.55 * np.exp(-0.5 * ((x - 1500) / 900) ** 2)
ax.fill_between(x, etroite, color=MINT, alpha=0.9, label="lot étroit (Ip ≈ 1,1)")
ax.fill_between(x, large, color=SAFRAN, alpha=0.45, label="lot large (Ip ≈ 2,2)")
ax.axvline(1500, color=FORET, ls="--", lw=1.4)
ax.text(1560, 0.95, "même masse moyenne", color=FORET, fontsize=7.6)
ax.set_xlabel("Masse (Da)"); ax.set_ylabel("Fréquence relative")
ax.set_yticks([])
ax.set_title("Deux lots, une même moyenne : deux comportements", color=FORET, fontweight="bold")
ax.legend(frameon=False, loc="upper right", fontsize=7.4)
ax.spines[["top", "right"]].set_visible(False)
fig.text(0.5, 0.005, "Le lot large contient une queue de molécules lourdes : film, trouble, rétention, "
                     "sensation collante.", ha="center", fontsize=7.2, color=GRIS)
save(fig, "f07p2-deux-lots")


# ------------------------------------------------- 5. coût par matière active
fig, ax = plt.subplots(figsize=(7.4, 3.5))
noms = ["A\n12 €/kg, MS 20 %", "B\n38 €/kg, MS 45 %", "C\n5 €/kg, MS 12 %"]
couts = [0.80, 0.53, 0.71]
cols = [MINT, "#F6E7C8", "#F2DEDB"]
bars = ax.bar(noms, couts, color=cols, edgecolor=FORET, lw=1.0, width=0.55)
for b, v in zip(bars, couts):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.02, f"{v:.2f} €".replace(".", ","),
            ha="center", fontsize=9, color=FORET, fontweight="bold")
ax.set_ylim(0, 1.0)
ax.set_ylabel("Coût en matière active\n(€ par kg de produit)")
ax.set_title("Le prix du fût ne dit rien : c'est la matière active qui décide", color=FORET,
             fontweight="bold")
ax.grid(axis="y", color="#E3E8E4", lw=0.6); ax.set_axisbelow(True)
ax.spines[["top", "right"]].set_visible(False)
fig.text(0.5, 0.005, "Exemple pédagogique : dosages 1,2 % / 0,6 % / 1,0 % de matière active, "
                     "fractions actives 90 % / 95 % / 70 %.", ha="center", fontsize=7.2, color=GRIS)
save(fig, "f07p2-cout-matiere-active")


# ------------------------------------------------- 6. matrice de compatibilité
fig, ax = plt.subplots(figsize=(7.4, 3.9))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("Compatibilité : lire la charge avant de lire le dosage", color=FORET, fontweight="bold")
cols_lab = ["Tensioactif\nanionique", "Tensioactif\nnon ionique", "Conservateur\ncationique",
            "Électrolyte", "Chélatant"]
rows_lab = ["Peptide\ncationique", "Peptide\nanionique"]
codes = [[2, 0, 1, 2, 0], [1, 0, 2, 2, 0]]
couleurs = {0: "#DFF0E4", 1: "#FBF0D2", 2: "#F6DDD7"}
x0, y0, w, h = 24, 40, 14, 18
for j, lab in enumerate(cols_lab):
    ax.text(x0 + j * w + w / 2, y0 + 2 * h + 6, lab, ha="center", fontsize=7.2, color=FORET)
for i, lab in enumerate(rows_lab):
    ax.text(x0 - 2, y0 + (1 - i) * h + h / 2, lab, ha="right", va="center", fontsize=7.2,
            color=FORET)
    for j in range(len(cols_lab)):
        ax.add_patch(mpatches.Rectangle((x0 + j * w, y0 + (1 - i) * h), w, h,
                                        fc=couleurs[codes[i][j]], ec="white", lw=1.2))
ax.text(x0, y0 - 8, "vert : compatible", fontsize=7.0, color="#2F6B44")
ax.text(x0 + 20, y0 - 8, "jaune : à tester", fontsize=7.0, color="#8A6416")
ax.text(x0 + 40, y0 - 8, "rouge : interaction probable", fontsize=7.0, color=ROUGE)
ax.text(50, 18, "Le test binaire (peptide + ingrédient) coûte une heure ; il évite une réclamation.",
        ha="center", fontsize=7.8, color=GRIS)
save(fig, "f07p2-compatibilite")


# ------------------------------------------------- 7. trois protocoles dans le temps
fig, ax = plt.subplots(figsize=(7.6, 3.4))
ax.set_xlim(-0.5, 30.5); ax.set_ylim(0, 3.4); ax.axis("off")
ax.set_title("Trois protocoles, trois durées, trois réponses", color=FORET, fontweight="bold")
protos = [("Binaire", 7, 2.55, MINT), ("Formule", 7, 1.65, "#F6E7C8"),
          ("Vieillissement 4 °C / 25 °C / 45 °C", 28, 0.75, "#DDE8F0")]
for nom, duree, y, col in protos:
    ax.add_patch(mpatches.FancyBboxPatch((0, y), duree, 0.55, boxstyle="round,pad=0.06",
                                         fc=col, ec=FORET, lw=1.0))
    ax.text(0.4, y + 0.72, nom, fontsize=8.0, color=FORET)
    ax.text(duree + 0.6, y + 0.26, f"J+{duree}" if duree < 28 else "S+4", fontsize=7.6,
            color=GRIS, va="center")
ax.plot([0, 0], [0.5, 3.1], color=SAFRAN, lw=2)
for j in range(0, 29, 7):
    ax.plot([j], [0.5], marker="|", color=SAFRAN, ms=9)
    ax.text(j, 0.25, f"J+{j}", ha="center", fontsize=7.0, color=GRIS)
ax.text(15, 0.02, "Aspect, pH, turbidité à chaque point ; viscosité et odeur sur le protocole formule",
        ha="center", fontsize=7.2, color=GRIS)
save(fig, "f07p2-trois-protocoles")

print("figures F07 P02 : six blocs + protocoles générés")
