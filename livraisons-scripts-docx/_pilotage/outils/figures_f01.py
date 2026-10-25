#!/usr/bin/env python3
"""Figures scientifiques SVG (et PNG 300 dpi pour PPTX) — Formation 01, Partie 01."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle
import numpy as np, os

OUT = "/home/user/plateforme-formulation-fa/livraisons-scripts-docx/presentations/assets/figures"
FORET, SAFRAN, PORCELAINE, GRIS, ROUGE = "#1D5648", "#D99A2B", "#F9F7F2", "#56655D", "#B4331F"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11,
                     "axes.edgecolor": GRIS, "text.color": "#101F1B",
                     "axes.labelcolor": "#101F1B", "xtick.color": GRIS, "ytick.color": GRIS})

def save(fig, nom):
    for ext in ("svg", "png"):
        fig.savefig(os.path.join(OUT, f"{nom}.{ext}"), dpi=300 if ext == "png" else None,
                    bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("  ", nom)

# 1. Chaîne QbD
fig, ax = plt.subplots(figsize=(12, 3.2))
ax.axis("off"); ax.set_xlim(0, 7.6); ax.set_ylim(0, 1.7)
etapes = ["Besoin\nutilisateur", "Profil qualité\ncible (QTPP)", "Attributs\nqualité",
          "Criticité\n(CQA)", "Matières et\nprocédé", "Contrôles\net preuves"]
for i, e in enumerate(etapes):
    x = 0.05 + i * 1.25
    col = SAFRAN if i == 3 else FORET
    ax.add_patch(FancyBboxPatch((x, 0.62), 1.08, 0.58, boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc=col, ec="none"))
    ax.text(x + 0.54, 0.91, e, ha="center", va="center", color="white", fontsize=9, weight="bold")
    if i < len(etapes) - 1:
        ax.annotate("", xy=(x + 1.22, 0.91), xytext=(x + 1.10, 0.91),
                    arrowprops=dict(arrowstyle="-|>", color=GRIS, lw=1.6))
ax.annotate("", xy=(7.2, 0.38), xytext=(0.4, 0.38),
            arrowprops=dict(arrowstyle="-|>", color=SAFRAN, lw=1.4, ls="--",
                            connectionstyle="arc3,rad=0.06"))
ax.text(3.8, 0.05, "révision documentée du dossier", ha="center", color=SAFRAN, fontsize=9, style="italic")
ax.set_title("Chaîne de raisonnement QbD appliquée au cosmétique", fontsize=13, weight="bold",
             color=FORET, pad=10)
save(fig, "01-chaine-qbd")

# 2. Matrice de criticité
fig, ax = plt.subplots(figsize=(6.6, 5.4))
grille = np.array([[i * p for p in range(1, 6)] for i in range(1, 6)])
for i in range(5):          # impact (y)
    for p in range(5):      # probabilité (x)
        v = (i + 1) * (p + 1)
        c = "#EAF0EC" if v <= 8 else ("#F6E3BE" if v <= 15 else "#E8B9AC")
        ax.add_patch(Rectangle((p + 1, i + 1), 1, 1, fc=c, ec="white", lw=2))
        ax.text(p + 1.5, i + 1.5, str(v), ha="center", va="center",
                fontsize=11, color=GRIS if v <= 8 else "#101F1B", weight="bold")
ax.set_xlim(1, 6); ax.set_ylim(1, 6)
ax.set_xticks(np.arange(1.5, 6)); ax.set_xticklabels(["1", "2", "3", "4", "5"])
ax.set_yticks(np.arange(1.5, 6)); ax.set_yticklabels(["1", "2", "3", "4", "5"])
ax.set_xlabel("Probabilité de dérive (P)", weight="bold")
ax.set_ylabel("Impact sur sécurité / usage (I)", weight="bold")
ax.set_title("Produit I × P (avant détectabilité)", fontsize=13, weight="bold", color=FORET, pad=12)
for s in ax.spines.values(): s.set_visible(False)
ax.tick_params(length=0)
save(fig, "02-matrice-criticite")

# 3. Courbe d'écoulement rhéologique (illustrative)
fig, ax = plt.subplots(figsize=(7.2, 4.4))
g = np.logspace(-1, 3, 200)
for eta0, n, lab, col in ((50, 0.35, "Gel structuré (n = 0,35)", FORET),
                          (5, 0.75, "Émulsion fluide (n = 0,75)", SAFRAN),
                          (1, 1.0, "Solution newtonienne (n = 1)", GRIS)):
    ax.loglog(g, eta0 / (1 + (g / 5) ** (1 - n)) if n < 1 else eta0 * np.ones_like(g),
              lw=2.4, color=col, label=lab)
ax.set_xlabel("Taux de cisaillement γ̇ (s⁻¹)")
ax.set_ylabel("Viscosité apparente η (Pa·s)")
ax.grid(True, which="both", ls=":", alpha=0.4)
ax.legend(frameon=False, fontsize=9, loc="lower left")
ax.set_title("Loi de comportement : pourquoi une seule viscosité ne décrit pas un produit",
             fontsize=12, weight="bold", color=FORET, pad=12)
save(fig, "03-ecoulement")

# 4. Marge de sécurité : deux hypothèses
fig, ax = plt.subplots(figsize=(7, 4.2))
bars = ax.bar(["5 % · absorption 20 %", "1 % · absorption 5 %"], [38.9, 779],
              color=[ROUGE, FORET], width=0.5)
ax.axhline(100, color=SAFRAN, lw=2, ls="--")
ax.text(1.42, 115, "seuil 100", color=SAFRAN, fontsize=10, ha="right", weight="bold")
ax.set_yscale("log"); ax.set_ylabel("MoS = NOAEL / SED  (échelle log)")
for b, v in zip(bars, [38.9, 779]):
    ax.text(b.get_x() + b.get_width() / 2, v * 1.15, f"{v:.0f}".replace(".", ","),
            ha="center", weight="bold", fontsize=12)
ax.set_ylim(10, 2000)
ax.set_title("Marge de sécurité d'un actif fictif (NOAEL 10 mg·kg⁻¹·j⁻¹)",
             fontsize=12, weight="bold", color=FORET, pad=12)
ax.spines[["top", "right"]].set_visible(False)
save(fig, "04-marge-securite")

# 5. Critères ISO 11930
fig, ax = plt.subplots(figsize=(8, 4.2))
org = ["Bactéries", "C. albicans", "A. brasiliensis"]
A = [3, 1, 1]; B = [3, 1, 0]
x = np.arange(len(org)); w = 0.36
ax.bar(x - w / 2, A, w, label="Critère A", color=FORET)
ax.bar(x + w / 2, B, w, label="Critère B (minimum)", color=SAFRAN)
for i, (a, b) in enumerate(zip(A, B)):
    ax.text(i - w / 2, a + 0.06, f"≥{a} log", ha="center", fontsize=9.5, weight="bold")
    ax.text(i + w / 2, b + 0.06, f"≥{b} log", ha="center", fontsize=9.5, weight="bold")
ax.set_xticks(x); ax.set_xticklabels(org)
ax.set_ylabel("Réduction minimale (log₁₀)")
ax.set_ylim(0, 3.8); ax.legend(frameon=False)
ax.set_title("ISO 11930 : réductions minimales à 28 jours", fontsize=12, weight="bold", color=FORET, pad=12)
ax.spines[["top", "right"]].set_visible(False)
save(fig, "05-iso11930")

# 6. Coût matière : contribution par ingrédient
fig, ax = plt.subplots(figsize=(7.4, 4.2))
noms = ["Actifs", "Phase huileuse", "Eau + humectant", "Émulsifiant", "Conservateur", "Polymère", "Ajusteurs"]
vals = [0.800, 1.200, 0.420, 0.360, 0.240, 0.125, 0.261]
order = np.argsort(vals)
ax.barh([noms[i] for i in order], [vals[i] for i in order],
        color=[SAFRAN if noms[i] == "Actifs" else FORET for i in order])
for i, v in zip(order, [vals[i] for i in order]):
    ax.text(v + 0.02, list(order).index(i), f"{v:.3f} €".replace(".", ","), va="center", fontsize=9.5)
ax.set_xlabel("Contribution au coût matière (€ par kg de produit)")
ax.set_xlim(0, 1.45)
ax.set_title("Coût matière d'une formule fictive : 3,41 €/kg", fontsize=12, weight="bold", color=FORET, pad=12)
ax.spines[["top", "right"]].set_visible(False)
save(fig, "06-cout-matiere")

# 7. Diagramme causes-effet (Ishikawa simplifié)
fig, ax = plt.subplots(figsize=(10, 5))
ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 5)
ax.annotate("", xy=(9.4, 2.5), xytext=(0.4, 2.5), arrowprops=dict(arrowstyle="-|>", lw=2.4, color=FORET))
ax.add_patch(FancyBboxPatch((8.2, 2.05), 1.6, 0.9, boxstyle="round,pad=0.02,rounding_size=0.1",
                            fc=FORET, ec="none"))
ax.text(9.0, 2.5, "Attribut\ncritique", ha="center", va="center", color="white", fontsize=9.5, weight="bold")
branches = [("Matières", 1.6, 1.1), ("Procédé", 3.4, 1.1), ("Matériel", 5.2, 1.1),
            ("Mesure", 2.5, 0.9), ("Milieu", 4.3, 0.9), ("Opérateur", 6.1, 0.9)]
for i, (nom, x, h) in enumerate(branches):
    sens = 1 if i % 2 == 0 else -1
    y0 = 2.5 + sens * h
    ax.plot([x, x - 0.7, x + 0.7], [2.5, y0, y0], color=GRIS, lw=1.2)
    ax.text(x + 0.75, y0, nom, fontsize=9.5, color=FORET, weight="bold", va="center")
ax.text(5, 0.35, "Chaque branche liste des causes possibles, hiérarchisées par criticité",
        ha="center", fontsize=9, color=GRIS, style="italic")
ax.set_title("Diagramme causes-effet : structurer les hypothèses avant les essais",
             fontsize=12, weight="bold", color=FORET, pad=8)
save(fig, "07-ishikawa")

# 8. TEWL : ordres de grandeur (littérature)
fig, ax = plt.subplots(figsize=(7.2, 3.8))
zones = ["Avant-bras\n(peau saine)", "Front", "Paume"]
low = [5, 8, 20]; high = [15, 25, 60]
ax.barh(zones, np.array(high) - np.array(low), left=low, color=FORET, height=0.45, alpha=0.85)
for i, (l, h) in enumerate(zip(low, high)):
    ax.text(h + 1.5, i, f"{l} – {h} g·m⁻²·h⁻¹", va="center", fontsize=9.5)
ax.set_xlabel("Perte insensible en eau (g·m⁻²·h⁻¹)")
ax.set_xlim(0, 72)
ax.set_title("Ordres de grandeur de la TEWL selon la zone (littérature)",
             fontsize=12, weight="bold", color=FORET, pad=12)
ax.spines[["top", "right"]].set_visible(False)
save(fig, "08-tewl")

print("Figures générées dans", OUT)
