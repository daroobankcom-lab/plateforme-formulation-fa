#!/usr/bin/env python3
import json, os
S = os.path.dirname(os.path.abspath(__file__)).replace("/outils", "/sources/Formation-02")
FIG = "/home/user/plateforme-formulation-fa/livraisons-scripts-docx/presentations/assets/figures"
PHO = "/home/user/plateforme-formulation-fa/livraisons-scripts-docx/presentations/assets/photos"

d = {
 "formation": "Formation 02 / 31 · Hydratation cutanée et humectants",
 "footer": "Formation 02 · Partie 01 / 04 · Physiologie de l'hydratation cutanée",
 "assets": FIG,
 "assets_photos": PHO,
 "slides": [
  {"type": "cover", "title": "Pourquoi la peau perd son eau",
   "subtitle": "Stratum corneum, gradient hydrique, facteur naturel d'hydratation et mesures",
   "meta": "Partie 01 / 04 · 1 h 15 · Exposé et lecture de données",
   "notes": "Ouvrir en annonçant la règle du programme : une estimation n'est jamais une mesure, une cible n'est jamais une norme."},
  {"type": "photo", "title": "Le sujet d'étude : une barrière de 10 à 20 µm",
   "image": "f01-texture-avant-bras.jpg",
   "caption": "L'hydratation se joue dans les toutes premières couches : quelques micromètres décident du confort et de la mesure.",
   "notes": "Photo d'ouverture. Rappeler que la couche cornée est morte : elle n'a pas de circulation, seulement des échanges passifs."},
  {"type": "section", "num": "01", "title": "Anatomie fonctionnelle de la barrière",
   "subtitle": "Ce que protège réellement la couche cornée",
   "notes": "Ne pas refaire un cours de dermatologie : insérer chaque structure dans une conséquence de formulation."},
  {"type": "bullets", "title": "Trois briques et un mortier",
   "bullets": [
    "**Cornéocytes** : cellules aplaties, enrichies en cornéocytes et en enveloppe cornée, empilées en colonnes.",
    "**Lipides intercellulaires** : céramides, cholestérol et acides gras libres en proportions voisines de 1:1:1.",
    "**Enveloppe cornée** : réseau de protéines réticulées et de lipides liés de façon covalente.",
    "**Organisation lamellaire** : les lipides forment des phases lamellaires empilées, qui constituent le seul chemin continu de diffusion.",
    "**Conséquence** : la barrière est un assemblage, pas une couche ; un défaut lipidique ne se corrige pas avec de l'eau."
   ],
   "notes": "Insister sur le mot « assembler » : cela prépare la formation 04 sur les lipides biologiques."},
  {"type": "table", "title": "Le trajet de l'eau et ses trois résistances",
   "headers": ["Étage", "Résistance au passage de l'eau", "Conséquence pratique"],
   "rows": [
    ["Couche cornée profonde", "Élevée : lipides lamellaires serrés", "Peu d'eau libre, forte rétention"],
    ["Couche cornée superficielle", "Plus faible", "Zone mesurée par la capacitance"],
    ["Interface viable / cornée", "Transition abrupte", "Gradient de 30 % à 70 % d'eau"],
    ["Épiderme viable", "Faible", "Réservoir d'eau constant"],
    ["Derme", "Négligeable", "Source d'eau, non limitante"]
   ],
   "note": "Le gradient est la donnée centrale : la surface est sèche non pas parce que l'eau manque, mais parce que la barrière la retient mal et que l'air l'attire."},
  {"type": "figure", "title": "Ce que mesure réellement chaque appareil",
   "image": "08-tewl.png",
   "caption": "TEWL : un flux, pas une quantité d'eau.",
   "notes": "Figure de la formation 01, réutilisée ici comme point de départ : la perte insensible mesure le débit sortant."},
  {"type": "bullets", "title": "Trois définitions à ne pas confondre",
   "bullets": [
    "**Contenu en eau** : quantité d'eau par unité de masse dans la couche cornée.",
    "**Hydratation mesurée** : signal instrumental corrélé au contenu en eau de surface.",
    "**Sensation d'hydratation** : perception de confort, dépendante du film résiduel et de l'ambiance.",
    "Les trois peuvent diverger : un film d'humectant augmente la mesure sans augmenter le contenu réel.",
    "**Une allégation doit nommer laquelle des trois elle revendique.**"
   ],
   "notes": "C'est la diapositive de vocabulaire la plus importante de la formation. Y revenir à chaque partie."},
  {"type": "section", "num": "02", "title": "Le facteur naturel d'hydratation",
   "subtitle": "Composition, rôle et hiérarchie des composants",
   "notes": "Rappeler que le NMF est un mélange, et que ses composants n'ont pas le même rôle."},
  {"type": "table", "title": "Composition approximative du NMF",
   "headers": ["Famille", "Exemples", "Part indicative", "Rôle principal"],
   "rows": [
    ["Acides aminés libres", "Sérine, glycine, alanine", "≈ 40 %", "Liaison hydrogène, rétention"],
    ["Pyrrolidone carboxylate", "PCA, PCA-Na", "≈ 12 %", "Hygroscopique, osmolyte"],
    ["Urée", "Urée", "≈ 7 %", "Humectant, perturbateur de liaison"],
    ["Sels minéraux", "Na⁺, K⁺, Cl⁻", "≈ 10 %", "Équilibre ionique"],
    ["Sucres et dérivés", "Glucose, tréhalose", "faible", "Protection osmotique"],
    ["Acide lactique et autres", "Lactate", "≈ 5 %", "Hydratation, pH"],
    ["Composés mineurs", "Panthénol, inositol", "traces", "Tampon, réparation"]
   ],
   "note": "Ordres de grandeur issus de la littérature sur la composition du NMF ; ils varient selon la méthode et le site."},
  {"type": "bullets", "title": "Le NMF est un mélange, pas une molécule",
   "bullets": [
    "Les acides aminés libres dérivent de la filaggrine, protéine dégradée dans les couches profondes.",
    "L'urée et le PCA sont hygroscopiques : ils fixent l'eau par des liaisons faibles.",
    "Les sels minéraux sont nécessaires à l'équilibre mais deviennent irritants à forte concentration.",
    "**Conséquence de formulation** : reproduire le NMF avec un seul composant est une approximation, jamais une équivalence.",
    "Un mélange de trois familles donne une courbe d'hydratation plus plate qu'un seul composant à dose égale."
   ],
   "notes": "Anticiper la partie 02 : la banque de molécules existe précisément pour combiner les familles."},
  {"type": "figure", "title": "Positionner les molécules : taille et potentiel de liaison",
   "image": "f02-humectants-positionnement.png",
   "caption": "Masse molaire et nombre de groupes hydroxyles : deux axes, deux comportements.",
   "notes": "Faire lire le graphique : glycérine petite et triol, tréhalose grande et polyol, urée petite et sans OH mais très polaire."},
  {"type": "section", "num": "03", "title": "Lipides et rétention",
   "subtitle": "Pourquoi l'eau seule ne suffit pas",
   "notes": "Charnière vers la formation 04. Ici, seulement le rôle fonctionnel des lipides."},
  {"type": "bullets", "title": "Trois lipides, trois fonctions",
   "bullets": [
    "**Céramides** : majoritaires, ils forment l'essentiel des phases lamellaires et assurent la continuité du film.",
    "**Cholestérol** : module la fluidité et l'épaisseur des lamelles.",
    "**Acides gras libres** : saturés et insaturés à chaîne longue, ils stabilisent l'empilement.",
    "Un déséquilibre de proportion altère l'organisation avant d'altérer la quantité totale.",
    "**Conséquence** : apporter des lipides sans respecter les proportions peut dégrader la barrière plutôt que la réparer."
   ],
   "notes": "Résultat classique de la littérature : les mélanges 1:1:1 restaurent mieux que chaque lipide seul."},
  {"type": "table", "title": "Deux causes de sécheresse, deux réponses",
   "headers": ["Cause dominante", "Signature", "Réponse de formulation", "Réponse inefficace"],
   "rows": [
    ["Défaut de rétention (lipides)", "TEWL élevé", "Lipides structurés, occlusifs légers", "Augmenter l'eau libre"],
    ["Défaut d'humectants (NMF)", "TEWL normal, capacitance basse", "Humectants combinés", "Occlusif lourd"],
    ["Les deux", "TEWL élevé et capacitance basse", "Double réponse", "Un seul levier"],
    ["Cause externe (détergent)", "TEWL élevé réversible", "Formule douce, délai de récupération", "Actif « réparateur » seul"]
   ],
   "note": "Tableau de décision : c'est le coeur du raisonnement de la formation."},
  {"type": "figure", "title": "Hydratation et barrière ne bougent pas ensemble",
   "image": "f02-quatre-signaux.png",
   "caption": "Quatre signaux mesurés sur une même formule : capacitance, TEWL, perception, rachat.",
   "notes": "Faire constater l'écart entre +27 % de capacitance, +3 % de TEWL et 46 % de rachat : ce sont quatre questions différentes."},
  {"type": "section", "num": "04", "title": "Mesurer : les grandeurs et leurs pièges",
   "subtitle": "Ce qu'un chiffre autorise à dire",
   "notes": "Rester au niveau des principes ; la partie 04 détaille les protocoles."},
  {"type": "table", "title": "Grandeur, méthode, interprétation",
   "headers": ["Grandeur", "Méthode usuelle", "Ce qu'elle dit", "Piège principal"],
   "rows": [
    ["Capacitance", "Cornéométrie", "Eau de surface", "Film résiduel, humidité ambiante"],
    ["TEWL", "Tewamètre", "Flux sortant, barrière", "Courants d'air, transpiration"],
    ["Perte après stress", "Lavage, stripping", "Capacité de récupération", "Stress mal calibré"],
    ["Élasticité", "Élastométrie", "Propriétés mécaniques", "Confusion avec la sensation"],
    ["Profil d'eau", "Raman confocal", "Eau en profondeur", "Coût, temps d'acquisition"]
   ],
   "note": "Les conditions de mesure (20–22 °C, 40–60 % HR, acclimatation ≥ 30 min) sont rappelées en partie 04."},
  {"type": "bullets", "title": "Le gradient de 30 % à 70 %",
   "bullets": [
    "La couche cornée profonde contient environ 70 % d'eau, la surface 30 % ou moins.",
    "Ce gradient est la force motrice de la perte insensible en eau.",
    "Un humectant agit sur la rétention locale ; un occlusif agit sur le débit sortant.",
    "Confondre les deux conduit à surestimer l'effet d'une formule et à sous-dimensionner l'autre.",
    "**Une formule complète joue sur les deux termes.**"
   ],
   "notes": "Faire dessiner le gradient au tableau : cela aide à comprendre pourquoi l'eau pure assèche."},
  {"type": "quote", "text": "L'eau n'hydrate pas : elle mouille. Ce qui hydrate, c'est ce qui la retient.",
   "author": "Règle de travail du cours",
   "notes": "Phrase à répéter. Elle prépare toute la partie 02."},
  {"type": "table", "title": "Trois profils de peau, trois leviers",
   "headers": ["Profil", "Constat instrumental", "Priorité", "Formule type"],
   "rows": [
    ["Peau sèche", "Capacitance basse, TEWL élevé", "Lipides + humectants", "Émulsion riche"],
    ["Peau déshydratée", "Capacitance basse, TEWL normal", "Humectants + eau", "Sérum aqueux"],
    ["Peau grasse déshydratée", "Capacitance basse, séborrhée", "Humectants légers", "Gel aqueux"],
    ["Peau réactive", "TEWL élevé, seuil bas", "Lipides + simplicité", "Formule courte"]
   ],
   "note": "Distinguer sécheresse (lipides) et déshydratation (eau) : vocabulaire du marketing et réalité physiologique ne coïncident pas."},
  {"type": "bullets", "title": "Ce que la littérature établit solidement",
   "bullets": [
    "La glycérine topique normalise l'hydratation chez un modèle murin déficient en sébum, alors qu'un mélange lipidique de type sébum est inefficace : l'effet est propre au glycérol.",
    "L'aquaporine 3 est impliquée dans le transport du glycérol et de l'eau ; son absence réduit hydratation, élasticité et fonction barrière.",
    "Ces résultats ne se transposent pas directement à l'humain, mais ils orientent le choix des humectants et justifient les mélanges.",
    "**Ils n'autorisent aucune extrapolation de dose.**"
   ],
   "notes": "Références : Fluhr 2003, Hara et Verkman 2003. Ne pas transformer un modèle murin en preuve clinique."},
  {"type": "figure", "title": "Fraction libre : le lien oublié entre humectants et conservation",
   "image": "f02-fraction-libre.png",
   "caption": "Plus la formule est riche en humectants, plus la fraction libre de conservateur baisse.",
   "notes": "Annonce de la partie 03 : le test de conservation dépend de la formule entière, pas du seul conservateur."},
  {"type": "table", "title": "Vocabulaire de la séance",
   "headers": ["Terme", "Définition opératoire"],
   "rows": [
    ["Couche cornée", "Couche superficielle kératinisée, 10 à 20 µm, siège de la rétention"],
    ["NMF", "Mélange hygroscopique intracellulaire dérivé notamment de la filaggrine"],
    ["TEWL", "Flux d'eau traversant l'épiderme vers l'ambiance"],
    ["Capacitance", "Grandeur diélectrique corrélée à l'eau de surface"],
    ["Humectant", "Substance qui retient l'eau par liaisons faibles"],
    ["Occlusif", "Substance qui réduit le flux sortant en formant un film"]
   ],
   "note": "Ces six termes suffisent pour suivre les quatre parties."},
  {"type": "end", "title": "À retenir de la partie 01",
   "subtitle": "La barrière est un assemblage lipidique et protéique ; l'eau est retenue, pas ajoutée.\nPartie 02 : la banque de molécules, leurs preuves et leurs limites.\nTrois questions à préparer : quelle grandeur mesure quoi, quelle cause produit quel symptôme, quelles preuves existent.",
   "notes": "Clore en annonçant que la partie 02 donne les molécules, la partie 03 le produit, la partie 04 la preuve."}
 ]
}
json.dump(d, open(os.path.join(S, "F02-Partie-01-deck.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("P01", len(d["slides"]))
