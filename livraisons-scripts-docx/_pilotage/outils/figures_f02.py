#!/usr/bin/env python3
"""Figures pour la Formation 02 (hydratation et humectants)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = "/home/user/plateforme-formulation-fa/livraisons-scripts-docx/presentations/assets/figures"
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({"font.size": 9, "axes.titlesize": 10, "axes.labelsize": 9,
                     "figure.dpi": 200, "savefig.dpi": 200})
FORET = "#1D5648"; SAFRAN = "#D99A2B"; GRIS = "#7C8A82"; MINT = "#EAF0EC"


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, name + ".png"), facecolor="white")
    fig.savefig(os.path.join(OUT, name + ".svg"), facecolor="white")
    plt.close(fig)


# 1. Cinétique de capacitance : base vs formule enrichie vs témoin occlusif
fig, ax = plt.subplots(figsize=(7.2, 4.0))
t = np.array([0, 1, 2, 4, 6, 8, 24])
base = np.array([0, 4, 5, 6, 5, 4, 1])
form = np.array([0, 18, 24, 27, 24, 19, 6])
occl = np.array([0, 32, 34, 30, 22, 15, 4])
ax.plot(t, base, "o-", color=GRIS, lw=1.8, label="Base sans humectant")
ax.plot(t, form, "o-", color=FORET, lw=2.4, label="Sérum humectant (4 % / 2 % / 1,5 %)")
ax.plot(t, occl, "s--", color=SAFRAN, lw=1.6, label="Contrôle sous occlusion")
ax.axhline(15, color=SAFRAN, lw=0.8, ls=":")
ax.text(9.5, 16, "cible : + 15 % à 8 h", color=SAFRAN, fontsize=8)
ax.set_xlabel("Temps après application (h)")
ax.set_ylabel("Variation de capacitance (%)")
ax.set_xlim(0, 25); ax.set_ylim(-4, 40)
ax.set_xticks(t)
ax.grid(alpha=0.25)
ax.legend(frameon=False, fontsize=8, loc="upper right")
ax.set_title("Cinétique d'hydratation : mesurer la durée, pas seulement le pic")
save(fig, "f02-cinetique-hydratation")

# 2. Familles d'humectants : masse molaire vs nombre de groupes OH
fig, ax = plt.subplots(figsize=(7.2, 4.0))
noms = ["Glycérine", "Propanediol", "Urée", "PCA-Na", "Bétaïne", "Panthénol", "Tréhalose"]
mm = [92.09, 76.09, 60.06, 151.11, 117.15, 205.25, 342.30]
oh = [3, 2, 0, 1, 0, 3, 8]
coul = [FORET, FORET, GRIS, SAFRAN, SAFRAN, GRIS, GRIS]
ax.scatter(mm, oh, s=90, c=coul)
for x, y, n in zip(mm, oh, noms):
    ax.annotate(n, (x, y), textcoords="offset points", xytext=(6, 5), fontsize=8)
ax.set_xlabel("Masse molaire (g/mol)")
ax.set_ylabel("Groupes hydroxyle par molécule")
ax.set_xlim(40, 390); ax.set_ylim(-0.7, 9)
ax.grid(alpha=0.25)
ax.set_title("Deux axes de lecture : taille de la molécule et potentiel de liaison hydrogène")
save(fig, "f02-humectants-positionnement")

# 3. Partition hydratation / TEWL / sensoriel
fig, ax = plt.subplots(figsize=(7.2, 4.0))
labels = ["Capacitance\n(eau de surface)", "TEWL\n(barrière)", "Panel\n(perception)", "Usage\n(rachat)"]
vals = [27, 3, 12, 46]
cols = [FORET, GRIS, SAFRAN, "#4F7A6E"]
b = ax.bar(labels, vals, color=cols, width=0.55)
ax.set_ylabel("Variation relative observée (%)")
ax.set_ylim(0, 55)
for r, v in zip(b, vals):
    ax.text(r.get_x() + r.get_width() / 2, v + 1.2, f"{v} %", ha="center", fontsize=9)
ax.axhline(0, color="black", lw=0.6)
ax.grid(axis="y", alpha=0.25)
ax.set_title("Quatre signaux, quatre conclusions : le cas du sérum à 8 % de glycérine")
save(fig, "f02-quatre-signaux")

# 4. Arbre de diagnostic
fig, ax = plt.subplots(figsize=(7.4, 4.6))
ax.axis("off")
etapes = [
    ("1. Décrire", "fait daté, quantifié"),
    ("2. Reproduire", "même phénomène"),
    ("3. Comparer les lots", "formule ou exécution ?"),
    ("4. Substituer", "matière en cause ?"),
    ("5. Isoler un paramètre", "procédé en cause ?"),
    ("6. Revenir à l'usage", "conditions réelles"),
]
y = 0.92
for i, (t1, t2) in enumerate(etapes):
    c = FORET if i < 3 else "#4F7A6E"
    ax.add_patch(plt.Rectangle((0.06, y - 0.10), 0.52, 0.105, color=c, alpha=0.92 if i % 2 == 0 else 0.78))
    ax.text(0.09, y - 0.048, t1, color="white", fontsize=10, va="center", fontweight="bold")
    ax.text(0.62, y - 0.048, t2, color="#33443D", fontsize=9, va="center")
    if i < 5:
        ax.annotate("", xy=(0.32, y - 0.125), xytext=(0.32, y - 0.104),
                    arrowprops=dict(arrowstyle="-|>", color=SAFRAN, lw=1.4))
    y -= 0.145
ax.text(0.06, 0.02, "Puis : documenter, corriger, verrouiller (standard, formation, contrôle).",
        fontsize=8.5, color=SAFRAN, style="italic")
ax.set_xlim(0, 1); ax.set_ylim(0, 1)
save(fig, "f02-arbre-diagnostic")

# 5. Coût matière cumulé par ingrédient
fig, ax = plt.subplots(figsize=(7.2, 4.0))
ings = ["HA\n0,15 %", "Bétaïne\n1,5 %", "Conserv.\n0,9 %", "PCA-Na\n1 %", "Propanediol\n2 %", "Panthénol\n0,5 %", "Polymère\n0,5 %", "Glycérine\n4 %", "Eau\n89,25 %"]
couts = [1.35, 0.38, 0.18, 0.18, 0.16, 0.15, 0.11, 0.10, 0.45]
order = np.argsort(couts)[::-1]
ings = [ings[i] for i in order]; couts = [couts[i] for i in order]
cols = [SAFRAN if c > 0.3 else FORET for c in couts]
b = ax.barh(ings, couts, color=cols, height=0.62)
ax.set_xlabel("Contribution au coût matière (€/kg)")
ax.set_xlim(0, 1.65)
for r, v in zip(b, couts):
    ax.text(v + 0.03, r.get_y() + r.get_height() / 2, f"{v:.2f}", va="center", fontsize=8)
ax.grid(axis="x", alpha=0.25)
ax.set_title("Coût matière : 3,07 €/kg, dont 44 % pour la seule hyaluronique")
save(fig, "f02-cout-matiere")

# 6. Fraction libre de conservateur et efficacité
fig, ax = plt.subplots(figsize=(7.2, 4.0))
x = np.array([88, 71, 52, 38])
y = np.array([3.4, 3.2, 2.1, 1.4])
noms = ["Sans humectant", "Amélioré", "Formule initiale", "Formule saturée"]
ax.plot(x, y, "o", color=FORET, ms=9)
ax.axhline(3, color=SAFRAN, lw=1.2, ls="--")
ax.text(37, 3.06, "critère A : ≥ 3 log (bactéries)", fontsize=8, color=SAFRAN)
for a, b_, n in zip(x, y, noms):
    ax.annotate(n, (a, b_), textcoords="offset points", xytext=(8, -10), fontsize=8)
ax.set_xlabel("Fraction libre de conservateur (%)")
ax.set_ylabel("Réduction de P. aeruginosa à T14 (log)")
ax.set_xlim(30, 95); ax.set_ylim(1.0, 3.8)
ax.grid(alpha=0.25)
ax.set_title("La fraction libre relie formulation et réussite du test de conservation")
save(fig, "f02-fraction-libre")

print("figures F02 : OK")
