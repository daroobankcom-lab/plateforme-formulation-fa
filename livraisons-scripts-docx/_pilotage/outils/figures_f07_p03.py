#!/usr/bin/env python3
"""Figures pour la Formation 07, partie 03 (charge, compatibilité, tensioactifs, électrolytes)."""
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


# ------------------------------------------------- 1. charge nette en fonction du pH
fig, ax = plt.subplots(figsize=(7.6, 3.6))
ph = np.linspace(2, 12, 400)


def charge(ph, pi, amplitude=1.0):
    """Courbe sigmoïde simple, centrée sur le point isoélectrique."""
    return amplitude * (1 - 2 / (1 + np.exp(-(ph - pi) * 1.6)))


for pi, lab, col, style in [(4.5, "peptide acide (pI 4,5)", ROUGE, "-"),
                            (9.5, "peptide basique (pI 9,5)", BLEU, "--"),
                            (7.0, "peptide neutre (pI 7,0)", GRIS, ":")]:
    ax.plot(ph, charge(ph, pi), color=col, lw=2.2, ls=style, label=lab)
ax.axhline(0, color="#333333", lw=0.8)
ax.axvspan(4.5, 5.5, color=MINT, alpha=0.8, zorder=0)
ax.text(5.0, 1.55, "pH d'un soin\ncapillaire", ha="center", fontsize=7.6, color=FORET)
ax.set_xlim(2, 12); ax.set_ylim(-1.8, 1.8)
ax.set_xlabel("pH"); ax.set_ylabel("charge nette (u. e.)")
ax.set_title("La charge n'est pas une propriété : c'est une fonction du pH", color=FORET,
             fontweight="bold")
ax.legend(loc="lower left", fontsize=7.4, frameon=False)
ax.text(11.9, -1.72, "modèle pédagogique : trois peptides de pI différent",
        ha="right", fontsize=7.0, color=GRIS, style="italic")
ax.grid(alpha=0.25, lw=0.6)
save(fig, "f07p3-charge-ph")


# ------------------------------------------------- 2. quatre mécanismes d'adsorption
fig, ax = plt.subplots(figsize=(7.8, 3.7))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("Quatre mécanismes, quatre façons de tester", color=FORET, fontweight="bold")
cases = [("Électrostatique", "forces opposées,\nsensibles au sel", 1, MINT),
         ("Hydrophobe", "faible solubilité aqueuse,\npeu sensible au sel", 2, "#F6E7C8"),
         ("Liaisons H", "groupements polaires,\nsensibles au pH", 3, "#DDE8F0"),
         ("Covalent", "irréversible,\nrare mais réel", 4, "#F2DEDB")]
for titre, sous, i, col in cases:
    x0 = 2 + (i - 1) * 24.6
    ax.add_patch(mpatches.FancyBboxPatch((x0, 40), 22.6, 34, boxstyle="round,pad=0.5",
                                         fc=col, ec=FORET, lw=1.0))
    ax.text(x0 + 11.3, 66, titre, ha="center", fontsize=9.4, color=FORET, fontweight="bold")
    ax.text(x0 + 11.3, 50, sous, ha="center", fontsize=7.2, color="#14524A")
ax.text(50, 30, "Un seul test ne sépare pas quatre mécanismes : le sel sépare l'électrostatique, "
                "le pH sépare l'hydrogène.", ha="center", fontsize=8.2, color=ROUGE, style="italic")
ax.text(50, 16, "Ordre de preuve : mesurer sans sel, avec sel, à deux pH, puis après rinçage.",
        ha="center", fontsize=8.0, color=GRIS)
save(fig, "f07p3-quatre-mecanismes")


# ------------------------------------------------- 3. rapport molaire peptide / tensioactif
fig, ax = plt.subplots(figsize=(7.6, 3.5))
especes = ["tensioactif\n12 % · 372 Da", "électrolyte\n10 meq/L", "peptide\n0,6 % · 1 200 Da"]
valeurs = [323, 10, 5]
cols = [GRIS, SAFRAN, FORET]
y = np.arange(len(especes))
ax.barh(y, valeurs, color=cols, height=0.55)
ax.set_xscale("log")
ax.set_yticks(y); ax.set_yticklabels(especes, fontsize=8)
ax.set_xlabel("concentration molaire (mmol/L, échelle log)")
for yi, v in zip(y, valeurs):
    ax.text(v * 1.15, yi, f"{v:g} mmol/L", va="center", fontsize=8.4, color=FORET)
ax.set_xlim(1, 3000)
ax.set_title("Le pourcentage cache le nombre de molécules : rapport 1 pour 65", color=FORET,
             fontweight="bold")
ax.text(2600, 1.55, "5 ÷ 323 ≈ 1/65", fontsize=9.4, color=ROUGE, fontweight="bold", ha="right")
ax.grid(axis="x", alpha=0.25, lw=0.6)
save(fig, "f07p3-ratio-molaire")


# ------------------------------------------------- 4. seuil de trouble et marge
fig, ax = plt.subplots(figsize=(7.6, 3.6))
nacl = np.linspace(0, 2.0, 300)


def trouble(x, seuil):
    return 100 / (1 + np.exp(-(x - seuil) * 14))


ax.plot(nacl, trouble(nacl, 1.2), color=FORET, lw=2.4, label="formule A : seuil 1,2 %")
ax.plot(nacl, trouble(nacl, 0.9), color=ROUGE, lw=2.4, ls="--", label="formule B : seuil 0,9 %")
ax.axvspan(0, 0.45, color=MINT, alpha=0.9, zorder=0)
ax.axvline(0.45, color=SAFRAN, lw=1.6, ls=":")
ax.text(0.22, 14, "sel apporté\n0,45 %", ha="center", va="center", fontsize=7.6, color=FORET)
ax.annotate("", xy=(1.2, 55), xytext=(0.45, 55),
            arrowprops=dict(arrowstyle="<->", color=BLEU, lw=1.5))
ax.text(0.82, 60, "marge A : 0,75 pt\n(62 %)", ha="center", fontsize=7.6, color=BLEU)
ax.annotate("", xy=(0.9, 28), xytext=(0.45, 28),
            arrowprops=dict(arrowstyle="<->", color=SAFRAN, lw=1.5))
ax.text(0.67, 33, "marge B : 0,45 pt\n(1/3)", ha="center", fontsize=7.6, color=SAFRAN)
ax.set_xlim(0, 2.0); ax.set_ylim(0, 105)
ax.set_xlabel("NaCl ajouté (%)"); ax.set_ylabel("turbidité relative (%)")
ax.set_title("Deux formules, deux marges : 62 % contre un tiers du seuil", color=FORET,
             fontweight="bold")
ax.legend(loc="upper left", fontsize=7.4, frameon=False)
ax.grid(alpha=0.25, lw=0.6)
save(fig, "f07p3-seuil-trouble")


# ------------------------------------------------- 5. compétition pour les sites
fig, ax = plt.subplots(figsize=(7.6, 3.5))
scenarios = ["peptide seul", "+ polymère\ncationique", "+ tensioactif\nanionique",
             "+ conservateur\ncationique"]
peptide = [72, 38, 46, 41]
autres = [0, 34, 30, 27]
libres = [28, 28, 24, 32]
y = np.arange(len(scenarios))
ax.barh(y, peptide, color=FORET, height=0.55, label="sites occupés par le peptide")
ax.barh(y, autres, left=peptide, color=SAFRAN, height=0.55, label="sites pris par un partenaire")
ax.barh(y, libres, left=np.array(peptide) + np.array(autres), color="#D7DEDA", height=0.55,
        label="sites restés libres")
ax.set_yticks(y); ax.set_yticklabels(scenarios, fontsize=8)
ax.set_xlabel("part des sites occupés (%)"); ax.set_xlim(0, 100)
ax.set_title("La compétition ne se devine pas : elle se compte en sites", color=FORET,
             fontweight="bold")
for yi, p in zip(y, peptide):
    ax.text(p / 2, yi, f"{p} %", va="center", ha="center", fontsize=8, color="white",
            fontweight="bold")
ax.legend(loc="lower center", bbox_to_anchor=(0.5, -0.42), ncol=3, fontsize=7.0, frameon=False)
ax.text(99, 3.45, "exemple pédagogique, à remplacer par une mesure", ha="right",
        fontsize=7.0, color=GRIS, style="italic")
ax.grid(axis="x", alpha=0.25, lw=0.6)
save(fig, "f07p3-competition")


# ------------------------------------------------- 6. douze symptômes
fig, ax = plt.subplots(figsize=(7.8, 4.2))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("Douze symptômes, douze premiers réflexes", color=FORET, fontweight="bold")
data = [("trouble immédiat", "pH et sel"), ("trouble au 10e jour", "microscope, odeur"),
        ("viscosité en baisse", "ordre d'ajout"), ("viscosité en hausse", "dose et pH"),
        ("mousse en baisse", "charge du tensioactif"), ("odeur", "conservation"),
        ("jaunissement", "sucre et lumière"), ("aucun effet", "charge et pH"),
        ("collant", "dose et masse"), ("irritation", "pH, conservateur"),
        ("déphasage", "émulsifiant"), ("labo ≠ production", "procédé écrit")]
for i, (sym, reflexe) in enumerate(data):
    col = i % 3
    row = i // 3
    x0 = 1.5 + col * 33
    y0 = 72 - row * 21.5
    ax.add_patch(mpatches.FancyBboxPatch((x0, y0), 30.5, 17, boxstyle="round,pad=0.4",
                                         fc=MINT if row % 2 == 0 else "#F7F3E8", ec=FORET, lw=0.9))
    ax.text(x0 + 1.6, y0 + 11.4, sym, fontsize=8.4, color=FORET, fontweight="bold")
    ax.text(x0 + 1.6, y0 + 4.6, "→ " + reflexe, fontsize=7.8, color="#14524A")
ax.text(50, 4, "Le symptôme ouvre une question ; il ne nomme jamais la cause.", ha="center",
        fontsize=8.4, color=ROUGE, style="italic")
save(fig, "f07p3-douze-symptomes")


# ------------------------------------------------- 7. programme de douze essais
fig, ax = plt.subplots(figsize=(7.8, 3.8))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("Douze essais, quatre blocs, une décision par bloc", color=FORET, fontweight="bold")
blocs = [("Bloc 1 · repères", ["témoin sans peptide", "dose 0,3 %", "dose 0,6 %"], MINT),
         ("Bloc 2 · pH", ["pH 4,5", "pH 5,5", "pH 6,5"], "#F6E7C8"),
         ("Bloc 3 · partenaires", ["+ polymère", "+ conservateur", "+ tensioactif"], "#DDE8F0"),
         ("Bloc 4 · milieu", ["+ 0,5 % NaCl", "eau dure", "rinçage ×3"], "#F2DEDB")]
for i, (titre, essais, col) in enumerate(blocs):
    x0 = 1.5 + i * 24.6
    ax.add_patch(mpatches.FancyBboxPatch((x0, 22), 22.8, 58, boxstyle="round,pad=0.5",
                                         fc=col, ec=FORET, lw=1.0))
    ax.text(x0 + 11.4, 71, titre, ha="center", fontsize=8.6, color=FORET, fontweight="bold")
    for j, e in enumerate(essais):
        ax.text(x0 + 11.4, 58 - j * 14, e, ha="center", fontsize=7.6, color="#14524A")
ax.text(50, 11, "Chaque bloc se termine par une décision écrite : garder, corriger, arrêter.",
        ha="center", fontsize=8.2, color=ROUGE, style="italic")
save(fig, "f07p3-programme-essais")
