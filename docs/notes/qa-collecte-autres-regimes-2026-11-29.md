# Collecte QA : autres régimes (S5) et cotisations imputées (S6)

Note de collecte du 29 novembre 2026, lots S5 et S6 de `docs/notes/qa-sources-manquantes.md`.
Elle répond à la question C10 de `docs/notes/qa-choix-pour-le-comptable-national.md`. Aucune
valeur n'a été versée au cache, ni à `postes-comptables.csv`.

> **Correction du 29/11/2026 (tenant de la liste).** « RNSA », dans la demande, était une faute de
> frappe pour **RSNA** : le régime des salariés non agricoles, un régime de la CNSS (précis,
> `#sec-rsna` ; séries `cnss-rsna-taux-equilibre`, `rsna-actualisation-salaires`). Il est déjà dans
> les chiffres de la CNSS et n'est pas un « autre régime ». La glose « non-salariés agricoles »
> plus bas est inexacte. Le RTNS existe en deux variantes (secteur agricole, décret n° 95-1166 ; secteur non
> agricole) et le régime des faibles revenus relève de la loi n° 2002-32 (précis, `#sec-cot-rtfr`) : tous
> sont des régimes de la CNSS, déjà dans ses totaux (`docs/notes/qa-choix-pour-le-comptable-national.md`, C17). Le résultat
> négatif sur « RNSA » est donc sans portée. « CRCD », cité par erreur dans la demande initiale, est retiré : l'auteur ne le connaît pas et il ne sert à aucun calcul (29/11/2026).

## 0. Constat préalable : l'attendu de la sonde porte sur l'économie totale, par construction

La règle de la sonde est donnée au § 1 de `qa-choix-pour-le-comptable-national.md` : une opération
est « la somme des secteurs de premier rang `snf, sf, apu, menages, rdm`, du côté dominant ».
L'attendu D.61 de `precis/fr/_dev/qa-d61.csv` (13 272,2 MD en 2020) est la ligne « Cotisations
sociales » du tableau « OPÉRATIONS AGRÉGÉES (suite) » (édition 2020-2024, p. 36). C'est aussi la
ligne D.61 « emplois » des ménages dans `cnat-secteurs.csv`. Ce n'est pas le D.61 reçu par les
administrations publiques (APU), qui vaut 12 313,6 MD la même année. De même, l'attendu D.62
(12 393,3 MD en 2020) est le total de l'économie, égal aux « Prestations sociales en espece »
reçues par les ménages. Les 13 à 17 % qui manquent sur D.61 et les 8 à 14 % qui manquent sur D.62
ne viennent donc pas surtout de caisses inconnues. Ce n'est pas une erreur : l'attendu est celui de
l'économie totale par construction, alors que le reconstruit ne couvre que les trois caisses de
S1314. L'écart comprend donc, par structure, les régimes hors APU, qui correspondent à des
sous-lignes que l'INS publie (§ 1 et § 3). La question A23 de
`questions-expert-comptabilite-nationale.md` reçoit ainsi une réponse chiffrée (§ 3.1) ; A7 (D.122
dans les rémunérations) est éclairée par le § 2.

## 1. S6 — Cotisations effectives et imputées : les montants publiés

### Trouvé : la ventilation pour l'économie totale, dans toutes les éditions en base 2015

- **Source** : INS, *Les comptes de la nation*, tableau « O P E R A T I O N S A G R E G E E S
  ( s u i t e ) », « Valeurs en millions de Dinars ». La page est **p. 38** dans l'édition
  2015-2020 (base 2015) et **p. 36** dans les éditions 2017-2021, 2018-2022, 2019-2023, 2020-2024
  et 2021-2025. Les folios ont été vérifiés page par page.
- **Copies locales** (non versionnées) :
  `~/projets/tunisia-data/data/raw/ins-publications/comptes-de-la-nation/<édition>.pdf`, catalogue
  `sources/ins-publications-urls.csv`. Empreintes SHA-256 relevées le 29/11/2026 :
  2015-2020-base-2015 `9b1ece3d…a48ffa2` ; 2017-2021 `9a7af171…6d025e3f` ; 2018-2022
  `180da43e…a148381bc7539e49e0f5fda2b4` ; 2019-2023 `10d4e0ec…fc22` ;
  2020-2024 `6fda4582…f626` ; 2021-2025 `b2fc75fd…773e`. Les empreintes complètes se recalculent
  par `sha256sum`.
- **Clé de citation** : `ins-cnat-2015`, déjà présente dans `precis/fr/references.json`. Elle
  couvre l'ensemble des éditions de 2001-2005 à 2021-2025 ; l'édition et la page se donnent dans le
  locator.
- **Unité** : millions de dinars courants. **Statut** : chaque année provient de l'édition la plus
  récente qui la porte, selon la même règle que `cnat-secteurs.csv`. Dans ces éditions, 2015-2023
  sont toutes imprimées sans astérisque, donc définitives.

Les libellés sont recopiés tels qu'ils sont imprimés. Les valeurs ont été relues dans le texte
extrait des PDF (MD) :

| Année | Édition | « Cotisations sociales » | « Cotisations sociales effectives » | « Cotisations sociales imputées » |
|---|---|---:|---:|---:|
| 2015 | 2015-2020, p. 38 | 8 312,9 | 7 632,8 | 680,1 |
| 2016 | 2015-2020, p. 38 | 9 441,6 | 8 658,5 | 783,1 |
| 2017 | 2017-2021, p. 36 | 10 176,9 | 9 231,3 | 945,5 |
| 2018 | 2018-2022, p. 36 | 10 870,3 | 9 816,3 | 1 054,1 |
| 2019 | 2019-2023, p. 36 | 12 228,1 | 11 237,7 | 990,4 |
| 2020 | 2020-2024, p. 36 | 13 272,2 | 12 270,9 | 1 001,3 |
| 2021 | 2021-2025, p. 36 | 13 970,4 | 12 848,7 | 1 121,7 |
| 2022 | 2021-2025, p. 36 | 15 839,9 | 14 424,5 | 1 415,4 |
| 2023 | 2021-2025, p. 36 | 16 594,3 | 14 902,1 | 1 692,3 |

| Année | « Prestations sociales » | « Prestations de sécurité sociale en espèces » | « Prestations d'assurance sociale » | « Prestations assurance sociale directe d'employeur » | « Autres prestations sociales en espèces » |
|---|---:|---:|---:|---:|---:|
| 2015 | 7 059,8 | 5 642,6 | 204,0 | 680,1 | 533,1 |
| 2016 | 8 172,2 | 6 575,7 | 235,8 | 783,1 | 577,6 |
| 2017 | 8 979,1 | 7 204,7 | 262,3 | 945,5 | 566,5 |
| 2018 | 10 124,3 | 8 272,5 | 267,9 | 1 054,1 | 529,8 |
| 2019 | 11 596,7 | 9 600,6 | 303,2 | 990,4 | 702,5 |
| 2020 | 12 393,3 | 10 322,3 | 326,4 | 1 001,3 | 743,3 |
| 2021 | 12 835,6 | 10 570,0 | 351,8 | 1 121,7 | 792,1 |
| 2022 | 14 382,7 | 11 692,0 | 404,4 | 1 415,4 | 870,9 |
| 2023 | 15 430,4 | 12 589,7 | 457,7 | 1 692,3 | 690,8 |

La même ventilation figure dans les éditions de la base 1983 : l'édition 2013-2017 porte des
« Cotisations sociales imputées » de 669,7 MD la première année. Elle n'est **pas raccordée** à la
série ci-dessus (voir § 5).

### Révisions des « Cotisations sociales imputées » d'une édition à l'autre (MD)

| Année | 2015-2020 | 2017-2021 | 2018-2022 | 2019-2023 | 2020-2024 | 2021-2025 |
|---|---:|---:|---:|---:|---:|---:|
| 2019 | 1 118,2* | 990,4 | 990,4 | 990,4 | — | — |
| 2020 | 1 186,8** | 1 043,2* | 1 001,3 | 1 001,3 | 1 001,3 | — |
| 2021 | — | 1 079,4** | 1 115,8* | 1 121,7 | 1 121,7 | 1 121,7 |
| 2022 | — | — | 1 305,1** | 1 412,3* | 1 415,4 | 1 415,4 |
| 2023 | — | — | — | 1 630,2** | 1 691,2* | 1 692,3 |

\* semi-définitif ; \*\* provisoire. Cela intéresse S9. La première estimation provisoire de 2020 (1 186,8) dépasse de 18,5 % la valeur
définitive (1 001,3) ; l'estimation semi-définitive de 2019 (1 118,2) dépasse la sienne de 12,9 %
(990,4). Le sens de la révision n'est pas constant : l'estimation provisoire de 2023 (1 630,2) a été
relevée à 1 692,3, soit une première estimation inférieure de 3,7 %.

### Trouvé : D.61 reçu et D.62 versé par secteur (tableaux des comptes des secteurs)

Dans les comptes des secteurs, D.61 et D.62 ne sont **pas** ventilés entre effectif et imputé.
Les montants par secteur figurent dans les tableaux EMPLOIS et RESSOURCES de chaque secteur et
sous-secteur, et dans le tableau « C O T I S A T I O N S S O C I A L E S R E C U E S P A R L E S
S E C T E U R S I N S T I T U T I O N N E L S » / « PRESTATIONS SOCIALES EN ESPÈCE VERSÉES… ». Ce
tableau est à la **p. 116** de l'édition 2015-2020 et à la **p. 114** de l'édition 2021-2025 ; il
n'y a pas de ventilation par sous-secteur des APU. Folios des comptes de sous-secteurs, vérifiés dans
2015-2020 et 2021-2025 : sociétés d'assurance pp. 92-93 / 90-91 ; administration centrale pp. 98-99
/ 96-97 ; collectivités locales pp. 100-101 / 98-99 ; organismes de sécurité sociale pp. 102-103 /
100-101. Les valeurs de `cnat-secteurs.csv` utilisées au § 2 ont été recontrôlées dans le texte
des éditions 2015-2020, 2017-2021, 2018-2022, 2019-2023, 2020-2024 et 2021-2025 ; toutes
concordent.

### S6 — Méthode : ce qu'on observe et ce qui n'est pas documenté

- **Ce qu'on observe dans les chiffres** : chaque année, « Cotisations sociales imputées » =
  « Prestations assurance sociale directe d'employeur ». Les deux valeurs sont identiques dans
  toutes les éditions lues. Dans les secteurs, les sociétés non financières, les institutions de
  crédit, les auxiliaires financiers, les collectivités locales et les ménages reçoivent en D.61
  exactement ce qu'ils versent en D.62. Les cotisations imputées sont donc mesurées par les
  prestations que l'employeur verse directement. C'est **une lecture des chiffres, pas une méthode
  déclarée par l'INS**.
- **Introuvable : un texte de méthode.** Recherche faite le 29/11/2026 dans le texte intégral :
  - voie 1, documents déjà dans l'entrepôt : chapitre « Éléments de méthodologie » des éditions
    2015-2020 et 2021-2025 ; note de synthèse du changement de base
    (`INS_2021-08-15_note_changement_de_base_2015.pdf`) ; présentation SCNT97
    (`INS_2021-03_cnat_presentation_SCNT97.pdf`). Libellés cherchés : « imput », « cotisation »,
    « D611 / D612 / D613 / D614 », « supplément ».
  - voie 2, sur le web : INS, *Série méthodes statistiques* (12 p.), et M. Frigui et P. Muller,
    « Le changement de base des comptes nationaux de la Tunisie », *Statéco* n° 113 (24 p.).
    Aucun des deux ne traite des cotisations imputées.
  - Seul élément de méthode trouvé : la présentation SCNT97 (p. 18) signale une « note technique »
    sur le passage des droits de caisse aux droits constatés pour les impôts et les cotisations
    sociales. Cette note n'a pas été localisée.
  - Aucune ligne D.614 (suppléments de cotisations des ménages) ni ventilation D.611 / D.613
    n'apparaît dans les éditions 2015-2020 à 2021-2025 : « supplément » n'y renvoie qu'à
    l'assurance-dommage.
  - Le recensement complet des tableaux de toutes les éditions, exigé par
    `docs/procedures/affirmer-une-absence.md` § 1, n'a pas été refait. Cette absence reste donc une
    question, pas un fait : elle est à verser à `docs/notes/questions-expert-comptabilite-nationale.md`
    (« méthode d'estimation des cotisations imputées des APU ; note technique droits constatés »).
- La méthode déclarée dans les éditions 2021-2025 (p. 15) donne les sources des comptes des APU :
  « les recettes et les dépenses détaillées de l'Etat et des collectivités locales et les états
  financiers des caisses de sécurité sociales ». Elle décrit l'Administration centrale comme « l'État
  (au sens de la comptabilité nationale) et les établissements publics non administratifs (EPNA) à
  compétence nationale, en particulier les hôpitaux publics ». Aucune liste des caisses classées en
  S1314 n'est donnée ; c'est la lacune L-s1.2 de l'entrepôt, toujours ouverte.

## 2. Ventilation par secteur reconstituée par identité comptable (estimation)

**Nature** : une **reconstitution**, pas une donnée publiée. L'INS ne publie la ventilation entre
effectif et imputé que pour l'économie totale. Hypothèses :

- (H1) pour les sociétés non financières, les institutions de crédit, les auxiliaires financiers,
  les collectivités locales et les ménages, D.61 reçu = D.62 versé = imputé ;
- (H2) « Prestations de sécurité sociale en espèces » est entièrement versé par S1314 ; l'excédent
  de D.62 de S1314 est imputé ;
- (H3) « Prestations d'assurance sociale » est entièrement versé par les sociétés d'assurance ;
  l'excédent est imputé ;
- (H4) « Autres prestations sociales en espèces » est entièrement versé par l'administration
  centrale ; le reste de son D.62 est imputé.

**Contrôle** : la somme des imputés reconstitués retombe sur le total publié à 0,1 MD près chaque
année (680,2 pour 680,1 ; 1 692,3 pour 1 692,3). La somme des effectifs retombe aussi sur le total
publié à 0,1 MD près. C'est **une équation de contrôle par grandeur** : elle valide les sommes,
pas la répartition entre secteurs. Script : scratchpad de session, `ident.py`, non versionné ; il
lit `cnat-secteurs.csv` et les valeurs du § 1.

| Année | S1314 effectif | S1314 imputé | Admin. centrale effectif | Admin. centrale imputé | Coll. locales imputé | Assurances effectif (= « Prestations d'assurance sociale ») | Assurances imputé | Inst. crédit | Aux. fin. | SNF | Ménages |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 7 237,6 | 6,3 | 191,2 | 293,0 | 9,9 | 204,0 | 6,8 | 26,8 | 2,7 | 289,2 | 45,5 |
| 2016 | 8 207,9 | 6,6 | 214,8 | 332,8 | 11,2 | 235,8 | 6,8 | 29,7 | 2,6 | 337,0 | 56,3 |
| 2017 | 8 737,5 | 7,3 | 231,5 | 357,4 | 11,8 | 262,3 | 8,1 | 34,3 | 2,9 | 389,2 | 134,7 |
| 2018 | 9 208,5 | 49,6 | 339,8 | 344,4 | 12,3 | 267,9 | 8,2 | 37,1 | 3,1 | 453,9 | 145,5 |
| 2019 | 10 656,4 | 6,8 | 278,0 | 307,2 | 10,4 | 303,2 | 8,5 | 39,6 | 2,4 | 465,4 | 150,2 |
| 2020 | 11 657,9 | 7,0 | 286,7 | 350,2 | 11,8 | 326,4 | 8,8 | 41,2 | 2,6 | 432,0 | 147,7 |
| 2021 | 12 190,2 | 7,5 | 306,7 | 370,4 | 12,7 | 351,8 | 9,2 | 48,3 | 2,8 | 502,6 | 168,2 |
| 2022 | 13 288,3 | 12,5 | 731,8 | 436,8 | 22,1 | 404,4 | 9,5 | 46,4 | 3,0 | 671,7 | 213,5 |
| 2023 | 14 085,9 | 12,8 | 358,4 | 385,0 | 13,1 | 457,7 | 10,7 | 50,1 | 3,2 | 945,2 | 272,2 |

MD. Les colonnes « S1314 effectif » et « Admin. centrale effectif » sont des différences.

**Valeurs atypiques, signalées sans être expliquées** :
- S1314 imputé de 2018 : 49,6, contre 6 à 13 les autres années.
- Effectif de l'administration centrale en 2022 : 731,8, contre 190 à 360 les autres années. Le
  D.61 de l'administration centrale vaut 1 168,6 MD en 2022 dans les éditions 2018-2022 à
  2021-2025, puis 743,4 en 2023.
- **Piste, non vérifiée** : ce que l'administration centrale reçoit en cotisations effectives
  (190 à 360 MD) pourrait comprendre la cotisation de 0,5 % au « fonds spécial de l'État » (loi
  n° 74-101, art. 57, cotisations_sociales/_taux_global.qmd). Aucun texte de l'INS ne le dit. Ni
  l'assiette ni le montant de cette cotisation n'ont été rapprochés.

**Ordre de grandeur pour les APU** (attendu APU = « Cotisations sociales » reçues par les APU,
p. 95 de l'édition 2021-2025) :
- imputé des APU (S1314, administration centrale, collectivités locales) : 2,8 à 4,1 % du D.61 des
  APU (309 MD en 2015, 411 MD en 2023) ;
- effectif de l'administration centrale : 2,3 à 3,4 %, et 5,0 % en 2022 ;
- S1314 : 93,6 % (2015) à 94,9 % (2023) du D.61 des APU ;
- en D.62, S1314 couvre 87,1 % (2015) à 92,0 % (2023) des APU.

## 3. S5 — Autres régimes : ce qui est trouvé

### 3.1 Décomposition de l'écart de la sonde (2020-2023, MD)

Le reconstruit du précis est pris dans `qa-d61.csv`, colonne `reconstruit_cotisations_seules_MDT`,
et dans `qa-d62.csv`, colonne `hors_CNAM_MDT`.

| D.61 | 2020 | 2021 | 2022 | 2023 |
|---|---:|---:|---:|---:|
| Attendu, économie totale | 13 272,2 | 13 970,4 | 15 839,9 | 16 594,3 |
| Reconstruit, trois caisses, cotisations seules | 11 288,2 | 12 147,4 | 13 165,1 | 14 334,4 |
| Écart total | 1 984,0 | 1 823,0 | 2 674,8 | 2 259,9 |
| dont imputées, tous secteurs (publié) | 1 001,3 | 1 121,7 | 1 415,4 | 1 692,3 |
| dont assurances, effectif (publié comme « Prestations d'assurance sociale ») | 326,4 | 351,8 | 404,4 | 457,7 |
| dont administration centrale, effectif (reconstitué, § 2) | 286,7 | 306,7 | 731,8 | 358,4 |
| dont résidu à l'intérieur de S1314 (S1314 effectif moins reconstruit) | 369,7 | 42,8 | 123,2 | −248,5 |

Pour 2021-2023, le résidu dépend de l'hypothèse de part constante de la CNRPS (C8). En 2023, le
reconstruit dépasse le S1314 effectif.

| D.62 | 2020 | 2021 | 2022 | 2023 |
|---|---:|---:|---:|---:|
| Attendu, économie totale | 12 393,3 | 12 835,6 | 14 382,7 | 15 430,4 |
| « Prestations de sécurité sociale en espèces » (INS) | 10 322,3 | 10 570,0 | 11 692,0 | 12 589,7 |
| Reconstruit hors CNAM (proxy) | 10 658,8 | 11 776,3 | 12 338,5 | 13 499,2 |
| Rapport reconstruit / sécurité sociale INS | 103,3 % | 111,4 % | 105,5 % | 107,2 % |
| Hors champ des caisses : directe d'employeur | 1 001,3 | 1 121,7 | 1 415,4 | 1 692,3 |
| Hors champ des caisses : assurance sociale | 326,4 | 351,8 | 404,4 | 457,7 |
| Hors champ des caisses : « Autres prestations sociales en espèces » (assistance, lot S4) | 743,3 | 792,1 | 870,9 | 690,8 |

Lecture : sur D.62, les trois caisses ne sont pas sous-couvertes ; le proxy dépasse même la ligne
de sécurité sociale de l'INS de 3 à 11 %. L'écart vient de trois blocs que l'INS publie à part :
les prestations directes d'employeur, les assurances et l'assistance. Pour S4, la ligne « Autres
prestations sociales en espèces » donne l'ordre de grandeur que vise l'INS, soit 530 à 871 MD sur
2015-2023. Le lot S4 n'a pas été collecté ici.

### 3.2 Régimes trouvés, avec leur ordre de grandeur annuel

- **Régimes d'employeurs non constitués** (prestations versées directement par l'employeur) : tous
  secteurs confondus, 680 MD (2015) à 1 692 MD (2023), lignes publiées au § 1. Ce sont surtout des
  régimes hors APU : sociétés non financières (289 à 945 MD), institutions financières, ménages. Que
  les régimes propres des entreprises publiques y figurent est plausible, mais n'est vérifié par
  aucun texte de l'INS. Ces régimes **ne sont pas** des
  caisses complémentaires constituées : l'INS les traite comme des prestations directes.
- **Assurances de personnes** (régimes d'assurance sociale gérés par les sociétés d'assurance) :
  « Prestations d'assurance sociale », 204,0 MD (2015) à 457,7 MD (2023). Elles sont classées dans
  les sociétés financières (S.128), hors APU.
- **Recoupement, autre famille de sources** (rapport sectoriel, à ne pas additionner aux montants
  de l'INS) : Comité général des assurances (CGA, ministère des Finances), *Rapport annuel du secteur des
  assurances 2021*. L'annexe 12 (p. 56),
  « Évolution des principaux indicateurs de l'assurance groupe maladie », en M.D, donne un chiffre
  d'affaires de 265,3 (2016), 294,1, 321,9, 342,4, 381,7 et 418,7 (2021), et des indemnisations
  réglées de 231,5 (2016), 258,9, 284,6, 298,5, 306,1 et 366,6 (2021). L'annexe 4 (p. 45), «
  Évolution du chiffre d'affaires par catégories d'assurance », donne pour l'« ASS. VIE &
  CAPITALISATION » 374,7 (2016) à 722,0 (2021), sans isoler la retraite de groupe. Statut : réalisé
  (rapport annuel). L'ordre de grandeur de l'assurance groupe maladie est voisin de la ligne de
  l'INS, mais la correspondance n'est pas établie : une partie de ces indemnités relève de soins
  remboursés. Source : `https://fair1964.org/sites/default/files/2023-08/Tunisia-RAP_CGA_FR_ANG_2021_nouvelle_version.pdf`
  (copie hébergée par la FAIR, pas par le site du CGA), collecté le 29/11/2026, SHA-256
  `991e3fe2a937a8aa8d67a21c850a92f3b982c38c0845fb00a10d61d2af49c0e9`, 104 p. Clé proposée :
  `cga-rapport-annuel-2021` (type `report`, auteur « Comité général des assurances », exercice 2021 ;
  date de parution non imprimée sur la couverture).

### 3.3 Introuvable ou ambigu

- **Mutuelles** (mutuelles d'agents publics, sociétés mutuelles) : leur existence juridique est
  attestée par `jort_cache.db`, interrogé le 29/11/2026 sur les titres. On y trouve 97 notices
  « statut(s) de la mutuelle… », par exemple l'arrêté du ministre des Affaires sociales du 3 juin
  2011 portant approbation des statuts de la mutuelle des fonctionnaires de l'État (JORT du 7 juin
  2011) et les arrêtés du 22 mai 2015 et du 29 juin 2020 modifiant le statut de la mutuelle de
  l'armée nationale. Aucun de ces textes ne donne de montant. Les comptes de la nation n'ont aucune
  ligne à part pour les mutuelles. Le régime conventionnel d'entreprise (décret n° 97-1645,
  entrée `regime-conventionnel-soins` du glossaire : assurance de groupe ou « mutuelle approuvée » ouvrant
  droit à une réduction de deux points de cotisation à la CNSS) relie ces mutuelles et l'assurance
  groupe maladie au § 3.2. Les mutuelles d'assurance (CTAMA, etc.) sont, selon toute vraisemblance,
  dans les sociétés d'assurance. Ce classement n'est vérifié par aucun texte de l'INS. Recherches :
  « mutuel » dans le texte des six éditions en base 2015 (2015-2020 à 2021-2025), sans résultat. États financiers
  CTAMA 2018 et 2020 déjà dans l'entrepôt (`data/raw/ctama/`), non relus ici.
- **Régimes spéciaux à l'intérieur de S1314** (parlementaires, membres du gouvernement, militaires,
  etc.) : la composition de S1314 n'est publiée dans aucune édition (L-s1.2). Ces régimes ne se
  distinguent pas dans les comptes de la nation. Le résidu S1314 du § 3.1 ne les mesure pas : il
  mêle périmètre, décalage entre caisse et droits constatés et hypothèse C8, et il est négatif en
  2023 (−248,5).
- **Caisses complémentaires constituées** (CRCD, régimes complémentaires d'entreprise dotés de
  fonds) : aucune ligne propre. « CRCD » et « RNSA » ne figurent ni dans `precis/glossaire.yml`, ni
  dans les `.qmd` de `precis/fr`, ni dans `tunisia-data/sources/*.md` (grep du 29/11/2026). Le sens
  de ces sigles dans le ticket S5 n'est donc pas établi : régime de la CNSS (le précis emploie
  « RSNA », non-salariés agricoles), ou caisse distincte ? À clarifier par le tenant de la liste.
  Les titres de `jort_cache.db` ne contiennent ni « régime complémentaire » ni « retraite
  complémentaire » (0 notice). « RNSA » et « CRCD » ne figurent dans aucune des six éditions
  en base 2015 (recherche texte du 29/11/2026). Ces caisses sont, selon le cas, dans les prestations directes d'employeur ou
  dans les sociétés d'assurance. **Ambigu.**
- **Recherches non faites** : rapports annuels du CGA autres que 2021 (cga.gov.tn) ; rapports de la
  FTUSA (le rapport 2022 est repéré à
  `https://www.ftusanet.org/wp-content/uploads/2023/09/Rapport-FTUSA-2022-1.pdf`, non téléchargé) ;
  annuaires du ministère des Affaires sociales. À faire si la sonde vise l'économie totale et doit
  boucler 2015-2023 sur une source sectorielle.

## 4. À verser à tunisia-data (aucune écriture faite ici, consigne de la mission)

Fichiers téléchargés dans le scratchpad de session (à déplacer sous `data/raw/` avec une ligne de
catalogue) :

| Fichier | URL | Date | SHA-256 | Destination proposée |
|---|---|---|---|---|
| `cga2021.pdf` | https://fair1964.org/sites/default/files/2023-08/Tunisia-RAP_CGA_FR_ANG_2021_nouvelle_version.pdf | 2026-11-29 | 991e3fe2a937a8aa8d67a21c850a92f3b982c38c0845fb00a10d61d2af49c0e9 | `data/raw/cga/`, nouveau catalogue `sources/cga-urls.csv` |
| `serie_methodes_statistiques.pdf` | https://www.ins.tn/sites/default/files-ftp3/files/publication/pdf/serie_methodes_statistiques.pdf | 2026-11-29 | 702a6b41a1ce8fd26085ca071d720bc8d52548bbcf89dc9525963c308e177226 | `data/raw/ins-publications/` |
| `4-ST113.pdf` (Frigui et Muller, Statéco 113) | https://www.insee.fr/fr/statistiques/fichier/4295002/4-ST113.pdf | 2026-11-29 | ad3dc4d9d95eae48b7c76ed523c82ce5818b3d58c65f985890df4204fc139aeb | `data/raw/ins-publications/` |

Ligne proposée pour l'index des tableaux de `sources/ins-comptes-nationaux-publications.md` :
- « OPÉRATIONS AGRÉGÉES (suite) » : cotisations effectives et imputées ; prestations ventilées
  sécurité sociale / assurance sociale / directe d'employeur / autres. p. 38 (2015-2020 base 2015),
  p. 36 (2017-2021 à 2021-2025).
- « Cotisations sociales reçues » et « Prestations sociales en espèce versées par les secteurs
  institutionnels » : p. 116 (2015-2020), p. 114 (2021-2025).

Ligne proposée pour le playbook `chercher-des-donnees-tunisie.md` : « assurances : rapports annuels
du CGA (annexes 4, 5 et 12 : chiffre d'affaires, indemnisations, assurance groupe maladie), copie
2021 sur fair1964.org ».

## 5. Nomenclatures

- **Cadre** : toutes les valeurs ci-dessus proviennent de la base 2015 de l'INS, dans le cadre du
  SCN 2008, comme l'INS l'indique. La base 1983 (éditions jusqu'à 2013-2017) imprime la même
  ventilation entre effectif et imputé, mais **ne se raccorde pas** à la base 2015. Pour S1314, la
  note `tunisia-data/docs/cnat-s1314-…` § 4 montre que 2015-2017 coïncident dans les deux bases ;
  cela n'a pas été vérifié pour les lignes agrégées de l'économie totale.
- **Variantes de libellés** : « espèce » au singulier dans les tableaux de secteurs (« Prestations
  sociales en espece », sans accent), « espèces » dans le tableau agrégé. La ligne « Prestations
  sociales » du tableau agrégé est la même grandeur que les « Prestations sociales en espece »
  reçues par les ménages : les totaux sont égaux, 12 393,3 en 2020. « Cotisations sociales » porte le
  même libellé partout. Dans les comptes des ménages, l'édition 2021-2025 imprime « Cotisations
  sociales imputées à la charge des employeurs » (D.122) : 214,0 en 2022, contre 213,5 en D.61
  reçu.
- **Correspondance avec le SCN 2008**. Ce qui suit est *ma lecture* ; l'INS n'imprime aucun code :
  - « Cotisations sociales effectives » ↔ D.611 + D.613 (D.614 non distingué) ;
  - « Cotisations sociales imputées » ↔ D.612 ;
  - « Prestations de sécurité sociale en espèces » ↔ D.621 ;
  - « Prestations d'assurance sociale » et « …directe d'employeur » ↔ D.622, scindé en régimes
    d'assurance et régimes directs d'employeur ;
  - « Autres prestations sociales en espèces » ↔ D.623 ;
  - « Prestations sociales en nature (APU) », tableau « TRANSFERTS SOCIAUX EN NATURE » (p. 114 de
    l'édition 2021-2025) ↔ D.632 : 1 701,0 MD (2021), 1 713,1 (2022), 1 764,5 (2023). Cela concerne
    la frontière C9 et le lot S3.
- **Périmètre des APU** en base 2015 : trois sous-secteurs. L'administration centrale comprend
  l'État et les EPNA nationaux, dont les hôpitaux. Les administrations locales comprennent les
  communes, les conseils de gouvernorat et les EPNA locaux. S1314 regroupe les organismes de
  sécurité sociale (édition 2021-2025, p. 15). La création de la CNAM en 2007 précède la fenêtre
  2015-2023 ; aucun changement de périmètre des caisses n'a été relevé sur la fenêtre.
- **Aucune addition de libellés** dans cette note sans identité vérifiée : les sommes du § 2
  reproduisent les totaux publiés, et les composantes du § 3.1 sont des sous-lignes d'un même
  tableau, ou des différences dont le mode de calcul est donné.

## 6. Recherches infructueuses (fiches)

Fiche proposée (registre `docs/recherches.yml`, non écrit ici) :
`r-ins-methode-cotisations-imputees` — objet : texte de méthode de l'INS sur l'estimation de D.612
et note technique « droits de caisse → droits constatés » (signalée p. 18 de la présentation
SCNT97). Où : publications de l'INS, Statéco. Requêtes faites : celles du § 1. Passe du
29/11/2026, résultat : aucun. Couverture : éditions 2015-2020 à 2021-2025, note de 2021, SCNT97,
*Série méthodes statistiques*, Statéco 113 ; lacunes : pas de recensement complet des tableaux,
note technique non cherchée sur le site de l'INS. Hors JORT : `iort_ar` sans objet. Aucune fiche
existante sur ce sujet (`scripts/recherches.py lister`, 29/11/2026). Questions d'expert déjà
ouvertes à compléter plutôt qu'à doubler : A7 et A23 de `questions-expert-comptabilite-nationale.md`.

## 7. État

| Lot | État | Détail |
|---|---|---|
| S5 | **partiel** | Ordres de grandeur publiés par l'INS, 2015-2023 : régimes directs d'employeur (680 à 1 692 MD) et assurances de personnes (204 à 458 MD) ; recoupement CGA 2021. Mutuelles, régimes spéciaux internes à S1314 et caisses complémentaires constituées : non isolés (ambigu). |
| S6 | **partiel** | Montants trouvés : cotisations effectives et imputées, économie totale, 2015-2023, p. 38 / p. 36. Ventilation par secteur reconstituée par identité (estimation). Méthode : aucun texte de l'INS trouvé sur deux voies ; égalité imputées = prestations directes observée. |
