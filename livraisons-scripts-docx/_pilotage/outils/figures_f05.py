#!/usr/bin/env python3
"""Figures pour la Formation 05 (occlusion, cires, atelier baume + crème)."""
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
ROUGE = "#A6432F"; BLEU = "#2E5A8A"


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, name + ".png"), facecolor="white")
    fig.savefig(os.path.join(OUT, name + ".svg"), facecolor="white")
    plt.close(fig)


# 1. Fenêtre de formulation : mow / beurre / huile
fig, ax = plt.subplots(figsize=(7.4, 4.0))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("Une fenêtre, pas une recette", color=FORET, fontweight="bold")
ax.add_patch(mpatches.Polygon([[50, 88], [12, 16], [88, 16]], closed=True,
                              fc=MINT, ec=FORET, lw=1.4))
ax.text(50, 92, "cires 10–20 %", ha="center", fontsize=9, color=FORET, fontweight="bold")
ax.text(20, 10, "beurre 20–40 %", ha="center", fontsize=9, color="#7A5310")
ax.text(80, 10, "huile 40–65 %", ha="center", fontsize=9, color=BLEU)
ax.plot([50], [47], marker="o", ms=9, color=SAFRAN)
ax.text(54, 50, "8 / 30 / 53", fontsize=9, color="#7A5310", fontweight="bold")
ax.text(50, 30, "corps", ha="center", fontsize=8.6, color=GRIS)
ax.text(50, 4, "Sortir du triangle = défaut prévisible, pas innovation", ha="center",
        fontsize=8.6, color=ROUGE, style="italic")
save(fig, "f05-fenetre-formulation")

# 2. Acides gras du beurre de karité
fig, ax = plt.subplots(figsize=(7.2, 3.8))
noms = ["C16:0", "C18:0", "C18:1", "C18:2", "C20:0"]
val = [4.0, 41.5, 46.4, 6.6, 1.3]
bar = ax.bar(noms, val, color=[SAFRAN, FORET, BLEU, GRIS, "#B9C6BF"], edgecolor="white")
for b, v in zip(bar, val):
    ax.text(b.get_x() + b.get_width() / 2, v + 1.2, f"{v:.1f}".replace(".", ","),
            ha="center", fontsize=9, color="#14332A")
ax.set_ylim(0, 55)
ax.set_ylabel("% masse")
ax.set_title("Karité : 41,5 % d'acide stéarique, 46,4 % d'oléique", color=FORET, fontweight="bold")
ax.grid(axis="y", color="#E3EAE6"); ax.set_axisbelow(True)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
save(fig, "f05-karite-acides-gras")

# 3. Dureté en fonction de la vitesse de refroidissement
fig, ax = plt.subplots(figsize=(7.2, 3.9))
vit = np.array([0.5, 1, 2, 4, 8])
durete = np.array([162, 158, 149, 131, 108])
ax.plot(vit, durete, "o-", color=FORET, lw=2, ms=6, label="dureté (unités)")
ax.set_xscale("log")
ax.set_xlabel("vitesse de refroidissement (°C/min, échelle log)")
ax.set_ylabel("dureté (u)")
ax.set_ylim(90, 180)
ax.axhspan(140, 170, color=MINT, alpha=0.8, label="cible atelier")
ax.set_title("Refroidir lentement durcit : les cristaux ont le temps de s'organiser",
             color=FORET, fontweight="bold")
ax.legend(frameon=False, fontsize=8.5, loc="lower left")
ax.grid(color="#E3EAE6"); ax.set_axisbelow(True)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
fig.text(0.5, 0.005, "Valeurs indicatives d'atelier, non publiées : elles montrent une tendance, pas une loi.",
         ha="center", fontsize=7.6, color=GRIS)
fig.subplots_adjust(bottom=0.24)
save(fig, "f05-durete-refroidissement")

# 4. Points de fusion des cires
fig, ax = plt.subplots(figsize=(7.2, 3.6))
noms = ["abeille", "candelilla", "carnuba", "riz", "karité"]
bas = [62, 68.5, 82, 75, 30]
haut = [65, 72.5, 86, 80, 35]
y = np.arange(len(noms))
for i, (b, h) in enumerate(zip(bas, haut)):
    ax.plot([b, h], [i, i], lw=7, color=FORET if i < 3 else GRIS, solid_capstyle="round")
    ax.text(h + 1.2, i, f"{b:g}–{h:g} °C".replace(".", ","), va="center", fontsize=8.8, color="#14332A")
ax.set_yticks(y); ax.set_yticklabels(noms)
ax.set_xlim(20, 100); ax.set_xlabel("température (°C)")
ax.set_title("Fusion : de 30 °C (karité) à 86 °C (carnuba)", color=FORET, fontweight="bold")
ax.grid(axis="x", color="#E3EAE6"); ax.set_axisbelow(True)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
save(fig, "f05-fusion-cires")

# 5. Cinétique gravimétrique
fig, ax = plt.subplots(figsize=(7.4, 3.9))
t = np.array([0, 1, 2, 3, 4, 6])
ref = np.array([0, 31, 54, 70, 82, 100])
baume = np.array([0, 9, 18, 30, 40, 50])
creme = np.array([0, 22, 36, 48, 58, 68])
ax.plot(t, ref, "o-", color=GRIS, lw=2, label="témoin nu")
ax.plot(t, baume, "o-", color=FORET, lw=2, label="baume 8/4/30/50/8")
ax.plot(t, creme, "o-", color=SAFRAN, lw=2, label="crème 25,5/71,5/3,5")
ax.set_xlabel("temps (h)"); ax.set_ylabel("perte cumulée (% du témoin à 6 h)")
ax.set_ylim(0, 108)
ax.set_title("Deux films, deux résistances", color=FORET, fontweight="bold")
ax.legend(frameon=False, fontsize=8.6, loc="upper left")
ax.grid(color="#E3EAE6"); ax.set_axisbelow(True)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
save(fig, "f05-cinetique-gravimetrie")

# 6. Flux en fonction de la dose déposée
fig, ax = plt.subplots(figsize=(7.2, 3.8))
dose = np.array([0, 1, 2, 4, 8])
flux = np.array([31.8, 24.5, 15.6, 11.2, 9.4])
ax.plot(dose, flux, "o-", color=FORET, lw=2, ms=6)
for d, f in zip(dose, flux):
    ax.annotate(f"{f:.1f}".replace(".", ","), (d, f), textcoords="offset points",
                xytext=(0, 8), ha="center", fontsize=8.6, color="#14332A")
ax.set_xlabel("dose déposée (mg/cm²)"); ax.set_ylabel("flux (g/m²/h)")
ax.set_ylim(0, 38); ax.set_xlim(-0.4, 9)
ax.set_title("La dose explique l'essentiel : comparer à dose égale", color=FORET, fontweight="bold")
ax.grid(color="#E3EAE6"); ax.set_axisbelow(True)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
save(fig, "f05-flux-dose")

# 7. Déroulé de l'atelier, huit séquences
fig, ax = plt.subplots(figsize=(8.4, 3.4))
ax.set_xlim(0, 420); ax.set_ylim(-0.6, 3.4); ax.axis("off")
seq = [("accueil", 20, FORET), ("formule", 40, SAFRAN), ("baume", 60, FORET),
       ("crème", 75, SAFRAN), ("mesures", 45, GRIS), ("gravimétrie", 90, FORET),
       ("rédaction", 60, SAFRAN), ("bilan", 30, GRIS)]
x = 0
ax.set_title("Huit séquences, sept heures utiles", color=FORET, fontweight="bold")
for nom, d, c in seq:
    ax.add_patch(FancyBboxPatch((x + 1, 1.1), d - 3, 0.9, boxstyle="round,pad=0.2,rounding_size=0.3",
                                fc=c, ec="white"))
    ax.text(x + d / 2, 1.55, f"{d}′", ha="center", va="center", color="white", fontsize=8.6,
            fontweight="bold")
    ax.text(x + d / 2, 2.4, nom, ha="center", fontsize=8.2, color="#14332A", rotation=0)
    x += d
ax.text(0, 0.35, "20 + 40 + 60 + 75 + 45 + 90 + 60 + 30 = 420 min", fontsize=8.6, color=GRIS)
save(fig, "f05-deroule-atelier")

# 8. Quatre paramètres de l'émulsification
fig, ax = plt.subplots(figsize=(7.6, 4.0))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("Quatre paramètres, aucun rattrapage", color=FORET, fontweight="bold")
ax.add_patch(FancyBboxPatch((37, 40), 26, 22, boxstyle="round,pad=0.6,rounding_size=1.5",
                            fc=FORET, ec=FORET))
ax.text(50, 51, "émulsion", ha="center", color="white", fontsize=10, fontweight="bold")
cases = [((6, 68), "température\ndes deux phases", MINT, FORET),
         ((72, 68), "ordre\nd'incorporation", "#FBF6EA", "#7A5310"),
         ((6, 16), "énergie\nmécanique", "#E8EFF6", BLEU),
         ((72, 16), "vitesse de\nrefroidissement", MINT, FORET)]
for (x, y), lab, fc, ec in cases:
    ax.add_patch(FancyBboxPatch((x, y), 22, 14, boxstyle="round,pad=0.5,rounding_size=1.0",
                                fc=fc, ec=ec, lw=1.2))
    ax.text(x + 11, y + 7, lab, ha="center", va="center", fontsize=8.4, color=ec)
    ax.annotate("", xy=(50, 51), xytext=(x + 11, y + 7),
                arrowprops=dict(arrowstyle="-|>", color=GRIS, lw=1.1))
ax.text(50, 6, "Une erreur sur un seul paramètre ne se corrige pas après la coulée.",
        ha="center", fontsize=8.4, color=ROUGE, style="italic")
save(fig, "f05-quatre-parametres")

# 9. Ordre des mesures, du non destructif au destructif
fig, ax = plt.subplots(figsize=(8.2, 3.2))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("Mesurer sans détruire : un ordre, pas un hasard", color=FORET, fontweight="bold")
etapes = [("observer", MINT, FORET), ("pH / conductivité", "#FBF6EA", "#7A5310"),
          ("viscosité", "#E8EFF6", BLEU), ("pénétrométrie", "#F4E7E4", ROUGE)]
for i, (lab, fc, ec) in enumerate(etapes):
    x = 4 + i * 24
    ax.add_patch(FancyBboxPatch((x, 34), 20, 24, boxstyle="round,pad=0.5,rounding_size=1.2",
                                fc=fc, ec=ec, lw=1.2))
    ax.text(x + 10, 52, lab, ha="center", fontsize=8.4, color=ec, fontweight="bold")
    ax.text(x + 10, 42, f"étape {i+1}", ha="center", fontsize=8, color=GRIS)
    if i < 3:
        ax.annotate("", xy=(x + 23.5, 46), xytext=(x + 20.5, 46),
                    arrowprops=dict(arrowstyle="-|>", color=GRIS, lw=1.2))
ax.text(50, 20, "destructif → en dernier", ha="center", fontsize=8.6, color=ROUGE)
save(fig, "f05-ordre-mesures")

# 10. Baume contre crème : deux structures
fig, axes = plt.subplots(1, 2, figsize=(9.0, 3.6))
ax = axes[0]
ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
ax.set_title("Baume : une seule phase", color=FORET, fontweight="bold")
rng = np.random.default_rng(3)
for _ in range(70):
    x, y = rng.uniform(0.6, 9.4), rng.uniform(0.6, 9.4)
    ax.plot([x], [y], marker="s", ms=4.2, color=FORET, alpha=0.55)
ax.add_patch(mpatches.Rectangle((0.3, 0.3), 9.4, 9.4, fill=False, ec=FORET, lw=1.4))
ax.text(5, -0.9, "réseau cristallin continu", ha="center", fontsize=8.4, color=GRIS)
ax = axes[1]
ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
ax.set_title("Crème : une dispersion", color="#7A5310", fontweight="bold")
for _ in range(26):
    x, y = rng.uniform(1.0, 9.0), rng.uniform(1.0, 9.0)
    ax.add_patch(mpatches.Circle((x, y), 0.55, fc=SAFRAN, ec="#7A5310", lw=0.8, alpha=0.85))
ax.add_patch(mpatches.Rectangle((0.3, 0.3), 9.4, 9.4, fill=False, ec="#7A5310", lw=1.4))
ax.text(5, -0.9, "gouttelettes dispersées, interface", ha="center", fontsize=8.4, color=GRIS)
fig.subplots_adjust(bottom=0.16)
save(fig, "f05-baume-contre-creme")

# 11. Arbre de décision devant un défaut
fig, ax = plt.subplots(figsize=(8.2, 4.2))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("Un défaut : trois questions avant la formule", color=FORET, fontweight="bold")


def boite(x, y, w, h, t, fc, ec):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.5,rounding_size=1.0",
                                fc=fc, ec=ec, lw=1.2))
    ax.text(x + w / 2, y + h / 2, t, ha="center", va="center", fontsize=8.2, color=ec)


boite(4, 74, 92, 14, "défaut observé", MINT, FORET)
boite(2, 46, 28, 18, "le procédé\nrespecté ?", "#FBF6EA", "#7A5310")
boite(36, 46, 28, 18, "les pesées\nconformes ?", "#FBF6EA", "#7A5310")
boite(70, 46, 28, 18, "le lot de matière\nest-il le même ?", "#FBF6EA", "#7A5310")
boite(20, 16, 60, 16, "alors, et seulement alors, reformuler", "#F4E7E4", ROUGE)
for x0 in (16, 50, 84):
    ax.annotate("", xy=(x0, 64), xytext=(x0, 73), arrowprops=dict(arrowstyle="-|>", color=GRIS, lw=1.1))
for x0 in (16, 50, 84):
    ax.annotate("", xy=(50, 33), xytext=(x0, 45), arrowprops=dict(arrowstyle="-|>", color=GRIS, lw=0.9))
save(fig, "f05-arbre-defaut")

# 12. Cinq crans de conservation
fig, ax = plt.subplots(figsize=(8.0, 3.2))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("Le conservateur n'est pas une option dans une crème", color=FORET, fontweight="bold")
etapes = ["formule\nprotégée", "pH et aw\nmaîtrisés", "emballage\nfermé", "test de\nchallenge", "traçabilité\ndu lot"]
for i, e in enumerate(etapes):
    y = 78 - i * 15
    ax.add_patch(FancyBboxPatch((8, y), 84, 11, boxstyle="round,pad=0.4,rounding_size=1.0",
                                fc=MINT if i % 2 == 0 else "#FBF6EA", ec=FORET, lw=1.0))
    ax.text(50, y + 5.5, e, ha="center", va="center", fontsize=8.6, color="#14332A")
save(fig, "f05-conservation-crans")

print("figures f05 ok")
