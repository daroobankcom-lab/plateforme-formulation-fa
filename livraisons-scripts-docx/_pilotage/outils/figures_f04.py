#!/usr/bin/env python3
"""Figures pour la Formation 04 (lipides biologiques et barrière cutanée)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Rectangle
import numpy as np

OUT = "/home/user/plateforme-formulation-fa/livraisons-scripts-docx/presentations/assets/figures"
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({"font.size": 9, "axes.titlesize": 10, "axes.labelsize": 9,
                     "figure.dpi": 200, "savefig.dpi": 200})
FORET = "#1D5648"; SAFRAN = "#D99A2B"; GRIS = "#7C8A82"; MINT = "#EAF0EC"
ROUGE = "#A6432F"


def save(fig, name, tight=True):
    if tight:
        fig.tight_layout()
    fig.savefig(os.path.join(OUT, name + ".png"), facecolor="white")
    fig.savefig(os.path.join(OUT, name + ".svg"), facecolor="white")
    plt.close(fig)


# 1. Comparaison interprétable : un facteur variable, six facteurs constants
fig, ax = plt.subplots(figsize=(7.6, 4.1))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("Comparer, c'est isoler une variable", color=FORET, fontweight="bold")

ax.add_patch(FancyBboxPatch((3, 46), 30, 34, boxstyle="round,pad=0.6,rounding_size=1.2",
                            fc=MINT, ec=FORET, lw=1.2))
ax.text(18, 73, "Une variable", ha="center", fontsize=10, color=FORET, fontweight="bold")
ax.text(18, 62, "ratio molaire\n3:1:1 → 1:1:1", ha="center", fontsize=8.5, color="#14332A")
ax.text(18, 51.5, "ou concentration 1 → 2 %", ha="center", fontsize=8.5, color="#14332A")

const = ["base émulsionnante", "procédé et températures", "pH cible",
         "conservateur", "conditionnement", "lot de matières"]
ax.add_patch(FancyBboxPatch((40, 34), 56, 50, boxstyle="round,pad=0.6,rounding_size=1.2",
                            fc="#FBF6EA", ec=SAFRAN, lw=1.2))
ax.text(68, 79, "Six facteurs constants", ha="center", fontsize=10,
        color="#7A5310", fontweight="bold")
for i, c in enumerate(const):
    ax.text(42.5, 71 - i * 6.4, "▪", fontsize=9, color=SAFRAN)
    ax.text(45.5, 71 - i * 6.4, c, fontsize=8.6, color="#3C2C0A")

ax.add_patch(mpatches.FancyArrowPatch((34, 63), (39, 63), arrowstyle="-|>",
                                      mutation_scale=13, color=GRIS, lw=1.3))
ax.text(50, 22, "Variable non maîtrisée + témoin absent = différence non attribuable",
        ha="center", fontsize=8.6, color=ROUGE, style="italic")
ax.text(50, 12, "Un seul facteur change ; le témoin véhicule fixe le niveau de référence.",
        ha="center", fontsize=8.6, color=GRIS)
save(fig, "f04-un-facteur-variable")

# 2. Plan à trois échantillons et calendrier de mesure
fig, ax = plt.subplots(figsize=(8.2, 3.9))
ax.set_xlim(-2, 102); ax.set_ylim(-1.6, 4.6); ax.axis("off")
ax.set_title("Trois échantillons, un calendrier commun", color=FORET, fontweight="bold")
lignes = [("V — véhicule", 3, MINT, FORET), ("A — formule 3:1:1", 2, "#E8EFF6", "#2E5A8A"),
          ("B — variante 1:1:1", 1, "#FBEFDD", "#8A5A18")]
for nom, y, fc, ec in lignes:
    ax.add_patch(Rectangle((0, y - 0.24), 100, 0.48, fc=fc, ec=ec, lw=1.0))
    ax.text(0, y + 0.40, nom, ha="left", va="bottom", fontsize=8.4, color=ec,
            fontweight="bold")
for t_, lab in [(0, "T0"), (14, "J14"), (28, "J28"), (56, "J56"), (90, "J90")]:
    ax.plot([t_, t_], [-0.55, 3.4], color=GRIS, lw=0.7, ls=":")
    ax.text(t_, -1.05, lab, ha="center", fontsize=7.8, color=GRIS)
    for _, y, fc, ec in lignes:
        ax.plot(t_, y, "o", ms=5.5, mfc="white", mec=ec, mew=1.2)
ax.text(50, 3.95, "pH, viscosité, aspect et sensoriel à chaque point ; TEWL aux points cutanés",
        ha="center", fontsize=8.2, color=FORET)
ax.text(50, -0.2, "échelle en jours", ha="center", fontsize=7.6, color=GRIS)
save(fig, "f04-plan-trois-echantillons")

# 3. Protocole TEWL : quatre conditions et piège occlusif
fig, axes = plt.subplots(1, 2, figsize=(8.2, 3.9))
ax = axes[0]
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("Quatre conditions à tenir", fontsize=9.5, color=FORET, fontweight="bold")
items = [("Température 20–22 °C", "notée avant chaque série"),
         ("Humidité relative 40–60 %", "stable pendant la mesure"),
         ("Acclimatation 20 min", "sans crème depuis 12 h"),
         ("Zone unique et sèche", "même site, même opérateur")]
for i, (t, s) in enumerate(items):
    y = 82 - i * 21
    ax.add_patch(FancyBboxPatch((4, y - 8), 92, 15, boxstyle="round,pad=0.4,rounding_size=1.0",
                                fc=MINT if i % 2 == 0 else "#F4F8F5", ec=FORET, lw=0.9))
    ax.text(8, y + 1.5, t, fontsize=8.6, color="#14332A", fontweight="bold")
    ax.text(8, y - 4.5, s, fontsize=7.9, color=GRIS)

ax = axes[1]
T = np.linspace(0, 4, 400)
ax.plot(T, 12.6 + 2.4 * np.exp(-1.1 * T), color=FORET, lw=2.4,
        label="valeur mesurée")
ax.axhline(12.6, color=SAFRAN, lw=1.4, ls="--", label="niveau de base de la peau")
ax.axvspan(0, 1.0, color=ROUGE, alpha=0.09)
ax.text(0.5, 15.4, "produit encore\nen surface", ha="center", fontsize=7.6, color=ROUGE)
ax.set_xlabel("Temps après application (h)")
ax.set_ylabel("TEWL (g/m²/h)")
ax.set_ylim(11.5, 16.0); ax.set_xlim(0, 4)
ax.set_yticks([12, 13, 14, 15])
ax.grid(alpha=0.25)
ax.legend(frameon=False, fontsize=7.4, loc="upper right")
ax.set_title("Effet occlusif : lire le premier point", fontsize=9.5,
             color=FORET, fontweight="bold")
ax.text(1.15, 11.75, "schéma de principe, valeurs illustratives", fontsize=7,
        color=GRIS, style="italic")
save(fig, "f04-protocole-tewl")

# 4. Molaire contre massique : ce que change la base
fig, ax = plt.subplots(figsize=(7.6, 3.9))
labels = ["3:1:1\nmolaire", "3:1:1\nmassique", "1:1:1\nmolaire", "1:1:1\nmassique"]
cer = [70.7, 44.5, 44.5, 33.3]; chol = [15.6, 29.5, 29.5, 33.3]; ag = [13.7, 26.0, 26.0, 33.4]
x = np.arange(len(labels)); w = 0.58
ax.bar(x, cer, w, color=FORET, label="céramide")
ax.bar(x, chol, w, bottom=cer, color=SAFRAN, label="cholestérol")
ax.bar(x, ag, w, bottom=np.array(cer) + np.array(chol), color=GRIS, label="acide gras")
for i, (c, ch, a) in enumerate(zip(cer, chol, ag)):
    ax.text(i, c / 2, f"{c:.1f}", ha="center", va="center", fontsize=8, color="white")
    ax.text(i, c + ch / 2, f"{ch:.1f}", ha="center", va="center", fontsize=8, color="#3C2C0A")
    ax.text(i, c + ch + a / 2, f"{a:.1f}", ha="center", va="center", fontsize=8, color="white")
ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=8.2)
ax.set_ylabel("Part massique (%)"); ax.set_ylim(0, 108)
ax.set_yticks([0, 25, 50, 75, 100])
ax.grid(axis="y", alpha=0.25)
ax.legend(frameon=False, fontsize=8, loc="upper center", ncol=3,
          bbox_to_anchor=(0.5, 1.02))
ax.set_title("La base change la part de chaque composant", color=FORET, fontweight="bold")
fig.text(0.5, 0.025, "masse molaire retenue : céramide 583,97 · cholestérol 386,65 · acide béhénique 340,59 g/mol",
         ha="center", fontsize=7.4, color=GRIS)
fig.subplots_adjust(left=0.09, right=0.98, top=0.88, bottom=0.24)
save(fig, "f04-molaire-massique", tight=False)

# 5. Chaîne de preuve : de la formule à l'allégation
fig, ax = plt.subplots(figsize=(8.4, 3.6))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("Quatre niveaux de preuve, quatre textes possibles", color=FORET,
             fontweight="bold")
niveaux = [("Composition", "formule + calcul", "« contient… »", MINT, FORET),
           ("Sensoriel", "panel codé", "« texture légère »", "#F1F6F2", FORET),
           ("Instrumental", "protocole + statistiques", "« réduit le TEWL »", "#FBF6EA", "#8A5A18"),
           ("Clinique", "essai, comité, consentement", "« améliore le score »", "#FBEFDD", ROUGE)]
for i, (t, s, claim, fc, ec) in enumerate(niveaux):
    y = 80 - i * 19.5
    ax.add_patch(FancyBboxPatch((3, y - 7), 46, 14, boxstyle="round,pad=0.4,rounding_size=1.0",
                                fc=fc, ec=ec, lw=1.1))
    ax.text(5.5, y + 2, t, fontsize=8.8, color=ec, fontweight="bold")
    ax.text(5.5, y - 4, s, fontsize=7.9, color=GRIS)
    ax.text(60, y, claim, fontsize=8.8, color="#1B2A24", va="center")
    ax.text(52, y, "→", fontsize=11, color=ec, va="center")
ax.text(50, 4, "Monter d'un niveau exige un protocole, un témoin et une décision écrite avant l'essai.",
        ha="center", fontsize=8.4, color=FORET, style="italic")
save(fig, "f04-chaine-preuve")

# 6. Plan de stabilité 90 jours (diagramme de Gantt)
fig, ax = plt.subplots(figsize=(8.0, 3.7))
taches = ["Contrôles immédiats", "Étude 4 °C", "Étude 25 °C", "Étude 40 °C",
          "Cyclage 4/40 °C", "Photostabilité", "Analyse et rapport"]
debut = [0, 0, 0, 0, 0, 0, 76]; duree = [2, 90, 90, 90, 42, 28, 14]
couleurs = [SAFRAN, FORET, FORET, ROUGE, "#5C7FA6", "#7C8A82", "#2E5A8A"]
for i, (t, d, du, c) in enumerate(zip(taches, debut, duree, couleurs)):
    ax.barh(i, du, left=d, height=0.5, color=c, alpha=0.85)
    ax.text(d + du + 1.5, i, f"{du} j", va="center", fontsize=7.8, color=GRIS)
ax.set_yticks(range(len(taches))); ax.set_yticklabels(taches, fontsize=8.2)
ax.invert_yaxis()
ax.set_xlim(0, 104); ax.set_xlabel("Jours")
ax.set_xticks([0, 14, 28, 45, 60, 76, 90])
ax.grid(axis="x", alpha=0.25)
ax.set_title("Plan de stabilité : un calendrier écrit dès le départ", color=FORET,
             fontweight="bold")
save(fig, "f04-plan-90-jours")

# 7. Cas comparatif : TEWL des trois échantillons (jeu pédagogique)
fig, ax = plt.subplots(figsize=(7.6, 3.9))
j = np.array([0, 14, 28])
V = np.array([14.2, 13.9, 13.8]); A = np.array([14.5, 13.1, 12.4]); B = np.array([14.3, 12.9, 12.1])
for y, lab, c, m in [(V, "V — véhicule", GRIS, "o"), (A, "A — 3:1:1", FORET, "s"),
                     (B, "B — variante 1:1:1", SAFRAN, "^")]:
    ax.plot(j, y, marker=m, color=c, lw=2.0, ms=6, label=lab)
    ax.annotate(f"{y[-1]:.1f}", (28, y[-1]), textcoords="offset points",
                xytext=(8, -2), fontsize=7.8, color=c)
ax.set_xticks(j); ax.set_xlabel("Jours"); ax.set_ylabel("TEWL (g/m²/h)")
ax.set_xlim(-1.5, 33); ax.set_ylim(11.6, 15.0)
ax.grid(alpha=0.25)
ax.legend(frameon=False, fontsize=8, loc="center right")
ax.set_title("Trois trajectoires : le témoin sépare l'effet du temps", color=FORET,
             fontweight="bold")
fig.text(0.5, 0.02, "jeu de données pédagogique simulé, non issu d'un essai réel",
         ha="center", fontsize=7.4, color=ROUGE, style="italic")
fig.subplots_adjust(left=0.10, right=0.97, top=0.88, bottom=0.20)
save(fig, "f04-cas-comparatif", tight=False)

# 8. Familles d'allégations : documents exigés et délai
fig, ax = plt.subplots(figsize=(8.4, 3.9))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("Chaque famille d'allégation a son prix documentaire", color=FORET,
             fontweight="bold")
lignes = [
    ("Composition", "formule, calcul, certificat de lot", "jours", MINT, FORET, 74),
    ("Sensoriel", "panel codé, protocole, accord entre juges", "1–3 semaines", "#E8EFF6", "#2E5A8A", 56),
    ("Instrumental", "protocole pré-écrit, témoin, statistiques", "1–3 mois", "#FBF6EA", "#8A5A18", 38),
    ("Clinique", "essai, comité d'éthique, consentement", "6–12 mois", "#FBEFDD", ROUGE, 20),
]
for nom, docs, delai, fc, ec, y in lignes:
    ax.add_patch(FancyBboxPatch((2, y - 8), 66, 15, boxstyle="round,pad=0.4,rounding_size=1.0",
                                fc=fc, ec=ec, lw=1.2))
    ax.text(4.5, y + 1.6, nom, fontsize=9, color=ec, fontweight="bold")
    ax.text(4.5, y - 4.4, docs, fontsize=7.9, color="#2B3A33")
    ax.add_patch(FancyBboxPatch((71, y - 8), 26, 15, boxstyle="round,pad=0.4,rounding_size=1.0",
                                fc="white", ec=GRIS, lw=0.9, ls="--"))
    ax.text(84, y, delai, ha="center", va="center", fontsize=8.2, color=GRIS)
ax.text(84, 84, "délai typique", ha="center", fontsize=7.8, color=GRIS, style="italic")
ax.annotate("", xy=(69, 8), xytext=(69, 82),
            arrowprops=dict(arrowstyle="-|>", color=GRIS, lw=1.0, ls=":"))
ax.text(50, 3, "Monter d'un niveau se prépare : protocole, témoin, décision écrite avant l'essai.",
        ha="center", fontsize=8.2, color=FORET, style="italic")
save(fig, "f04-familles-allegations")

print("figures F04 :", sorted(f for f in os.listdir(OUT) if f.startswith("f04-")))

# 9. Les quatre étages de la couche cornée (schéma)
fig, ax = plt.subplots(figsize=(8.2, 3.8))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("Quatre étages, une seule barrière", color=FORET, fontweight="bold")
etages = [("1. Film hydrolipidique", 78, "#F3E7C8", "#8A5A18"),
          ("2. Couche cornée : cornéocytes + lipides intercellulaires", 56, "#FBE9D6", "#A6432F"),
          ("3. Enveloppe cornée et cornéodesmosomes", 34, "#EAF0EC", FORET),
          ("4. Épiderme vivant et jonction dermo-épidermique", 12, "#E8EFF6", "#2E5A8A")]
for nom, y, fc, ec in etages:
    ax.add_patch(FancyBboxPatch((3, y - 7), 94, 14, boxstyle="round,pad=0.4,rounding_size=1.0",
                                fc=fc, ec=ec, lw=1.2))
    ax.text(6, y, nom, fontsize=8.8, color=ec, va="center", fontweight="bold")
ax.annotate("", xy=(2, 90), xytext=(2, 4), arrowprops=dict(arrowstyle="-|>", color=GRIS, lw=1.0))
ax.text(0.6, 47, "profondeur", rotation=90, fontsize=7.4, color=GRIS, va="center")
ax.text(50, 96, "Le TEWL mesure la perméabilité de l'ensemble : il ne localise pas le défaut.",
        ha="center", fontsize=8, color=GRIS, style="italic")
save(fig, "f04-quatre-etages")

# 10. Phases lamellaires 6 nm et 13 nm
fig, ax = plt.subplots(figsize=(8.0, 3.8))
ax.set_xlim(0, 100); ax.set_ylim(0, 78); ax.axis("off")
ax.set_title("Deux périodicités, deux organisations", color=FORET, fontweight="bold")
for i in range(7):
    y = 62 - i * 8.2
    ax.plot([10, 48], [y, y], color=FORET, lw=3.2, solid_capstyle="butt", alpha=0.85)
    ax.plot([56, 94], [y, y], color=SAFRAN, lw=3.2, solid_capstyle="butt", alpha=0.9)
ax.annotate("", xy=(34, 62), xytext=(34, 53.8), arrowprops=dict(arrowstyle="<|-|>", color=FORET, lw=1.1))
ax.text(35.5, 57.5, "≈ 6 nm\nphase courte", fontsize=8, color=FORET, va="center")
ax.annotate("", xy=(90, 62), xytext=(90, 45.6), arrowprops=dict(arrowstyle="<|-|>", color="#8A5A18", lw=1.1))
ax.text(89, 66.5, "≈ 13 nm — phase longue", fontsize=8, color="#8A5A18", ha="right", va="center")
ax.text(29, 4, "empilement compact", ha="center", fontsize=8, color=FORET)
ax.text(75, 4, "bicouche étendue, plus perméable", ha="center", fontsize=8, color="#8A5A18")
ax.text(50, 74, "schéma de principe (périodicités mesurées par diffusion des rayons X)",
        ha="center", fontsize=7.2, color=GRIS, style="italic")
save(fig, "f04-phases-lamellaires")

# 11. Familles de céramides : trois groupes de nomenclature
fig, ax = plt.subplots(figsize=(8.2, 4.0))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("Nomenclature ABC : lire un nom de céramide", color=FORET, fontweight="bold")
groupes = [("Céramides simples", 74, MINT, FORET,
            "NP · NS · ND · NH · AP · AS · AH\nune seule chaîne, pas de liaison ester"),
           ("Céramides ω-hydroxylées", 46, "#FBF6EA", "#8A5A18",
            "EOS · EOH · EOP\nliaison ester, chaîne très longue, rôle d'ancrage"),
           ("Dérivés et apparentés", 18, "#E8EFF6", "#2E5A8A",
            "glucosyl-céramides, phytosphingosine,\nesters de céramide : précurseurs ou formes modifiées")]
for nom, y, fc, ec, detail in groupes:
    ax.add_patch(FancyBboxPatch((3, y - 12), 94, 24, boxstyle="round,pad=0.4,rounding_size=1.2",
                                fc=fc, ec=ec, lw=1.2))
    ax.text(6, y + 6, nom, fontsize=9.2, color=ec, fontweight="bold")
    ax.text(6, y - 6, detail, fontsize=8.2, color="#2B3A33", va="center")
ax.text(50, 96, "L'étiquette INCI ne dit ni la longueur de chaîne, ni la pureté, ni le taux réel.",
        ha="center", fontsize=8, color=ROUGE, style="italic")
save(fig, "f04-familles-ceramides")
