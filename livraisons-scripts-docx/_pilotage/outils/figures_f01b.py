#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Figures SVG + PNG pour les parties 03 a 08 de la Formation 01."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon

OUT = "/home/user/plateforme-formulation-fa/livraisons-scripts-docx/presentations/assets/figures"
os.makedirs(OUT, exist_ok=True)

FORET = "#1F3D2B"
SAFRAN = "#D9A03C"
PORCELAINE = "#F5F1E8"
INK = "#2B2B2B"
GRIS = "#8C8C86"
BRUN = "#7A4B2A"

plt.rcParams.update({
    "font.family": "DejaVu Serif",
    "font.size": 8,
    "axes.edgecolor": INK,
    "axes.labelcolor": INK,
    "text.color": INK,
    "xtick.color": INK,
    "ytick.color": INK,
    "axes.titlesize": 9,
    "figure.facecolor": PORCELAINE,
    "axes.facecolor": "white",
    "savefig.facecolor": PORCELAINE,
})


def save(fig, name):
    for ext in ("svg", "png"):
        fig.savefig(os.path.join(OUT, f"{name}.{ext}"), dpi=300,
                    bbox_inches="tight", pad_inches=0.18)
    plt.close(fig)


# 09 - HLB requis et melange
fig, ax = plt.subplots(figsize=(6.4, 3.4))
familles = ["Antimousse", "E/H", "Mouillant", "H/E", "Détergent", "Solubilisant"]
requis = [1.5, 5.0, 9.0, 11.0, 14.0, 16.5]
couleurs = [GRIS, BRUN, SAFRAN, FORET, SAFRAN, GRIS]
ax.barh(familles, requis, color=couleurs, height=0.6)
ax.axvline(11.5, color=INK, linestyle="--", linewidth=1)
ax.text(11.65, 5.35, "Melange A + B : HLB 11,5", fontsize=8, color=INK)
for y, v in enumerate(requis):
    ax.text(v + 0.15, y, f"{v:g}", va="center", fontsize=7.5)
ax.set_xlim(0, 20)
ax.set_xlabel("HLB requis par fonction")
ax.set_title("HLB : chaque fonction a une plage, pas une valeur unique")
ax.grid(axis="x", color="#DDD8CA", linewidth=0.6)
ax.set_axisbelow(True)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
save(fig, "09-hlb-fonctions")

# 10 - Ostwald-de Waele
fig, ax = plt.subplots(figsize=(6.4, 3.8))
g = np.logspace(-1, 2.3, 200)
A = 40 * g ** (-0.75)
B = 8 * g ** (-0.30)
ax.loglog(g, A, color=FORET, linewidth=2, label="Produit A : K = 40, n = 0,25")
ax.loglog(g, B, color=SAFRAN, linewidth=2, label="Produit B : K = 8, n = 0,70")
ax.plot([1, 1, 100, 100], [40, 8, 1.26, 2.01], "o", color=INK, markersize=5, linestyle="none")
ax.annotate("1 s-1 : A = 40 Pa.s ; B = 8 Pa.s", xy=(1, 40), xytext=(1.6, 110),
            fontsize=7.5, arrowprops=dict(arrowstyle="->", color=GRIS, lw=0.8))
ax.annotate("100 s-1 : A = 1,26 Pa.s ; B = 2,01 Pa.s", xy=(100, 2.01), xytext=(1.2, 0.62),
            fontsize=7.5, arrowprops=dict(arrowstyle="->", color=GRIS, lw=0.8))
ax.set_xlabel("Taux de cisaillement (s-1)")
ax.set_ylabel("Viscosite apparente (Pa.s)")
ax.set_ylim(0.45, 200)
ax.set_xlim(0.08, 250)
ax.set_title("Le classement s'inverse : rhéofluidifiant fort contre rhéofluidifiant faible")
ax.legend(frameon=False, fontsize=7.5, loc="upper right")
ax.grid(True, which="both", color="#E4DFD2", linewidth=0.5)
ax.set_axisbelow(True)
for s_ in ("top", "right"):
    ax.spines[s_].set_visible(False)
save(fig, "10-ostwald")

# 11 - changement d'echelle
fig, ax = plt.subplots(figsize=(6.4, 3.4))
regles = ["Vitesse de rotation\nconstante", "Vitesse en bout\nde pale constante", "Puissance spécifique\nconstante"]
valeurs = [600, 240, 326]
ax.bar(regles, valeurs, color=[GRIS, FORET, SAFRAN], width=0.55)
for i, v in enumerate(valeurs):
    ax.text(i, v + 15, f"{v} tr/min", ha="center", fontsize=8.5, color=INK)
ax.axhline(600, color=INK, linestyle=":", linewidth=0.9)
ax.text(2.42, 612, "référence laboratoire : 600 tr/min", ha="right", fontsize=7.5, color=GRIS)
ax.set_ylim(0, 720)
ax.set_ylabel("Vitesse de rotation du mobile de 100 mm")
ax.set_title("Passer de 40 à 100 mm : trois règles, trois vitesses différentes")
ax.grid(axis="y", color="#DDD8CA", linewidth=0.6)
ax.set_axisbelow(True)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
save(fig, "11-changement-echelle")

# 12 - refroidissement
fig, ax = plt.subplots(figsize=(6.4, 3.4))
t = np.linspace(0, 60, 400)
lent = 25 + 50 * np.exp(-t / 22.0)
rapide = 25 + 50 * np.exp(-t / 6.0)
ax.plot(t, rapide, color=SAFRAN, linewidth=2, label="Refroidissement rapide (4 K/min)")
ax.plot(t, lent, color=FORET, linewidth=2, label="Refroidissement lent (1,5 K/min)")
ax.axhspan(38, 42, color=BRUN, alpha=0.12)
ax.text(31, 43.2, "Palier de cristallisation : la structure se met en place", fontsize=7.5, color=BRUN)
ax.set_xlabel("Temps (min)")
ax.set_ylabel("Température du produit (°C)")
ax.set_ylim(20, 82)
ax.set_title("Deux vitesses de refroidissement, deux structures")
ax.legend(frameon=False, fontsize=7.5, loc="upper right")
ax.grid(color="#E4DFD2", linewidth=0.5)
ax.set_axisbelow(True)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
save(fig, "12-refroidissement")

# 13 - plan de stabilite
fig, ax = plt.subplots(figsize=(6.6, 3.2))
lignes = [
    ("25 °C / 60 % HR", 0, 24, FORET, "24 mois"),
    ("30 °C / 65 % HR", 0, 12, SAFRAN, "12 mois"),
    ("40 °C / 75 % HR", 0, 6, BRUN, "6 mois"),
    ("Cycles -10 / 25 °C", 0, 1.2, GRIS, "5 cycles (10 j)"),
    ("Lumière 1,2 M lux·h", 0, 1.7, GRIS, "≈ 50 j"),
]
for i, (nom, debut, fin, coul, lab) in enumerate(lignes):
    ax.barh(i, fin - debut, left=debut, height=0.5, color=coul, alpha=0.9)
    ax.text(fin + 0.35, i, lab, va="center", fontsize=7.5)
ax.set_yticks(range(len(lignes)))
ax.set_yticklabels([l[0] for l in lignes], fontsize=8)
ax.invert_yaxis()
ax.set_xlim(0, 27)
ax.set_xlabel("Durée (mois)")
ax.set_title("Plan de stabilité : conditions, durées et points de mesure")
for x in (0, 1, 2, 3, 6, 9, 12, 18, 24):
    ax.axvline(x, color="#D9D3C4", linewidth=0.5, zorder=0)
ax.set_axisbelow(True)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
save(fig, "13-plan-stabilite")

# 14 - pyramide documentaire
fig, ax = plt.subplots(figsize=(6.2, 3.8))
ax.set_xlim(0, 10)
ax.set_ylim(0, 7.2)
ax.axis("off")
niveaux = [
    ("Politique", "engagement", FORET),
    ("Procédures", "organisation", "#35624A"),
    ("Instructions", "exécution", SAFRAN),
    ("Enregistrements", "preuve", BRUN),
]


def demi(y):
    return 4.5 - 0.52 * y


for i, (nom, sous, coul) in enumerate(niveaux):
    y0 = i * 1.55 + 0.15
    y1 = y0 + 1.4
    poly = Polygon([[5 - demi(y0), y0], [5 + demi(y0), y0],
                    [5 + demi(y1), y1], [5 - demi(y1), y1]],
                   closed=True, facecolor=coul, edgecolor="white", linewidth=1.5)
    ax.add_patch(poly)
    ax.text(5, y0 + 0.86, nom, ha="center", va="center", color="white",
            fontsize=8.5, weight="bold")
    ax.text(5, y0 + 0.42, sous, ha="center", va="center", color="white", fontsize=7)
ax.annotate("", xy=(9.55, 0.15), xytext=(9.55, 6.55),
            arrowprops=dict(arrowstyle="->", color=GRIS, lw=1))
ax.text(9.75, 3.35, "durable", rotation=90, va="center", fontsize=7, color=GRIS)
ax.set_title("Quatre niveaux documentaires : de l'engagement à la preuve")
save(fig, "14-pyramide-documentaire")

# 15 - temperature accelere
fig, ax = plt.subplots(figsize=(6.2, 3.2))
T = np.linspace(20, 50, 200)
Ea = 75000.0
R = 8.314
k = np.exp(-Ea / R * (1 / (T + 273.15) - 1 / 298.15))
ax.plot(T, k, color=FORET, linewidth=2)
ax.plot([40], [np.exp(-Ea / R * (1 / 313.15 - 1 / 298.15))], "o", color=SAFRAN, markersize=7)
ax.annotate("40 °C : facteur 4,3\n(3 mois ≈ 13 mois à 25 °C)", xy=(40, 4.27), xytext=(30.5, 6.2),
            fontsize=7.5, arrowprops=dict(arrowstyle="->", color=GRIS, lw=0.8))
ax.axhline(1, color=GRIS, linestyle=":", linewidth=0.9)
ax.set_xlabel("Température d'essai (°C)")
ax.set_ylabel("Facteur d'accélération (base 25 °C)")
ax.set_title("Arrhenius : Ea = 75 kJ/mol, une extrapolation indicative")
ax.grid(color="#E4DFD2", linewidth=0.5)
ax.set_axisbelow(True)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
save(fig, "15-arrhenius")
print("OK")
