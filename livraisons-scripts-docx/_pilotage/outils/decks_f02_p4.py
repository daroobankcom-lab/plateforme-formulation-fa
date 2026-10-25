#!/usr/bin/env python3
import json, os
S = os.path.dirname(os.path.abspath(__file__)).replace("/outils", "/sources/Formation-02")
FIG = "/home/user/plateforme-formulation-fa/livraisons-scripts-docx/presentations/assets/figures"
PHO = "/home/user/plateforme-formulation-fa/livraisons-scripts-docx/presentations/assets/photos"

d = {
 "formation": "Formation 02 / 31 · Hydratation cutanée et humectants",
 "footer": "Formation 02 · Partie 04 / 04 · Performance et dépannage",
 "assets": FIG, "assets_photos": PHO,
 "slides": [
  {"type": "cover", "title": "Mesurer la performance, réparer les dérives",
   "subtitle": "Protocoles, statistiques utiles, arbre de diagnostic et communication des résultats",
   "meta": "Partie 04 / 04 · 1 h 15 · Étude de cas et atelier de diagnostic",
   "notes": "Annoncer les trois scènes : l'effet qui disparaît, l'odeur à six semaines, l'allégation contestée."},
  {"type": "photo", "title": "La mesure est un protocole, pas un appareil",
   "image": "f02-mesure-corneometrie.jpg",
   "caption": "Température, humidité, acclimatation, opérateur : quatre conditions qui décident du résultat.",
   "notes": "Insister : l'appareil coûte cher, le protocole ne coûte rien et compte davantage."},
  {"type": "section", "num": "01", "title": "Trois niveaux de preuve",
   "subtitle": "Instrumental, sensoriel, perceptuel",
   "notes": "Ces trois niveaux ne se remplacent pas."},
  {"type": "table", "title": "Ce que chaque niveau autorise à écrire",
   "headers": ["Niveau", "Objet", "Méthode", "Formulation autorisée"],
   "rows": [
    ["Instrumental", "Grandeur physique", "Cornéométrie, TEWL", "« augmente la capacitance de X % »"],
    ["Sensoriel", "Perception entraînée", "Panel descriptif", "« moins collant que la référence »"],
    ["Perceptuel", "Satisfaction", "Étude consommateurs", "« 78 % des utilisatrices… »"],
    ["Croisé", "Cohérence", "Deux méthodes", "« hydratation mesurée et perçue »"]
   ],
   "note": "Une phrase d'allégation doit correspondre au niveau de preuve disponible, jamais au niveau supérieur."},
  {"type": "bullets", "title": "La règle du témoin",
   "bullets": [
    "Sans témoin, une mesure d'efficacité est une observation.",
    "Le témoin peut être l'état avant application, une zone non traitée, un placebo ou un produit de référence.",
    "Chaque choix de témoin répond à une question différente : effet, supériorité, équivalence.",
    "**Écrire la question avant de choisir le témoin évite 80 % des protocoles inutiles.**"
   ],
   "notes": "Faire proposer au public le témoin adapté à trois allégations différentes."},
  {"type": "section", "num": "02", "title": "Protocole et statistiques utiles",
   "subtitle": "Onze rubriques et quatre notions",
   "notes": "Rester opérationnel : pas de cours de statistiques."},
  {"type": "table", "title": "Onze rubriques d'un protocole exploitable",
   "headers": ["Rubrique", "Contenu", "Erreur fréquente"],
   "rows": [
    ["Objectif", "Question précise", "Trop large"],
    ["Hypothèse", "Sens attendu", "Absente"],
    ["Plan", "Apparié, parallèle, croisé", "Non justifié"],
    ["Population", "Critères d'inclusion", "Non définie"],
    ["Effectif", "Calcul de puissance", "« 20 par habitude »"],
    ["Produits", "Test et témoin", "Témoin mal choisi"],
    ["Sites", "Zone, côté, randomisation", "Non contrôlé"],
    ["Conditions", "Température, humidité", "Non enregistrées"],
    ["Mesures", "Appareils, opérateurs", "Opérateur variable"],
    ["Analyse", "Test, seuil, écarts", "Choisi après les données"],
    ["Écart", "Définition, traitement", "Non défini"]
   ],
   "note": "La rubrique la plus souvent absente est la dernière : la définition de ce qui constitue un écart."},
  {"type": "table", "title": "Quatre notions suffisent",
   "headers": ["Notion", "Ce qu'elle dit", "Ce qu'elle ne dit pas"],
   "rows": [
    ["p", "Compatibilité avec l'hypothèse nulle", "La taille de l'effet"],
    ["Taille d'effet", "Amplitude du changement", "La pertinence clinique"],
    ["Intervalle de confiance", "Précision de l'estimation", "La validité externe"],
    ["Puissance", "Chance de détecter un effet", "La représentativité"]
   ],
   "note": "Un résultat sans intervalle de confiance n'est pas présentable à un client averti."},
  {"type": "bullets", "title": "Pourquoi le plan apparié change tout",
   "bullets": [
    "La variabilité entre sujets domine largement la variabilité instrumentale.",
    "Comparer chaque sujet à lui-même supprime cette source de bruit.",
    "À effectif égal, un plan apparié détecte des effets deux à trois fois plus petits.",
    "La randomisation du côté traité est indispensable : le visage n'est pas symétrique.",
    "**Un résultat non significatif en plan parallèle ne prouve pas l'absence d'effet.**"
   ],
   "notes": "Cas des deux équipes, développé à l'oral : même produit, deux plans, deux conclusions."},
  {"type": "section", "num": "03", "title": "L'arbre de diagnostic",
   "subtitle": "Six étapes, un ordre non négociable",
   "notes": "Sauter l'étape 1 est la cause la plus fréquente de diagnostic faux."},
  {"type": "figure", "title": "Les six étapes du diagnostic",
   "image": "f02-arbre-diagnostic.png",
   "caption": "Décrire, reproduire, comparer les lots, substituer, isoler, revenir à l'usage — puis verrouiller.",
   "notes": "Faire dérouler l'arbre sur un cas simple proposé par le public."},
  {"type": "table", "title": "Ce que révèle la comparaison des lots",
   "headers": ["Observation", "Interprétation probable", "Première action"],
   "rows": [
    ["Un lot sur dix affecté", "Exécution ou matière", "Vérifier les paramètres du lot"],
    ["Tous les lots récents", "Formule ou matière", "Comparer les certificats"],
    ["Tous les lots depuis toujours", "Formule", "Revoir la conception"],
    ["Lots anciens puis arrêt", "Usage ou stockage", "Enquête terrain"]
   ],
   "note": "Cette étape coûte quelques heures et élimine la moitié des hypothèses."},
  {"type": "table", "title": "Douze pannes et leur première question",
   "headers": ["Symptôme", "Cause probable", "Test décisif"],
   "rows": [
    ["Séparation", "Déséquilibre interfacial", "Test à 40 °C"],
    ["Dérive de pH", "Hydrolyse, CO₂, contamination", "Cinétique de la dérive"],
    ["Chute de viscosité", "Électrolyte, cisaillement", "Témoin sans électrolyte"],
    ["Odeur aigre", "Oxydation ou contamination", "Dénombrement + substitution"],
    ["Jaunissement", "Oxydation, lumière, ions", "Flacon protégé vs exposé"],
    ["Précipitation", "Solubilité, froid", "Cycle thermique"],
    ["Échec microbiologique", "Fraction libre, pH", "Test en emballage final"],
    ["Mousse", "Tensioactif, polymère", "Test d'usage"],
    ["Sédimentation", "Taille, densité", "Microscopie"],
    ["Colmatage de filtre", "Particules", "Analyse du résidu"],
    ["Pompe bloquée", "Gel, clapet", "Démontage, essai"],
    ["Teinte variable", "Matière colorée, thermique", "Spectrophotométrie"]
   ],
   "note": "Chaque ligne renvoie à un test qui coûte moins d'une journée : commencer par là."},
  {"type": "section", "num": "04", "title": "Trois cas guidés",
   "subtitle": "L'effet qui disparaît, l'odeur à six semaines, l'allégation contestée",
   "notes": "Traiter en trois groupes, restitution en trois minutes chacun."},
  {"type": "table", "title": "Cas 1 : + 32 % puis + 8 % — que s'est-il passé ?",
   "headers": ["Facteur", "Étude 1", "Étude 2", "Effet"],
   "rows": [
    ["Effectif", "12", "20", "Puissance"],
    ["Humidité relative", "18 %", "55 %", "Signal"],
    ["Opérateur", "A", "B", "Variabilité"],
    ["Saison", "Janvier", "Juin", "Confusion"]
   ],
   "note": "Leçon : un résultat d'hydratation sans humidité relative enregistrée n'est pas interprétable."},
  {"type": "table", "title": "Cas 2 : odeur à six semaines, pH stable",
   "headers": ["Preuve", "Résultat", "Conclusion"],
   "rows": [
    ["Dénombrement", "Conforme", "Pas une contamination"],
    ["pH", "Stable", "Pas une hydrolyse alcaline"],
    ["Substitution de matière", "Odeur disparaît", "Matière en cause"],
    ["Volatils", "Acides courts", "Dégradation de matière"]
   ],
   "note": "Leçon : un certificat d'analyse est un état à réception, pas une garantie dans le temps."},
  {"type": "table", "title": "Cas 3 : allégation 24 h contestée",
   "headers": ["Défaut", "Conséquence", "Correction"],
   "rows": [
    ["Pas de témoin", "Effet non attribuable", "Placebo sans actif"],
    ["n = 6", "Non concluant", "Calcul de puissance"],
    ["Pas d'intervalle", "Amplitude inconnue", "IC 95 %"],
    ["Mesure unique", "Pas de cinétique", "0, 1, 4, 8, 24 h"]
   ],
   "note": "Avec un écart-type de 18 et 6 sujets, l'erreur standard vaut 7,3 : un effet de 4 est indiscernable du bruit."},
  {"type": "section", "num": "05", "title": "Documenter et communiquer",
   "subtitle": "Six champs, quatre règles",
   "notes": "La qualité de la documentation décide de la solidité de l'allégation."},
  {"type": "table", "title": "Six champs pour documenter un écart",
   "headers": ["Champ", "Question", "Erreur à éviter"],
   "rows": [
    ["Description", "Que voit-on ?", "Mélanger fait et interprétation"],
    ["Conditions", "Quand, où, à quelle température ?", "Champ vide"],
    ["Portée", "Quels lots, combien d'unités ?", "Sous-estimation"],
    ["Impact", "Sécurité, efficacité, conformité ?", "Non évalué"],
    ["Cause", "Prouvée ou supposée ?", "Confusion"],
    ["Action", "Qui, quoi, quand ?", "Sans échéance"]
   ],
   "note": "La distinction entre cause prouvée et supposée est le point le plus souvent négligé."},
  {"type": "table", "title": "Quatre règles de communication",
   "headers": ["Règle", "Formulation correcte", "Formulation fautive"],
   "rows": [
    ["Portée", "« dans les conditions de l'essai »", "« prouvé »"],
    ["Taille", "« + 18 % en moyenne »", "« efficace »"],
    ["Nature", "« capacitance mesurée »", "« peau hydratée »"],
    ["Durée", "« jusqu'à 8 heures »", "« 24 heures »"]
   ],
   "note": "Ces quatre règles suffisent à rendre un dossier défendable en réunion commerciale comme en audit."},
  {"type": "quote", "text": "Ce qui n'est pas mesuré ne peut pas être revendiqué ; ce qui n'a pas de témoin ne peut pas être défendu.",
   "author": "Règle de preuve du programme", "notes": "Phrase à laisser affichée pendant l'atelier final."},
  {"type": "bullets", "title": "Atelier final : le dossier à deux erreurs",
   "bullets": [
    "Le dossier fourni contient une formule, trois lots, des mesures et une allégation envisagée.",
    "Deux erreurs y sont volontairement présentes : une allégation qui dépasse les données et un défaut de traçabilité.",
    "En 40 minutes, produire quatre livrables : analyse de l'essai, hypothèse de défaut, reformulation de l'allégation, trois actions de verrouillage.",
    "**Restitution en 5 minutes et 3 diapositives : constat, preuve, décision.**"
   ],
   "notes": "L'évaluation porte sur la rigueur, pas sur le style."},
  {"type": "end", "title": "Fin de la Formation 02",
   "subtitle": "Quatre parties : physiologie, molécules, produit, preuve.\nUn fil : la rétention de l'eau se mesure, se prouve et se documente.\nFormation suivante : émollients, esters et cascade d'étalement.",
   "notes": "Clore en rappelant les trois phrases de la partie 04 et en annonçant la formation 03."}
 ]
}
json.dump(d, open(os.path.join(S, "F02-Partie-04-deck.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("P04", len(d["slides"]))
