#!/usr/bin/env python3
"""Figures pour la Formation 06 (rhéologie, hydratation, dispersion, gel, lotion, stabilité)."""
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


# 1. Trois étapes : disperser, hydrater, structurer
fig, ax = plt.subplots(figsize=(7.6, 3.9))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("Trois étapes, un seul geste à ne pas rater", color=FORET, fontweight="bold")
blocs = [("Disperser", "séparer les particules\n(turbulence, pré-dispersion)", 3, 30, MINT),
         ("Hydrater", "l'eau entre dans le grain\n(le temps, la température)", 35, 62, "#F6E7C8"),
         ("Structurer", "les chaînes s'organisent\n(le réseau se construit)", 67, 94, "#DDE8F0")]
for titre, sous, x0, x1, col in blocs:
    ax.add_patch(mpatches.FancyBboxPatch((x0, 45), x1 - x0, 30, boxstyle="round,pad=0.6",
                                         fc=col, ec=FORET, lw=1.2))
    ax.text((x0 + x1) / 2, 68, titre, ha="center", fontsize=10.5, color=FORET, fontweight="bold")
    ax.text((x0 + x1) / 2, 55, sous, ha="center", fontsize=8, color="#14524A")
for x in (32.5, 64.5):
    ax.annotate("", xy=(x + 3.4, 60), xytext=(x - 0.6, 60),
                arrowprops=dict(arrowstyle="-|>", color=SAFRAN, lw=1.8))
ax.text(50, 30, "Un défaut naît presque toujours dans l'étape 1 et se révèle dans l'étape 3",
        ha="center", fontsize=8.6, color=ROUGE, style="italic")
ax.text(50, 12, "La question n'est jamais « combien de temps ? » mais « à quel moment a lieu la rencontre ? »",
        ha="center", fontsize=8.4, color=GRIS)
save(fig, "f06-trois-etapes")

# 2. Cinétique d'hydratation : trois polymères
fig, ax = plt.subplots(figsize=(7.2, 3.9))
t = np.array([0, 15, 30, 60, 120, 240, 360, 480, 720, 1440])
xanth = np.array([200, 2600, 3100, 5400, 7900, 9800, 10700, 11500, 12400, 13100])
sclero = np.array([900, 1500, 2100, 3600, 5600, 7400, 8600, 9400, 10300, 11200])
hec = np.array([700, 1900, 3000, 4300, 5900, 7200, 8000, 8600, 9100, 9600])
ax.plot(t, xanth, "o-", color=FORET, lw=2, ms=4, label="xanthane 0,35 %")
ax.plot(t, sclero, "s-", color=SAFRAN, lw=2, ms=4, label="sclérotique 0,35 %")
ax.plot(t, hec, "^-", color=BLEU, lw=2, ms=4, label="HEC 0,35 %")
ax.set_xscale("log")
ax.set_xlabel("temps (min, échelle log)")
ax.set_ylabel("viscosité (mPa·s)")
ax.set_ylim(0, 14500)
ax.axvspan(0, 60, color=MINT, alpha=0.7)
ax.text(20, 13800, "première heure :\nl'essentiel du réseau", fontsize=8, color=FORET)
ax.set_title("L'hydratation est une cinétique, pas un état", color=FORET, fontweight="bold")
ax.legend(frameon=False, fontsize=8.5, loc="lower right")
ax.grid(color="#E3EAE6"); ax.set_axisbelow(True)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
save(fig, "f06-cinetique-hydratation")

# 3. Trois régimes d'agitation
fig, ax = plt.subplots(figsize=(7.6, 3.6))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("Agiter juste : entre le tas et la mousse", color=FORET, fontweight="bold")
cols = [("Trop lent", "le polymère sédimente\net fait des grumeaux", "#F5D9D3", ROUGE),
        ("Juste", "vortex court, surface\nentraînée, pas d'air", "#DFF0E4", FORET),
        ("Trop vite", "vortex profond, air\nocclus, mousse stable", "#F6E7C8", "#8A5A10")]
for i, (titre, sous, col, tcol) in enumerate(cols):
    x = 4 + i * 32
    ax.add_patch(mpatches.FancyBboxPatch((x, 42), 28, 34, boxstyle="round,pad=0.5",
                                         fc=col, ec=tcol, lw=1.2))
    ax.text(x + 14, 68, titre, ha="center", fontsize=10, color=tcol, fontweight="bold")
    ax.text(x + 14, 55, sous, ha="center", fontsize=8, color="#14524A")
ax.text(50, 28, "La bonne vitesse n'est pas un chiffre : c'est la vitesse qui disperse sans faire mousser",
        ha="center", fontsize=8.6, color=GRIS, style="italic")
ax.text(50, 12, "À noter : trop vite est le défaut le plus fréquent en atelier, parce qu'il « se voit » moins",
        ha="center", fontsize=8.4, color=ROUGE)
save(fig, "f06-regimes-agitation")

# 4. Gel contre lotion
fig, axes = plt.subplots(1, 2, figsize=(7.8, 3.4))
ax = axes[0]
ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
ax.set_title("Gel : un réseau continu", color=FORET, fontweight="bold", fontsize=9.5)
rng = np.random.default_rng(3)
pts = rng.uniform(0.6, 9.4, size=(16, 2))
for i in range(16):
    for j in range(i + 1, 16):
        if np.hypot(*(pts[i] - pts[j])) < 3.4:
            ax.plot(*zip(pts[i], pts[j]), color="#9CBCAE", lw=0.8, zorder=1)
ax.scatter(pts[:, 0], pts[:, 1], s=26, color=FORET, zorder=2)
ax.text(5, 0.2, "toute la phase aqueuse est prise", ha="center", fontsize=8, color=GRIS)
ax = axes[1]
ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
ax.set_title("Lotion : des gouttes dispersées", color=FORET, fontweight="bold", fontsize=9.5)
ax.add_patch(mpatches.Rectangle((0.4, 0.4), 9.2, 9.2, fc="#EAF0EC", ec="#C9D8CF", lw=0.8))
for x, y, r in [(2.2, 2.2, 0.55), (4.4, 1.8, 0.42), (6.6, 2.6, 0.62), (8.0, 1.6, 0.38),
                (2.6, 4.6, 0.48), (4.8, 4.2, 0.66), (7.2, 4.6, 0.44), (3.2, 7.2, 0.52),
                (5.6, 6.6, 0.4), (7.8, 7.0, 0.58), (2.0, 8.6, 0.36), (5.0, 8.6, 0.5)]:
    ax.add_patch(mpatches.Circle((x, y), r, fc=SAFRAN, ec="#8A5A10", lw=0.7, alpha=0.85))
ax.text(5, 0.2, "l'huile est dispersée, la phase aqueuse reste continue", ha="center",
        fontsize=8, color=GRIS)
save(fig, "f06-gel-contre-lotion")

# 5. Refroidissement : avec et sans agitation
fig, ax = plt.subplots(figsize=(7.2, 3.9))
T = np.linspace(80, 25, 60)
avec = 900 + 5200 * np.exp(-(T - 25) / 26)
sans = 900 + 5200 * np.exp(-(T - 25) / 26)
sans = np.where(T > 45, sans * 0.72, sans * 0.95)
ax.plot(T, avec, color=FORET, lw=2.2, label="refroidissement agité")
ax.plot(T, sans, color=ROUGE, lw=2.2, ls="--", label="refroidissement sans agitation")
ax.axvspan(35, 50, color=MINT, alpha=0.75)
ax.text(42, 1200, "zone critique :\nla structure se fige", ha="center", fontsize=8, color=FORET)
ax.invert_xaxis()
ax.set_xlabel("température (°C) — de 80 à 25")
ax.set_ylabel("viscosité (mPa·s)")
ax.set_ylim(0, 6600)
ax.set_title("Ce n'est pas la vitesse de refroidissement, c'est l'agitation pendant", color=FORET,
             fontweight="bold")
ax.legend(frameon=False, fontsize=8.5, loc="upper left")
ax.grid(color="#E3EAE6"); ax.set_axisbelow(True)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
save(fig, "f06-refroidissement-agite")

# 6. Arbre de défauts
fig, ax = plt.subplots(figsize=(7.8, 4.2))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("Trois symptômes, trois chemins", color=FORET, fontweight="bold")
def boite(x, y, w, h, texte, col=MINT, tc=FORET, fs=8.2):
    ax.add_patch(mpatches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.35",
                                         fc=col, ec=tc, lw=1.0))
    ax.text(x + w / 2, y + h / 2, texte, ha="center", va="center", fontsize=fs, color=tc)
boite(38, 82, 24, 11, "Un défaut apparaît", "#F6E7C8", "#8A5A10", 9)
boite(4, 55, 26, 12, "Grumeaux", MINT)
boite(37, 55, 26, 12, "Mousse / air", MINT)
boite(70, 55, 26, 12, "Séparation", MINT)
for x in (17, 50, 83):
    ax.annotate("", xy=(x, 67.5), xytext=(50, 81),
                arrowprops=dict(arrowstyle="-|>", color="#9CBCAE", lw=1.4))
ax.text(17, 47, "poudre versée d'un coup,\nvitesse trop faible", ha="center", fontsize=7.6, color=GRIS)
ax.text(50, 47, "vortex profond,\nversement de haut", ha="center", fontsize=7.6, color=GRIS)
ax.text(83, 47, "refroidissement sans agitation,\némulsifiant insuffisant", ha="center",
        fontsize=7.6, color=GRIS)
boite(4, 20, 26, 12, "Pré-dispersion\n+ versement en pluie", "#DFF0E4")
boite(37, 20, 26, 12, "Réduire le vortex\n+ dégazer", "#DFF0E4")
boite(70, 20, 26, 12, "Agiter jusqu'à 35 °C\n+ contrôler le HLB", "#DFF0E4")
for x in (17, 50, 83):
    ax.annotate("", xy=(x, 32.5), xytext=(x, 44.5),
                arrowprops=dict(arrowstyle="-|>", color=SAFRAN, lw=1.4))
save(fig, "f06-arbre-defauts")

# 7. Matrice 108 mesures
fig, ax = plt.subplots(figsize=(7.4, 3.8))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("108 mesures : 3 familles × 4 doses × 3 sels × 3 pH", color=FORET,
             fontweight="bold")
ax.text(6, 84, "familles", fontsize=8.4, color=GRIS, rotation=90, va="center")
for i, fam in enumerate(["xanthane", "sclérotique", "HEC"]):
    y = 66 - i * 22
    ax.add_patch(mpatches.FancyBboxPatch((10, y), 20, 15, boxstyle="round,pad=0.3",
                                         fc=MINT, ec=FORET, lw=0.9))
    ax.text(20, y + 7.5, fam, ha="center", va="center", fontsize=8.2, color=FORET)
    ax.text(34, y + 7.5, "4 doses", ha="center", va="center", fontsize=7.8, color=GRIS)
    ax.annotate("", xy=(41, y + 7.5), xytext=(38, y + 7.5),
                arrowprops=dict(arrowstyle="-|>", color="#9CBCAE", lw=1.1))
    ax.text(52, y + 7.5, "3 sels × 3 pH", ha="center", va="center", fontsize=7.8, color=GRIS)
    ax.annotate("", xy=(67, y + 7.5), xytext=(60, y + 7.5),
                arrowprops=dict(arrowstyle="-|>", color="#9CBCAE", lw=1.1))
    ax.text(78, y + 7.5, "= 36 essais", ha="center", va="center", fontsize=8.2, color=SAFRAN,
            fontweight="bold")
ax.text(50, 6, "36 × 3 familles = 108 ; à 15 min par essai : 27 h de paillasse",
        ha="center", fontsize=8.4, color=ROUGE, style="italic")
save(fig, "f06-matrice-108")

# 8. Plan de stabilité
fig, ax = plt.subplots(figsize=(7.6, 3.6))
ax.set_xlim(-5, 100); ax.set_ylim(-5, 100); ax.axis("off")
ax.set_title("Trois températures, quatre lectures", color=FORET, fontweight="bold")
jours = [0, 7, 30, 60, 90]
for y, lab, col in [(74, "45 °C", ROUGE), (48, "25 °C", SAFRAN), (22, "5 °C", BLEU)]:
    ax.plot([8, 92], [y, y], color=col, lw=2.4, alpha=0.85)
    ax.text(2, y, lab, fontsize=8.6, color=col, fontweight="bold", va="center")
    for x, etiquette in zip([12, 30, 50, 70, 90], ["J0", "J7", "J30", "J60", "J90"]):
        ax.plot([x], [y], "o", ms=5.5, color=col)
        if lab == "25 °C":
            ax.text(x, y + 5, etiquette, ha="center", fontsize=7.6, color=GRIS)
ax.text(50, 6, "Viscosité, pH, aspect, masse : les mêmes mesures aux mêmes dates",
        ha="center", fontsize=8.4, color=GRIS, style="italic")
save(fig, "f06-plan-stabilite")

# 9. Coût matière par kg
fig, ax = plt.subplots(figsize=(7.0, 3.7))
noms = ["xanthane\n1,2 %", "sclérotique\n0,8 %", "HEC\n1,5 %", "carbomère\n0,25 %"]
cout = [0.108, 0.232, 0.135, 0.055]
bar = ax.bar(noms, cout, color=[FORET, SAFRAN, BLEU, GRIS], edgecolor="white")
for b, v in zip(bar, cout):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.006, f"{v:.3f}".replace(".", ","),
            ha="center", fontsize=8.6, color="#14332A")
ax.set_ylabel("€ de gélifiant par kg de produit")
ax.set_ylim(0, 0.27)
ax.set_title("Le prix au kilo de poudre ne dit rien du coût au kilo de produit", color=FORET,
             fontweight="bold")
ax.grid(axis="y", color="#E3EAE6"); ax.set_axisbelow(True)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
save(fig, "f06-cout-matiere")

# 10. Courbes d'écoulement : trois comportements
fig, ax = plt.subplots(figsize=(7.2, 3.9))
g = np.linspace(0.1, 100, 300)
newton = 1200 * g
rheo = 9000 * g ** 0.55
bingham = 3500 + 900 * g
ax.loglog(g, newton, color=BLEU, lw=2.2, label="newtonien : pente 1")
ax.loglog(g, rheo, color=FORET, lw=2.2, label="rhéofluidifiant : pente < 1")
ax.loglog(g, bingham, color=SAFRAN, lw=2.2, label="à seuil : pente 1, offset")
ax.set_xlabel("vitesse de cisaillement (s⁻¹, log)")
ax.set_ylabel("contrainte (Pa, log)")
ax.set_title("Trois courbes, trois lectures — la même poudre peut donner les trois", color=FORET,
             fontweight="bold")
ax.legend(frameon=False, fontsize=8.5, loc="upper left")
ax.grid(True, which="both", color="#E9EFEB"); ax.set_axisbelow(True)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
save(fig, "f06-courbes-ecoulement")

# 11. Loi de puissance en log-log
fig, ax = plt.subplots(figsize=(7.0, 3.8))
c = np.array([0.20, 0.25, 0.30, 0.35, 0.40])
eta = 42000 * c ** 2.6
ax.loglog(c, eta, "o", color=FORET, ms=7, label="mesures")
cf = np.linspace(0.2, 0.4, 50)
ax.loglog(cf, 42000 * cf ** 2.6, color=SAFRAN, lw=1.8, label="régression : K = 42 000, n = 2,6")
ax.set_xlabel("concentration (% masse, log)")
ax.set_ylabel("viscosité (mPa·s, log)")
ax.set_title("Une pente droite en log-log : l'exposant est la sensibilité", color=FORET,
             fontweight="bold")
ax.legend(frameon=False, fontsize=8.5, loc="lower right")
ax.grid(True, which="both", color="#E9EFEB"); ax.set_axisbelow(True)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
save(fig, "f06-loi-puissance")

# 12. Hystérésis / thixotropie
fig, ax = plt.subplots(figsize=(7.2, 3.8))
g = np.linspace(0.1, 60, 200)
montee = 8000 * g ** 0.45
descente = 8000 * (g * 0.55) ** 0.45
ax.loglog(g, montee, color=FORET, lw=2.2, label="montée en cisaillement")
ax.loglog(g, descente, color=SAFRAN, lw=2.2, ls="--", label="descente")
ax.fill_between(g, descente, montee, color=MINT, alpha=0.7)
ax.set_xlabel("vitesse de cisaillement (s⁻¹, log)")
ax.set_ylabel("contrainte (Pa, log)")
ax.set_title("La boucle n'est pas un défaut : c'est la mémoire du gel", color=FORET,
             fontweight="bold")
ax.legend(frameon=False, fontsize=8.5, loc="upper left")
ax.grid(True, which="both", color="#E9EFEB"); ax.set_axisbelow(True)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
save(fig, "f06-hysteresis")

# 13. Trois géométries de mesure
fig, ax = plt.subplots(figsize=(7.6, 3.5))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("Plan-plan, cône-plan, mobile : trois façons de cisailler", color=FORET,
             fontweight="bold")
ax.plot([8, 30], [30, 30], color=FORET, lw=3)
ax.plot([8, 30], [58, 58], color=FORET, lw=3)
ax.text(19, 20, "plan-plan", ha="center", fontsize=8.8, color=FORET, fontweight="bold")
ax.text(19, 40, "entrefer large :\npâtes, gels", ha="center", fontsize=7.6, color=GRIS)
ax.add_patch(mpatches.Polygon([[44, 58], [62, 58], [53, 30]], closed=True,
                              fc=MINT, ec=FORET, lw=1.2))
ax.plot([42, 66], [30, 30], color=FORET, lw=3)
ax.text(53, 20, "cône-plan", ha="center", fontsize=8.8, color=FORET, fontweight="bold")
ax.text(53, 42, "cisaillement homogène", ha="center", fontsize=7.6, color=GRIS)
ax.add_patch(mpatches.Rectangle((76, 26), 14, 34, fc="#F6E7C8", ec=FORET, lw=1.2))
ax.plot([83, 83], [20, 64], color=FORET, lw=3)
ax.text(83, 16, "mobile", ha="center", fontsize=8.8, color=FORET, fontweight="bold")
ax.text(83, 66, "fluides peu visqueux", ha="center", fontsize=7.6, color=GRIS)
ax.text(50, 4, "Le même produit mesuré dans deux géométries ne donne pas le même chiffre",
        ha="center", fontsize=8.2, color=ROUGE, style="italic")
save(fig, "f06-geometries")

print("figures F06 : 13 fichiers générés")
