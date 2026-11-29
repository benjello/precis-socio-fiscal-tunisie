# Collecte QA, lots S7, S8 et S10 : loyers, subventions, échanges extérieurs, administrations locales et entreprises publiques

Statut : 29 novembre 2026. Note de collecte demandée par `docs/notes/qa-sources-manquantes.md`
(lots S7, S8, S10). Elle ne modifie ni le registre `precis/fr/postes-comptables.csv`, ni le
cache `precis/_seriescache`, ni aucun script. La colonne « état » de `qa-sources-manquantes.md`
est tenue par un autre agent : le tableau final de la présente note lui fournit la matière.

L'attendu est la table `precis/_seriescache/cnat-secteurs.csv` : INS, comptes des secteurs
institutionnels, base 2015, dernière édition de chaque année. Les années 2015 à 2023 y sont
« definitif », 2024 « semi_definitif » et 2025 « provisoire ». Les montants sont en MD, millions
de dinars courants.

Ordre de recherche suivi :
1. le cache du précis ;
2. l'entrepôt `~/projets/tunisia-data`, avec ses `sources/`, ses `data/raw/` et la branche
   `main` pour les fichiers traités ;
3. `jort_cache.db` ;
4. le web, pour un seul contrôle (S8, MBP6 avant 2019).

Chaque valeur citée ci-dessous a été relue dans le fichier brut le 29/11/2026, sauf mention
contraire.

## 0. Constat transversal : trois lignes « non résolues » ont leur série dans le cache

Trois lignes du registre sont classées « non résolu » dans
`precis/fr/_dev/qa-couverture-lignes.csv`. La série existe pourtant dans le cache et porte les
années demandées. Le blocage vient du résolveur `charger_annuel` / `_charger_long`
(`scripts/qa_reconstruction_couverture.py`, l. 59-108). Celui-ci accepte deux formes de série :
- une colonne `annee` et une colonne du nom demandé ;
- un format long, avec `indicateur` ou `variable` et `valeur`, et une valeur unique pour chaque
  année.

| Ligne du registre | Série | Cause exacte | Ce qui la lèverait (au script ou au registre, hors de cette note) |
|---|---|---|---|
| `redevance-gazoduc` (D.45) | `minfin-recettes-non-fiscales`, colonne demandée `redevance_gazoduc` | Format long, mais la clé s'appelle `rubrique` (ni `indicateur` ni `variable`) et la valeur `valeur_md` (pas `valeur`) | Accepter `rubrique` et `valeur_md` dans `_charger_long` ; la rubrique `redevance_gazoduc` porte une valeur par année, de 1986 à 2025 |
| `compensation` (D.31) | `compensation-parts`, colonne demandée `total` | La clé est `poste`, la valeur `valeur_MDT`. Plusieurs `famille` par année : `budget`, `budget_dotation_cgc_bct`, `cgc_*`, `fonds_special_lf`, `fmi_*`, `compte_operations_*`. Le seul `poste=total` est donc ambigu | Filtrer sur `famille=budget` et `poste=total`. Le signe aussi : la série est positive, l'attendu INS est négatif (ressource négative des administrations). Le registre a un `montant_reference` négatif (−4 486) mais pas de `facteur` −1 |
| `remunerations-entreprises-publiques` (D.1) | `entreprises-publiques-effectifs-par-entreprise` | Pas de colonne `annee` (l'axe s'appelle `exercice`). Sélecteur `|` (cas C11). Plusieurs éditions par exercice, à filtrer sur `derniere_edition=True` | Lire `exercice` ; sommer `charges_personnel_md` sur les 19 entités du sélecteur, `derniere_edition=True` |

### 0.1 Le filtre `sous_ligne == "0"` de l'attendu

Le code de la sonde a été lu : `attendu_toutes_annees`, `scripts/qa_reconstruction_annees.py`,
l. 33-55. L'attendu ne garde que les lignes `sous_ligne == "0"` des secteurs de premier rang,
dans la dernière édition de l'année. Il somme chaque côté, puis retient le côté de plus grande
valeur absolue.

Lignes de `cnat-secteurs.csv` relues pour 2023, édition 2021-2025 :
- **D.41** : les intérêts versés par les administrations publiques (emplois, « Intérêts »,
  5 919,9) et par les ménages (1 419,2) sont en `sous_ligne` 1, sous la « Correction SIFIM ».
  Ils sont **exclus**.
  - L'attendu D.41 de la sonde, 15 215,0, est donc la somme des emplois du reste du monde
    (691,2), des sociétés financières (10 957,7) et des sociétés non financières (3 566,1).
  - Il ne contient pas les intérêts publics, que le reconstruit (État + communes, 5 856,1)
    mesure.
  - Les « 35 % » de D.41 comparent deux périmètres disjoints. Avec tous les emplois de premier
    rang (15 215,0 + 5 919,9 + 1 419,2 = 22 554,1, hors correction SIFIM), la couverture 2023
    serait de 26 %.
  - Face aux seuls emplois des administrations publiques, elle serait de 99 % (5 856,1 contre
    5 919,9).
- **P.61, P.62** : les lignes `exportations_biens` et `exportations_services` sont en
  `sous_ligne` 1, sous `exportations` (P.6). D'où l'absence d'attendu, et non la règle du côté
  dominant (§ 2.1). P.71 et P.72 sont en `sous_ligne` 0 et sont comparés.
- **D.45** : les emplois des ménages (384,0 en 2023) sont en `sous_ligne` 1. Le côté retenu est
  celui des ressources, total de 2 990,4 en 2023 : administrations publiques 2 227,8, ménages
  656,4, reste du monde 99,3, sociétés non financières 6,9.
- **D.31** : l'attendu existe, ressource négative des administrations : −2 870,4 en 2015, … ,
  −11 926,3 en 2023. Seuls le résolveur et le signe bloquent la comparaison.
- **P.51g, D.1** : toutes les lignes de premier rang sont en `sous_ligne` 0. Les attendus sont
  complets : en 2023, P.51g 23 537,2 et D.1 66 291,3, qui bouclent en emplois.

**Conséquences**
- La comparaison de D.31 se lève au résolveur (§ 0) et au signe, sans collecte.
- Celle de D.45 aussi. Mais la redevance gazoduc ne couvre que la part de l'administration
  centrale : 38,4 sur 549,8, soit 7 %, en 2015 ; 2 064,6 sur 2 990,4, soit 69 %, en 2023.
- Le filtre `sous_ligne` est à revoir dans le script, par son auteur. Cette note ne le modifie
  pas.

## 1. S7 — Loyers (D.45) et subventions sur les produits (D.31)

### 1.1 D.45, administration centrale : redevance gazoduc — TROUVÉ, déjà dans le cache

- **Série** : `minfin-recettes-non-fiscales`, rubrique `redevance_gazoduc`. Elle est déjà dans le
  cache.
- **Source brute** : `~/projets/tunisia-data/data/raw/minfinances/recettes_non_fiscales.xls`.
  - Ministère des Finances, « Série des recettes non fiscales », feuille `Rec nn fis`, ligne 2
    « Redevance Gazoduc », en-tête « En MD ».
  - Adresse d'origine : https://www.finances.gov.tn/sites/default/files/users/user93/S%C3%A9rie%20Recettes_non_fiscales.xls
  - Collecte du 2026-11-10, SHA-256 `9e7cb518…2fef3dc`, catalogue
    `sources/minfinances-indicateurs-urls.csv`, l. 7.
  - Le classeur n'a pas de pagination imprimée : on cite la feuille et la ligne.
- **Unité** : MD.
- **Statut** : colonnes « réalisé », c'est-à-dire l'année seule, distinguée des colonnes LF et LFC.
- **Nomenclature** : budgétaire. Classement de la loi organique du budget n° 2004-42 (note (*) du
  classeur). Libellé constant, « Redevance Gazoduc », de 1986 à 2025.

| Année | MF, réalisé (MD) | INS, administration centrale, D.45 « Loyers nets des terres et redevances » (MD) | Écart |
|---|---:|---:|---:|
| 2015 | 38,4 | 38,4 | 0 |
| 2016 | 293,0 | 293,0 | 0 |
| 2017 | 555,1 | 555,1 | 0 |
| 2018 | 605,4 | 624,7 | +19,3 (INS > MF) |
| 2019 | 322,7 | 322,7 | 0 |
| 2020 | 332,2 | 332,2 | 0 |
| 2021 | 582,2 | 582,2 | 0 |
| 2022 | 1 828,7 | 1 572,0 | −256,7 (INS < MF) |
| 2023 | 2 064,6 | 2 064,4 | −0,2 |
| 2024 | 1 553,8 | 1 553,8 (semi-définitif) | 0 |
| 2025 | 1 525,1 | 1 525,1 (provisoire) | 0 |

Lecture :
- L'INS reprend la redevance gazoduc du ministère comme D.45 de l'administration centrale, à la
  décimale près, neuf années sur onze.
- 2018 et 2022 sont à qualifier sur l'axe « base » (C6), sans correction. En 2022, l'INS ne
  reprend ni le réalisé du MF (1 828,7), ni la LFC 2022 du même classeur (1 527), ni la
  balance des paiements (1 807,4, ci-dessous).
- **Ambigu.** La cause des écarts de 2018 et 2022 est à demander au comptable national (redevance
  en nature valorisée autrement ? autre millésime ?).
- Le D.45 de l'administration centrale ne contient **pas** les « Revenus pétroliers » du même
  classeur (ligne 1 : 150,0 en 2015, 609,5 en 2017, 922,0 en 2022). Sans eux, l'égalité tient.

**Recoupement avec la balance des paiements**

La redevance gaz de la balance des paiements correspond, du côté du reste du monde, aux emplois
D.45. Sources : BCT, *Balance des paiements de la Tunisie*,
`~/projets/tunisia-data/data/raw/bct-archives/106/`. Montants en MDT, libellé « dont :
Redevance-gaz » (MBP5, rangé sous « Autres transports ») ou « dont : Redevance gaz » (MBP6,
sous « Autres modes de transport »).

| Année | BdP (MDT) | Édition, page imprimée, tableau | INS, emplois D.45 du reste du monde (MD) |
|---|---:|---|---:|
| 2015 | 180,6 | `balance2018.pdf`, p. 52, tableau « Paiements extérieurs de la Tunisie : évolution des recettes courantes et des entrées de capitaux (5ème édition) » | 254 |
| 2016 | 341,7 | `balance2019.pdf`, p. 52, même tableau (MBP5) | 425 |
| 2017 | 437,3 | idem | 529 |
| 2018 | 534,8 | `balance2021.pdf`, p. 52, même tableau (MBP5) | 649 |
| 2019 | 384,2 | idem | 511 |
| 2020 | 316,5 | idem | 437 |
| 2021 | 728,4 | `balance2021.pdf`, p. 52 (MBP5) ; `balance2022.pdf`, tableau 19, colonne 2021 (MBP6), même montant | 874 |
| 2022 | 1 807,4 | `balance2023.pdf`, p. 41, tableau 19 (MBP6) | 2 398 |
| 2023 | 2 093,7 | `balance2023.pdf`, p. 41, tableau 19 ; `balance2024.pdf`, p. 41, tableau 19 | 2 098 |
| 2024 | 1 688,4 | `balance2024.pdf`, p. 41, tableau 19 | 1 681 |

Lecture :
- Le reste du monde verse, chez l'INS, davantage que la redevance gaz de la BCT avant 2023, de
  +73 à +591 MD. Le contenu de ce surplus n'est pas documenté.
- Les montants de la BCT diffèrent de ceux du MF : par exemple 341,7 contre 293,0 en 2016. La BCT
  enregistre le flux en devises de l'année, le MF l'encaissement budgétaire.
- **Ne pas additionner** la BdP au MF : les deux mesurent le même flux, vu de chaque côté.

**Nomenclature et ruptures (redevance)**
- Note (**) du classeur MF, relue :
  > « Les redevances en espèces et les redevances complémentaires, qui ont été classés en revenus
  > pétroliers, sont reclassées en recettes fiscales (impôts sur les sociétés pétrolières) à partir
  > de 2012 et à partir de la LFC 2015 il y a eu l'adoption du principe de séparation des
  > opérations de commercialisation des hydrocarbures. »

  Cette note porte sur les revenus pétroliers. **Hypothèse, non sourcée** : la séparation des
  opérations de commercialisation des hydrocarbures à la LFC 2015 expliquerait aussi le creux de
  la redevance gazoduc en 2015 (38,4, contre 121,5 en 2014), si la part du gaz reçue en nature
  sortait du budget. La note ne le dit pas de la redevance gazoduc. **À vérifier.**
- Balance des paiements : la redevance est un service de transport en MBP5 comme en MBP6. Le
  passage établi (catalogue `bct-bdp-postes-s2`) la retire de P.62 pour la ranger en D.45.

### 1.2 D.45, administrations locales — AMBIGU

- **Attendu INS** (administrations locales, ressources D.45) : 246 (2015), 84, 93, 103, 114, 97,
  110, 151, 163 (2023). Le saut de 2015 à 2016 est une **anomalie à confirmer** auprès de l'INS.
- **Candidats** : `finances-locales-communes-agregats`, déjà dans le cache, DGCT, communes seules.
  - `loyers_immeubles_equipements` : 38,5 (2022) ; 41,5 (2023, provisoire au 10/01/2024). Il
    n'est publié qu'au groupe d'articles, en 2022-2023.
  - `revenus_domaine_divers` : 47,8 (2018) à 99,7 (2023), catégorie 5 du titre 1.
  - `occupation_exploitation_biens` : 4,8 à 7,8, catégorie 4.
- **Pourquoi pas d'addition**
  - Les libellés arabes des catégories 2 et 4 changent en 2023 (fiche
    `tunisia-data/sources/finances-locales-communes.md`, § 2) : catégorie 2 « المداخيل الجبائية
    الأخرى » jusqu'en 2022, puis « مداخيل إشغال الملك العمومي البلدي… » ; catégorie 4 « مداخيل
    إشغال واستعمال أملاك الجماعة… », puis « المداخيل الجبائية الاعتيادية الأخرى ».
  - La catégorie 5 mêle loyers, participations et recettes diverses.
  - Le périmètre DGCT exclut les conseils régionaux.
  - Aucune combinaison ne retrouve 246 en 2015 ; la DGCT n'a d'ailleurs pas de détail avant 2018.
- **Source qui trancherait** : la nomenclature des comptes des administrations locales de l'INS,
  c'est-à-dire le passage des articles budgétaires au D.45. Question pour le comptable national.

### 1.3 D.31, subventions sur les produits : compensation — TROUVÉ (majorant de calendrier), déjà dans le cache

- **Série** : `compensation-parts`, `famille=budget`, `poste=total`. Elle est déjà dans le cache.
- **Lecture du cache** : il porte la mention « non relue ici » sur toutes les lignes. Les valeurs
  ci-dessous ont été **relues le 29/11/2026** dans les rapports annuels de la BCT, tableau
  « Dépenses hors service de la dette » (source citée par la BCT : ministère des Finances),
  `~/projets/tunisia-data/data/raw/bct-archives/109/`.
- **Règle d'édition** : pour chaque année, la colonne N-1 du rapport N+1, c'est-à-dire le
  réalisé de l'édition la plus récente.

| Année | Compensation (MDT) | Rapport, page imprimée, tableau | Libellé de la ligne | INS D.31 (MD) | Couverture |
|---|---:|---|---|---:|---:|
| 2015 | 2 882,9 | RA 2016, p. 45, tableau 2-12 | « Compensation » | −2 870,4 | 100,4 % |
| 2016 | 2 210,7 | RA 2017, p. 41, tableau 2-12 | « Compensation » | −2 186,3 | 101,1 % |
| 2017 | 3 492,2 | RA 2018, p. 41, tableau 2-12 | « Compensation » | −3 735,0 | 93,5 % |
| 2018 | 4 900,0 | RA 2019, p. 60, tableau 2-12 | « Compensation » | −5 620,6 | 87,2 % |
| 2019 | 4 788 | RA 2020, p. 62, tableau 2-12 (le RA 2019 donnait 4 789,5) | « Compensation », sous « Dépenses de fonctionnement » | −5 429,1 | 88,2 % |
| 2020 | 4 486 | RA 2021, p. 57, tableau 2-11 | « Dont : Compensation », sous « Dépenses d'intervention » | −3 714,8 | 120,8 % |
| 2021 | 6 031,0 | RA 2022, p. 60, tableau 2-11 | idem | −6 151,0 | 98,0 % |
| 2022 | 11 999,0 | RA 2023, p. 64, tableau 2-10 | « – Compensation », sous « Dépenses d'intervention » | −15 077,8 | 79,6 % |
| 2023 | 11 479,5 | RA 2024, p. 65, tableau 2-11 (le RA 2023 donnait 11 475,0) | « Dont : – Compensation » | −11 926,3 | 96,3 % |

Unité : « En MDT sauf indication contraire », en tête de chaque tableau.

**Statut**
- Les colonnes N-1 ne portent ni astérisque ni mention « provisoire ». Seule la colonne N+1 est
  marquée « * Provisoires (LF …) », par exemple au RA 2023, p. 64.
- Le cache les dit « non qualifié ». Ce sont des montants d'exécution budgétaire (caisse) du MF.
- Pour 2018, le cache cite une note d'exécution de décembre 2018. Le RA 2019, colonne 2018, donne
  le même 4 900,0. Montant rond, égal à la LFC 2018 selon le cache. La qualité de réalisé d'année
  pleine reste **à confirmer** : la loi de règlement 2018 (ci-dessous) ne l'isole pas.
- 2020 : la note du MF de décembre 2020 (p. 5) imprime 4 486,0 dans la colonne « LFC 2020 » comme
  dans la colonne 2020 sans en-tête. Le réalisé 2020 est donc égal à la LFC. Même réserve que pour
  2018.

**Lecture**
- La compensation couvre de 80 à 121 % de D.31, avec un mouvement opposé en 2020 (121 %) et en
  2022 (80 %). C'est la signature d'un décalage caisse / droits constatés (axe C6) : arriérés
  envers la STEG, la STIR ou l'Office des céréales, réglés une autre année. Ce n'est pas prouvé.
- **Recherche faite** sur cette piste : les lois de règlement 2017-2020 (JORT 2024-03-07, lois
  2024-18 à 2024-21, `~/projets/PDFs-legislation-tunisie/PDFs/JORT/2024/fr/Jo0352024.pdf`). Elles
  ne donnent la dépense qu'au niveau de la partie : « Troisième partie : Interventions
  publiques », 5 772 748 595,941 dinars en 2017 (loi 2024-18). La compensation n'y est pas
  isolée. La ligne « Caisse générale de compensation » (74 427 501,868 dinars) figure au tableau
  des « Fonds de trésor », colonne « Excédents transférés au budget de 2017 ». C'est l'excédent
  du fonds spécial, pas la dépense de compensation.
- **Source cible** : un document qui distingue le dû de l'exercice et l'apurement des arriérés
  (2020, 2022). Fichiers déjà dans l'entrepôt, non lus sur ce point :
  - `minfinances/resultats_provisoires_execution_budget_fin_decembre_2023.pdf` ;
  - `minfinances/rapport_semestriel_budget_etat_fin_decembre_2023.pdf` ;
  - `compensation-produits-base/minfin_2021_rapport_budget_etat_2021_fr.pdf` ;
  - `compensation-produits-base/minfin_2022-12_rapport_budget_etat_2023_ar.pdf` ;
  - `compensation-produits-base/minfin_2023-10_rapport_budget_etat_2024_ar_sipri.pdf`.

  La note de décembre 2020 (`execution_budget_dec2020.pdf`, p. 5) a été lue : elle ne ventile
  pas les arriérés.
- **Reste de D.3** : D.3 − D.31 = « autres subventions sur la production » (D.39). Il vaut 71 à
  263 MD de 2015 à 2022 (263 en 2020) (INS, administration centrale). Il est hors de ce lot.

**Nomenclature et ruptures (compensation)**
- **2019-2020 : changement de présentation des dépenses de l'État dans le tableau de la BCT.**
  - Au RA 2020 : « Dépenses de fonctionnement », avec « Compensation » dessous, à côté de
    « Traitements et salaires ».
  - Au RA 2021 et après : « Dépenses de rémunération / de gestion / d'intervention »,
    « Compensation » étant un « dont » des dépenses d'intervention.

  Ce passage coïncide avec l'entrée en application de la loi organique du budget de 2019. Le
  lien n'est pas sourcé : **à vérifier**. L'agrégat « compensation » et ses trois postes
  (produits de base, carburants, transport) gardent le même libellé, et les montants 2016-2020
  sont identiques dans l'ancienne présentation (note du MF de décembre 2020, p. 5). La sommation
  reste licite d'une année à l'autre.
- « Carburants » est le libellé français de la BCT et du MF. La note bilingue du MF sur
  l'exécution du budget à fin décembre 2020 imprime en arabe « المحروقات » (hydrocarbures) en
  regard de « Carburants » : `tunisia-data/data/raw/minfinances/execution_budget_dec2020.pdf`,
  p. 5, « Classification Economique », ligne « dont Compensation / منها الدعم ». Que ce poste
  couvre aussi l'électricité et le gaz de la STEG reste une **hypothèse** à vérifier dans le
  rapport sur la compensation.
- La rupture de 2015 dans les carburants (périmètre élargi) est consignée dans la colonne
  `rupture` du cache.
- Signe : l'INS inscrit D.31 en ressource négative des administrations publiques. La table
  `cnat-secteurs.csv` duplique les lignes (`apu` et `apu_centrale`) : ne compter qu'un premier
  rang.

## 2. S8 — Exportations et importations de biens et de services

### 2.1 1994-2024 : TROUVÉ, déjà dans le cache (`bct-bdp-postes-s2`)

- **Série** : `bct-bdp-postes-s2`. Elle est déjà dans le cache, construite par
  `tunisia-data/scripts/passage_bdp_scn.py`, sortie `data/processed/bct/bct_bdp_postes_s2.csv`
  sur `main`.
- **Unité** : millions de dinars courants (catalogue).
- **Années** : P.61 et P.71 en 1994-2024, P.62 en 1995-2024, P.72 en 1994-2024 ; P.71 2022 vide
  (§ 2.2).
- **Présentation, indicateur par indicateur** (colonne `presentation` du cache, relue ligne par
  ligne) :

| Indicateur | MBP5 | MBP6 | Libellé et calcul en MBP5 | Calcul en MBP6 |
|---|---|---|---|---|
| P.61 | 1994-2021 | 2022-2024 | « exportations de marchandises (FOB), en brut, travail à façon compris » | biens + exportations de produits transformés (texte des rapports, au dixième de milliard) |
| P.71 | 1994-2021 | 2023-2024 (2022 vide) | « importations de marchandises FOB, en brut, travail à façon compris » | biens + importations pour fabrication |
| P.62 | 1995-2018 | 2019-2024 | « services (recettes) moins redevance gaz » | services − services de fabrication − redevance gaz |
| P.72 | 1994-2018 | 2019-2024 | « services (dépenses) », assurance comptée en brut | services, débits |

**Pourquoi la sonde ne les compare pas.** L'absence d'attendu pour P.61 et P.62 ne tient pas à
une source manquante.
- L'attendu existe, pour le reste du monde en emplois : P.61 = 27 664 en 2015, … 62 824 en 2023.
- Ces lignes sont en `sous_ligne` 1 sous P.6, et le filtre `sous_ligne == "0"` de la sonde les
  écarte (§ 0.1). Le `qa-annees.csv` ne contient ni `exportations_biens` ni
  `exportations_services`.

Valeurs du cache, relues sur `bct-bdp-postes-s2.csv` (MD), avec la présentation de chaque
cellule :

| Année | P.61 | P.62 | P.71 | P.72 |
|---|---:|---:|---:|---:|
| 2015 | 27 607,2 (MBP5) | 6 631,8 (MBP5) | 37 473,8 (MBP5) | 6 218,0 (MBP5) |
| 2016 | 29 145,6 (MBP5) | 7 004,1 (MBP5) | 39 469,0 (MBP5) | 6 658,3 (MBP5) |
| 2017 | 34 426,6 (MBP5) | 7 883,2 (MBP5) | 47 267,7 (MBP5) | 7 581,9 (MBP5) |
| 2018 | 40 987,4 (MBP5) | 10 103,0 (MBP5) | 57 193,8 (MBP5) | 8 740,6 (MBP5) |
| 2019 | 43 855,4 (MBP5) | 13 007,3 (MBP6) | 60 153,5 (MBP5) | 8 651,7 (MBP6) |
| 2020 | 38 705,9 (MBP5) | 6 270,8 (MBP6) | 48 849,8 (MBP5) | 5 949,3 (MBP6) |
| 2021 | 46 654,2 (MBP5) | 8 211,0 (MBP6) | 60 012,8 (MBP5) | 7 255,5 (MBP6) |
| 2022 | 58 314,8 (MBP6) | 13 562,7 (MBP6) | vide (§ 2.2) | 9 987,7 (MBP6) |
| 2023 | 63 181,6 (MBP6) | 16 703,4 (MBP6) | 76 881,8 (MBP6) | 12 004,5 (MBP6) |
| 2024 | 62 504,1 (MBP6) | 18 426,1 (MBP6) | 78 125,0 (MBP6) | 12 177,9 (MBP6) |

De 1994 à 2014, les quatre colonnes sont en MBP5 (P.62 à partir de 1995). Statut : dernière
édition de la balance des paiements qui publie l'année. Les éditions de la BCT ne distinguent
pas « provisoire » et « définitif » dans ces tableaux.

Recouvrement déjà mesuré (catalogue), base 2015, 2015-2021 :
- P.61 : 99,7-99,8 % ;
- P.71 : 96,4-98,1 % ;
- P.62 : 94,3-98,1 % ;
- P.72 : 115-121 % en MBP5, contre 107-111 % en MBP6 (2019-2021).

**Les 113 % de P.72**
- Ils viennent du segment MBP5 (2015-2018), où l'assurance est comptée en brut.
- Rupture 2018/2019, publiée au catalogue : en 2019, 9 198,7 en MBP5 contre 8 651,7 en MBP6.
- Pas de rétropolation MBP6 avant 2019 dans l'entrepôt :
  - `bct_bdp_raccord_mbp5_mbp6.csv` (worktree `tunisia-data-wt-bctbdp64`) ne couvre que le
    chevauchement 2019-2021 ;
  - `data/raw/bct-stat/` ne contient que `endettement.html`.
- Contrôle web : CEIC annonce une série annuelle MBP6 de la Tunisie à partir de 2018 (agrégateur,
  pas la BCT ; non vérifié à la source). **Piste** : la base statistique de la BCT, pour un MBP6
  2018, voire avant.

### 2.2 P.71 2022 — TROUVÉ (nouvelle valeur, pas dans le cache)

- Le cache laisse 2022 vide : le texte du rapport « Balance des paiements 2022 » (p. 31, fichier
  `balance2022.pdf`) dit seulement des importations pour fabrication qu'elles « dépasser le cap
  des 20 milliards de dinars en 2022 ».
- **Source trouvée** : BCT, *Balance des paiements 2024*, `balance2024.pdf`, p. 31, figure 9,
  « Evolution des échanges commerciaux liés aux services de fabrication fournis sur des intrants
  physiques détenus par des tiers », « (En MDT) ». Étiquettes de la figure, de 2018 à 2024 :

| Année | Exportations (produits transformés) | Importations (pour fabrication) | Solde |
|---|---:|---:|---:|
| 2018 | 24 347 | 16 095 | 8 252 |
| 2019 | 26 695 | 17 059 | 9 636 |
| 2020 | 22 933 | 13 968 | 8 965 |
| 2021 | 27 034 | 16 530 | 10 505 |
| 2022 | 31 545 | 20 089 | 11 457 |
| 2023 | 35 101 | 20 673 | 14 428 |
| 2024 | 34 668 | 19 885 | 14 784 |

- **Contrôles**
  - Exportations − importations = solde, à 1 MDT près chaque année : 31 545 − 20 089 = 11 456.
  - Le solde est égal aux « Services de fabrication fournis sur des intrants physiques détenus
    par des tiers » du tableau 19 : 11 456,5 en 2022 (`balance2023.pdf`, p. 41) ; 14 427,8 en 2023.
  - Le texte donne 31,5 et 35,1 milliards (exportations 2022 et 2023) et 20,7 milliards
    (importations 2023), ce qui concorde.
- **P.71 2022** = biens, débits 2022 (`balance2023.pdf`, p. 41, tableau 19, colonne 2022 :
  « 1.1.a. Biens » 59 803,8) + 20 089 = **79 892,8 MD**. L'INS donne 81 258,9, soit une
  couverture de 98,3 %, dans la plage de 2015-2021.
- **Nature** : MBP6 ; valeur de figure, arrondie au MDT.
- Elle pourrait aussi remplacer, en 2018-2024, les montants au dixième de milliard tirés du texte
  (`sources/bct-produits-transformes.csv` sur `main` de tunisia-data). En 2023, la figure donne
  35 101 et 20 673, le texte 35 100 et 20 700.
- **Indice de révision** : le tableau 19 du `balance2022.pdf` donnait 59 954,6 pour les biens en
  débit de 2022 ; l'édition 2023 donne 59 803,8. Garder la dernière édition.

### 2.3 Avant 1994 — PARTIEL

- **1978-1992 : biens.** `bct-ra-bdp-1978-1996`, déjà dans le cache, a des lignes `retenu` pour
  1978-1992.
  - Postes : « Exportations de marchandises (FOB) », 372 (1978) à 3 567 (1992), et
    « Importations FOB », 734 à 5 376.
  - Rapports annuels de la BCT, chapitre « Les paiements extérieurs » ; par exemple RA 1992,
    p. 114, pour 1990.
  - Unité : MD **entiers**, tels qu'imprimés. Présentation antérieure au MBP5.
- **Services avant 1993.**
  - Le tableau publie transports, tourisme ou voyages, redevance-gaz, grands travaux et
    « autres ».
  - Il ne publie pas de total des services : « autres recettes courantes » mêle services et
    transferts. Ne pas reconstruire un total par différence sans règle écrite.
- **1965-1977.** Branche `donnees/bct-ra-bdp-1964-1977` de tunisia-data (commit `acee3f0`, worktree
  `tunisia-data-wt-bctbdp64`), **non fusionnée** dans `main`.
  - « Balance générale des paiements de la Tunisie avec les pays étrangers », RA 1965-1977.
  - **Unité : milliers de dinars.** Piège d'unité à ne pas raccorder sans division par 1 000.
  - Édition 1964 en dinars constants, non versée.
- **Attendu avant 2015** : bases 1997 (2005-2017) et 1983 (2001-2008) de l'INS, déjà lues par la
  sonde (C13). Ne jamais raccorder les bases.

### 2.4 D.1 reçue du reste du monde (lien avec S10)

- Pourquoi D.1 est « partiel » en 2015-2018 : la ligne manquante est
  `remunerations-recues-du-rdm` (BdP, MBP6, 2019-2024 seulement).
- En MBP5, la BCT ne publie que « Revenus du travail (Recettes) » : 5 035 MDT en 2019
  (`balance2021.pdf`, tableau de synthèse des paiements courants, MBP5). Ce poste mêle la rémunération des salariés et les envois de fonds : en
  MBP6, 2019, D.1 reçue 1 228,4 + envois de fonds 3 767,9 = 4 996,3.
- La ligne est en outre **incomparable** à l'attendu. La BdP donne 1 228,4 en 2019 ; l'INS met
  224,4 en emplois D.1 du reste du monde (rapport 0,18, `bct_bdp_passage_s2.csv` sur `main`).
  L'inclure gonfle D.1 d'environ 1 000 MD par an.
- **Ambigu** : signaler au comptable national et à l'auteur du registre.

## 3. S10 — Administrations locales et entreprises publiques : D.41, P.51g, D.1

### 3.0 Plafond : ce que S10 peut apporter

L'attendu est la somme des premiers rangs : sociétés non financières, sociétés financières,
administrations publiques, ménages, reste du monde. Les couvertures de 35 %, 33 % et 38 % ne
viennent pas surtout des collectivités ni des entreprises publiques.

| Opération, 2023 | Attendu total | Reconstruit | Administrations publiques (INS) | dont locales | Sociétés non financières | Sociétés financières |
|---|---:|---:|---:|---:|---:|---:|
| D.41 intérêts (emplois) | 15 215,0 (sans les administrations publiques ni les ménages, § 0.1) | 5 856,1 | 5 920 (`sous_ligne` 1) | 30 | 3 566 | 10 958 |
| P.51g FBCF | 23 537,2 | 9 147,0 | 5 346 | 436 | 9 929 | 532 |
| D.1 rémunérations (emplois) | 66 291,3 | 23 705,4 | 22 946 | 726 | 31 873 | 3 496 |

- **D.41** : la colonne « Administrations publiques » vient de la ligne `sous_ligne` 1, que
  l'attendu de la sonde exclut (§ 0.1). La colonne « Attendu total » (15 215,0) est la somme des
  emplois du reste du monde, des sociétés financières et des sociétés non financières.
  - Le reconstruit (État + communes, 5 856,1) couvre les intérêts versés par les administrations
    publiques (5 919,9 à la ligne `sous_ligne` 1 ; 5 828 dans le pivot par sous-secteur).
  - Le local pèse 30 MD.
  - La couverture de 35 % tient d'abord au filtre de la sonde, pas aux collectivités.
  - Gain maximal de S10 : les intérêts des entreprises publiques non financières, faute de série
    D.41 (§ 3.2).
- **P.51g** : la ligne « équipement » de l'État fait **187 %** de la FBCF de l'administration
  centrale en 2023 (9 147,0 contre 4 899). Elle contient le financement public (transferts aux
  entreprises et établissements) et les fonds du Trésor.
  - Ajouter l'investissement local ou celui des entreprises publiques ferait un **double compte**.
  - Il faut d'abord ramener l'État à ses investissements directs (§ 3.3).
- **D.1** : ajouter les 21 autres entreprises non financières du rapport du MF apporte au plus
  ≈ 1 560 MD en 2020, soit +3 points.

### 3.1 Administrations locales (communes)

Source : `finances-locales-communes-agregats`, déjà dans le cache.
- DGCT, données ouvertes, `tunisia-data/sources/finances-locales-communes.md`.
- Périmètre : **communes seules**, sans les conseils régionaux.
- Unité : MD.
- Statut : 2021 « situation au 25/12/2021 », exercice non clos ; 2023 « provisoire au
  10/01/2024 » ; autres années définitives.

**D.1 — TROUVÉ, déjà dans le registre** (`remunerations-collectivites`)
- Libellé « Rénumération » [sic] (classeur `Les-dépenses-ordinaires.xls`, feuille `dep`, relu),
  2008-2019.
- Puis section des dépenses de rémunération, somme des budgets par commune, 2020-2023.

| | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| DGCT (MD) | 369 | 405 | 430 | 450 | 544 | 619,1 | 672,0 | 693,2 | 689,4 |
| INS, administrations locales | 395 | 450 | 470 | 491 | 579 | 654 | 707 | 727 | 726 |
| Couverture | 93 % | 90 % | 91 % | 92 % | 94 % | 95 % | 95 % | 95 % | 95 % |

- **Rupture** : 2008-2019, agrégat DGCT arrondi à l'unité ; 2020-2023, somme des 350 communes au
  dinar. 2018-2019 existent dans les deux. Le cache retient l'agrégat jusqu'en 2019.
- Le reste de l'écart (5 à 10 %) est vraisemblablement celui des conseils régionaux et des
  cotisations imputées. **À confirmer.**

**D.41 — TROUVÉ 2018-2023 (déjà dans le registre) ; approximation possible pour 2015-2017 (nouvelle)**
- Communes (`interets_dette`, somme des budgets par commune) : 25,2 (2018), 26,2, 21,2, 28,7,
  28,7, 25,6 (2023).
- INS, administrations locales : 26, 27, 22, 29, 29, 30.
- 2015-2017 : la DGCT ne publie pas d'intérêts dans ses agrégats 2008-2019. Le classeur
  `Les-dépenses-ordinaires.xls` n'a que trois colonnes (rémunérations, moyens des services,
  interventions publiques), relues ; `depenses-ordinaires-gestion.xlsx` est identique.
- **Approximation candidate** (nouvelle, non versée) : intérêts reçus par la CPSCL, principal
  prêteur des collectivités.
  - Série `finances-locales-cpscl`, `interets_sur_prets`, déjà dans le cache.
  - Ligne « Intérêts sur les prêts accordés » de l'état de résultat, relue en dinars dans les
    états financiers de la CPSCL : `cpscl_etats_financiers_2016.pdf` à `_2018.pdf`, deuxième
    page (état de résultat) ; colonne N-1 de l'édition N+1 :
    - 2015 : 27 471 437 DT ;
    - 2016 : 26 830 512 DT ;
    - 2017 : 25 956 502 DT.
  - Recouvrement 2018-2023, CPSCL / communes / INS :
    - 2018 : 25,9 / 25,2 / 26 ;
    - 2019 : 27,5 / 26,2 / 27 ;
    - **2020 : 32,2 / 21,2 / 22** ;
    - 2021 : 29,2 / 28,7 / 29 ;
    - 2022 : 27,9 / 28,7 / 29 ;
    - 2023 : 27,3 / 25,6 / 30.
  - Écart à l'INS : −3 à +10 MD. L'INS suit la DGCT quand elles divergent (2020). La CPSCL compte
    des intérêts **courus** (droits constatés, prêteur), les communes des intérêts **payés**
    (caisse). La CPSCL publie aussi des « Intérêts sur prêts encaissés » (flux de trésorerie :
    20,9 en 2015, 21,9 en 2016, 21,5 en 2017).
  - L'erreur est bornée à ±10 MD sur une opération de 5 000 à 15 000 MD : sans effet sur la
    couverture de D.41.
- **Source qui remplacerait la CPSCL** : les intérêts payés par les communes en 2015-2017. Pistes
  non lues, toutes dans `data/raw/finances_locales/dgct_portail/` :
  - `RAPPORT-ANALYSE-CF.2019.pdf` ;
  - `analfinancom2020.pdf` ;
  - `التحاليل_المالية_على_البلديات_بعنوان_سنة_2018.pdf`.

**P.51g — PARTIEL (nouvelle ligne possible, pas dans le registre)**
- Candidats, 2018-2023 :
  - `depenses_developpement`, dépenses de développement du titre 2 : 263,5, 271,8, 224,7,
    283,4, 344,6, 301,9 ;
  - `investissements_directs` : 283,0, 344,1, 301,4, en 2021-2023 seulement.
- INS, administrations locales : 515, 463, 386, 426, 480, 436, soit une couverture de 51 à 72 %.
  2015-2017 : seulement le total du titre 2 (281, 275, 315), qui contient le remboursement du
  principal. Le contrôle `depenses_t2` 2018 = développement + remboursement + crédits transférés
  donne 333,5 contre 333.
- **Double compte** : les communes reçoivent des « subventions d'équipement » (173,7 à 474,9 MD)
  et des transferts de la CPSCL. Une partie de leur investissement est déjà dans
  l'« équipement » de l'État (financement public). Ne pas ajouter la ligne locale tant que l'État
  n'est pas ramené aux investissements directs.

### 3.2 Entreprises publiques

Source : rapports du ministère des Finances sur les entreprises publiques, annexés aux lois de
finances 2020 à 2025, `tunisia-data/data/raw/caisses/minfin/`. Séries
`entreprises-publiques-effectifs-par-entreprise`, `entreprises-publiques-fiches-entreprises` et
`entreprises-publiques-resultats-agreges`, toutes déjà dans le cache. Unité : « millions de
dinars courants ».

**D.1 — TROUVÉ 2018-2023 ; plafond chiffré ; 2015-2016 INTROUVABLE dans l'entrepôt**

Somme des `charges_personnel_md`, `derniere_edition=True`, par catégorie du cache :

| Catégorie (nombre d'entités) | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 |
|---|---:|---:|---:|---:|---:|---:|
| entreprise (40) | 3 236,4 | 3 474,8 | 3 625,8 | 3 692,8 | 3 819,3 | 3 484,1 |
| dont les 19 du registre | 1 835,5 | 1 972,0 | 2 062,4 | 2 130,8 | 2 208,9 | 2 290,3 |
| banque (5) | 490,7 | 525,4 | 515,2 | 627,3 | 654,6 | 706,0 |
| caisse sociale (3) | 300,5 | 318,1 | 328,8 | 323,1 | 322,3 | 416,1 |
| secteur financier (CPSCL, Poste) | 0,0 | 0,0 | 378,9 | 380,7 | 387,3 | 408,0 |

- Les 19 entités du registre ont une valeur chaque année de 2018 à 2023, dans les éditions
  LF 2022 (2018-2019), LF 2024 (2020) et LF 2025 (2021-2023). C'est la série que produirait la
  levée du blocage (§ 0). En 2016-2017, seules 5 et 12 entités ont une ligne, sans charges de
  personnel.
- **Ne pas additionner les catégories.** Les caisses sociales relèvent de la sécurité sociale
  (administrations publiques), les banques des sociétés financières. Les offices (céréales,
  commerce, huile, ONAS, OACA…) sont rangés par le registre hors du marchand (SCN 2008, § 22.29,
  22.34-22.35).
- Statut : pour les trois éditions, fiches « réalisé », « provisoire », « estimé », « probable »
  ou « comptes non approuvés », selon les entités.
- **Agrégat imprimé**, `entreprises-publiques-resultats-agreges`, ligne « charges de
  personnel » :
  - 2017 : 3 372,9 (78 entreprises, LF 2021, tableau 1, p. 20) ;
  - 2018 : 3 492,1 (77, LF 2022, tableau 2, p. 14) ;
  - 2019 : 3 770,31 (81, LF 2023, tableau 1, p. 21) ;
  - 2020 : 4 113,1 (88, LF 2024, tableau 1, p. 23) ;
  - 2021 : 4 144,1 (85, LF 2025, tableau 1, p. 13) ;
  - 2022 : 4 279,3 (85, idem).
  - **Rupture de périmètre chaque année** : 77 à 88 entreprises, liste non constante. Ne pas en
    faire une série sans fixer la liste.
- **2015-2016** : les rapports annexés aux LF 2018 et LF 2019 ne sont pas dans l'entrepôt
  (`data/raw/caisses/minfin/`, `data/raw/entreprises-publiques/rapports-ep-loi-finances/`
  listés). L'annexe LF 2020 (`annexe9_LF2020_entreprises_publiques_fr.txt`) est en arabe et porte
  sur 31 entreprises, sans tableau agrégé repéré par `grep` des libellés français (seconde voie
  non faite : recherche des libellés arabes). Voir Lacunes.

**D.41 — INTROUVABLE sous une forme compatible**
- `charges_financieres_nettes` (fiches, 39 à 42 entités) est **rejeté**. Il est net des produits
  financiers et inclut les pertes et gains de change : la somme vaut −312,9 MD en 2019 et
  2 811,1 en 2018. Ce n'est pas D.41.
- Aucune ligne « intérêts » ou « charges d'intérêts » n'existe dans les indicateurs des fiches
  (47 indicateurs, listés).
- Pistes : états financiers individuels, notes aux états financiers, ligne « charges
  financières », dont intérêts. Pour quelques grandes entreprises :
  - `steg-etats-financiers`, déjà dans le cache ;
  - `entreprises-publiques-comptes-primaires`, BVMT, sociétés cotées.

  Ce n'est pas un agrégat.

**P.51g — PARTIEL, non sommable en l'état**
- `investissements` (fiches) : 41 entités, 2018-2020 seulement (4 101,3 ; 3 245,4 ; 2 220,8).
- Statuts « provisoire », « probable », « estimé ». Le contenu du libellé (acquisitions
  d'immobilisations ou flux d'investissement) n'est pas vérifié. Mêmes réserves de double compte
  avec le financement public de l'État.

### 3.3 État : décomposition de l'« équipement » (pour corriger le double compte P.51g)

- **Série** : nouvelle au niveau des composantes. Le cache ne garde que le total
  (`budget-desagregation-nature`, `equipement_MDT`).
- **Source** : `~/projets/tunisia-data/data/raw/minfinances/repartition_depenses_LF2026.xls`.
  - MF, « Série répartition économique des dépenses », feuille `Rep eco dep`, « En MD », colonnes
    « réalisé ».
  - Catalogue `sources/minfinances-indicateurs-urls.csv`, l. 3, collecte du 2026-11-09.
  - Présentation de la loi organique 2004-42 (note (*)), conservée jusqu'en 2025.

| Rubrique (libellé imprimé) | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 « Dépenses d'Equipement » | 4 798,9 | 5 421,6 | 5 729,7 | 5 944,5 | 6 157,9 | 7 207,3 | 8 680,1 | 8 281,5 | 9 146,98 |
| 2.1 « Investisements Directs » [sic] | 2 355,9 | 2 795,9 | 2 570,3 | 2 792,0 | 2 713,0 | 3 020,0 | 2 918,0 | 2 653,0 | 3 361,45 |
| 2.2 « Financement Public » | 1 407,2 | 1 384,4 | 1 826,8 | 1 717,0 | 1 924,0 | 2 387,4 | 3 404,7 | 2 723,5 | 3 110,55 |
| 2.3 « Investissements de l'Etat sur Emprunts Extérieurs » | 493,9 | 645,5 | 673,0 | 706,5 | 668,9 | 849,0 | 1 559,6 | 1 709,1 | 1 988,8 |
| 2.4 « Fonds du Trésor » | 541,9 | 595,8 | 659,6 | 729,0 | 852,0 | 950,9 | 797,8 | 1 195,9 | 686,18 |
| INS FBCF, administration centrale | 4 156 | 4 495 | 4 764 | 4 665 | 4 497 | 5 086 | 4 620 | 4 162 | 4 899 |

Ces valeurs sont lues dans le classeur.
- Investissements directs seuls : 54 à 69 % de l'attendu de l'administration centrale.
- Avec les investissements sur emprunts extérieurs : 68 à 109 %, instable.
- La FBCF de l'administration centrale (INS) inclut celle des établissements publics
  administratifs, financée par le « financement public ». Aucune combinaison de rubriques n'est
  stable : **ambigu**.
- Question pour le comptable national : quelles rubriques du titre II passent en P.51g de
  l'administration centrale.

## 4. Nomenclatures et ruptures

| Objet | Nomenclature | Rupture | Effet sur la sommation |
|---|---|---|---|
| Attendu INS | SCN 2008, base 2015 ; libellés « Loyers nets des terres et redevances » (D.45), « Subventions sur les produits » (D.31) | Bases 1983 / 1997 / 2015 jamais raccordées (C13) ; la dernière édition révise les années récentes (2015-2016 édition 2015-2020 ; 2022-2025 édition 2021-2025) | Comparer à l'année et à l'édition de l'attendu |
| Redevance gazoduc, MF | Budgétaire, LOB 2004-42 ; libellé constant 1986-2025 | Reclassement des redevances pétrolières en recettes fiscales en 2012 ; séparation de la commercialisation des hydrocarbures à la LFC 2015 (note (**)) | Série homogène pour la redevance gazoduc depuis 2015 ; creux de 2015 à expliquer |
| Redevance gaz, BCT | MBP5 (« Autres transports ») puis MBP6 (« Autres modes de transport ») | Pas de changement de montant au passage | Ne s'additionne pas à la ligne MF (même flux) |
| Compensation | Budgétaire ; tableau de la BCT « Dépenses hors service de la dette » | RA 2020 → RA 2021 : passage de « Dépenses de fonctionnement » à « Dépenses d'intervention » (LOB 2019, présentation par nature) ; carburants : périmètre élargi en 2015 | Agrégat et trois postes au même libellé : sommables ; caisse, pas droits constatés |
| Balance des paiements | MBP5 jusqu'en 2018 (P.62, P.72) ou 2021 (P.61, P.71), MBP6 ensuite ; avant 1994, présentation antérieure au MBP5 | Travail à façon brut en MBP5, services de fabrication nets en MBP6 ; assurance brute en MBP5 ; 1965-1977 en milliers de dinars | P.61 et P.71 en MBP6 = biens + flux de transformation (figure 9, BdP 2024) ; P.72 : ne pas enchaîner 2018-2019 sans le dire |
| Comptes des communes | Budgets communaux (titres, catégories, sections ; parties et articles en 2022-2023) | FCCL supprimé en 2018 sous le même intitulé ; libellés des catégories 2 et 4 changés en 2023 ; agrégat DGCT (2008-2019) puis somme des communes (2018-2023) ; 2021 non clos, 2023 provisoire ; conseils régionaux absents | D.1 et D.41 : sommables ; D.45 : non |
| CPSCL | États financiers (droits constatés, prêteur) | Présentation du passif changée en 2012 ; retraitements N / N+1 (dernière édition retenue) | Approximation de D.41 local seulement, nommée comme telle |
| Entreprises publiques, rapports du MF | Fiches par entreprise, statut par fiche ; agrégats de 77 à 88 entreprises | Liste des entreprises changeante d'une édition à l'autre ; catégories mêlées (caisses sociales, banques, offices) | Sommer à liste fixe et par secteur SCN ; agrégats imprimés non enchaînables |
| Dépenses de l'État par nature | LOB 2004-42 (note (*)), présentation conservée jusqu'en 2025 dans le classeur | Passage à la LOB 2019 non visible dans le classeur : **à vérifier** avant de s'y fier pour 2021-2025 | Composantes sommables entre elles (2.1 à 2.5 = 2) |

## 5. Références candidates (aucune n'est versée ; les clés existent dans le catalogue de l'entrepôt)

- `minfin-recettes-non-fiscales-xls` : existe (catalogue du cache).
- `bct-balance-paiements` : existe. Éditions 2018, 2019, 2021, 2022, 2023, 2024 citées.
- `bct-ra-2016` à `bct-ra-2024` : vérifier leur présence dans `references.json` avant de les
  citer dans le précis. Le cache emploie déjà `bct-ra-2020` à `bct-ra-2025`.
- `minfin-repartition-depenses-xls` : existe (registre).
- `dgct-donnees-ouvertes` : existe (registre). États financiers de la CPSCL : clé à vérifier dans
  le catalogue `finances-locales-cpscl`.
- Lois de règlement 2017-2020 : lois n° 2024-18 à 2024-21 du 5 mars 2024, JORT du 7 mars 2024
  (n° 35). URL pist.tn à relever si l'on cite ; non citées comme source de valeur ici.

## 6. Lacunes (TODO)

1. D.31 : réalisé de compensation **dû par exercice** et apurements d'arriérés, 2020 et 2022.
   Cible : les fichiers de l'entrepôt énumérés au § 1.3, puis le rapport sur la compensation
   annexé aux LF 2022-2024.
2. D.31, 2018 : confirmer qu'il s'agit d'un réalisé d'année pleine et pas de la LFC.
3. D.45 : cause des écarts de 2018 (+19,3) et 2022 (−256,7) entre l'INS et le MF ; contenu du
   surplus du reste du monde chez l'INS par rapport à la BCT (2015-2022) ; saut de 2015 du D.45
   local de l'INS (246).
4. D.41 local 2015-2017 : lire `RAPPORT-ANALYSE-CF.2019.pdf`, `analfinancom2020.pdf` et l'analyse
   financière 2018 en arabe, avant de retenir la CPSCL.
5. Entreprises publiques 2015-2016 : rapports sur les entreprises publiques annexés aux LF 2018 et
   LF 2019, absents de l'entrepôt. Les chercher sur finances.gov.tn et dans les archives du web.
6. Entreprises publiques D.41 : aucune série d'intérêts bruts. Seule voie : notes aux états
   financiers, entreprise par entreprise.
7. P.72 avant 2019 en MBP6 : base statistique de la BCT (indice CEIC : 2018).
8. P.51g de l'administration centrale : rubriques du titre II retenues par l'INS (question pour le
   comptable national).
9. D.1 reçue du reste du monde : BdP 5,5 fois l'INS en 2019 ; ligne du registre à revoir par
   l'auteur.

## 7. Recherches infructueuses

Aucune fiche `docs/recherches.yml` n'est proposée : aucun texte du JORT n'est attendu ici.

- Compensation dans les lois de règlement : `jort_cache.db`, `titre LIKE '%règlement%budget%'`,
  publication ≥ 2014. Quatre lois trouvées (2017-2020), lues au fascicule (JORT n° 35 du
  7 mars 2024) : la compensation n'est pas isolée. Aucune conclusion n'est tirée sur
  l'existence des lois de règlement d'autres années : la requête arabe essayée ne retrouvait pas
  même les quatre lois connues.
- Intérêts des communes 2015-2017 : classeurs DGCT `Les-dépenses-ordinaires.xls`,
  `depenses-ordinaires-gestion.xlsx`, `open-data-CL-2018.xlsx` (catégories sans libellé
  d'intérêts) lus. Les rapports PDF de la DGCT ne sont pas lus.
- Rétropolation MBP6 : `bct_bdp_raccord_mbp5_mbp6.csv` (chevauchement 2019-2021 seulement),
  `data/raw/bct-stat/` (un seul fichier), une recherche web (CEIC, secondaire).

## 8. État

| Lot | Opération | État | Ce qui est dans le cache / ce qui est nouveau |
|---|---|---|---|
| S7 | D.45, administration centrale | **trouvé** (2015-2025) ; écarts de 2018 et 2022 ambigus ; 7 % (2015) à 69 % (2023) de l'attendu total D.45 | cache : `minfin-recettes-non-fiscales` ; bloqué par le résolveur (§ 0) |
| S7 | D.45, administrations locales | **ambigu** | candidats DGCT dans le cache, non sommables |
| S7 | D.31 | **trouvé** (2015-2023, 80 à 121 %, décalage de calendrier probable) | cache : `compensation-parts` (famille `budget`), relu ; bloqué par le résolveur et le signe (§ 0) |
| S8 | P.61, P.62, P.71, P.72, 1994-2024 | **trouvé** | cache : `bct-bdp-postes-s2` ; P.61 et P.62 sans attendu à cause du filtre `sous_ligne` (§ 0.1), pas de la source |
| S8 | P.71 2022 | **trouvé** (79 892,8 MD, MBP6, figure 9 de la BdP 2024) | nouveau |
| S8 | avant 1994 | **partiel** (biens 1978-1992 ; services sans total ; 1965-1977 non fusionné, en milliers de dinars) | cache : `bct-ra-bdp-1978-1996` ; branche tunisia-data non fusionnée |
| S8 | P.72 MBP6 avant 2019 | **introuvable** dans l'entrepôt (piste : base de la BCT) | — |
| S10 | D.1 local | **trouvé** (90 à 95 %) | cache : déjà dans le registre |
| S10 | D.41 local | **trouvé** 2018-2023 ; 2015-2017 par approximation CPSCL (±10 MD) | cache ; approximation nouvelle |
| S10 | P.51g local | **partiel** (2018-2023, 51 à 72 % ; risque de double compte) | cache, ligne nouvelle possible |
| S10 | D.1 des entreprises publiques | **trouvé** 2018-2023 (+≈ 1 560 MD au plus) ; 2015-2016 **introuvable** dans l'entrepôt | cache ; bloqué par le résolveur (§ 0) |
| S10 | D.41 des entreprises publiques | **introuvable** sous forme compatible | — |
| S10 | P.51g des entreprises publiques | **partiel** (2018-2020, contenu non vérifié) | cache |
| S10 | P.51g de l'État, ramené aux investissements directs | **ambigu** (54 à 109 % selon les rubriques) | nouveau (composantes du classeur MF) |

**Synthèse par lot** :
- **S7** : trouvé, sauf D.45 local, qui reste ambigu.
- **S8** : trouvé pour 1994-2024 et pour P.71 2022 ; partiel avant 1994.
- **S10** : partiel. Le gain plafonne à quelques points.
  - Pour D.41, la couverture de 35 % vient d'abord du filtre `sous_ligne` de la sonde, qui
    retire de l'attendu les intérêts des administrations publiques (§ 0.1).
  - Pour P.51g, c'est d'abord un double compte dans la ligne de l'État.
  - Pour D.1, l'écart restant est celui des sociétés privées.

Sources web consultées :
- [CEIC, Tunisia BPM6 Balance of Payments, annual](https://www.ceicdata.com/en/tunisia/bpm6-balance-of-payments-detailed-presentation-annual)
