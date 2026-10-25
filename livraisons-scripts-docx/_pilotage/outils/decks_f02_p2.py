#!/usr/bin/env python3
import json, os
S = os.path.dirname(os.path.abspath(__file__)).replace("/outils", "/sources/Formation-02")
FIG = "/home/user/plateforme-formulation-fa/livraisons-scripts-docx/presentations/assets/figures"
PHO = "/home/user/plateforme-formulation-fa/livraisons-scripts-docx/presentations/assets/photos"

d = {
 "formation": "Formation 02 / 31 · Hydratation cutanée et humectants",
 "footer": "Formation 02 · Partie 02 / 04 · La banque de molécules",
 "assets": FIG, "assets_photos": PHO,
 "slides": [
  {"type": "cover", "title": "Glycérine, hyaluronique, urée, bétaïne",
   "subtitle": "Douze humectants, leurs mécanismes, leurs doses utiles et leurs limites",
   "meta": "Partie 02 / 04 · 1 h 15 · Exposé, tableaux de décision et cas guidés",
   "notes": "Rappeler que les concentrations proposées sont des exemples de travail, à confirmer par essais internes."},
  {"type": "photo", "title": "Une bibliothèque de molécules, pas une liste de courses",
   "image": "f02-texture-serum.jpg", "caption": "Chaque humectant apporte une propriété et un défaut : le choix est un arbitrage.",
   "notes": "Photo de texture : montrer la viscosité du sérum et rappeler qu'elle vient du polymère, pas des humectants."},
  {"type": "section", "num": "01", "title": "Glycérine : la référence",
   "subtitle": "Pourquoi elle reste incontournable, et pourquoi on ne la met pas partout",
   "notes": "Point de départ : la molécule la mieux documentée et la moins chère."},
  {"type": "table", "title": "Glycérine : fiche technique",
   "headers": ["Caractéristique", "Valeur", "Conséquence de formulation"],
   "rows": [
    ["Masse molaire", "92,09 g/mol", "Petite molécule, pénètre les couches superficielles"],
    ["Fonctions", "Trois hydroxyles", "Trois sites de liaison hydrogène"],
    ["Solubilité", "Miscible à l'eau", "Aucune limite de solubilité"],
    ["Dose usuelle", "2 à 8 %", "Au-delà, collant et hygroscopique"],
    ["Point critique", "10 % : sensation de film", "Préférer les mélanges"],
    ["Coût", "Faible", "Le moins cher des humectants"]
   ],
   "note": "La limite pratique est sensorielle, pas toxicologique."},
  {"type": "bullets", "title": "Trois mécanismes attribués, un seul solide",
   "bullets": [
    "**Rétention d'eau par liaisons hydrogène** : mécanisme principal, bien établi.",
    "**Effet sur les aquaporines** : documenté chez la souris, plausible chez l'humain, non quantifié en formulation.",
    "**Effet sur la maturation des cornéocytes** : discuté, dépendant de la dose et du véhicule.",
    "**Ce qui est solide** : la glycérine augmente la capacitance et réduit le TEWL dans de nombreux essais.",
    "Ce qui est fragile : toute extrapolation de dose d'un modèle animal à un produit fini."
   ],
   "notes": "Fluhr 2003 (asebia), Hara et Verkman 2003 (AQP3). Ne pas confondre mécanisme et preuve clinique."},
  {"type": "bullets", "title": "Le défaut de la glycérine",
   "bullets": [
    "Au-delà de 8 à 10 %, elle laisse un film hygroscopique perceptible : sensation de collant, surtout en air sec.",
    "En air très sec, elle peut absorber l'eau de la peau vers la surface, avec un effet asséchant ressenti.",
    "Elle est hygroscopique : un flacon mal fermé se concentre et la formule dérive.",
    "**Réponse** : combiner avec des humectants moins collants et ajuster selon le climat visé."
   ],
   "notes": "Cette diapositive explique le cas guidé de la partie 04 (produit efficace mais déplaisant)."},
  {"type": "section", "num": "02", "title": "Acide hyaluronique : la famille",
   "subtitle": "Trois classes de masse molaire, trois effets",
   "notes": "Distinguer haut, moyen et bas poids moléculaire, et les esters."},
  {"type": "table", "title": "Les trois classes et leurs usages",
   "headers": ["Classe", "Masse molaire indicative", "Effet principal", "Dose typique"],
   "rows": [
    ["Haut poids", "> 1 000 kDa", "Film de surface, effet immédiat", "0,05 à 0,2 %"],
    ["Moyen", "100 à 1 000 kDa", "Rétention, toucher soyeux", "0,05 à 0,3 %"],
    ["Bas poids", "< 100 kDa", "Pénétration superficielle, signal biologique discuté", "0,05 à 0,2 %"],
    ["Ester réticulé", "variable", "Résistance au rinçage, durée", "0,1 à 1 %"]
   ],
   "note": "Les gammes de masse molaire varient selon les fournisseurs : toujours demander la distribution, pas seulement la moyenne."},
  {"type": "bullets", "title": "Ce que l'hyaluronique fait et ne fait pas",
   "bullets": [
    "Il retient de grandes quantités d'eau par gramme : c'est son intérêt principal.",
    "Le film de surface est efficace mais se rince : l'effet mesuré après lavage chute fortement.",
    "Les allégations de « repulpage » profond ne sont pas soutenues par les données disponibles à dose cosmétique.",
    "À 0,15 %, l'essentiel de l'effet est de surface, ce qui suffit pour l'hydratation mesurée à court terme.",
    "**Une formule qui pèle au séchage est souvent un dosage excessif de haut poids moléculaire.**"
   ],
   "notes": "Cas guidé : sérum à 1 % de haut poids qui pèle — réduire et combiner avec un ester."},
  {"type": "table", "title": "Quatre erreurs classiques avec l'hyaluronique",
   "headers": ["Erreur", "Symptôme observé", "Correction"],
   "rows": [
    ["Dose trop élevée", "Pelage, film brillant", "Réduire, combiner les classes"],
    ["Dispersion directe", "Mottes insolubles", "Pré-dispersion, hydratation lente"],
    ["Absence de polymère", "Sérum qui coule", "Gélifiant compatible électrolytes"],
    ["Attente de pénétration", "Déception après rinçage", "Reformuler l'allégation"]
   ],
   "note": "Ces erreurs se voient toutes en production avant de se voir en test clinique."},
  {"type": "section", "num": "03", "title": "Urée, PCA et bétaïne",
   "subtitle": "Trois hygroscopiques, trois comportements",
   "notes": "L'urée est bifonctionnelle : humectant et kératolytique selon la dose."},
  {"type": "table", "title": "Urée : trois régimes de dose",
   "headers": ["Régime", "Dose", "Effet dominant", "Formulation"],
   "rows": [
    ["Humectant", "3 à 10 %", "Rétention d'eau", "Gel ou émulsion douce"],
    ["Kératolytique doux", "10 à 20 %", "Desquamation, film", "Émulsion riche, pH contrôlé"],
    ["Kératolytique fort", "20 à 40 %", "Épaississement traité", "Usage ciblé, avis médical"],
    ["Piège", "> 10 %", "Odeur d'ammoniaque", "Incorporation à froid, tampon"]
   ],
   "note": "L'urée s'hydrolyse lentement en ammoniaque : la température d'incorporation et le pH décident de l'odeur."},
  {"type": "bullets", "title": "PCA et bétaïne : les discrètes",
   "bullets": [
    "**PCA-Na** : composant du NMF, très hygroscopique, bon marché, mais électrolyte — il perturbe les gélifiants classiques.",
    "**Bétaïne** : osmolyte, excellente rétention avec très peu de collant, coût plus élevé.",
    "**Tréhalose** : sucre, protection osmotique, faible effet mesuré seul.",
    "**Panthénol** : humectant modeste, mais intéressant pour la tolérance et la sensation.",
    "Le mélange PCA + bétaïne + glycérine couvre trois familles chimiques pour un coût maîtrisé."
   ],
   "notes": "Le point électrolyte est la raison technique de choisir un polymère compatible (partie 03)."},
  {"type": "figure", "title": "Positionner les candidats avant de formuler",
   "image": "f02-humectants-positionnement.png",
   "caption": "Masse molaire et groupes hydroxyles : un premier filtre, jamais une décision.",
   "notes": "Faire dire au public quel candidat serait le plus collant, le plus pénétrant, le plus cher."},
  {"type": "section", "num": "04", "title": "Construire un mélange",
   "subtitle": "Trois règles et un cas guidé",
   "notes": "Passer du catalogue à la décision."},
  {"type": "table", "title": "Marche à suivre pour un mélange à quatre",
   "headers": ["Étape", "Question", "Exemple de réponse"],
   "rows": [
    ["1. Objectif", "Quelle grandeur veut-on bouger ?", "Capacitance à 8 h"],
    ["2. Familles", "Quelles familles combiner ?", "Polyol, osmolyte, sucre, acide"],
    ["3. Doses", "Quelle dose par famille ?", "4 / 1,5 / 0,5 / 0,15 %"],
    ["4. Sensoriel", "Quel attribut limite ?", "Collant ≤ 2 sur 5"],
    ["5. Coût", "Quel budget ?", "< 4 €/kg de matières"],
    ["6. Essai", "Comment vérifier ?", "Capacitance 1, 4, 8 h + panel"]
   ],
   "note": "Cette trame est reprise telle quelle dans l'atelier de la partie 03."},
  {"type": "bullets", "title": "Cas guidé : passer de 10 % de glycérine à un mélange",
   "bullets": [
    "Formule initiale : 10 % de glycérine, capacitance +22 % à 4 h, collant 4,2 sur 5.",
    "Objectif : conserver l'effet mesuré et ramener le collant sous 2,5.",
    "Essai : 5 % glycérine + 3 % bétaïne + 2 % propanediol + 0,15 % hyaluronique.",
    "Résultat : capacitance +29 % à 4 h, collant 2,3, coût matières +0,55 €/kg.",
    "**Un mélange bien dosé peut être à la fois plus efficace et plus agréable que l'original.**"
   ],
   "notes": "Chiffres d'exemple pédagogique, à ne pas présenter comme résultat publié."},
  {"type": "table", "title": "Coût et effet : arbitrer avec des chiffres",
   "headers": ["Humectant", "Dose", "Coût indicatif (€/kg de formule)", "Effet attendu"],
   "rows": [
    ["Glycérine", "4 %", "0,10", "Rétention, collant modéré"],
    ["Propanediol", "2 %", "0,16", "Sensorial, rétention"],
    ["Bétaïne", "1,5 %", "0,38", "Rétention peu collante"],
    ["PCA-Na", "1 %", "0,18", "Logique NMF, électrolyte"],
    ["Hyaluronique", "0,15 %", "1,35", "Film, effet immédiat"],
    ["Panthénol", "0,5 %", "0,15", "Tolérance, toucher"]
   ],
   "note": "Prix indicateurs : ordres de grandeur pédagogiques, pas des tarifs d'achat."},
  {"type": "table", "title": "Quatre cas de reformulation",
   "headers": ["Situation", "Décision", "Justification"],
   "rows": [
    ["Sérum qui pèle", "0,3 % haut + 0,2 % bas + 1 % ester", "Répartir le film"],
    ["Crème à l'urée qui sent", "Incorporation à 35 °C, tampon citrate", "Limiter l'hydrolyse"],
    ["Gel qui perd sa viscosité", "Polymère compatible électrolytes", "PCA et sels en cause"],
    ["Produit efficace mais collant", "Remplacer 50 % de glycérine", "Changer la famille, pas la dose"]
   ],
   "note": "Chaque cas est développé en partie 03 ou 04."},
  {"type": "quote", "text": "Un humectant ne s'ajoute pas : il se choisit pour la propriété qu'il apporte et le défaut qu'il introduit.",
   "author": "Règle de décision de la partie 02", "notes": "Relire la phrase avec le public."},
  {"type": "end", "title": "À retenir de la partie 02",
   "subtitle": "Glycérine : référence peu chère, limite sensorielle au-delà de 8 à 10 %.\nHyaluronique : trois classes, effet surtout de surface, prudence sur les doses.\nMélanger les familles est la seule façon d'obtenir rétention et confort.\nPartie 03 : transformer ces choix en un sérum de 500 g documenté.",
   "notes": "Annoncer l'atelier de la partie 03 : formule, feuille de pesée, procédé."}
 ]
}
json.dump(d, open(os.path.join(S, "F02-Partie-02-deck.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("P02", len(d["slides"]))
