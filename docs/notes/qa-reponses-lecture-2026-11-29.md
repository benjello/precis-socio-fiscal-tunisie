# Réponses de lecture aux questions QC1, QC2, QC8, QC9, QC31 (reconstruction QA)

Statut : 29 novembre 2026. Réponses tirées de la lecture des publications entreposées dans
`tunisia-data` (`data/raw/ins-publications/comptes-de-la-nation/`, `data/raw/caisses/cnss/`), couche
texte (`pdftotext -layout`) puis image pour les lignes en cause. Pages citées = pages imprimées
(elles coïncident avec la page du fichier dans toutes les éditions consultées). Montants en MD
courants, base 2015. Questions : `docs/notes/qa-questions-comptable-national.md`. Aucun fichier du
dépôt n'a été modifié ; aucun téléchargement.

## Récapitulatif

| N° | Réponse | Statut | Page |
|---|---|---|---|
| QC1 | Oui pour D.211, D.61, D.62, D.5, P.6 ; pour D.41, la règle « côté dominant » donne 22 554,1 alors que l'INS imprime 22 462,0 : l'écart est exactement la Correction SIFIM (−92,1) | établi par les pages imprimées 35, 36, 94 et 112 de l'édition 2021-2025 | p. 35, 36, 94, 112 |
| QC2 | La ligne 1 n'est ni une ligne d'opération de même rang ni un « dont » : c'est une composante imprimée en retrait et en italique, qui épuise la ligne parente d'un autre code ; l'indicateur `sous_ligne` ne la repère pas de façon fiable | établi par les pages imprimées 94, 102, 106, 107 (2021-2025) et la règle du script d'extraction | p. 94, 102, 106, 107 |
| QC8 | Aucun des 11 cas n'est un changement dans le temps : chaque libellé figure dans les six éditions, sur une page de secteur fixe ; 1 erreur imprimée (F.5), 2 troncatures d'extraction (B.11, B.5g), 1 cas mixte troncature et variante (D.5), 1 typographie (D.72), 6 variantes de libellé selon la page, sans changement de contenu | établi par les pages imprimées et les équilibres emplois = ressources (écart ≤ 0,2 MD, 2015-2025) | voir § QC8 |
| QC9 | Ce n'est pas une erreur d'extraction : « Compte de production » est imprimé par l'INS à la place de « Actions et titres d'OPC » dans cinq éditions, corrigé en 2021-2025 ; le cache garde en outre deux lignes pour cette case en 2021-2024 | établi par la page imprimée 84 (2020-2024, lue à l'image) et p. 86 (2015-2020), p. 84 (2017-2021 à 2021-2025) | p. 84, 86 |
| QC31 | Les 10,4 MD (2020) et 10,3 MD (2019) sont exactement les pensions des travailleurs de chantiers et des artistes : seule combinaison des dix régimes qui ferme à 0,05 MD les deux années ; ni ligne « ensemble », ni « non-assujettis » | non établi par une mention de la CNSS ; concordance arithmétique exacte, à l'arrondi | planches CNSS 2020 « Les pensions » et « Évolution des dépenses de prestations servies » ; 2018 « Les pensions (Année 2019) » |

## QC1. L'attendu par secteurs de premier rang, côté dominant, et les totaux imprimés

**Réponse.** La somme des secteurs de premier rang retrouve le total imprimé de l'INS pour D.211, D.61,
D.62, D.5 et P.6 ; pour D.41, elle le retrouve côté ressources, mais la règle du côté dominant retient
les emplois, qui excèdent le total imprimé de la Correction SIFIM.

**Statut.** Établi par les pages imprimées de l'édition 2021-2025 (« Opérations agrégées » p. 35-36 ;
« Impôts indirects nets de subventions sur les produits » p. 112 ; compte des APU, emplois, p. 94).

Comparaison, année 2023 (somme du cache `cnat-secteurs.csv`, secteurs `snf, sf, apu, menages, rdm`,
lignes `sous_ligne` 0 et 1, regroupées par `operation` comme le fait la sonde) :

| Opération | Emplois | Ressources | Côté dominant | Total imprimé (page) | Écart |
|---|---:|---:|---:|---:|---:|
| D.211 TVA | — | 10 404,7 | 10 404,7 | 10 404,7 (p. 112 « TVA non déductible » ; aussi p. 95) | 0,0 |
| D.61 cotisations sociales | 16 594,3 | 16 594,3 | 16 594,3 | 16 594,3 (p. 36 « Cotisations sociales ») | 0,0 |
| D.41 intérêts | 22 554,1 | 22 462,0 | 22 554,1 | 22 462,0 (p. 35 « Intérêts ») | +92,1 |

Pièces annexes, même édition : D.62 15 430,4 = p. 36 « Prestations sociales » ; D.5 16 774,9
(ressources ; emplois 15 532,2 + 1 242,6 sous un libellé tronqué, voir QC8) = p. 36 « Impôts
directs » ; P.6 79 417,9 = p. 35 « Exportation de biens & services », = P.61 62 824,1 + P.62 16 593,8.
D.211 n'a pas de ligne sur les pages 35-36 : le total imprimé est p. 112.

**D.41.** P. 94 (APU, emplois), la ligne « Revenus de la propriété » (5 827,8) se décompose en
« Intérêts » 5 919,9 et « Correction SIFIM » −92,1. Le total « Intérêts » de la p. 35 est net de
cette correction :

| Année | Emplois (Intérêts) | Correction SIFIM | Emplois corrigés | Ressources | Imprimé p. 35 |
|---|---:|---:|---:|---:|---:|
| 2021 | 15 163,3 | −72,3 | 15 091,0 | 15 091,1 | 15 091,1 |
| 2022 | 18 399,2 | −78,6 | 18 320,6 | 18 320,7 | 18 320,6 |
| 2023 | 22 554,1 | −92,1 | 22 462,0 | 22 462,0 | 22 462,0 |
| 2024 | 24 161,7 | −89,1 | 24 072,6 | 24 072,5 | 24 072,5 |
| 2025 | 24 780,0 | −117,1 | 24 662,9 | 24 662,9 | 24 616,8 |

L'identité emplois + correction SIFIM = ressources tient aussi de 2015 à 2020 dans le cache (écart
≤ 0,2 MD). P. 35, « Intérêts versés par les résidents » 21 770,8 = 3 566,1 + 10 957,7 + 5 919,9 +
1 419,2 − 92,1 : l'INS compte les intérêts versés nets de la correction. En 2025 (compte provisoire),
le total imprimé p. 35 s'écarte de 46,1 de la somme des comptes de secteurs : incohérence possible de
la publication pour une année provisoire, à noter dans les exceptions des contrôles, sans effet sur les
années définitives.

**Ce que la réponse change pour la sonde.** La lecture « premiers rangs, côté dominant » est conforme
aux totaux imprimés pour D.211, D.61, D.62, D.5 et P.6. Pour D.41, l'attendu conforme à la page est
22 462,0 (ressources, ou emplois plus la Correction SIFIM), non 22 554,1 : la couverture de D.41 est
calculée sur un attendu trop fort de 92,1 MD (0,4 %) en 2023. C'est une pièce pour QC3 (la correction
SIFIM fait partie des intérêts dans les totaux de l'INS) ; la décision de méthode reste à l'auteur.
Ligne en passant : la p. 35 imprime « Impôts indirects sur les produits » −2 119,6 en 2023, valeur
que je ne rapproche pas des comptes de secteurs (18 423,9 − 11 926,3 = 6 497,6, p. 112) ; non
examiné plus avant.

## QC2. La ligne `sous_ligne` 1 : ligne d'opération ou « dont » ?

**Réponse.** Les lignes marquées 1 sont des composantes imprimées en retrait et en italique sous une
ligne parente d'un autre code, dont elles épuisent la valeur ; ce ne sont pas des « dont » (parts), et
l'indicateur `sous_ligne` ne distingue pas ces composantes de façon fiable, parce qu'il est posé sur un
retrait de couche texte.

**Statut.** Établi par les pages imprimées 94, 102, 106 et 107 de l'édition 2021-2025 (lues à l'image
pour p. 94 et 106) et par la règle du script.

**La règle du script.** `sous_ligne` vient de `tunisia-data/scripts/extraire_cnat_secteurs.py`
(branche `main`), l. 195-205 : pour chaque bloc de compte d'une page, on prend le retrait le plus
fréquent de la couche texte (`Counter(...).most_common(1)`) et `sous_ligne = indent > retrait modal`.
`scripts/generate_cnat_secteurs.py` du précis le recopie sans le modifier. L'indicateur dépend donc de
la composition de chaque bloc, non de la hiérarchie imprimée.

**La page imprimée.**
- P. 94 (APU, emplois) : « Revenus de la propriété » 5 827,8 ; en retrait et en italique « Intérêts »
  5 919,9 et « Correction SIFIM » −92,1 ; 5 919,9 − 92,1 = 5 827,8. Même présentation pour la
  rémunération (« Salaires bruts », « Cotis. sociales à la charge des employeurs ») et les transferts.
- P. 106 (opérations avec l'extérieur, emplois) : « Exportation de biens & services » 79 417,9 ; en
  retrait et en italique « Exportation de biens » 62 824,1 et « Exportation de services » 16 593,8 ;
  la somme est exacte. « Revenus de la propriété » 3 438,3 = « Intérêts » 691,2 + « Revenus
  distribués » 649,4 + « Loyers des terrains et gisements » 2 097,7.
- P. 102 (ménages, emplois) : « Revenus de la propriété » 1 803,2 = « Intérêts » 1 419,2 + « Loyers
  nets des terres et redevances » 384,0.
- Les vrais « dont » de l'INS portent le mot : p. 35, « Dont impôts sur les importations », « dont
  versés à l'extérieur », « dont reçus de l'extérieur ». Recherche du mot « dont » (`grep -i '\bdont\b'`)
  sur les pages de comptes de secteur (repérées par l'en-tête « Opérations et soldes comptables »,
  24 pages par édition, p. 80-112) des six éditions 2015-2020 à 2021-2025, le 29/11/2026 : zéro
  occurrence.

**L'indicateur ne suit pas la page.** Pour une même présentation imprimée (composante en retrait sous
« Revenus de la propriété ») :

| Ligne (2023) | Page | `sous_ligne` |
|---|---|---:|
| APU emplois, Intérêts 5 919,9 | p. 94 | 1 |
| Ménages emplois, Intérêts 1 419,2 | p. 102 | 1 |
| Reste du monde emplois, Intérêts 691,2 | p. 106 | 0 |
| APU ressources, Intérêts 353,2 | p. 95 | 0 |
| SF ressources, Intérêts 14 485,2 | p. 87 | 1 |
| SNF emplois, Intérêts 3 566,1 | p. 84 | 0 |
| APU emplois, Salaires bruts 18 837,7 | p. 94 | 0 |
| Ménages emplois, Salaires bruts 5 950,6 | p. 102 | 1 |
| Reste du monde emplois, Exportation de biens 62 824,1 / de services 16 593,8 | p. 106 | 1 |
| Reste du monde ressources, Importation de biens 77 435,9 / de services 11 041,1 | p. 107 | 0 |

Le retrait des lignes p. 84, 87 et 95 a été vérifié dans la couche texte (« Intérêts » en retrait sous
« Revenus de la propriété ») ; les p. 94 et 106 l'ont été à l'image. Les deux dernières lignes du
tableau expliquent l'état d'avant le 29/11 : avec le filtre « 0 seul », P.71 et P.72 avaient un
attendu, P.61 et P.62 n'en avaient pas, pour une présentation imprimée identique.

Sur la p. 94, « Autres impôts sur la production » est imprimé avec un léger retrait mais sans italique :
c'est une ligne de premier niveau, et son retrait suffit à faire du retrait 1 le retrait modal du bloc
« Compte d'exploitation », d'où `Salaires bruts` à 0 pour les APU.

**Ce que la réponse change pour la sonde.** Garder les lignes 0 et 1 (correction C2 bis) est correct
pour D.41, P.61 et P.62 : ces lignes sont la seule ligne imprimée de leur code dans la case, et le
parent porte un autre code (D.4, P.6), regroupé sous une autre `operation`. Il n'y a pas de double
compte tant que l'invariant « une ligne par case (secteur, côté, opération, année) » tient ; il tient
en base 2015 sauf pour F.5 des SNF en emplois (QC9). L'attendu P.61 = 62 824,1 et P.62 = 16 593,8
(2023) est conforme à la page. L'attendu D.41 l'est aux réserves de QC1 (Correction SIFIM). Le vrai
contrôle à porter dans la sonde est l'unicité de la ligne par case, non la valeur de `sous_ligne`.
Le commentaire de `qa_reconstruction_couverture.py` (l. 41-43) reste exact dans son effet.

## QC8. Les 11 opérations « à examiner » de la base 2015

**Réponse.** Aucun changement de libellé n'est un changement dans le temps : chaque variante figure
dans les six éditions de la base 2015 (2015-2020 à 2021-2025), sur une page de secteur fixe ; les
variantes tiennent à la page, et aucune ne change le contenu, sauf l'erreur imprimée de F.5.

**Statut.** Établi par les pages imprimées citées ci-dessous et par les équilibres emplois = ressources
des secteurs de premier rang, calculés sur le cache : écart ≤ 0,2 MD chaque année 2015-2025 pour D.45,
D.92, F.6, D.72, D.75 et D.5.

Méthode : pour chaque opération, liste des libellés avec les secteurs, côtés, éditions et pages qui les
portent (`cnat_secteurs.csv` de `tunisia-data`, branche `main`), puis lecture de la page.

| Opération | Libellés | Où (2021-2025) | Classement | Appui |
|---|---|---|---|---|
| F.5 `actions_opc` | « Actions et titres d'OPC » (deux apostrophes) / « Compte de production » | partout / SNF emplois p. 84 | erreur imprimée, voir QC9 | p. 84 lue à l'image |
| D.92 `aides_investissement` | « Subventions d'investissement » / « Aides à l'investissement à recevoir » | APU emplois p. 94, SNF et ménages ressources / entreprises individuelles ressources p. 105 | variante de page | équilibre 2023 : 1 011,8 = 391,8 + 620,0 ; la ligne des entreprises individuelles (26,4) est une part des ménages (620,0), hors premier rang |
| D.5 `impots_courants` | « Impôts courants sur les revenus et le patrimoine » / « … patri- » / « Impôts directs » | partout / SF emplois p. 86 / entreprises individuelles emplois p. 104 | troncature d'extraction (« patri- », césure sur deux lignes p. 86) ; variante de page (« Impôts directs ») | p. 36 emploie « Impôts directs » pour le total 16 774,9 = somme D.5 |
| D.72 `indemnites_assurance_dommages` | « Indemnités d'assurance-dommages » / « Indemnités D'Assurance-Dommage » | partout / sociétés d'assurance emplois | typographie | équilibre ≤ 0,2 MD |
| D.45 `loyers` | « Loyers nets des terres et redevances » / « Loyers des terrains et gisements » | secteurs résidents / reste du monde p. 106-107 | variante de page | équilibre 2023 : emplois 508,5 + 384,0 + 2 097,7 = 2 990,2 ; ressources 6,9 + 2 227,8 + 656,4 + 99,3 = 2 990,4 : les deux libellés forment une seule opération |
| P.1 `production` | « Production des biens et services » / « Production » | APU, ménages / institutions de crédit et assurances, p. 89 | variante de page | p. 89 : « Production » 6 461,6 = marchande 2 166,8 + non marchande 168,3 + SIFIM 4 126,5 : c'est le total de production |
| P.13 `production_non_marchande` | « Production des services non marchands » / « Production non marchande » (deux casses) | APU / SF, ménages | variante de page | même code, même position dans le compte de production |
| F.6 `provisions_assurance` | « Provisions techniques d'assurance(s) » / « Réserves techniques d'assurances » | APU, SNF, SF, ménages / APU locales, sécurité sociale, assurances, crédit | variante de page | équilibre ≤ 0,1 MD |
| B.11 `solde_echanges_exterieurs` | « … de Biens & Services » / « … de Biens » | reste du monde emplois p. 106 / ressources p. 107 | troncature d'extraction : p. 107 imprime le libellé sur deux lignes, les chiffres sur la première, et la règle de recollage ne s'applique qu'à une ligne de chiffres sans libellé | même valeur des deux côtés (9 059,0 en 2023) |
| B.5g `solde_revenus_primaires` | « … / Revenu national » / « … / Revenu » | partout / SF emplois p. 86 | troncature d'extraction (« national » à la ligne suivante, p. 86) | — |
| D.75 `transferts_courants_divers` | « Autres transferts courants divers » (deux casses) / « Transferts courants divers » | partout / entreprises individuelles emplois p. 104 | variante de page | équilibre ≤ 0,2 MD |

**Ce que la réponse change pour la sonde.** En base 2015, les 11 opérations se comparent sans rupture
sur 2015-2025 : la sonde `qa_nomenclatures.py` peut les reclasser (« page » ou « extraction ») au lieu
de « à examiner », avec la réserve de P.1 notée dans les lacunes. Rien ne change pour D.41, P.61, P.62. Les bases 1997 et 1983 (11 et 21 cas) n'ont
pas été examinées ici : là, des changements dans le temps sont possibles (SCN 1968/1993).

## QC9. « Compte de production » sur l'opération de titres F.5

**Réponse.** Ce n'est pas une erreur d'extraction : l'INS imprime « Compte de production » à la place
de « Actions et titres d'OPC » dans le compte financier des sociétés non financières, emplois, de
l'édition 2015-2020 à l'édition 2020-2024 ; l'édition 2021-2025 rétablit le libellé.

**Statut.** Établi par la page imprimée 84 de l'édition 2020-2024, lue à l'image (ligne entre
« Crédits » et « Provisions techniques d'assurance », valeurs −15,2 ; 629,0 ; 660,4 ; −420,2 ;
1 096,7) ; même libellé dans la couche texte de 2015-2020 p. 86, 2017-2021, 2018-2022 et 2019-2023
p. 84. P. 84 de 2021-2025 : « Actions et titres d'OPC » 629,0 ; 660,4 ; 1 711,9 ; 1 820,9 ; −2 597,0.
Les valeurs communes 2021-2022 (629,0 ; 660,4) confirment qu'il s'agit de la même ligne.

**Défaut du cache, à signaler.** `scripts/generate_cnat_secteurs.py` dédoublonne sur
`["secteur", "cote", "operation", "libelle_ins", "annee"]`. Le libellé faisant partie de la clé, la
case SNF / emplois / F.5 garde deux lignes en 2021-2024 : celle de 2020-2024 (« Compte de
production ») et celle de 2021-2025. En 2023, la valeur périmée −420,2 coexiste avec 1 711,9 ; en 2024,
1 096,7 avec 1 820,9. C'est le seul cas de double ligne par case en base 2015 dans le cache (8 lignes).
Correction possible : corriger le libellé dans le dictionnaire ou retirer `libelle_ins` de la clé ;
non faite ici.

**Ce que la réponse change pour la sonde.** Aucun effet sur D.41, P.61, P.62. Une sonde qui comparerait
F.5 des SNF additionnerait deux valeurs en 2021-2024.

## QC31. Les 10,5 MD entre les dix régimes de la CNSS et la planche

**Réponse.** L'écart n'est dû ni à une ligne « ensemble des régimes » ni aux « non-assujettis » : il
égale, à l'arrondi, les pensions des travailleurs de chantiers (convention) et des artistes, créateurs
et intellectuels, que la planche d'évolution des dépenses semble exclure en 2019 et 2020.

**Statut.** Non établi par une mention de la CNSS ; concordance arithmétique exacte à l'arrondi, unique
parmi les 1 024 combinaisons des dix régimes.

**Lectures.**
- Somme des dix régimes (`cnss_pensions_par_regime.csv`, lignes « dépenses de pensions » ; planche
  2020 « Les pensions », `2020/15_Les_pensions.pdf`) : 4 024,007 MD, et non 4 024,1. La répartition par
  nature de pension du même document somme à 4 024,028 ; les parts imprimées sont calculées sur ce total
  (RSNA 3 340,044 / 4 024,0 = 83,00 %). Les lignes « ensemble des régimes » du CSV sont la ventilation
  par nature, non un total ajouté aux régimes. « Non-assujettis » : une seule ligne dans le CSV
  (2019, actifs, 925 personnes), aucune ligne de pensions ; zéro occurrence de « assujetti » dans la
  couche texte de `2020/15_Les_pensions.pdf` (recherche du 29/11/2026).
- Planche « Évolution des dépenses de prestations servies » (`2020/12_…pdf`) : segment Pensions
  4 013,6 ; la barre ferme sur son total : 4 013,6 + 73,8 + 72,5 + 22,1 + 1,9 = 4 183,9 (imprimé
  4 184,0) ; 2019 : 3 635,6 + 78,5 + 76,2 + 18,2 + 2,8 = 3 811,3 (imprimé 3 811,3). Ce n'est pas une
  erreur de lecture de la planche.
- Somme des dix régimes moins chantiers et artistes : 2020 : 4 024,007 − 9,800 − 0,568 = 4 013,639
  (planche 4 013,6) ; 2019 (planche « Les pensions (Année 2019) », `2018/Tab12-fr.pdf`) :
  3 645,856 − 9,667 − 0,603 = 3 635,586 (planche 3 635,6). Recherche exhaustive des sous-ensembles à
  retirer à 0,05 MD près : un seul, le même les deux années.
- 2016 et 2017 : la somme des dix régimes égale la planche (2 631,485 et 2 916,585 contre 2 631,5 et
  2 916,6). La rupture se place donc en 2018 ou 2019 ; le fichier 2018 par régime
  (`cnss_annuaire_2018_regimes_pensions_brut.csv`) ne porte pas le RSNA et ne permet pas de la situer.
- La note de collecte `qa-collecte-caisses-2026-11-29.md` (§ pensions par régime) jugeait l'égalité
  « pas exacte » : elle l'est à l'arrondi de la planche.
- La planche « Répartition des titulaires de pensions par régime » 2020 ne liste pas les chantiers
  (elle liste les artistes, 173 titulaires) ; indice, non preuve.

**Ce que la réponse change pour la sonde.** Prendre la somme des dix régimes (4 024,0) plutôt que la
planche (4 013,6) ajoute 10,4 MD au reconstruit D.62 de la CNSS en 2020, soit moins de 0,1 % de D.62 ;
sans effet sur D.41, P.61, P.62.

## Lacunes et suites

- QC3 n'est pas tranchée : la page montre que les totaux de l'INS incluent la Correction SIFIM dans
  les intérêts ; la convention de la sonde reste à décider par l'auteur.
- Écart de 46,1 MD sur D.41 en 2025 (provisoire) entre p. 35 et les comptes de secteurs : à porter
  aux exceptions des contrôles de `tunisia-data` après relecture.
- Ligne p. 35 « Impôts indirects sur les produits » (−2 119,6 en 2023) non rapprochée.
- Dédoublonnage du cache sur `libelle_ins` (QC9) : correction à faire dans le dépôt de données ou le
  script de génération, par son auteur.
- QC8 pour les bases 1997 et 1983 : non examiné.
- P.1 éclaté sur plusieurs `operation` : l'opération `production` des secteurs de premier rang ne
  couvre que les APU et les ménages (111 508,2 en 2023, contre 269 906,6 imprimé p. 35) ; les lignes de
  production des SNF et des SF portent d'autres identifiants. Le classement « variante de page » vaut
  pour les deux libellés comparés, pas comme feu vert pour un attendu P.1. Sans effet sur D.41, P.61,
  P.62.
- Question à la CNSS : pourquoi la planche des dépenses exclut-elle, en 2019-2020, les pensions des
  chantiers et des artistes (QC31) ?

## À verser

Aucun téléchargement : toutes les pièces lues étaient déjà dans `tunisia-data/data/raw/`
(`ins-publications/comptes-de-la-nation/` éditions 2015-2020 à 2021-2025 ; `caisses/cnss/2018/`,
`caisses/cnss/2020/`).
