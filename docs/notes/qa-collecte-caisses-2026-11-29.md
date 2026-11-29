# Collecte QA : caisses sociales (S1 à S4), 29 novembre 2026

Note de collecte pour la sonde de reconstruction (`docs/notes/qa-sources-manquantes.md`, S1 à S4 ;
choix C7 à C10 de `docs/notes/qa-choix-pour-le-comptable-national.md`). Aucune série du cache ni
aucun registre n'a été modifié. Chemins des fichiers : entrepôt `~/projets/tunisia-data`
(abrégé `td/`), fichiers bruts non versionnés.

Montants en **millions de dinars courants (MD)** sauf mention. « p. N » = page imprimée.

## Synthèse

| N° | État | En une ligne |
|---|---|---|
| S1 | **introuvable** pour 2021-2023 | La caisse ne publie rien après l'exercice 2020. Le seul total mesuré reste les « recettes techniques » du ministère des Finances, sans ventilation. Aucune base pour remplacer l'hypothèse C8. |
| S2 | **partiel** | Prestations par régime trouvées pour 2019 et 2020 (pensions, capital-décès, prestations familiales). Ventilation par branche des charges techniques trouvée pour 2018-2020, plus le total des charges techniques 2021 (dérivé). Cotisations par régime 2019-2023 et prestations 2022-2023 introuvables. |
| S3 | **partiel** | Indemnités de maladie et de couches de la CNAM trouvées pour 2008-2021. Prestations en espèces AT-MP et années 2022-2023 non trouvées. |
| S4 | **partiel** (déjà en cache, non câblé) | Crédits affectés du programme Amen social 2021-2023 déjà dans `mas-amen-social-2023-credits-bruts`. Ce sont des crédits, pas des réalisations. Rien de neuf sur 2015-2020. |

## S1. CNRPS : cotisations seules et prestations seules, 2021-2023

### Ce qui est trouvé

Seulement des totaux et des variations sans ventilation par nature. Ils ne remplacent pas l'hypothèse C8.

| Année | Grandeur (libellé imprimé) | Valeur | Unité d'origine | Statut | Source |
|---|---|---:|---|---|---|
| 2021 | « إيرادات فنية » (recettes techniques) | 5 807,8 | MD | réalisé (« منجز ») | rapport sur les entreprises publiques (EP), LF 2025, tableau des caisses (suite), p. 44 ; même valeur, sans mention, LF 2024, tableau 28, p. 67 |
| 2022 | idem | 6 197,6 | MD | réalisé (LF 2025, p. 44) ; 6 218,0 provisoire (« وقتي ») dans la LF 2024, p. 67 | EP LF 2025 et LF 2024 |
| 2023 | idem | 6 666,4 | MD | provisoire (« وقتي ») | EP LF 2025, p. 44 |
| 2021 | total des charges d'exploitation | 6 827,0 | MD | réalisé (LF 2025, p. 44) ; 6 843,7 sans mention dans la LF 2024, p. 67 | idem |
| 2022 | idem | 7 017,4 | MD | réalisé (LF 2025) ; 7 036,7 provisoire (LF 2024) | idem |
| 2023 | idem | 7 734,5 | MD | provisoire | EP LF 2025, p. 44 |
| 2021-2023 | charges de personnel | 59,9 / 60,1 / 78,7 | MD | réalisé / réalisé / provisoire | EP LF 2025, p. 44 |
| 2021 | « تكلفة أنظمة التقاعد » (coût des régimes de retraite) : **hausse** prévue | +471 | MD | **prévision** (édition LF 2023, rédigée en 2022) | EP LF 2023 (`td/data/raw/caisses/minfin/rapport_ep_2023.pdf`), p. 80 |
| 2022 | Motif qualitatif : hausse des recettes « بعنوان التعديل الآلي للجرايات وخاصة المحمولة على كاهل المؤسسات المشغلة » (péréquation des pensions, surtout la part des employeurs) | aucun montant | — | prévision | EP LF 2024 (`rapport_ep_LF2024.pdf`), p. 69 |

Lecture : la prose des éditions LF 2023, LF 2024 et LF 2025 (p. 80-81, p. 69, p. 47) explique les
résultats nets par la CSS, l'aide de l'État et les « recettes des régimes sociaux » prises comme un
bloc. Elle ne donne jamais les cotisations salariales, patronales ou la péréquation en niveau.

### Recherches faites (pour l'absence)

1. **Entrepôt** : `td/sources/cnrps-publications.md`, `cnrps-etats-financiers.md`,
   `minfin-ep-cnrps-finances.md`, `mas-rap-pap-cnrps.md`, `minfin-transferts-cnrps.md`,
   `lf-tableau-a-caisses.md`, les trois `cour-des-comptes-*offices-finance-caisses.csv` (seul 2018
   et antérieur), `td/data/raw/caisses/cnrps/` : les rapports d'activité s'arrêtent à `ra_2020.pdf`,
   les états financiers à `bilan2018.pdf` (`bilan2019.pdf` tronqué).
2. **`rapport_ada_2019` à `rapport_ada_2025.pdf`** (`td/data/raw/caisses/cnrps/`) : 10 à 12
   pages. Pages 1 à 3 de l'édition 2025 lues à l'image : titre « تقرير نشاط الصندوق الوطني
   للتقاعد والحيطة الاجتماعية في مجال تكريس الحق في النفاذ إلى المعلومة لسنة 2025 » (rapport
   d'activité de la caisse en matière d'accès à l'information, loi organique n° 22 de 2016). Pas
   de comptes dans ces pages. Les éditions 2019-2022 ont une couche texte illisible et n'ont pas
   été vues à l'image. **Ils
   n'ont pas de ligne dans `td/sources/cnrps-urls.csv` ni dans `manifeste.csv`** (seuls 2013-2015
   y sont) : lacune de catalogue à combler dans l'entrepôt.
3. **Wayback CDX** (29/11/2026), `www.cnrps.nat.tn/upload/*`, filtre PDF : derniers rapports
   `ra_2020.pdf` (capture 2022-07-09) et `bilan2019.pdf` ; aucun `ra_2021`, `bilan2020`,
   `bilan2021` ni au-delà.
4. **Site de la caisse en direct** (29/11/2026) : `http://www.cnrps.nat.tn/upload/acces_docs/Rapports/`
   + `ra_2021.pdf`, `bilan2021.pdf`, `ra_2022.pdf`, `bilan2022.pdf`, `ra_2023.pdf`, `bilan2023.pdf`
   → aucune réponse (code 000 pour les six). La fiche `cnss-donnees-statistiques.md` notait déjà que le site
   bloque les requêtes (404 sur `/fr/statistiques`, 18/09/2026).
5. **Prose des rapports EP** LF 2023 (p. 78-82), LF 2024 (p. 69-72), LF 2025 (p. 45-48) : lue en
   couche texte après normalisation NFKC (voir ci-dessus).
6. **MAS, RAP 2021** (fr) : le texte (p. 38) donne les crédits d'intervention du programme 2
   (péréquation des pensions 155 500 « MD », en fait milliers de dinars), pas les comptes de la
   caisse. RAP 2022 et 2023 (arabe) : seules les pages de ratios ont été lues (fiche
   `mas-rap-pap-cnrps.md`), pas de nouvelle lecture.
7. **`jort_cache.db`** : notices de 2020 et après dont le titre cite la CNRPS ou la CNSS avec
   « états financiers », « القوائم المالية », « comptes » ou « budget » : deux résultats, sans
   rapport (décret n° 2021-153, arrêté du 24 mars 2022). Requête sur les titres seuls, le
   29/11/2026 (index à jour au 2026-10-29) : aucune notice trouvée, ce qui ne prouve pas
   l'absence.
8. **Recherche web** (deux requêtes, arabe et français) : seulement des résultats marocains ou
   de presse.

**Conclusion** : pas de ventilation 2021-2023 dans les sources atteintes. Ce n'est pas une
preuve d'absence : les rapports d'activité 2021-2023 de la caisse existent peut-être sans être en
ligne. Prochaine voie : une demande d'accès à l'information à la CNRPS (loi organique 2016-22 :
la caisse publie ses rapports ADA, elle a donc un correspondant).

### Ce qui reste ambigu

- **Péréquation** (« التعديل الآلي للجرايات ») : à garder en colonne propre. La part des
  « affiliés » est à la charge du bénéficiaire de la pension (art. 37 de la loi n° 85-12, cité
  d'après le précis). La part employeur sur 36 mois est payée en une fois en 2016. Les deux
  peuvent relever de D.61 (cotisations effectives, y compris celles des retraités) en SCN 2008 :
  c'est au comptable national de trancher (C8). La part 2020 de 78,5 % exclut la péréquation.
- **Recettes techniques MinFin et recettes du régime** : écart de +138 à +197 MD en 2016-2020
  (fiche `minfin-ep-cnrps-finances.md`), non décomposé.

## S2. CNSS : cotisations seules et prestations seules par régime, 2019-2023

### Trouvé 1 : charges techniques ventilées par branche, 2018-2020

Source : CNSS, « La CNSS en chiffres », planche « Évolution des dépenses de prestations
servies » (barres empilées, MD), millésime 2020
(`td/data/raw/caisses/cnss/2020/12_Évolution_des_dépenses_des_régimes_de_sécurité_s.pdf`,
URL `https://www.cnss.tn/fr/c/document_library/get_file?uuid=06bdd6d0-dcdf-47b9-8873-3fdaf06f40a6&groupId=10156`).
Millésime 2019 : `2018/Tab9-fr.pdf`, mêmes valeurs pour 2018-2019. Valeurs lues en couche texte.
Le rattachement de chaque segment à sa branche s'est fait **à l'image**, par la couleur de la
légende (orange : pensions ; jaune : actions sociales ; vert : assurances sociales, prestations en
espèces ; rose : prestations familiales ; gris : protection sociale des travailleurs ; bleu : AT-MP,
absent après 2007).

| Année | Pensions | Assurances sociales (espèces) | Prestations familiales | Actions sociales | Protection sociale des travailleurs | Total imprimé | Somme |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2018 | 3 226,4 | 72,6 | 78,7 | 31,6 | 2,6 | 3 411,9 | 3 411,9 |
| 2019 | 3 635,6 | 76,2 | 78,5 | 18,2 | 2,8 | 3 811,3 | 3 811,3 |
| 2020 | 4 013,6 | 73,8 | 72,5 | 22,1 | 1,9 | 4 184,0 | 4 183,9 |

Unité d'origine : MD. Statut : réalisé (« Bilan »). Le total est égal aux charges techniques des
états financiers 2018 (3 411 951 mD) et du récapitulatif du budget 2022, colonne « Bilan 2020 »
(4 184 018 mD, `2020/03_Budget.pdf`).

### Trouvé 2 : prestations par régime, 2019 et 2020

Sources : planches « Les pensions », « Prestations en espèces des assurances sociales (indemnité
de décès et capital décès) » et « Prestations familiales ». Pour 2019 (millésime 2018/2019,
`2018/Tab12-fr.pdf`, `Tab11-fr.pdf`, `Tab10-fr.pdf`, dossier Liferay 3661732), les montants sont
**lus à l'image** : la couche texte ne porte que les pourcentages. Pour 2020 (millésime 2020,
`2020/15_Les_pensions.pdf`, `14_…`, `13_…`), ils sont lus en couche texte. Unité imprimée : MD,
trois décimales.

**Pensions par régime**

| Régime (libellé imprimé) | 2019 | 2020 |
|---|---:|---:|
| Régime des Salariés Non Agricoles | 3 041,873 | 3 340,044 |
| Régime Complémentaire | 151,729 | 178,272 |
| Régime des Salariés Agricoles | 26,253 | 27,618 |
| Régime des Travailleurs Non Salariés (Secteur non Agricole) | 243,690 | 277,048 |
| Régime des Travailleurs Non Salariés (Secteur Agricole) | 122,779 | 131,556 |
| Régime des Salariés Agricoles Amélioré | 24,876 | 28,109 |
| Régime des Travailleurs Tunisiens à l'Etranger | 2,993 | 3,512 |
| Régime des Artistes, des Créateurs et des Intellectuels | 0,603 | 0,568 |
| Travailleurs de Chantiers (convention) | 9,667 | 9,800 |
| Faibles revenus | 21,393 | 27,480 |
| **Somme des régimes** | 3 645,856 | 4 024,007 |
| Par nature : retraite / invalidité / survie conjoints / survie orphelins | 2 946,427 / 64,022 / 545,575 / 89,229 (somme 3 645,253) | 3 260,535 / 64,668 / 601,973 / 96,852 (somme 4 024,028) |

**Écart non résolu** : la somme des régimes dépasse le segment « Pensions » de la planche
d'évolution de 10,3 MD (2019) et 10,4 MD (2020). L'ordre de grandeur est celui des pensions des
chantiers et des artistes (10,27 et 10,37 MD), mais l'égalité n'est pas exacte. Ne pas conclure
sans autre source.

**Capital-décès et indemnité de décès par régime** (2019 / 2020) : salariés non agricoles 57,901
/ 54,760 ; salariés agricoles 0,009 / « --- » ; non-salariés non agricoles 13,886 / 13,080 ;
non-salariés agricoles 4,271 / 5,762 ; salariés agricoles amélioré 0,055 / 0,047 ; Tunisiens à
l'étranger 0,042 / 0,173. Sommes : 76,164 et 73,822, égales aux segments « assurances sociales »
de la planche (76,2 et 73,8). Par nature, 2019 : indemnité de décès 0,517, capital-décès 75,647.
2020 : 0,421 et 73,401.

**Prestations familiales par régime** (2019 / 2020) : salariés non agricoles 73,941 / 73,481 ;
étudiants 0,035 / 0,029 ; salariés agricoles amélioré 4,483 / 1,779, plus en 2020 une
« Correction comptable RSAA de − 2,808 MD ». Sommes : 78,459 et 72,481 (correction comprise),
égales aux segments de la planche (78,5 et 72,5).

### Trouvé 3 : charges techniques 2021, dérivées de la prose du ministère

EP LF 2024 (`rapport_ep_LF2024.pdf`), p. 70-71, section CNSS : la marge brute technique
(« الهامش الخام (للنتيجة الفنية) ») passe à « -945,2 م د سنة 2021 مقابل -745 م د سنة 2020 »,
avec une baisse de 191,2 MD. Les recettes techniques montent de 319,2 MD et les charges
techniques de 510,4 MD.

- **Charges techniques 2021 = 4 184,0 + 510,4 = 4 694,4 MD.** Le contrôle est exact : recettes
  techniques 2021 de 3 749,2 (tableau 28) + 945,2 = 4 694,4. **Valeur calculée** à partir de deux nombres imprimés, non
  imprimée telle quelle. Statut : réalisé (« منجز » pour 2021 dans la LF 2025, p. 43, recettes
  techniques 3 749,2). Contrôle dans la même famille de sources : le budget CNSS 2022
  (`2020/03_Budget.pdf`) prévoyait des charges techniques « Probable 2021 » de 4 724 488 mD,
  soit 30 MD (0,6 %) au-dessus de la valeur dérivée.
- **Coquille relevée** : « -745 » pour 2020 est une interversion de chiffres. Le récapitulatif du
  budget CNSS imprime un résultat technique 2020 de −753 997 mD, et −945,2 + 191,2 = −754,0.
- 2022 et 2023 : la prose de la LF 2025 (p. 45) ne donne que les produits et charges
  d'**exploitation** totaux (+435,2 et +367,7 MD en 2022 ; +411,2 et +510,0 MD prévus en 2023),
  pas les charges techniques. **Introuvable.**

### Ce que cela apporte à C9 (proxy D.62)

Le proxy « charges d'exploitation − charges de personnel » de la CNSS vaut 4 534,3 en 2020
(4 681,5 − 147,2) et 5 009,3 en 2021 (5 148,6 − 139,3), contre des charges techniques de 4 184,0
et 4 694,4. Il **surestime les prestations d'environ 315 à 350 MD**. Le récapitulatif du budget
2022 permet de décomposer 2020 : provisions pour dépréciation des comptes des cotisants 234,8 ;
charges administratives nettes 158,1 ; charges des polycliniques 96,5.

### Introuvable

- **Cotisations par régime, 2019-2023** : la planche « Évolution des cotisations CNSS (ensemble
  des régimes) » ne donne qu'un total, et ce total est celui des produits techniques (voir
  « Nomenclatures »). Le dernier annuaire par régime est celui de 2018
  (`annuaires/annuaire_statistique_2018_fr.pdf`, déjà transcrit).
- **Millésime « La CNSS en chiffres » postérieur à 2020** : CDX du 29/11/2026 sur la page
  canonique `cnss.tn/fr/qui_sommes_nous/-/asset_publisher/PTz2/content/la-cnss-en-chiffres`
  (dernière capture 2019), sur le domaine `cnss.tn` depuis 2023 (aucune URL contenant chiffres,
  statistique, annuaire ou rapport) et sur les PDF `cnss.tn/*` capturés depuis 2021 (1 447
  lignes, collapse par URL). Les dossiers Liferay de 2022 (5095724 fr, 5095519 ar) portent le
  millésime 2020, déjà entreposé. **Les 122 uuid `get_file` absents du catalogue** (131 URL fr/ar,
  captures de 2021 : 10, 2022 : 67, 2023 : 4, 2024 : 29, 2025 : 12, 2026 : 9) ont tous été demandés
  en brut (`id_`). 120 fichiers ont été obtenus, dont deux tronqués à 1 Mio (368ce6e8, 4a12d45a,
  sept. 2022) ; 12 demandes ont échoué malgré les reprises. La première page de chacun a été lue.
  Il s'agit de formulaires, d'avis d'appel d'offres, de décrets, d'un dépliant, du récapitulatif
  du budget 2018, d'un résumé du budget de fonctionnement 2022 en arabe, et des jumeaux arabes
  des planches de 2019 et 2020 (pensions 2020, prestations en espèces 2019…). **Aucune planche
  postérieure à 2020.** Ces fichiers n'ont pas été conservés : seuls les jumeaux arabes des
  planches pourraient compléter le catalogue. Le site en direct ne répond pas (code 000,
  29/11/2026). Les 12 échecs et les deux fichiers tronqués laissent une part non lue.

## S3. CNAM : indemnités journalières et prestations en espèces, 2016-2023

### Trouvé : indemnités de maladie et de couches, 2008-2021

Source : CNAM, « Données relatives aux prestations en espèces des Assurances Sociales —
Indemnité de maladie et Indemnité de couches : 2008-2021 »
(`td/data/raw/caisses/cnam/assurance_sociale_fr_2021.pdf`, p. 1, la p. 2 répétant la même
table ; URL `http://www.cnam.nat.tn/doc/upload/assurance_sociale_fr_2021.pdf`). L'unité
imprimée est « en millions de dinars », trois décimales. Statut : non qualifié par la source (2021
sans mention « provisoire »). **Absente du cache du précis.**

| Année | Indemnité de maladie | Indemnité de couches | Total « Dépenses » |
|---|---:|---:|---:|
| 2008 | 38,309 | 5,235 | 43,544 |
| 2009 | 41,460 | 5,269 | 46,729 |
| 2010 | 41,746 | 9,102 | 50,848 |
| 2011 | 42,040 | 12,222 | 54,262 |
| 2012 | 48,889 | 14,373 | 63,262 |
| 2013 | 49,383 | 15,462 | 64,845 |
| 2014 | 45,807 | 15,896 | 61,703 |
| 2015 | 43,142 | 16,877 | 60,019 |
| 2016 | 36,440 | 17,080 | 53,520 |
| 2017 | 38,430 | 17,800 | 56,230 |
| 2018 | 41,462 | 19,467 | 60,929 |
| 2019 | 44,828 | 21,483 | 66,311 |
| 2020 | 45,054 | 19,824 | 64,878 |
| 2021 | 47,283 | 19,435 | 66,718 |

Rupture apparente en 2012 : les bénéficiaires de l'indemnité de couches passent de 21 849 à
49 927. La cause n'est pas dite par la source.

### Introuvable

- **Prestations en espèces AT-MP** (indemnités journalières d'accident du travail, rentes) :
  rien dans `EVOLUTION_AT2019-2021.pdf` (effectifs et jours perdus seulement), ni dans les
  séries extraites du bilan AT-MP 2023 (`cnam_atmp_2023_series_brutes.csv` : accidents, jours
  perdus, maladies professionnelles). Les bilans arabes `ANNUEL_2018` à `2021` et
  `statistiques_2022.pdf` n'ont pas été relus pour leurs dépenses : à faire.
- **2022-2023** pour les indemnités de maladie et de couches : aucune édition postérieure dans
  l'entrepôt.

## S4. Assistance sociale en espèces de l'État

Déjà dans le cache, non câblé dans la sonde : `mas-amen-social-2023-credits-bruts`. Source :
MAS, suivi et évaluation du programme Amen social 2023 (arabe), tableau 1. Ce sont des **crédits
affectés en milliers de dinars**, pas des réalisations. Exemple : transfert mensuel direct de
645 000 / 687 400 / 867 000 mD en 2021, 2022 et 2023. S'y ajoutent l'allocation pour les
enfants de moins de 6 ans (2022-2023), les transferts pour les fêtes et la rentrée scolaire.
Aucune recherche nouvelle sur 2015-2020 dans cette passe. Pistes : RAP de la mission Affaires
sociales, programme 3 « promotion sociale » (`td/data/raw/caisses/mas/rap_2019_fr.pdf` à
`rap_2023_ar.pdf`), et lois de règlement.

## Nomenclatures

- **SCN 2008** : les codes visés sont D.61 (cotisations sociales nettes), D.62 (prestations
  sociales autres que transferts en nature) et D.632 (transferts sociaux en nature, produits
  marchands achetés). Les remboursements de soins de la CNAM relèvent de D.632. Les indemnités
  journalières de maladie et de couches (S3) sont des prestations en espèces (D.62).
- **SCN 1993 et SCN 2008** : la base 2015 de l'INS suit le SCN 2008, la base 1997 le SCN 1993
  (`docs/notes/annexe-pib.md`, § 1.4 et tableau des bases). D'après les deux manuels (à vérifier
  sur leur texte avant emploi, non relus ici) : D.632 désigne en SCN 1993 les transferts de biens
  et services non marchands individuels, les remboursements étant en D.6311 ; en SCN 2008, D.632
  désigne la production marchande achetée, où vont les remboursements. **Le même flux CNAM
  change donc de code d'un SCN à l'autre.** D.612 (cotisations sociales imputées à la charge des
  employeurs) est le bloc de C10 et S6 : aucune des séries de cette note ne le mesure.
- **Bases INS 1983, 1997, 2015 et MBP5 / MBP6** : sans objet pour les séries de cette note, qui
  sont des comptes de caisses et des documents budgétaires. Ce n'est pas un oubli.
- **Nomenclature budgétaire de l'État** : les RAP de la mission Affaires sociales et le suivi
  Amen social présentent des **crédits par programme** (budget par objectifs, généralisé en
  2019), pas des dépenses par nature économique. Les crédits affectés ne sont pas des
  réalisations.
- **Caisses, plan comptable et intitulés** :
  - CNSS, définitions des états financiers (`2020/02_Note_explicative_des_Etats_financiers.pdf`,
    notes 5 et 6) : les « produits techniques regroupent principalement le montant « net
    constaté » des cotisations en principal sans T.O et le montant « net recouvré » des
    cotisations en taxation d'office et en pénalités au titre des quatre trimestres civils ». Les
    « charges techniques regroupent principalement les prestations familiales, les assurances
    sociales (indemnités de décès et capital décès), les prestations de vieillesse, d'invalidité
    et de survivants, les prestations du régime de protection sociale et les Actions sanitaires
    aux pensionnés ainsi que les actions sociales ». Les produits techniques contiennent donc des
    **pénalités**, qui ne sont pas des cotisations. L'écart mesuré en 2017 (2 794,3 contre
    2 774,2 MD de cotisations hors T.O. dans l'annuaire, environ 20 MD, 0,7 %) borne l'erreur du
    proxy C7 pour la CNSS cette année-là. Les charges techniques contiennent des **actions
    sanitaires aux pensionnés**, qui relèvent plutôt de prestations en nature.
  - CNSS : la planche « Évolution des cotisations CNSS (ensemble des régimes) » porte en fait les
    **produits techniques** (2017 : 2 794 MD = états financiers 2 794 297 mD, contre 2 774 188 mD
    de cotisations hors T.O. dans l'annuaire). Son titre ne doit pas la faire lire comme D.61.
  - CNSS, « charges techniques » (= « dépenses de prestations servies ») : elles comprennent les
    **actions sociales** (où la note 6 range aussi les actions sanitaires aux pensionnés) et la
    **protection sociale des travailleurs**. Leur classement en D.62 est à trancher. Les prêts
    sociaux ont des planches distinctes. Qu'ils soient hors des charges techniques n'est pas
    vérifié.
  - CNSS : la **création de la CNAM** (loi n° 2004-71 ; transfert effectif des branches maladie
    et AT-MP en 2006-2007) coupe la série. La légende AT-MP de la planche d'évolution reste
    affichée, mais aucun segment AT-MP n'apparaît en 2018-2020.
  - Ministère des Finances, rapport EP : « إيرادات فنية » (recettes techniques) n'est pas
    « المساهمات » (cotisations) de la caisse. Les « charges techniques » ne sont publiées que dans
    les LF 2020-2022. À partir de la LF 2023 viennent les « total des charges d'exploitation »
    (personnel, provisions et polycliniques compris). La **LF 2025** passe à des produits
    d'exploitation **y compris subventions** (CSS et aides de l'État).
  - CNRPS : les états financiers distinguent « المساهمات » (salariales + patronales) et
    « المداخيل الأخرى » (péréquation, validation, bonification…) depuis 2016. Les rapports
    d'activité 2019-2020 ne donnent que des hausses, sans niveau.
  - Les unités changent d'une source à l'autre : MD (planches CNSS, rapport EP, CNAM indemnités),
    milliers de dinars (budget CNSS, Amen social), dinars (états financiers CNRPS). Le RAP 2021
    (fr) écrit « MD » pour des milliers de dinars (« 500.000 MD »).
- **Rien n'est additionné ici à travers deux libellés.** Les dérivations faites (charges
  techniques CNSS 2021, sommes par régime) restent dans un seul libellé et une seule source.

## Fiches de recherche

`scripts/recherches.py lister` (29/11/2026) : le registre `docs/recherches.yml` porte des fiches
de textes du JORT (ancre dans un chapitre, requêtes sur `jort_cache`, iort, corpus local). Son
schéma ne s'applique pas à ces recherches de données de caisses. Aucune fiche n'est proposée :
les recherches sont consignées ci-dessus.

## Catalogue de l'entrepôt : lacunes relevées (non corrigées ici)

- `td/data/raw/caisses/cnrps/rapport_ada_2019` à `2025.pdf` : pas de ligne dans `cnrps-urls.csv`
  ni dans `manifeste.csv`.
- La fiche `cnss-donnees-statistiques.md` dit que le segment « Pensions » de la planche
  d'évolution n'a pas été extrait : la ventilation par branche 2018-2020 ci-dessus vient la
  compléter.
- Playbook (`td/sources/chercher-des-donnees-tunisie.md`) : une ligne à ajouter. La prose arabe
  des rapports EP LF 2023 à 2025 se lit en couche texte après NFKC. Les variations y permettent de
  reconstituer des niveaux (charges techniques CNSS 2021).

## Prochain pas

1. Câbler dans la sonde, comme variantes : les prestations CNSS par branche 2018-2020 et les
   charges techniques 2021 (D.62 sans le proxy), les indemnités CNAM 2016-2021 (S3), les crédits
   Amen social 2021-2023 (S4, étiquetés « crédits »).
2. S1 : demande d'accès à l'information à la CNRPS pour les états financiers ou les rapports
   d'activité 2021-2023. D'ici là, garder C8 étiqueté « hypothèse ».
3. Relire à l'image les bilans AT-MP arabes de la CNAM (2018-2022) pour leurs dépenses
   (indemnités et rentes).
