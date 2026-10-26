#!/usr/bin/env python3
"""Figures pour la Formation 03 (émollients, huiles, matières structurantes)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
import numpy as np

OUT = "/home/user/plateforme-formulation-fa/livraisons-scripts-docx/presentations/assets/figures"
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({"font.size": 9, "axes.titlesize": 10, "axes.labelsize": 9,
                     "figure.dpi": 200, "savefig.dpi": 200})
FORET = "#1D5648"; SAFRAN = "#D99A2B"; GRIS = "#7C8A82"; MINT = "#EAF0EC"
ROUGE = "#A6432F"


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, name + ".png"), facecolor="white")
    fig.savefig(os.path.join(OUT, name + ".svg"), facecolor="white")
    plt.close(fig)


# 1. Profils de fusion schématiques : trois comportements
fig, ax = plt.subplots(figsize=(7.2, 4.0))
T = np.linspace(15, 90, 600)
cacao = 100 / (1 + np.exp(-(T - 34) / 1.6))
shea = 100 / (1 + np.exp(-(T - 42) / 7.5))
cire = 100 / (1 + np.exp(-(T - 63) / 3.2))
ax.plot(T, cacao, color=FORET, lw=2.6, label="Beurre de cacao : fusion étroite")
ax.plot(T, shea, color=SAFRAN, lw=2.6, label="Beurre de karité : fusion étalée")
ax.plot(T, cire, color=GRIS, lw=2.6, label="Cire d'abeille : fusion haute")
ax.axvspan(30, 37, color=FORET, alpha=0.07)
ax.text(21, 104, "schéma de principe, non tracé sur données mesurées",
        fontsize=7.5, color=GRIS, style="italic")
ax.annotate("peau : 32–34 °C", xy=(33, 50), xytext=(20, 72),
            fontsize=8, color=FORET,
            arrowprops=dict(arrowstyle="->", color=FORET, lw=0.9))
ax.set_xlabel("Température (°C)")
ax.set_ylabel("Fraction fondue (%)")
ax.set_xlim(15, 90); ax.set_ylim(0, 112)
ax.set_yticks([0, 25, 50, 75, 100])
ax.grid(alpha=0.25)
ax.legend(frameon=False, fontsize=8, loc="lower right")
ax.set_title("Lire un profil de fusion : pente, position, largeur")
save(fig, "f03-profils-fusion")

# 2. Réseau cristallin et fraction liquide
fig, axes = plt.subplots(1, 2, figsize=(7.8, 3.8))
rng = np.random.default_rng(11)
configs = [
    ("Réseau fin et continu", 150, 4.0, 1.5, FORET, "texture lisse, liquide retenu"),
    ("Réseau lâche, cristaux grossiers", 26, 11.0, 3.0, "#7A8C82", "liquide libre → exsudation"),
]
for ax, (titre, n, long, ep, coul, sous) in zip(axes, configs):
    ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
    ax.set_title(titre, fontsize=9.5, color=FORET, fontweight="bold")
    for _ in range(n):
        x, y = rng.uniform(4, 92), rng.uniform(8, 92)
        a = rng.uniform(0, np.pi)
        ax.plot([x, x + long * np.cos(a)], [y, y + long * np.sin(a)],
                color=coul, lw=ep + 1.2, solid_capstyle="round", alpha=0.9)
    ax.text(50, 2, sous, ha="center", fontsize=8, color=GRIS, style="italic")
axes[0].add_patch(mpatches.Circle((66, 62), 5, color=SAFRAN, alpha=0.45))
axes[0].text(66, 62, "liquide\nretenu", ha="center", va="center", fontsize=6.5, color="#4A3000")
axes[1].add_patch(mpatches.Circle((30, 30), 8, color=SAFRAN, alpha=0.5))
axes[1].add_patch(mpatches.Circle((62, 46), 6, color=SAFRAN, alpha=0.5))
axes[1].add_patch(mpatches.Circle((78, 22), 10, color=SAFRAN, alpha=0.55))
axes[1].annotate("", xy=(50, 96), xytext=(78, 30),
                 arrowprops=dict(arrowstyle="-|>", color=ROUGE, lw=1.4))
axes[1].text(50, 97, "migration", ha="center", fontsize=7.5, color=ROUGE)
fig.suptitle("Un solide cosmétique : des cristaux et du liquide immobilisé", fontsize=10.5, color=FORET)
save(fig, "f03-reseau-cristallin")

# 3. Polymorphes du beurre de cacao (Wille & Lutton 1966)
fig, ax = plt.subplots(figsize=(7.2, 3.8))
formes = ["I", "II", "III", "IV", "V", "VI"]
tfusion = [17.3, 23.3, 25.5, 27.5, 33.8, 36.3]
couleurs = [GRIS, GRIS, SAFRAN, SAFRAN, FORET, "#2E7A63"]
barres = ax.barh(formes, tfusion, color=couleurs, height=0.62)
for b, v in zip(barres, tfusion):
    ax.text(v + 0.6, b.get_y() + b.get_height() / 2, f"{v}".replace(".", ",") + " °C",
            va="center", fontsize=8.5, color="#243B33")
ax.axvline(32, color=ROUGE, lw=0.9, ls=":")
ax.text(32.6, 4.6, "peau : 32–34 °C", fontsize=7.5, color=ROUGE)
ax.set_xlim(0, 46)
ax.set_xlabel("Point de fusion des formes cristallines (°C)")
ax.set_title("Beurre de cacao : six formes, une seule recherchée (forme V)")
fig.text(0.02, 0.01, "Valeurs : Wille & Lutton, JAOCS 1966. La forme VI se forme par transformation de la forme V.",
         fontsize=7, color=GRIS, style="italic")
ax.grid(axis="x", alpha=0.22)
fig.subplots_adjust(bottom=0.22)
save(fig, "f03-polymorphes")

# 4. Abaissement eutectique schématique
fig, ax = plt.subplots(figsize=(7.0, 3.9))
x = np.linspace(0, 100, 400)
lineaire = 42 - 0.0 * x
courbe = 42 - 26 * (np.sin(np.pi * x / 100) ** 1.5)
ax.plot(x, lineaire, "--", color=GRIS, lw=1.6, label="Prévision linéaire (moyenne)")
ax.plot(x, courbe, color=FORET, lw=2.6, label="Comportement réel d'un mélange")
imin = int(np.argmin(courbe))
ax.plot(x[imin], courbe[imin], "o", color=ROUGE, ms=6)
ax.annotate("abaissement eutectique :\nle mélange fond plus bas\nque ses composants",
            xy=(x[imin], courbe[imin]), xytext=(52, 24),
            fontsize=8.5, color=ROUGE,
            arrowprops=dict(arrowstyle="->", color=ROUGE, lw=1.0))
ax.set_xlabel("Proportion de beurre de karité dans le mélange (% masse)")
ax.set_ylabel("Température de fusion observée (°C)")
ax.set_xlim(0, 100); ax.set_ylim(10, 52)
ax.grid(alpha=0.25)
ax.legend(frameon=False, fontsize=8, loc="upper center", bbox_to_anchor=(0.5, 1.0))
ax.set_title("Mélanger n'est pas additionner : le cas cacao + karité")
fig.subplots_adjust(bottom=0.2)
fig.text(0.02, 0.015, "schéma pédagogique : allure qualitative, pas une courbe mesurée",
         fontsize=7, color=GRIS, style="italic")
save(fig, "f03-eutectique")

# 5. Arbre de diagnostic des défauts
fig, ax = plt.subplots(figsize=(7.6, 4.5))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")


def boite(x, y, w, h, texte, couleur, tc="white", fs=8):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.5,rounding_size=1.0",
                                linewidth=0, facecolor=couleur))
    ax.text(x + w / 2, y + h / 2, texte, ha="center", va="center",
            fontsize=fs, color=tc, linespacing=1.35)


def fleche(x1, y1, x2, y2):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=GRIS, lw=0.9,
                                shrinkA=1, shrinkB=3))


boite(36, 86, 28, 9, "Défaut observé", FORET, fs=9.5)
C1, C2, C3 = 3.0, 36.0, 69.0
W = 28.0
boite(C1, 66, W, 9, "Surface\n(blanc, gras)", SAFRAN, tc="#3B2400")
boite(C2, 66, W, 9, "Texture\n(grain, dureté)", SAFRAN, tc="#3B2400")
boite(C3, 66, W, 9, "Tenue\n(déformation)", SAFRAN, tc="#3B2400")
fleche(50, 86, C1 + W / 2, 75); fleche(50, 86, C2 + W / 2, 75); fleche(50, 86, C3 + W / 2, 75)

boite(C1, 46, W, 11, "Brillant et gras\n→ exsudation\n(réduire la fraction liquide)", MINT, tc=FORET, fs=7.8)
boite(C1, 28, W, 11, "Pellicule mate\n→ blanchiment\n(tempérage, stockage)", MINT, tc=FORET, fs=7.8)
boite(C2, 46, W, 11, "Granuleux\n→ cristaux grossiers\n(revoir le refroidissement)", MINT, tc=FORET, fs=7.8)
boite(C2, 28, W, 11, "Plus ferme que le témoin\n→ cristallisation lente\n(dose de matière dure)", MINT, tc=FORET, fs=7.8)
boite(C3, 37, W, 11, "S'affaisse à 35 °C\n→ réseau trop faible\n(plus de structurant)", MINT, tc=FORET, fs=7.8)
fleche(C1 + W / 2, 66, C1 + W / 2, 57); fleche(C1 + W / 2, 46, C1 + W / 2, 39)
fleche(C2 + W / 2, 66, C2 + W / 2, 57); fleche(C2 + W / 2, 46, C2 + W / 2, 39)
fleche(C3 + W / 2, 66, C3 + W / 2, 48)
ax.text(50, 8, "Un même symptôme peut avoir deux causes : observer, comparer à un témoin, puis mesurer.",
        ha="center", fontsize=8, color=GRIS, style="italic")
ax.set_title("Diagnostiquer avant de corriger : quatre défauts, quatre causes")
save(fig, "f03-defauts")

# 6. Échelle des mesures
fig, ax = plt.subplots(figsize=(7.2, 3.6))
mesures = ["Point de goutte", "Pénétrométrie", "Cycles 4/40 °C", "Microscopie polarisante"]
ce_qu_il_dit = ["début de fusion", "résistance mécanique", "tenue dans le temps", "taille et forme des cristaux"]
delai = [1, 1, 4, 2]
couts = [0.35, 0.55, 0.75, 0.45]
ax.scatter(delai, couts, s=320, color=[FORET, SAFRAN, "#2E7A63", GRIS], zorder=3)
for d, c, m, q in zip(delai, couts, mesures, ce_qu_il_dit):
    ax.annotate(f"{m}\n{q}", xy=(d, c), xytext=(d + 0.12, c + 0.07),
                fontsize=8, color="#243B33")
ax.set_xlabel("Délai avant d'obtenir un résultat (semaines)")
ax.set_ylabel("Investissement relatif")
ax.set_xlim(0.5, 5.2); ax.set_ylim(0.2, 0.95)
ax.set_yticks([])
ax.grid(alpha=0.22)
ax.set_title("Quatre mesures complémentaires : aucune ne remplace les autres")
save(fig, "f03-mesures")

print("figures F03 : 6 fichiers générés")

# 7. Cascade d'étalement (schéma à quatre phases)
fig, ax = plt.subplots(figsize=(7.4, 3.7))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
phases = [("1. Dépôt", 3, 22, "contact, mouillage"), ("2. Étirement", 27, 24, "film mince, friction"),
          ("3. Rupture", 53, 22, "émulsion, résidu"), ("4. Résidu", 77, 21, "film, sensation")]
for titre, x, w, sous in phases:
    ax.add_patch(FancyBboxPatch((x, 48), w, 26, boxstyle="round,pad=0.4,rounding_size=1.2",
                                linewidth=0, facecolor=FORET))
    ax.text(x + w / 2, 61, titre, ha="center", va="center", color="white", fontsize=9, fontweight="bold")
    ax.text(x + w / 2, 35, sous, ha="center", va="center", color=GRIS, fontsize=7.8)
for x in (25.5, 51.5, 75.5):
    ax.annotate("", xy=(x + 2, 61), xytext=(x - 1.5, 61),
                arrowprops=dict(arrowstyle="-|>", color=SAFRAN, lw=1.6))
ax.text(2, 18, "Le geste dure quelques secondes ; chaque phase a sa propre physique et son propre descripteur sensoriel.",
        fontsize=7.8, color=GRIS, style="italic")
ax.text(2, 8, "Aucun émollient n'est bon ou mauvais en soi : il est adapté ou non à la phase qu'on veut piloter.",
        fontsize=7.8, color=FORET)
ax.set_title("La cascade d'étalement : quatre phases, quatre questions")
save(fig, "f03-cascade-etalement")

# 8. Trois émollients clés : profil comparé (scores pédagogiques)
fig, ax = plt.subplots(figsize=(7.2, 3.9))
criteres = ["Légèreté", "Étalement", "Résistance\nà l'oxydation", "Affinité\ncutanée", "Coût\nmodéré"]
coco = [5, 5, 4, 3, 4]
jojoba = [3, 3, 5, 4, 2]
squalane = [4, 4, 5, 5, 1]
import numpy as np
x = np.arange(len(criteres)); w = 0.26
ax.bar(x - w, coco, w, label="Coco-caprylate/caprate", color=FORET)
ax.bar(x, jojoba, w, label="Cire de jojoba", color=SAFRAN)
ax.bar(x + w, squalane, w, label="Squalane", color=GRIS)
ax.set_xticks(x); ax.set_xticklabels(criteres, fontsize=8)
ax.set_yticks([0, 1, 2, 3, 4, 5]); ax.set_ylim(0, 6.2)
ax.set_ylabel("Score comparatif (1 à 5)")
ax.legend(frameon=False, fontsize=8, ncol=3, loc="upper center", bbox_to_anchor=(0.5, 1.02))
ax.grid(axis="y", alpha=0.22)
ax.set_title("Trois matières, trois profils : comparer, pas classer")
fig.text(0.02, 0.015, "Scores pédagogiques destinés à la discussion : ils résument des tendances, ils ne mesurent rien.",
         fontsize=7, color=GRIS, style="italic")
fig.subplots_adjust(bottom=0.22, top=0.86)
save(fig, "f03-trois-emollients")

# 9. Cinétique d'oxydation et effet d'un antioxydant
fig, ax = plt.subplots(figsize=(7.2, 3.9))
t = np.array([0, 1, 2, 3, 4, 6, 8, 10])
sans = np.array([1.0, 1.6, 2.9, 5.2, 8.6, 18.5, 32.0, 51.0])
avec = np.array([1.0, 1.2, 1.5, 1.9, 2.4, 3.6, 5.4, 7.9])
ax.plot(t, sans, "o-", color=ROUGE, lw=2.2, label="Huile riche en linoléique, sans protection")
ax.plot(t, avec, "s-", color=FORET, lw=2.2, label="Même huile, antioxydant + flacon ambré")
ax.axhline(10, color=GRIS, ls=":", lw=0.9)
ax.text(0.2, 10.8, "seuil interne d'alerte (exemple)", fontsize=7.5, color=GRIS)
ax.set_xlabel("Mois à 25 °C"); ax.set_ylabel("Indice de peroxyde (meq O₂/kg)")
ax.set_xlim(0, 10.2); ax.set_ylim(0, 56)
ax.grid(alpha=0.25)
ax.legend(frameon=False, fontsize=8, loc="upper left")
ax.set_title("L'oxydation n'est pas linéaire : la période d'induction se mesure")
fig.text(0.02, 0.015, "Allure pédagogique inspirée de la cinétique classique d'oxydation ; valeurs non issues d'un essai réel.",
         fontsize=7, color=GRIS, style="italic")
fig.subplots_adjust(bottom=0.2)
save(fig, "f03-oxydation")

print("figures F03 : 9 fichiers générés")
