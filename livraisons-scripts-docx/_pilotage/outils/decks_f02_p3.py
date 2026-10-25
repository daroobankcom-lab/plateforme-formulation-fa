#!/usr/bin/env python3
import json, os
S = os.path.dirname(os.path.abspath(__file__)).replace("/outils", "/sources/Formation-02")
FIG = "/home/user/plateforme-formulation-fa/livraisons-scripts-docx/presentations/assets/figures"
PHO = "/home/user/plateforme-formulation-fa/livraisons-scripts-docx/presentations/assets/photos"

d = {
 "formation": "Formation 02 / 31 · Hydratation cutanée et humectants",
 "footer": "Formation 02 · Partie 03 / 04 · Concevoir un sérum hydratant de 500 g",
 "assets": FIG, "assets_photos": PHO,
 "slides": [
  {"type": "cover", "title": "Du profil qualité au flacon de 30 mL",
   "subtitle": "Formule, feuille de pesée, procédé, contrôles, coût complet et dossier de lot",
   "meta": "Partie 03 / 04 · 1 h 15 · Atelier guidé et calculs",
   "notes": "Annoncer les quatre livrables attendus : profil qualité, formule fermée, feuille de pesée, plan d'évaluation."},
  {"type": "photo", "title": "Le produit cible : un sérum transparent, fluide, non collant",
   "image": "f02-flacon-serum.jpg",
   "caption": "Flacon pompe 30 mL, gel aqueux transparent, pH 5,5, matière à moins de 9 €/kg.",
   "notes": "Montrer le flacon, puis annoncer les cinq contraintes du cahier des charges."},
  {"type": "section", "num": "01", "title": "Profil qualité et décisions",
   "subtitle": "Ce que la cible impose avant même de peser",
   "notes": "Rappeler que le profil qualité élimine des options : c'est son rôle."},
  {"type": "table", "title": "Dix attributs critiques",
   "headers": ["Attribut", "Exigence", "Méthode", "Critère"],
   "rows": [
    ["Hydratation", "Effet mesurable 8 h", "Capacitance", "+ 15 % vs base"],
    ["TEWL", "Pas de dégradation", "Tewamètre", "± 10 %"],
    ["pH", "Compatibilité cutanée", "pH-mètre", "5,3 à 5,7"],
    ["Viscosité", "Fluide sans fil", "Rhéomètre", "800 à 2 500 mPa·s"],
    ["Aspect", "Transparent à opalescent", "Visuel", "Sans particule"],
    ["Odeur", "Neutre", "Panel 2 personnes", "Conforme référence"],
    ["Conservation", "Efficacité antimicrobienne", "ISO 11930", "Critère A"],
    ["Stabilité", "12 semaines à 40 °C", "Test accéléré", "Sans séparation"],
    ["Coût", "< 9 €/kg", "Calcul", "Validé"],
    ["Sensorial", "Non collant, absorption rapide", "Panel 10 personnes", "≥ 3,5 / 5"]
   ],
   "note": "Ces dix attributs suffisent : au-delà, la formule devient impossible à satisfaire."},
  {"type": "bullets", "title": "Ce que le profil élimine",
   "bullets": [
    "La transparence exclut les émulsions classiques et les fortes charges lipidiques.",
    "Le coût exclut l'hyaluronique haut poids à forte dose.",
    "La fluidité exclut les gels de carbomère à 1 %.",
    "La conservation exclut les systèmes sans test.",
    "**Ces exclusions sont des décisions, pas des contraintes subies.**"
   ],
   "notes": "Faire formuler par le public les exclusions : c'est un exercice rapide et efficace."},
  {"type": "table", "title": "Décisions de formule",
   "headers": ["Décision", "Choix", "Raison"],
   "rows": [
    ["Système", "Gel aqueux, polymère compatible électrolytes", "Transparence + présence de sels"],
    ["Humectants", "4 familles combinées", "Rétention + confort"],
    ["Polymère", "0,5 % réticulé", "Viscosité stable en présence de PCA"],
    ["Conservation", "Système acide + chélatant", "Efficacité à pH 5,5"],
    ["Agent tampon", "Non, sauf dérive constatée", "Simplifier au départ"]
   ],
   "note": "Chaque décision devra être confirmée par un essai : le tableau est une hypothèse structurée."},
  {"type": "section", "num": "02", "title": "La formule fermée",
   "subtitle": "Somme à 100,000 % et balance de masse",
   "notes": "Le point le plus souvent raté en atelier : la somme doit être exacte."},
  {"type": "table", "title": "Formule pour 500 g",
   "headers": ["Ingrédient", "Rôle", "% livré", "Masse (g)"],
   "rows": [
    ["Eau purifiée", "Véhicule", "89,250", "446,25"],
    ["Glycérine", "Humectant", "4,000", "20,00"],
    ["Propanediol", "Humectant", "2,000", "10,00"],
    ["Bétaïne", "Humectant", "1,500", "7,50"],
    ["PCA-Na", "Humectant", "1,000", "5,00"],
    ["Hyaluronique (mélange)", "Film", "0,150", "0,75"],
    ["Polymère réticulé", "Gélifiant", "0,500", "2,50"],
    ["Panthénol", "Tolérance", "0,500", "2,50"],
    ["EDTA disodique", "Chélatant", "0,100", "0,50"],
    ["Conservateurs", "Protection", "0,900", "4,50"],
    ["Ajusteur de pH", "Ajustement", "0,100", "0,50"],
    ["Total", "", "100,000", "500,00"]
   ],
   "note": "La somme des pourcentages doit être vérifiée deux fois : une erreur de 0,5 % fait 2,5 g d'eau en trop."},
  {"type": "bullets", "title": "L'erreur de somme, et pourquoi elle coûte cher",
   "bullets": [
    "Une première version indiquait 89,750 % d'eau : la somme atteignait 100,500 %.",
    "À l'échelle de 500 g, cela représente 2,5 g d'eau en trop et une viscosité plus basse.",
    "À l'échelle de 100 kg, cela représente 500 g et un lot hors spécification.",
    "**Règle** : la somme se vérifie à chaque modification, avant la pesée, et une seconde fois après.",
    "La feuille de pesée ne se corrige jamais à la main : on reprend la formule et on reconstruit."
   ],
   "notes": "Faire refaire la somme par le public sur la diapositive."},
  {"type": "table", "title": "Feuille de pesée : onze lignes",
   "headers": ["Ligne", "Ingrédient", "Théorique", "Tolérance", "Balance"],
   "rows": [
    ["1", "Eau purifiée", "446,25 g", "± 0,5 g", "2 kg / 0,01 g"],
    ["2", "Glycérine", "20,00 g", "± 0,20 g", "2 kg / 0,01 g"],
    ["3", "Propanediol", "10,00 g", "± 0,10 g", "2 kg / 0,01 g"],
    ["4", "Bétaïne", "7,50 g", "± 0,08 g", "200 g / 0,001 g"],
    ["5", "PCA-Na", "5,00 g", "± 0,05 g", "200 g / 0,001 g"],
    ["6", "Hyaluronique", "0,750 g", "± 0,010 g", "200 g / 0,001 g"],
    ["7-11", "Autres", "voir formule", "± 0,5 à 5 %", "200 g / 0,001 g"]
   ],
   "note": "La tolérance suit la sensibilité du produit à l'ingrédient, pas la taille de la pesée."},
  {"type": "section", "num": "03", "title": "Le procédé en sept étapes",
   "subtitle": "L'ordre et le temps comptent autant que la composition",
   "notes": "Insister sur la dispersion des poudres avant les humectants."},
  {"type": "table", "title": "Sept étapes, sept critères de fin",
   "headers": ["Étape", "Action", "Condition", "Critère de fin"],
   "rows": [
    ["1", "Eau à 40 °C", "Chauffage doux", "Température atteinte"],
    ["2", "EDTA et PCA", "200 tr/min", "Solution limpide"],
    ["3", "Polymère", "Pluie fine, agitation lente", "Sans grumeau"],
    ["4", "Hyaluronique", "Agitation très lente", "Sans grumeau"],
    ["5", "Humectants", "200 tr/min", "Homogène"],
    ["6", "Ajustement pH", "Ajout progressif", "5,5 ± 0,1"],
    ["7", "Conservateurs", "< 35 °C", "Homogène, pH contrôlé"]
   ],
   "note": "Un critère de fin non mesurable rend la step inutilisable par un autre opérateur."},
  {"type": "bullets", "title": "Pourquoi disperser les poudres avant les humectants",
   "bullets": [
    "La glycérine rend la phase aqueuse visqueuse et collante.",
    "Une poudre versée dans une phase collante forme des grumeaux difficiles à mouiller.",
    "Le polymère et l'hyaluronique s'hydratent lentement : ils ont besoin d'eau libre.",
    "**Conséquence** : l'ordre n'est pas une tradition, c'est une contrainte physique.",
    "Même logique pour les conservateurs : ils s'ajoutent après l'ajustement de pH, car leur forme active en dépend."
   ],
   "notes": "Faire le lien avec la formation 01 : l'ordre d'incorporation modifie les propriétés finales."},
  {"type": "figure", "title": "Hydratation du polymère : attendre avant de mesurer",
   "image": "f02-cinetique-hydratation.png",
   "caption": "La viscosité et l'effet mesuré évoluent pendant les premières heures.",
   "notes": "Lecture croisée : la cinétique de la formule et la cinétique de la mesure ne sont pas la même chose."},
  {"type": "section", "num": "04", "title": "Contrôles, évaluation, coût",
   "subtitle": "Ce qu'on vérifie, quand, et combien cela coûte",
   "notes": "Trois contrôles en cours, quatre contrôles de libération."},
  {"type": "table", "title": "Contrôles en cours de fabrication",
   "headers": ["Moment", "Contrôle", "Critère", "Action en cas d'écart"],
   "rows": [
    ["Après dispersion", "Aspect", "Sans grumeau visible", "Agitation douce prolongée"],
    ["Après ajustement", "pH", "5,5 ± 0,1", "Correction par petites doses"],
    ["Après 12 h", "Viscosité", "800 à 2 500 mPa·s", "Ajuster le polymère"],
    ["Avant conditionnement", "Densité", "Écart < 1 % de la théorie", "Dégazer"]
   ],
   "note": "Mesurer la viscosité après une heure est l'erreur la plus fréquente : le polymère n'a pas fini de s'hydrater."},
  {"type": "table", "title": "Coût matière : 3,07 €/kg",
   "headers": ["Poste", "Contribution (€/kg)", "Part"],
   "rows": [
    ["Hyaluronique", "1,35", "44 %"],
    ["Eau", "0,45", "15 %"],
    ["Bétaïne", "0,38", "12 %"],
    ["Conservateurs", "0,18", "6 %"],
    ["PCA-Na", "0,18", "6 %"],
    ["Propanediol", "0,16", "5 %"],
    ["Autres", "0,37", "12 %"],
    ["Total", "3,07", "100 %"]
   ],
   "note": "L'eau coûte 0,45 €/kg du fait de sa purification et des contrôles, pas de sa molécule."},
  {"type": "figure", "title": "Où va réellement l'argent",
   "image": "f02-cout-matiere.png",
   "caption": "Une seule matière fait 44 % du coût : c'est là que se joue la négociation.",
   "notes": "Enchaîner sur le coût complet : le flacon coûte 0,60 à 1,20 €, soit 6 à 13 fois la matière."},
  {"type": "table", "title": "Coût complet par unité de 30 mL",
   "headers": ["Poste", "Ordre de grandeur", "Commentaire"],
   "rows": [
    ["Matières", "0,093 €", "3,07 €/kg × 30,3 g"],
    ["Conditionnement", "0,60 à 1,20 €", "Flacon pompe, étiquette"],
    ["Remplissage", "0,15 à 0,40 €", "Selon l'atelier"],
    ["Contrôles", "0,10 à 0,30 €", "Libération du lot"],
    ["Tests de développement", "Amortis", "Sur les premiers lots"]
   ],
   "note": "Conséquence stratégique : optimiser le flacon rapporte plus que remplacer un humectant."},
  {"type": "table", "title": "Plan d'évaluation",
   "headers": ["Volet", "Protocole", "Effectif", "Critère"],
   "rows": [
    ["Capacitance", "0, 1, 4, 8 h", "20 sujets", "+ 15 % à 8 h"],
    ["TEWL", "Mêmes temps", "20 sujets", "± 10 %"],
    ["Sensoriel", "4 descripteurs", "10 panélistes", "Collant ≤ 2/5"],
    ["Conservation", "ISO 11930", "4 souches", "Critère A"],
    ["Stabilité", "12 semaines à 40 °C", "5 cycles + lumière", "Sans dérive"]
   ],
   "note": "Le volet conservation démarre en même temps que la stabilité, sinon le projet perd deux mois."},
  {"type": "section", "num": "05", "title": "Trois cas guidés",
   "subtitle": "Viscosité, pH, conservation",
   "notes": "Les cas sont traités en atelier : temps de réflexion avant la réponse."},
  {"type": "table", "title": "Cas 1 : viscosité de 1 900 à 790 mPa·s en deux semaines",
   "headers": ["Hypothèse", "Test de discrimination", "Résultat observé"],
   "rows": [
    ["Dégradation du polymère", "Échantillon frais", "Viscosité haute"],
    ["Effet des électrolytes", "Témoin sans PCA", "Stable"],
    ["Dispersion incomplète", "Échantillon frais", "Viscosité haute"],
    ["Conclusion", "Polymère classique remplacé par polymère réticulé, PCA réduit à 0,8 %", "Stable"]
   ],
   "note": "Le témoin sans électrolyte est l'expérience décisive : elle coûte une heure et évite trois mois d'errance."},
  {"type": "table", "title": "Cas 2 : pH de 5,50 à 6,10 en trois mois",
   "headers": ["Source", "Contribution", "Correction"],
   "rows": [
    ["Hydrolyse du PCA-Na", "≈ 0,45 unité", "Acide PCA partiel, tampon citrate"],
    ["Libération d'amine du panthénol", "≈ 0,10 unité", "Réduire la dose"],
    ["Résiduel", "Non attribué", "Répéter la mesure"],
    ["Effet sur la conservation", "Système acide affaibli", "Revérifier la zone d'efficacité"]
   ],
   "note": "Une dérive de pH n'est jamais un problème esthétique : elle déplace l'efficacité du conservateur."},
  {"type": "table", "title": "Cas 3 : échec ISO 11930 sur Pseudomonas aeruginosa",
   "headers": ["Formule", "Fraction libre", "Réduction à T14", "Verdict"],
   "rows": [
    ["Témoin sans humectant", "88 %", "3,4 log", "Conforme"],
    ["Formule initiale", "52 %", "2,1 log", "Non conforme"],
    ["Système renforcé", "71 %", "3,2 log", "Conforme"]
   ],
   "note": "Critère A : au moins 3 log sur les bactéries à T14 et T28. La fraction libre explique l'écart."},
  {"type": "bullets", "title": "Passage à l'échelle : ce qui change à 5 kg",
   "bullets": [
    "Le diamètre du récipient passe de 9 à 24 cm : les gradients de cisaillement augmentent.",
    "À vitesse constante, le cisaillement en bout de pale triple ; le polymère peut se dégrader.",
    "Règle appliquée : 80 tr/min pour une pale de 12 cm, soit environ 30 % de plus que l'équivalence théorique.",
    "Le temps d'hydratation passe de 2 à 4–6 heures : le planning doit l'intégrer.",
    "**Trois lots pilotes valident le transfert avant toute production.**"
   ],
   "notes": "Vitesse en bout de pale : v = π D n. Le calcul est repris en atelier."},
  {"type": "end", "title": "À retenir de la partie 03",
   "subtitle": "Le profil qualité décide avant la formule.\nLa somme doit faire 100,000 % et la feuille de pesée suit la sensibilité, pas la masse.\nL'ordre d'incorporation est une contrainte physique.\nLe coût se calcule par unité de vente, pas par kilo de produit.",
   "notes": "Annoncer la partie 04 : mesurer, prouver, diagnostiquer."}
 ]
}
json.dump(d, open(os.path.join(S, "F02-Partie-03-deck.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("P03", len(d["slides"]))
