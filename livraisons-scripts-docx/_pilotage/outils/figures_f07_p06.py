#!/usr/bin/env python3
"""Figures pour la Formation 07, partie 06 (masque capillaire protéiné : tests et mèches).
Toutes les valeurs chiffrées reprennent le texte de la partie (exemples pédagogiques)."""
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


# ------------------------------------------------- 1. trois fonctions -> trois mesures
fig, ax = plt.subplots(figsize=(7.8, 3.6))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("Un masque, trois fonctions, trois familles de mesures", color=FORET, fontweight="bold")
fonctions = [("Démêlage", "force de peigne\nsur mèche mouillée", "dynamomètre", MINT),
             ("Sensation", "douceur, brillance,\nabsence de gras", "jury entraîné\n+ brillancemètre", "#F6E7C8"),
             ("Dépôt", "protéine retenue\nsur la fibre", "dosage, témoin P0", "#DCE7F2")]
for i, (titre, desc, mesure, col) in enumerate(fonctions):
    x0 = 3 + i * 33
    ax.add_patch(mpatches.FancyBboxPatch((x0, 40), 30, 46, boxstyle="round,pad=0.6", fc=col, ec=FORET, lw=1.1))
    ax.text(x0 + 15, 80, titre, ha="center", fontsize=9.6, color=FORET, fontweight="bold")
    ax.text(x0 + 15, 62, desc, ha="center", va="center", fontsize=7.8, color="#14524A")
    ax.add_patch(mpatches.FancyBboxPatch((x0 + 3, 12), 24, 18, boxstyle="round,pad=0.4", fc="white", ec=GRIS, lw=0.8))
    ax.text(x0 + 15, 21, mesure, ha="center", va="center", fontsize=7.4, color="#333333")
ax.text(50, 3, "Le témoin sans protéine est dans chaque colonne : il sépare l'effet de la base de l'effet de la protéine.",
        ha="center", fontsize=7.6, color=ROUGE, style="italic")
save(fig, "f07p6-trois-fonctions")

# ------------------------------------------------- 2. composition de référence (barres horizontales)
ingr = ["Eau", "Béhentrimonium\n(50 % MA)", "Alcool cétylstéarylique", "Glycérine", "Hydrolysat de blé\n(25 % MS)",
        "Conservateur", "Jojoba", "Monostéarate de glycéryle", "Panthénol", "Acide citrique\n(10 %)", "Parfum"]
pct = [80.4, 4.0, 4.0, 3.0, 4.0, 0.9, 1.0, 1.0, 0.5, 1.0, 0.2]
fig, ax = plt.subplots(figsize=(7.6, 4.0))
ordre = np.argsort(pct)
couleurs = [SAFRAN if "Béhen" in ingr[i] else (FORET if "Eau" in ingr[i] else GRIS) for i in ordre]
ax.barh(np.arange(len(ordre)), np.array(pct)[ordre], color=couleurs)
ax.set_yticks(np.arange(len(ordre)))
ax.set_yticklabels([ingr[i] for i in ordre], fontsize=7.6)
for k, i in enumerate(ordre):
    ax.text(pct[i] + 0.8, k, f"{pct[i]:.2f} %".replace(".", ","), va="center", fontsize=7.4)
ax.set_xlim(0, 95)
ax.set_xlabel("Pourcentage en masse (exemple de travail, eau ajustée)")
ax.set_title("Composition pédagogique d'un masque P1 (100 g)", color=FORET, fontweight="bold")
ax.spines[["top", "right"]].set_visible(False)
save(fig, "f07p6-composition")

# ------------------------------------------------- 3. procédé : température et pH au fil du temps
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.8, 3.4), gridspec_kw={"width_ratios": [1.5, 1]})
t = np.array([0, 20, 40, 60, 80, 85, 110, 125, 140])
T = np.array([25, 75, 75, 75, 60, 40, 40, 40, 25])
ax1.plot(t, T, color=FORET, lw=1.8, marker="o", ms=3)
ax1.axhline(40, color=ROUGE, ls="--", lw=0.9)
ax1.text(88, 47, "ajout protéine : 40 °C", fontsize=7.2, color=ROUGE)
ax1.set_ylim(15, 90); ax1.set_xlabel("Temps (minutes, exemple)"); ax1.set_ylabel("Température (°C)")
ax1.set_title("Profil thermique", color=FORET, fontweight="bold")
ax1.spines[["top", "right"]].set_visible(False)
etapes = ["chauffer", "émulsionner", "refroidir", "protéine", "acidifier"]
ax2.bar(np.arange(5), [20, 5, 25, 2, 5], color=[SAFRAN, SAFRAN, GRIS, FORET, FORET])
ax2.set_xticks(np.arange(5)); ax2.set_xticklabels(etapes, rotation=35, ha="right", fontsize=7.4)
ax2.set_ylabel("Durée (min)"); ax2.set_ylim(0, 30)
for k, v in enumerate([20, 5, 25, 2, 5]):
    ax2.text(k, v + 0.8, f"{v}", ha="center", fontsize=7.4)
ax2.set_title("Durées par étape", color=FORET, fontweight="bold")
ax2.spines[["top", "right"]].set_visible(False)
save(fig, "f07p6-profil-procede")

# ------------------------------------------------- 4. peignage : F0 et F1 par mèche (données d'exemple)
mèches = np.array([1, 2, 3])
F0 = np.array([80, 74, 91]); F1_P0 = np.array([62, 57, 70]); F1_P1 = np.array([33, 30, 37])
R_P0 = (F0 - F1_P0) / F0 * 100; R_P1 = (F0 - F1_P1) / F0 * 100
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.8, 3.4))
w = 0.26
ax1.bar(mèches - w, F0, w, color=GRIS, label="F0 (mouillé, avant)")
ax1.bar(mèches, F1_P0, w, color=SAFRAN, label="F1 témoin P0")
ax1.bar(mèches + w, F1_P1, w, color=FORET, label="F1 blé P1")
ax1.set_xticks(mèches); ax1.set_xticklabels([f"Mèche {m}" for m in mèches])
ax1.set_ylabel("Force de peigne (cN)"); ax1.set_ylim(0, 130)
ax1.legend(fontsize=6.8, loc="upper center", frameon=False, ncol=3, bbox_to_anchor=(0.5, 1.02))
ax1.set_title("Forces mesurées", color=FORET, fontweight="bold")
ax1.spines[["top", "right"]].set_visible(False)
ax2.bar(mèches - 0.18, R_P0, 0.34, color=SAFRAN, label="P0 témoin")
ax2.bar(mèches + 0.18, R_P1, 0.34, color=FORET, label="P1 blé 1 %")
for m, a, b in zip(mèches, R_P0, R_P1):
    ax2.text(m - 0.18, a + 1.5, f"{a:.1f}".replace(".", ","), ha="center", fontsize=7)
    ax2.text(m + 0.18, b + 1.5, f"{b:.1f}".replace(".", ","), ha="center", fontsize=7)
ax2.set_xticks(mèches); ax2.set_xticklabels([f"Mèche {m}" for m in mèches])
ax2.set_ylabel("Réduction (%)"); ax2.set_ylim(0, 80)
ax2.legend(fontsize=6.8, loc="upper left", frameon=False)
ax2.set_title("R = (F0 − F1) ÷ F0 × 100", color=FORET, fontweight="bold")
ax2.spines[["top", "right"]].set_visible(False)
save(fig, "f07p6-peignage")

# ------------------------------------------------- 5. dose sur tresse de 2 g
ratios = [0.3, 0.5, 1.0, 2.0]
pour_cent = [r / 2 * 100 for r in ratios]
prot = [r * 10 for r in ratios]
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.8, 3.3))
couleurs = [FORET, FORET, SAFRAN, ROUGE]
ax1.bar(np.arange(4), pour_cent, color=couleurs)
ax1.set_xticks(np.arange(4)); ax1.set_xticklabels([f"{r} g".replace(".", ",") for r in ratios])
for k, v in enumerate(pour_cent):
    ax1.text(k, v + 3, f"{v:.0f} %", ha="center", fontsize=7.6)
ax1.set_ylim(0, 125); ax1.set_ylabel("Produit / masse de mèche (%)")
ax1.set_title("Ratio d'application", color=FORET, fontweight="bold")
ax1.spines[["top", "right"]].set_visible(False)
ax2.bar(np.arange(4), prot, color=couleurs)
ax2.set_xticks(np.arange(4)); ax2.set_xticklabels([f"{r} g".replace(".", ",") for r in ratios])
for k, v in enumerate(prot):
    ax2.text(k, v + 0.5, f"{v:g} mg".replace(".", ","), ha="center", fontsize=7.6)
ax2.set_ylim(0, 25); ax2.set_ylabel("Protéine appliquée (mg, P1 à 1 %)")
ax2.set_title("Protéine appliquée", color=FORET, fontweight="bold")
ax2.spines[["top", "right"]].set_visible(False)
save(fig, "f07p6-dose-tresse")

# ------------------------------------------------- 6. tenue sur dix cycles (données d'exemple)
cycles = np.arange(0, 11)
P1 = np.array([0, 59, 45, 52, 40, 46, 37, 42, 33, 36, 30])
P0 = np.array([0, 23, 20, 22, 18, 21, 17, 19, 16, 18, 15])
fig, ax = plt.subplots(figsize=(7.6, 3.5))
ax.plot(cycles[1:], P1[1:], color=FORET, marker="o", ms=3.5, lw=1.8, label="P1 blé 1 % (exemple)")
ax.plot(cycles[1:], P0[1:], color=SAFRAN, marker="s", ms=3.2, lw=1.4, label="P0 témoin (exemple)")
ax.set_xlabel("Cycle de lavage (0 = état initial)")
ax.set_ylabel("Réduction de la force de peigne (%)")
ax.set_ylim(0, 75); ax.set_xticks(cycles[1:])
ax.legend(fontsize=7.4, frameon=False, loc="upper right")
ax.set_title("Tenue de l'effet après lavages (données pédagogiques)", color=FORET, fontweight="bold")
ax.spines[["top", "right"]].set_visible(False)
ax.text(1, 6, "Lecture : rétention = valeur au cycle 10 ÷ valeur au cycle 1, soit 30 ÷ 59 ≈ 51 %.",
        fontsize=7.2, color=ROUGE)
save(fig, "f07p6-tenue")

# ------------------------------------------------- 7. résultats croisés (données d'exemple, trois panneaux)
formules = ["P0\ntémoin", "P1\nblé 1 %", "P2\nkératine 1 %"]
red = [23, 59, 55]; bril = [0, 12, 9]; lisse = [5.2, 7.1, 6.8]
fig, axes = plt.subplots(1, 3, figsize=(7.8, 3.2))
for ax, val, titre, unite, lim, col in [
        (axes[0], red, "Réduction du peigne", "%", 80, FORET),
        (axes[1], bril, "Brillance (Δ)", "%", 16, SAFRAN),
        (axes[2], lisse, "Toucher (jury)", "/10", 10, GRIS)]:
    ax.bar(np.arange(3), val, color=[GRIS, col, col])
    for k, v in enumerate(val):
        ax.text(k, v + lim * 0.03, f"{v:g}".replace(".", ","), ha="center", fontsize=7.4)
    ax.set_xticks(np.arange(3)); ax.set_xticklabels(formules, fontsize=6.8)
    ax.set_ylim(0, lim); ax.set_ylabel(unite)
    ax.set_title(titre, color=FORET, fontweight="bold", fontsize=8.6)
    ax.spines[["top", "right"]].set_visible(False)
fig.suptitle("Données pédagogiques : lecture comparée au témoin", color=ROUGE, fontsize=8.4, y=0.99)
save(fig, "f07p6-resultats")

print("figures P06 écrites dans", OUT)
