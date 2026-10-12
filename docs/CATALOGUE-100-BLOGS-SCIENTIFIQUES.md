# Catalogue Scientifique des 113 Articles de Blog en Persan (Formulation Cosmétique — Iran 2026)

Ce document récapitule l'architecture éditoriale, scientifique et SEO mise en place pour le blog de la plateforme (`data/articles.json`, `/blog` et `/blog/[slug]`), rédigée selon les méthodologies combinées de :
- **`skills/scientific-skills/`** (*K-Dense AI Scientific Agent Skills* — chimie des colloïdes, HLB, rhéologie, galénique, dermatologie clinique, biométrie cutanée) ;
- **`skills/claude-seo/`** (*Claude SEO* — architecture de clusters thématiques E-E-A-T, balisage JSON-LD `BlogPosting`, maillage interne vers les 31 cours vidéo) ;
- **`skills/marketing-skills/`** (*Marketing Skills* — écriture humanisée à la première personne du laboratoire, adaptation au climat iranien, à la dureté de l'eau, aux phototypes locaux et à la réglementation IFDA/ISIRI).

---

## 1. Synthèse Quantitative & Qualitative

| Indicateur | Valeur atteinte | Objectif initial |
| :--- | :--- | :--- |
| **Nombre total d'articles publiés (`data/articles.json`)** | **113 articles** | Au moins 100 articles |
| **Longueur par article (mots en persan)** | **3 861 à 4 327 mots / article** (moyenne : **4 038 mots**) | Minimum 1 500 mots / article |
| **Volume éditorial total** | **456 275 mots** en persan | ~150 000 mots |
| **Images par article** | **1 image de couverture + 3 visuels intégrés dans le corps** (2 photographies de laboratoire + 1 diagramme scientifique SVG RTL sur mesure) | 2 ou 3 images par article |
| **Diagrammes scientifiques SVG générés** | **113 diagrammes RTL** (`public/images/blog/diagrams/diag-<slug>.svg`) | — |
| **Photographies de laboratoire haute résolution** | **14 photographies** (`public/images/blog/` + `public/images/`) | — |
| **Pôles thématiques (Catégories)** | **6 pôles scientifiques** couvrant les 31 cours de la plateforme | — |

---

## 2. Structure Humanisée de Chaque Article (8 Sections de Laboratoire)

Chaque article est rédigé en persan (`fa`) avec le ton authentique d'un formulateur senior travaillant sur paillasse (observations au bécher, erreurs fréquentes en production, comportement rhéologique réel, climat sec de Téhéran/Ispahan vs humidité du Nord/Sud, dureté de l'eau urbaine en Iran) :

1. **Introduction & Retour d'expérience sur paillasse** + **Citation de laboratoire (`quote`)**
2. **Section 1 — Fondements biochimiques, physico-chimiques et mécanisme d'action moléculaire** (fenêtre de pH, profil thermique, cisaillement rotor-stator, HLB / système vecteur)
   - *Visuel 1 (`img`) : Photographie de laboratoire commentée*
3. **Section 2 — Décryptage des matières premières clés (INCI), dosages optimaux et synergies fonctionnelles** (analyse détaillée des 4 actifs/excipients majeurs et pureté COA)
   - *Visuel 2 (`img`) : Diagramme technique SVG RTL sur mesure (`diag-<slug>.svg`) illustrant la fenêtre de procédé et l'architecture INCI*
4. **Section 3 — Formule cadre de référence (Benchmark Master Formula % w/w) et stœchiométrie des phases A, B, C, D**
5. **Section 4 — Protocole opératoire standardisé (SOP) pas-à-pas au laboratoire et transposition industrielle (Scale-up 500 g → 1 000 kg sous vide)**
   - *Visuel 3 (`img`) : Photographie de contrôle texture / stabilité / qualité*
6. **Section 5 — Diagnostic et résolution des problèmes au laboratoire (Troubleshooting : déphasage, pilling, savonnage, oxydation, cristallisation)**
7. **Section 6 — Protocole de contrôle qualité (QC), stabilité accélérée (étuve 45 °C, Freeze-Thaw, centrifugation), microbiologie (ISO 11930 / ISO 17516) et conformité IFDA / ISIRI (Iran)**
8. **Section 7 — Approfondissement scientifique spécialisé par pôle** (cinétique de perméation de Fick & tribologie sensorielle / physique micellaire capillaire / cristallisation des acides gras en cure de savonnerie)
9. **Section 8 — Liste d'audit pré-industrialisation (5 questions critiques du formulateur) & conclusion**

---

## 3. Répartition des 113 Articles par Pôle Scientifique

### Pôle 1 — Pré-formulation & Matières Premières (`پیش‌فرمولاسیون و مواد اولیه` — 25 articles)
- `pre-formulation-galenic-design-brief` — Cahier des charges galénique et méthodologie de pré-formulation
- `humectants-nmf-tewl-iran-dry-climate` — Ingénierie des humectants, NMF et contrôle du TEWL dans le climat sec iranien
- `hyaluronic-acid-multi-molecular-weight-formulation` — Acide hyaluronique multi-poids moléculaires et acide polyglutamique (PGA)
- `lipid-cascade-emollients-esters-spreading` — Cascade lipidique (Lipid Cascade) et vitesse d'étalement des émollients
- `vegetable-oils-oxidation-iodine-value-rancidity` — Chimie des huiles végétales, indice d'iode et prévention du rancissement
- `ceramides-cholesterol-fatty-acids-barrier-ratio` — Céramides NP/AP/EOP, cholestérol et acides gras libres (ratio molaire 3:1:1)
- `vegan-waxes-occlusives-balms-lipsticks` — Cires végétales, agents occlusifs et prévention de la synérèse des baumes
- `rheology-modifiers-gums-polymers-thixotropy` — Rhéologie cosmétique, gommes naturelles, carbomers et thixotropie
- `biomimetic-peptides-hydrolyzed-proteins-skin-hair` — Peptides biomimétiques (Matrixyl, Argireline, GHK-Cu) et protéines hydrolysées
- `chelating-agents-sodium-phytate-edta-hard-water` — Agents chélatants (Sodium Phytate, GLDA vs EDTA) et eau dure
- `solvents-glycols-penetration-enhancers-dermal-delivery` — Solvants, glycols (Propanediol, Pentylene Glycol, DMI) et perméation cutanée
- `ectoin-osmolytes-pollution-uv-stress-protection` — Éctoïne, bétaïne et tréhalose : osmolytes extrêmophiles anti-pollution
- `squalane-hemisqualane-biomimetic-lipids-comparison` — Squalane, hémisqualane et lipides biomimétiques
- `amino-acids-urea-lactate-advanced-hydration` — Acides aminés, urée (stabilisation contre l'ammoniac) et lactate de sodium
- `botanical-extracts-standardization-active-markers-qc` — Standardisation des extraits botaniques et dosage de marqueurs actifs
- `natural-polysaccharides-pullulan-inulin-aloe-film-formers` — Polysaccharides filmogènes (Pullulan, Inuline, Bêta-glucane, Aloe Vera)
- `sensory-modifiers-starches-silica-velvet-matte-finish` — Modificateurs sensoriels, poudres d'amidon, silice et toucher velours mat
- `water-quality-purification-ro-edi-cosmetic-manufacturing` — Qualité de l'eau pharmaceutique/cosmétique (RO, EDI, conductivité, TOC)
- `liposomes-nanocarriers-encapsulation-active-delivery` — Liposomes, niosomes et nanovecteurs phospholipidiques
- `lip-balms-overnight-masks-plumping-peptides-anhydrous-engineering` — Ingénierie des baumes et masques de nuit pour les lèvres
- `reverse-engineering-decoding-inci-lists-benchmark-formulation` — Ingénierie inverse (Reverse Engineering) et décodage des listes INCI
- `iranian-endemic-botanicals-saffron-damask-rose-pomegranate-licorice-formulation` — Actifs botaniques endémiques d'Iran (Safran, Rose de Kashan, Grenade, Réglisse)
- `fragrance-free-vs-unscented-masking-base-odors-allergen-free-perfumery` — Formulation sans parfum (Fragrance-Free vs Unscented) et masquage d'odeurs
- `color-stability-natural-synthetic-colorants-chelating-uv-absorbers` — Stabilité des colorants naturels et synthétiques face aux UV
- `cost-optimization-value-engineering-cosmetic-formulation-iran-market` — Ingénierie de la valeur et optimisation du coût de revient (Cost-Engineering)
- `waterless-cosmetics-solid-serums-cleansing-powders-sustainability-2026` — Cosmétique anhydre (Waterless Beauty 2026) : poudres nettoyantes et sticks

### Pôle 2 — Émulsions & Galénique Avancée (`امولسیون‌ها و گالنیک` — 12 articles)
- `why-cream-separates` — Thermodynamique des émulsions et causes physico-chimiques du déphasage
- `hlb-simply` — Maîtrise du système HLB de Griffin et calcul pratique des émulsifiants
- `oeleogels-anhydrous-serums-balm-to-milk-formulation` — Oléogels, sérums anhydres et baumes nettoyants auto-émulsionnants (Balm-to-Milk)
- `liquid-crystals-lamellar-gel-networks-emulsion-science` — Cristaux liquides lamellaires (phases alpha-gel) et émulsifiants biomimétiques
- `water-in-oil-wo-emulsions-magnesium-sulfate-stability` — Émulsions Eau-dans-Huile (W/O) et stabilisation osmotique au sulfate de magnésium
- `hipe-high-internal-phase-emulsions-light-water-creams` — Émulsions à phase interne élevée (HIPE) et Water-Drop Creams
- `cold-process-emulsions-energy-saving-heat-sensitive-actives` — Émulsions à froid (Cold Process) pour actifs thermosensibles
- `galenic-foams-self-foaming-cleansers-pump-engineering` — Mousses galéniques sans gaz propulseur et mécanique des pompes moussantes
- `silicones-volatile-alkanes-skin-care-sensory-strategies` — Silicones et alcanes volatils biosourcés (Undecane, Tridecane)
- `modified-siloxane-polymers-w-si-emulsions-primers` — Élastomères de silicone et émulsions Eau-dans-Silicone (W/Si)
- `pickering-emulsions-surfactant-free-mineral-particles` — Émulsions de Pickering sans tensioactif stabilisées par particules solides
- `microemulsions-nanoemulsions-transparent-serums-lotions` — Microémulsions et nanoémulsions transparentes (méthode PIT)

### Pôle 3 — Dermocosmétique & Actifs Ciblés (`درموکازمتیک و مواد فعال` — 40 articles)
- `anti-acne-seboregulation-salicylic-zinc-pca-niacinamide` — Formulation anti-acné et séborégulatrice (Acide salicylique, Zinc PCA, Niacinamide)
- `retinoids-hpr-retinaldehyde-bakuchiol-anti-aging-stability` — Rétinoïdes de nouvelle génération (HPR, Rétinaldéhyde, Rétinol, Bakuchiol)
- `hydroxy-acids-aha-bha-pha-pka-free-acid-value` — Acides hydroxylés (AHA, BHA, PHA), équation de Henderson-Hasselbalch et acide libre
- `chemical-peeling-professional-neutralization-safety-formulation` — Peelings chimiques professionnels (15–30 %) et tampons de neutralisation
- `hyperpigmentation-melasma-tyrosinase-inhibitors-iranian-skin` — Dépigmentation, mélasma et inhibiteurs multi-voies de la tyrosinase
- `vitamin-c-ascorbic-acid-derivatives-ferulic-stabilization` — Vitamine C (Acide L-ascorbique, 3-O-Ethyl Ascorbic Acid, SAP, MAP, THD)
- `reactive-sensitive-skin-neurocosmetics-atopic-dermatitis` — Peaux réactives, atopie et neurocosmétique (inhibition TRPV1)
- `cutaneous-inflammation-microcirculation-redness-dark-circles` — Microcirculation cutanée, couperose, cernes vasculaires et poches
- `mineral-sunscreen-spf-uva-zinc-oxide-dispersion-engineering` — Écrans solaires minéraux (ZnO, TiO2), enrobage silane et transparence
- `gentle-facial-cleansers-micellar-waters-cleansing-emulsions` — Nettoyants visage doux, eaux micellaires et laits démaquillants
- `facial-masks-clays-kaolin-bentonite-hydrogel-active-masks` — Masques d'argile (Kaolin, Bentonite), contrôle microbien et hydrogels
- `balancing-toners-astringents-hydrolats-microbiome-lotions` — Toniques équilibrants, hydrolats et essences prébiotiques
- `azelaic-acid-potassium-azeloyl-diglycinate-formulation` — Acide azélaïque micronisé (10–15 %) et Potassium Azeloyl Diglycinate (PAD)
- `tranexamic-acid-kojic-acid-dipalmitate-synergy-brightening` — Synergie Acide tranexamique, Acide kojique et Dipalmitate kojique
- `biphasic-makeup-removers-shake-well-lotions-interface-control` — Démaquillants biphasiques : équation de Stokes et séparation nette
- `pdrn-exosomes-regenerative-skincare-formulation-2026` — PDRN (Polydésoxyribonucléotide) et exosomes biomimétiques (tendances 2026)
- `skin-microbiome-prebiotics-postbiotics-lactobacillus-ferment` — Microbiome cutané : prébiotiques, postbiotiques et lysats fermentaires
- `hybrid-chemical-sunscreens-next-gen-uv-filters-photostability` — Filtres UV organiques nouvelle génération (Tinosorb S/M, Uvinul A Plus/T 150)
- `tinted-sunscreens-iron-oxides-visible-light-hev-melasma` — Écrans solaires teintés aux oxydes de fer contre la lumière bleue (HEV)
- `enzymatic-exfoliants-papain-bromelain-bacillus-ferment-stabilization` — Exfoliants enzymatiques (Papaïne, Bromélaïne, ferment de Bacillus)
- `post-laser-microneedling-cica-repair-balm-formulation` — Baumes réparateurs Cica post-laser et post-microneedling
- `eye-contour-gels-creams-peptide-retinal-ophthalmological-safety` — Formulation contour des yeux, osmolarité lacrymale et absence d'œdème
- `glutathione-ferulic-resveratrol-antioxidant-network-formulation` — Réseau antioxydant (Glutathion réduit, Acide férulique, Resvératrol)
- `spilanthol-biomimetic-neuropeptides-expression-lines-formulation` — Spilanthol (Acmella oleracea) et neuropeptides myorelaxants (Botox-like)
- `sponge-spicules-hydrolyzed-sponge-liquid-microneedling-formulation` — Spicules d'éponge hydrolysés (Liquid Microneedling)
- `body-care-keratosis-pilaris-urea-lactic-salicylic-lotions` — Soins corps kératolytiques (Kératose pilaire, Urée 10 %, Acide lactique)
- `deodorants-antiperspirants-triethyl-citrate-zinc-ricinoleate-microbiome` — Déodorants sans sels d'aluminium (Triethyl Citrate, Zinc Ricinoleate)
- `intimate-hygiene-gels-lactic-acid-prebiotics-mucosal-mildness` — Gels d'hygiène intime au pH physiologique (3.8–4.5) et prébiotiques
- `baby-skincare-formulation-vernix-caseosa-biomimicry-toxicology` — Pédiatrie : soins bébé biomimétiques du Vernix Caseosa
- `aftershave-balms-ingrown-hair-pseudofolliculitis-barbae-formulation` — Baumes après-rasage et prévention des poils incarnés
- `hand-foot-crack-repair-creams-high-urea-allantoin-lanolin-alternatives` — Crèmes réparatrices mains et crevasses talons (Urée 15–25 %)
- `chrono-cosmetics-circadian-rhythm-night-recovery-formulation` — Chronocosmétique et rythme circadien cutané (gènes CLOCK/BMAL1)
- `acne-spot-treatments-hydrocolloid-patches-sulfur-salicylic-gels` — Soins ciblés anti-imperfections (Soufre colloïdal, BHA, Niacinamide)
- `stretch-marks-striae-body-firming-centella-peptides-oils` — Prévention et soin des vergetures (Striae Distensae)
- `nad-boosters-longevity-cellular-senescence-skincare-formulation` — Boosters de NAD+ et sénolytiques cutanés (Longévité cellulaire 2026)
- `after-sun-cooling-hydrogels-thermal-burn-erythema-relief` — Hydrogels après-soleil, agonistes TRPM8 et transfert thermique
- `neck-decollete-firming-creams-gravity-tech-neck-formulation` — Crèmes raffermissantes cou et décolleté (Tech-Neck)
- `intimate-brightening-body-hyperpigmentation-aha-pha-tranexamic-formulation` — Soins éclaircissants zones sensibles et plis corporels (PHA, Tranexamique)
- `post-acne-erythema-pie-vs-pih-azelaic-tranexamic-centella-formulation` — Traitement combiné érythème post-acnéique (PIE) et hyperpigmentation (PIH)

### Pôle 4 — Sciences Capillaires & Tensioactifs (`علوم مو و سورفکتانت‌ها` — 16 articles)
- `hair-fiber-biology-cuticle-cortex-isoelectric-point-18-mea` — Biologie de la fibre capillaire, point isoélectrique (pH 3.67) et couche 18-MEA
- `sulfate-free-shampoo-formulation-viscosity-salt-curve-foam` — Shampoings sans sulfate : rhéologie, courbe de sel et mousse dense
- `cationic-conditioners-btms-behentrimonium-esterquats-detangling` — Après-shampoings et masques cationiques (BTMS, Behentrimonium, Esterquats)
- `hair-performance-evaluation-tress-testing-combing-force-gloss` — Métrologie sur mèches de cheveux (force de peignage, brillance, casse)
- `anti-hair-loss-scalp-serums-caffeine-peptides-rosemary-minoxidil-alternatives` — Sérums antichute (Caféine, Capixyl, Procapil, Redensyl, Romarin, Saw Palmetto)
- `anti-dandruff-seborrheic-dermatitis-shampoo-piroctone-climbazole-salicylic` — Shampoings antipelliculaires et dermite séborrhéique (Piroctone Olamine)
- `bond-building-hair-repair-plex-technology-maleic-itaconic-acids` — Technologie Plex et reconstructeurs de ponts disulfures et ioniques
- `leave-in-conditioners-lamellar-water-heat-protectant-sprays` — Sprays sans rinçage, eaux lamellaires (Lamellar Water) et thermoprotecteurs
- `curl-defining-creams-gels-wavy-curly-hair-humidity-shield` — Crèmes et gels définisseurs de boucles et bouclier anti-humidité
- `purple-toning-shampoo-masks-color-theory-acid-violet-43` — Shampoings et masques violets déjaunisseurs (Acid Violet 43)
- `scalp-exfoliation-scrubs-aha-bha-prebiotic-serums-skinification` — Skinification du cuir chevelu : sérums exfoliants AHA/BHA et prébiotiques
- `dry-shampoo-powder-mists-starch-sebum-absorption-formulation` — Shampoings secs sans aérosol et poudres absorbantes de sébum
- `hair-oils-serums-botanical-silicone-alternatives-split-ends` — Huiles et élixirs capillaires sans silicone lourd (Brocoli, Crambe, Hémisqualane)
- `solid-shampoo-bars-syndet-sci-scs-pressing-formulation` — Shampoings solides Syndet (SCI, SCS, SLSA) à pH acide
- `hard-water-chelators-shampoo-soap-scum-iran-water-chemistry` — Shampoings anti-eau dure adaptés à la minéralité de l'eau en Iran
- `silicones-in-haircare-amodimethicone-dimethiconol-water-soluble-myth-vs-science` — Chimie de l'Amodiméthicone (monocouche auto-limitante sans build-up)

### Pôle 5 — Savonnerie & Chimie Alcaline (`صابون‌سازی و شیمی قلیایی` — 8 articles)
- `saponification-chemistry-sap-value-naoh-koh-stoichiometry` — Chimie de la saponification, indices SAP (NaOH/KOH), iode et INS
- `cold-process-soap-making-trace-control-superfat-curing-science` — Savonnerie à froid (Cold Process), contrôle de la trace, surgraissage et cure
- `hot-process-soap-gel-phase-fluid-hp-transparent-glycerin-soap` — Savonnerie à chaud (Hot Process), Fluid HP et savons glycérinés transparents
- `essential-oils-fragrance-anchoring-alkaline-soap-ifra-stability` — Parfumer le savon alcalin : point d'éclair, accélération de trace et IFRA
- `liquid-soap-making-potassium-hydroxide-koh-castile-clarity` — Savon liquide au KOH : neutralisation, transparence cristalline et épaississement
- `soap-defects-troubleshooting-soda-ash-dos-rancidity-glycerin-rivers` — Diagnostic des 15 défauts en savonnerie (Soda Ash, DOS, rivières de glycérine)
- `herbal-medicinal-soaps-turmeric-charcoal-sulfur-goat-milk-formulation` — Savons botaniques et dermatologiques (Curcuma, Charbon, Soufre, Lait de chèvre glacé)
- `shaving-soaps-creams-stearic-acid-dual-lye-koh-naoh-foam-cushion` — Savons et crèmes à raser à double alcali (KOH + NaOH) riches en acide stéarique

### Pôle 6 — Contrôle Qualité, Biométrie & Réglementation (`کنترل کیفیت و ارزیابی بالینی` — 12 articles)
- `choosing-preservatives` — Ingénierie des systèmes conservateurs selon le pH, le partage huile/eau et la galénique
- `clinical-evaluation-human-skin-corneometry-tewl-cutometer-claims` — Biométrie cutanée clinique (Corneometer, Tewameter, Cutometer, Mexameter)
- `accelerated-stability-testing-freeze-thaw-centrifuge-arrhenius-shelf-life` — Protocoles de stabilité accélérée, loi d'Arrhenius et cycles Freeze-Thaw
- `microbiological-challenge-test-iso-11930-preservative-efficacy` — Challenge Test microbiologique (ISO 11930) et dénombrement (ISO 17516)
- `hurdle-technology-self-preserving-cosmetics-water-activity` — Technologie des barrières multiples (Hurdle Technology) et auto-conservation
- `cosmetic-packaging-compatibility-airless-plastics-leaching-sorption` — Compatibilité contenant-contenu (PP, PE, PET, verre ambré, pompes Airless)
- `scale-up-cosmetic-manufacturing-beaker-to-1000kg-vacuum-homogenizer` — Transposition industrielle (Scale-up) du bécher de 500 g au mélangeur sous vide de 1 000 kg
- `iso-22716-gmp-bpl-documentation-traceability-cosmetic-lab` — Norme ISO 22716 (BPF/GMP cosmétiques), BPL et traçabilité des lots
- `iran-ifda-isiri-cosmetic-regulations-pif-safety-assessment` — Réglementation iranienne IFDA (TTAC), normes ISIRI et Dossier d'Information Produit (PIF)
- `rheology-brookfield-viscometry-yield-stress-thixotropic-loop-qc` — Viscosimétrie Brookfield (mobiles RV/LV, Helipath T-bar) et contrôle qualité rhéologique
- `sensory-evaluation-panel-Quantitative-Descriptive-Analysis-QDA-cosmetics` — Analyse descriptive quantitative (QDA) et panels sensoriels sur diagramme radar
- `complete-cosmetic-brand-launch-roadmap-iran-r-and-d-to-market` — Feuille de route complète pour lancer une marque dermocosmétique en Iran (de la R&D au marché)
