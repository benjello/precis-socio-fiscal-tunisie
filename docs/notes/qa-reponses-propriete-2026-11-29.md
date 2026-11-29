# Réponses du comptable national : revenus de la propriété et importations de services (QC3, QC23, QC24, QC28, QC29)

Statut : 29 novembre 2026. Réponses aux questions de `docs/notes/qa-questions-comptable-national.md`,
tirées des normes entreposées (SCN 2008, MSFP 2014, MBP6 ; `~/projets/tunisia-data/data/raw/normes/`)
et de la pratique de l'INS et de la BCT telle que la montrent leurs publications. Montants en MD
courants, base 2015. Les pages de l'INS sont des pages imprimées : dans l'édition 2021-2025 elles
coïncident avec le rang de la page dans le fichier. Rien n'est modifié dans le registre ni dans
les scripts. Les choix qui en découlent reviennent à l'auteur.

Sources de l'INS lues : *Les comptes de la nation*, éditions 2015-2020 (base 2015), 2017-2021,
2018-2022, 2019-2023, 2020-2024, 2021-2025
(`~/projets/tunisia-data/data/raw/ins-publications/comptes-de-la-nation/`), et la note de
changement de base du 15/08/2021. Sources de la BCT : *Balance des paiements de la Tunisie*,
éditions 2022, 2023 et 2024 (`data/raw/bct-archives/106/`), et le *Rapport annuel sur la
supervision bancaire 2022* (`data/raw/bct-archives/198/sup_bc_fr_2022.pdf`). Valeurs des comptes
lues dans `precis/_seriescache/cnat-secteurs.csv`, dernière édition de chaque année.

## Récapitulatif

| N° | Réponse | Statut | Source |
|---|---|---|---|
| QC3 | Oui : D.41 des administrations publiques = « Intérêts » + « Correction SIFIM », et l'attendu D.41 de 2023 vaut 22 462,0 et non 22 554,1. | Tranché par la norme (SCN 2008 § 6.163-6.165, 7.116, 17.250) ; pratique de l'INS établie par deux identités vérifiées de 2015 à 2025. | SCN 2008 ch. 6 et 7 ; INS 2021-2025, p. 94 ; `cnat-secteurs.csv` |
| QC23 | La redevance de gazoduc est un loyer (D.45) de l'administration centrale par choix de l'INS en base 2015, et les écarts de 2018 et 2022, jamais révisés, restent à expliquer par l'INS. | Classement : pratique de l'INS établie par INS 2021-2025, p. 15, admis par MBP6 § 4.32 a) ; valorisation en nature : non tranchée par la norme ; écarts : à demander à l'INS. | INS 2021-2025, p. 15 et 97 ; éditions 2015-2020 p. 99, 2017-2021 à 2020-2024 p. 97 ; MBP6 § 4.32, 11.89 |
| QC24 | Par nature, les redevances à l'État propriétaire vont en D.45, les dividendes de l'ETAP en D.42 et l'impôt sur les bénéfices en D.51, mais le contenu de la ligne « Revenus pétroliers » et sa place chez l'INS (ni D.45 central, ni D.42 d'après les tests) sont inconnus. | Règles par composante : tranchées par la norme (SCN 2008 § 7.160 ; MSFP 5.54, 5.82, 5.111, 5.130) ; contenu et place : à demander à l'INS et au ministère des Finances. | SCN 2008 ch. 7 ; MSFP 2014 ch. 5 ; classeur du ministère, note (**) |
| QC28 | Le reconstruit de dette publique se compare aux emplois D.41 des administrations publiques nets de la correction SIFIM (couverture 99,4 à 100,5 % en 2019-2023), les autres secteurs n'ayant pas de série tunisienne d'intérêts au sens du SCN. | Définition : tranchée par la norme (SCN 2008 § 7.115-7.116) ; périmètre : décision de l'auteur ; sources sectorielles listées, aucune compatible sans ajustement. | INS 2021-2025, p. 94 ; BCT, supervision bancaire 2022, tableau 27, p. 55 ; BdP 2023, tableau 19, p. 41 |
| QC29 | Le travail à façon n'explique pas l'excès de P.72 (débits de services de fabrication nuls) : l'excès vient du segment MBP5 (assurance en brut) puis, en MBP6, d'un écart de 500 à 1 400 MD (2019-2024) que le rapprochement par produit situe dans les transports, les voyages, les dépenses publiques à l'étranger et les services financiers. | Fabrication et assurance : tranchées par la norme (MBP6 § 10.62, appendice 8 ; SCN 2008 § 14.38) ; écart MBP6 : à demander à l'INS (la p. 15 de l'INS énumère des causes générales d'écart avec la BdP, dont le taux CAF/FAB, sans les rapporter à P.72). | MBP6 ; SCN 2008 § 3.149, 14.38 ; INS 2021-2025, p. 11, 15, 74 ; BdP 2023 et 2024, tableau 19, p. 41 |

## QC3 — La « Correction SIFIM » et les intérêts D.41

**Réponse.** La correction s'ajoute aux intérêts : D.41 versé par les administrations publiques =
« Intérêts » + « Correction SIFIM ». Pour 2023, cela donne 5 919,9 − 92,1 = 5 827,8, et l'attendu
D.41 toutes branches vaut 22 462,0.

**Statut : tranché par la norme ; la pratique de l'INS l'établit.**

Norme :
- SCN 2008, § 6.164 : « les montants des intérêts enregistrés comme tels dans le SCN correspondent
  au taux de référence multiplié par le niveau du crédit ou du dépôt en question. La différence
  entre ces montants et les montants effectivement payés à l'institution financière est enregistrée
  en tant que service payé par l'emprunteur ou le déposant à l'institution financière. »
- SCN 2008, § 7.116 : « Les recettes ou les paiements effectifs aux sociétés financières ou
  provenant de ces dernières — les intérêts bancaires — doivent être scindés de telle sorte que les
  intérêts au sens du SCN et le service soient enregistrés séparément. »
- SCN 2008, § 6.165 : les SIFIM s'appliquent « uniquement aux crédits et dépôts et seulement
  lorsque ces crédits sont consentis par des institutions financières ou ces dépôts effectués
  auprès d'institutions financières ». La correction ne touche donc pas les titres de la dette de
  l'État. Cela explique son faible montant : 92,1 MD sur 5 919,9 en 2023.
- SCN 2008, § 17.250 : « pour les crédits, il est égal à l'intérêt bancaire moins l'intérêt au sens
  du SCN ». Le service est retranché de l'intérêt payé par l'emprunteur, d'où le signe négatif.
- SCN 2008, § 8.24 : pour les secteurs autres que les ménages et les intermédiaires financiers,
  « les SIFIM sont traités comme faisant partie de la consommation intermédiaire ».

Pratique de l'INS :
- *Les comptes de la nation 2021-2025*, p. 94, compte des administrations publiques, emplois. Les
  lignes « Revenus de la propriété », « Intérêts » et « Correction SIFIM » se suivent. Même
  présentation pour l'administration centrale (p. 96) et l'administration locale (p. 98).
- Identité 1, vérifiée par script sur `cnat-secteurs.csv` de 2015 à 2025 (dernière édition) :
  D.4 emplois des administrations publiques = « Intérêts » + « Correction SIFIM », à 0,1 près
  chaque année. En 2023 : 5 919,9 − 92,1 = 5 827,8.
- Identité 2, même vérification. La somme des emplois D.41 des cinq secteurs de premier rang plus
  la correction égale la somme des ressources D.41, à 0,1 près chaque année :

| Année | Emplois « Intérêts » | Correction SIFIM | Emplois corrigés | Ressources |
|---|---:|---:|---:|---:|
| 2015 | 8 088,6 | −25,2 | 8 063,4 | 8 063,3 |
| 2018 | 14 446,1 | −59,3 | 14 386,8 | 14 386,9 |
| 2020 | 14 946,3 | −66,1 | 14 880,2 | 14 880,3 |
| 2022 | 18 399,2 | −78,6 | 18 320,6 | 18 320,7 |
| 2023 | 22 554,1 | −92,1 | 22 462,0 | 22 462,0 |
| 2025 | 24 780,0 | −117,1 | 24 662,9 | 24 662,9 |

  Années omises du tableau (2016, 2017, 2019, 2021, 2024) : écart de 0,0 à 0,2.

- Observation, sans explication : dans le cache, la ligne « Correction SIFIM » n'existe que pour
  les administrations publiques (`apu`, `apu_centrale`, `apu_locale`), en emplois, onze années sur
  onze. Elle manque pour les ménages, les sociétés non financières et le reste du monde. Une
  hypothèse est que les intérêts des autres secteurs sont déjà au sens du SCN, et que ceux des
  administrations sont repris en intérêts bancaires des documents budgétaires. Elle n'est **pas
  sourcée**. Recherche faite le 29/11/2026, sur le texte des éditions 2013-2017, 2015-2020,
  2017-2021, 2018-2022, 2019-2023, 2020-2024, 2021-2025 et de la note de changement de base, avec
  les motifs « intérêts bancaires », « intérêts du SCN », « taux de référence », « Correction
  SIFIM » : seuls les libellés des tableaux répondent (trois par édition de base 2015), aucun texte
  de méthode. Le texte de méthode (2021-2025, p. 11-12) ne décrit que le calcul de la production
  des SIFIM et leur « ventilation […] entre secteurs utilisateurs ». **À demander à l'INS.**

**Ce que la réponse change.**
- Attendu D.41 : additionner la ligne `correction_sifim` aux intérêts. Sur le côté emplois,
  22 554,1 devient 22 462,0 en 2023. Les côtés emplois et ressources s'équilibrent alors
  exactement, ce qui règle aussi la question de l'écart emplois/ressources de QC2 pour D.41.
- Comparaison des administrations publiques : le reconstruit de dette (État + communes) couvre les
  intérêts nets de la correction à 99,4 % en 2019 et à 100,5 % en 2023 ; il couvre les intérêts
  avant correction à 97,5 % puis 98,9 %. Les deux variantes varient d'environ un point : la stabilité ne
  les départage pas. Ce qui tranche est la définition (ci-dessus) : l'attendu D.41 est l'intérêt
  au sens du SCN, correction incluse. Le reconstruit budgétaire mesure un intérêt bancaire payé ;
  il doit donc dépasser l'intérêt au sens du SCN de la part SIFIM des crédits, ce qui est
  compatible avec des couvertures de 99,4 à 100,5 %, sans le démontrer. 2018 fait exception : 106,1 % et 103,8 %.

| Année | Reconstruit | APU avant correction | Couverture | APU après correction (D.4) | Couverture |
|---|---:|---:|---:|---:|---:|
| 2018 | 2 827,1 | 2 724,3 | 103,8 % | 2 665,0 | 106,1 % |
| 2019 | 3 230,7 | 3 312,3 | 97,5 % | 3 249,2 | 99,4 % |
| 2020 | 3 757,4 | 3 828,2 | 98,2 % | 3 762,1 | 99,9 % |
| 2021 | 3 729,3 | 3 792,0 | 98,3 % | 3 719,7 | 100,3 % |
| 2022 | 4 692,1 | 4 752,8 | 98,7 % | 4 674,2 | 100,4 % |
| 2023 | 5 856,1 | 5 919,9 | 98,9 % | 5 827,8 | 100,5 % |

  Reconstruit : `precis/fr/_dev/qa-annees.csv`, opération `interets`.

## QC23 — Redevance de gazoduc : D.45 de l'administration centrale

**Réponse.** L'INS range la redevance de transit du gaz algérien en loyer (D.45) reçu par
l'administration centrale et versé par le reste du monde. Ce choix est propre à la base 2015 :
auparavant, la redevance était comptée en production du transport, et la BCT la garde dans les
services de transport, même en MBP6. Les valeurs de l'INS pour 2018 (624,7) et 2022 (1 572,0) n'ont
jamais été révisées. Les écarts au réalisé du ministère ne viennent donc pas d'un millésime.

**Statut.**
- Classement en D.45 : **pratique de l'INS établie par** *Les comptes de la nation 2021-2025*,
  p. 15 : « reclassement en revenu de propriété de la redevance liée au passage du gaz algérien sur
  le territoire Tunisien, auparavant comptabilisée comme production du secteur transport ». La même
  page range ce reclassement parmi les causes d'écart avec la balance des paiements : « (iii) le
  reclassement de la redevance liée au passage du gaz algérien sur le territoire Tunisien comme un
  revenu de propriété et non plus comme production du secteur transport comme auparavant ».
- Ce classement est **admis par la norme** sans être imposé.
  - MBP6, § 4.32 : « un oléoduc multiterritorial qui traverse un territoire, mais n'est pas géré
    par une entité juridique distincte sur ce territoire, sera identifié comme constituant une
    succursale en cas de présence physique substantielle, de tenue de comptes distincts, etc.
    Lorsque de telles opérations ne constituent pas des unités institutionnelles distinctes : a) il
    pourra y avoir versement d'un loyer à une unité fictive propriétaire du terrain, ou location à
    long terme […] ; ou b) on aura affaire à une entreprise multiterritoriale ».
  - SCN 2008, § 4.13, cite « d'oléoducs ou de gazoducs » parmi les entreprises multiterritoriales,
    à ventiler « au prorata, entre les différents territoires économiques concernés ».
  - MBP6, § 11.86 : « Les loyers payés ou perçus par l'État pour l'usage d'un domaine foncier
    non bâti (pour des bases militaires, par exemple) doivent apparaître comme tels, et non comme
    des biens et services publics n.i.a. » Le paragraphe vise un terrain non bâti ; il ne parle pas
    d'un gazoduc.
- Moment d'enregistrement : **tranché par la norme**, en droits constatés (SCN 2008 § 7.155 ;
  MBP6 § 11.89 ; MSFP 5.123). Un écart entre caisse budgétaire et droits constatés est donc
  admissible, mais rien ne dit que c'est la cause des écarts observés.
- Valorisation de la part en nature : **non tranchée par la norme** pour ce cas. SCN 2008 § 7.156
  et MSFP 5.126 ne visent que les terrains (« Les loyers peuvent être payés en espèces ou en
  nature », valeur « aux prix de base des récoltes »). Aucun paragraphe lu ne traite d'un loyer de
  transit payé en gaz.
- Écarts de 2018 et 2022 : **à demander à l'INS**.

**Test de révision (fait le 29/11/2026).** Ligne « Loyers nets des terres et redevances » du
compte de l'administration centrale, ressources, lue dans chaque édition :

| Édition | Page | 2018 | 2022 |
|---|---|---:|---:|
| 2015-2020 | 99 | 624,7 | — |
| 2017-2021 | 97 | 624,7 | — |
| 2018-2022 | 97 | 624,7 | 1 572,0 (provisoire) |
| 2019-2023 | 97 | — | 1 572,0 |
| 2020-2024 | 97 | — | 1 572,0 |
| 2021-2025 | 97 | — | 1 572,0 |

- Les années voisines ont bien été révisées vers le réalisé du ministère : 2019 vaut 323,2 dans
  l'édition 2015-2020 puis 322,7 (ministère : 322,7) ; 2020 vaut 317,2 puis 332,2 (ministère :
  332,2). Pour 2018 et 2022, la première valeur est restée.
- Valeurs à rapprocher (classeur du ministère, `recettes_non_fiscales.xls`, ligne 2) : 2018 :
  LF 473,8, réalisé 605,4 ; 2022 : LF 659, LFC 1 527, réalisé 1 828,7. Les chiffres de la LFC 2022
  (1 527) et de l'INS (1 572,0) ont les mêmes chiffres, permutés. C'est une observation : rien ne
  dit qu'il s'agit d'une erreur de saisie. **À demander à l'INS**, avec la question suivante.
- Bouclage du D.45 en 2022 (dernière édition) : le reste du monde verse 2 397,9 (emplois),
  l'administration centrale reçoit 1 572,0. Les autres ressources D.45 sont celles des ménages
  (934,0), des administrations locales (150,9), des sociétés non financières (206,8) et du reste
  du monde (100,5). Total des ressources : 2 964,2, égal aux emplois. Question précise pour
  l'INS : quel secteur reçoit la part de la redevance de 2022 qui n'est pas dans l'administration
  centrale (1 807,4 selon la BCT, 1 828,7 selon le ministère, contre 1 572,0) ?

**Part en nature.** Seule une source de presse, non fiable, donne une répartition : *L'Economiste
maghrébin*, « Gazoduc TransMed – Entre opportunité budgétaire et incertitude… », 3 octobre 2025,
https://www.leconomistemaghrebin.com/?p=645276, consulté le 29/11/2026. Texte : « sur la période
2022-2024, la Tunisie a pu percevoir un total de 5 589,5 MDT » « dont 1 930,2 MDT sous la forme de
flux financiers et 3 659,3 MDT en nature ». L'article ne cite pas de source. Recoupement : la
somme des redevances gaz de la BCT pour 2022-2024 vaut 1 807,4 + 2 093,7 + 1 688,4 = 5 589,5, soit
le même total. La source probable est donc la BCT, mais la répartition entre espèces et nature
n'est pas publiée dans les tableaux de la BCT lus. *Webmanagercenter* (28/04/2026,
https://www.webmanagercenter.com/2026/04/28/565589/gaz-naturel-quel-avenir-pour-le-transmed/,
consulté le 29/11/2026) écrit que la redevance, « de 5,25 à 6,75 % du gaz transitant », est perçue
« soit en gaz naturel (66 % de sa consommation) soit en devises », sans source.
- Ce que l'on ne sait pas : si le budget enregistre la part en nature, et comment. Ce serait le cas
  si le gaz est cédé à la STEG et que le produit de la cession entre au budget. Aucune source n'a
  été trouvée.
- Source qui trancherait : la loi de règlement ou le rapport sur l'exécution du budget, article de
  la redevance gazoduc, et la note de méthode de l'INS sur le reste du monde, annoncée à la
  note 1, p. 3, de la note de changement de base (« Une note méthodologique plus complète
  accompagne la publication des résultats selon la nouvelle base »), non trouvée dans l'entrepôt.

**Ce que la réponse change.**
- Le D.45 de l'administration centrale se reconstruit par la redevance du ministère pour toutes
  les années, sauf 2018 et 2022, à laisser en écart documenté sur l'axe « base » (C6).
- Ne pas ajouter la balance des paiements au ministère : les deux mesurent le même flux.
- P.62 : le retrait de la redevance gaz des services, déjà fait dans `bct-bdp-postes-s2`, est
  conforme à la pratique de l'INS (p. 15).

## QC24 — « Revenus pétroliers » de l'État (150,0 en 2015, 609,5 en 2017, 922,0 en 2022)

**Réponse.** La norme classe chaque composante selon sa nature, pas selon la ligne budgétaire :
- les redevances versées à l'État propriétaire du sous-sol sont un loyer (D.45) ;
- les bénéfices distribués par l'ETAP, société publique, sont des dividendes (D.42) ;
- l'impôt sur les bénéfices des sociétés pétrolières est un impôt (D.51).

Or le contenu de la ligne « Revenus pétroliers » du ministère a changé en 2012 et en 2015, et il
n'est décrit que par la note (**) du classeur. La norme ne s'applique donc pas à la ligne entière.

**Statut.**
- Règles par composante : **tranchées par la norme**.
  - SCN 2008, § 7.160 : les paiements des exploitants de gisements « sont souvent qualifiés de
    redevances (« royalties »), mais ils n'en constituent pas moins essentiellement des loyers »,
    et ils « peuvent être fonction de la quantité ou du volume des actifs extraits ». Voir aussi
    § 7.110.
  - MSFP 2014, 5.54 (p. 97, impôts classés ailleurs) : « Les paiements en faveur d'unités d'administration publique
    en qualité de propriétaires de terrains ou de gisements pour l'exploitation de telles
    ressources naturelles (souvent dénommées « royalties ») sont à enregistrer dans les loyers
    (1415). »
  - MSFP 2014, 5.82 : « Lorsque les paiements au titre de l'abattage d'arbres et l'extraction de
    ressources non renouvelables sont perçus par l'unité d'administration publique propriétaire des
    gisements, ils sont enregistrés comme loyers (1415) ». Voir aussi 5.130.
  - Dividendes : MSFP 2014, 5.111, « Les dividendes (1412) sont les bénéfices distribués aux
    unités du secteur des administrations publiques ou du secteur public en tant que propriétaires
    du capital ».
- Contrats de partage de production et bénéfice de la commercialisation des hydrocarbures de
  l'État : **non tranchés par les trois normes lues**. Recherche du 29/11/2026 dans le texte du
  SCN 2008, du MBP6 et du MSFP 2014, motifs « partage de production », « partage de la
  production », « production sharing » : aucune occurrence. Le MSFP ne traite que le « partage des
  actifs » (A4.36).
- Contenu de la ligne et place dans les comptes de l'INS : **à demander à l'INS et au ministère
  des Finances**.

**Ce que l'on sait de la ligne.**
- Classeur du ministère (`recettes_non_fiscales.xls`, ligne 1, note (**)) : « Les redevances en
  espèces et les redevances complémentaires, qui ont été classés en revenus pétroliers, sont
  reclassées en recettes fiscales (impôts sur les sociétés pétrolières ) à partir de 2012 et à
  partir de la LFC 2015 il y a eu l'adoption du principe de séparation des opérations de
  commercialisation des hydrocarbures. »
- La colonne « réalisé » est vide en 2012, 2013, 2014 et 2016. Elle vaut 150,0 en 2015, puis 609,5,
  635,0, 532,4, 280,0, 593,0, 922,0, 616,4, 457,0 et 374,0 de 2017 à 2025.
- Inférence tirée de la seule note (**) : après la LFC 2015, la ligne porterait sur la
  commercialisation des hydrocarbures revenant à l'État. Le texte de la note ne le dit pas en ces
  termes ; aucune autre source lue ne décrit le contenu de la ligne.

**Tests sur les comptes de l'INS** (administration centrale, ressources, dernière édition) :
- D.45 : la redevance gazoduc seule l'égale neuf années sur onze (QC23). Les revenus pétroliers
  n'y sont donc pas. Les y ajouter casserait l'égalité.
- D.42 face aux « Revenus des participations » du ministère, seuls ou augmentés des revenus
  pétroliers : aucun ajustement. Résidu D.42 − participations − pétrole : 481,5 (2015), 272,5
  (2017), 728,8 (2018), −93,2 (2019), 601,4 (2020), 538,4 (2021), 332,9 (2022), 423,7 (2023).
  Le résidu est instable et devient négatif en 2019. On ne peut donc pas conclure que les revenus
  pétroliers sont dans D.42. Il faut un autre contenu : la part de l'État dans le résultat de la
  BCT, d'autres unités, un décalage de calendrier.
- Conséquence de la norme, à poser à l'INS : depuis 2012, le ministère range les redevances
  pétrolières en recettes fiscales. Le SCN 2008 (§ 7.160) et le MSFP (5.54, 5.82) les mettraient
  en D.45 de l'administration centrale. Or le D.45 central de l'INS ne contient que la redevance
  gazoduc. Où l'INS range-t-il les redevances pétrolières : en impôts, avec la ligne budgétaire,
  ou ailleurs ? C'est une question, pas un constat.

**Ce que la réponse change.**
- Ne rien ajouter au reconstruit de D.45 central.
- Ne pas rattacher les revenus pétroliers à D.42 sans la réponse de l'INS.
- Ajouter une question au cahier `questions-expert-comptabilite-nationale.md` : place des
  redevances pétrolières, reclassées en fiscal en 2012, et du produit de la commercialisation des
  hydrocarbures de l'État (LFC 2015) dans les comptes de l'INS.

## QC28 — D.41 : quels composants ajouter au reconstruit ?

**Réponse.** Le reconstruit (dette de l'État et des communes) mesure les intérêts versés par les
administrations publiques. Il se compare à leurs emplois D.41 nets de la correction SIFIM, non au
total de l'économie : couverture de 99,4 à 100,5 % sur 2019-2023 (QC3). Atteindre le total de
22 462,0 (2023, correction incluse) exigerait les intérêts au sens du SCN de quatre autres
secteurs. Aucun n'a de série tunisienne directement compatible.

**Statut.** Définition : **tranchée par la norme**. SCN 2008, § 7.115 : « Les intérêts sont
enregistrés sur la base des droits constatés » ; § 7.116 : séparation des intérêts bancaires et
du service. Choix du périmètre de comparaison : **décision de l'auteur**. Sources : ci-dessous.

Composition de l'attendu 2023 (emplois D.41, `cnat-secteurs.csv`, édition 2021-2025) :

| Secteur | Emplois D.41 | Source tunisienne candidate | Compatibilité |
|---|---:|---|---|
| Administrations publiques | 5 919,9 − 92,1 = 5 827,8 | Déjà reconstruit : dette de l'État + communes, 5 856,1 | Couverture 100,5 % |
| Sociétés financières | 10 957,7 (dont crédit 10 888,0 ; assurance 53,5 ; auxiliaires 16,2) | BCT, *Rapport annuel sur la supervision bancaire 2022*, tableau 27, p. 55, « Intérêts Encourus et Charges Assimilées » des banques résidentes : 4 591 (2020), 4 339 (2021), 5 051 (2022, provisoire). État de résultat des banques résidentes, annexe : 5 054 615 milliers de dinars en 2022. | Incompatible sans ajustement. En 2022, l'INS met 8 686,7 pour les institutions de crédit. Trois écarts de périmètre : (1) intérêts bancaires, non intérêts au sens du SCN : sur les dépôts, l'intérêt SCN = intérêt bancaire + SIFIM (SCN 2008 § 6.164, 17.250) ; (2) banques résidentes seules, sans la BCT, les établissements de leasing ni la microfinance ; (3) date (provisoire). L'écart n'est pas bornable : pas d'approximation. |
| Sociétés non financières | 3 566,1 | Comptes des entreprises publiques (rapport du ministère des Finances sur les entreprises publiques, charges financières) pour une part seulement ; pour le reste, liasses fiscales et ENAE, non publiées en intérêts | Partiel. Charges financières comptables, non intérêts SCN. |
| Ménages | 1 419,2 (dont entrepreneurs individuels 922,6) | Pas de série publiée d'intérêts versés par les ménages. Un calcul encours de crédit aux particuliers × taux a une erreur non bornable. | À refuser comme approximation. |
| Reste du monde | 691,2 | BCT, *Balance des paiements 2023*, tableau 19, p. 41, « Revenus des investissements », crédits 2023 : 872,0, dont investissements directs 94,7, de portefeuille 36,7, autres 740,6 (dont « Intérêts sur capitaux à CT » 719,3) | Proche : intérêts CT et portefeuille, 756,0 contre 691,2 en 2023 ; 315,7 contre 238,7 en 2022. Le partage entre intérêts et autres revenus dans les investissements directs et de portefeuille n'est pas publié dans ce tableau. Indicatif. |

Total : 5 919,9 + 10 957,7 + 3 566,1 + 1 419,2 + 691,2 = 22 554,1, et 22 462,0 avec la correction.

**Ce que la réponse change.**
- Recommandation à l'auteur : comparer D.41 par secteur. Le reconstruit actuel se compare aux
  administrations publiques, correction incluse. Les autres secteurs restent hors de
  l'ouvrage : un `renvoi` ou un `vide` dans la matrice, sans reconstruit.
- La couverture « 26 % » de D.41 compare deux périmètres disjoints. Elle ne mesure pas une lacune
  des volumes.
- Si l'auteur veut le total : le reste du monde est le seul secteur ajoutable à partir d'une source
  tunisienne, avec un écart d'environ 10 % et un poste à définir. Les banques demandent un
  ajustement SIFIM que l'INS ne publie pas par secteur. La production de SIFIM des sociétés
  financières est publiée (4 126,5 en 2023), mais pas son partage entre dépôts et crédits. Les
  sociétés non financières et les ménages n'ont pas de source.

## QC29 — Importations de services (P.72) à 108-120 % de l'attendu

**Réponse.** Le travail à façon (« services de fabrication fournis sur des intrants physiques
détenus par des tiers ») n'entre pas dans l'écart de P.72 : la BCT n'a aucun débit à ce poste
(0,0 en 2022 et 2023). Le MBP6 change la place de la fabrication pour les **exportations** de
services et pour les biens, pas pour les importations de services de la Tunisie. L'excès vient
d'abord du segment MBP5 (2015-2018 dans le cache, 116 à 120 %). Il reste en MBP6 un écart
de 500 à 1 400 MD (2019-2024 ; 107 à 111 %, 113 % en 2024). L'INS en donne des causes générales, mais
pas le passage poste par poste.

**Statut.**
- Fabrication : **tranché par la norme**.
  - MBP6, § 10.62 : « Les services de fabrication sont fournis par une entité qui ne détient pas la
    propriété des biens et qui est payée par leur propriétaire en échange de ses services. Dans
    pareils cas, il n'y a pas transfert de propriété, et la transaction entre le prestataire des
    services et le propriétaire n'est pas enregistrée dans les marchandises générales. »
  - MBP6, appendice 8, changements par rapport au MBP5 : « Les services de fabrication fournis sur
    des intrants physiques détenus par des tiers sont enregistrés comme des services dans tous les
    cas. Auparavant, lorsque les biens étaient fournis par le propriétaire et lui étaient
    retournés, la valeur du service était incluse dans la valeur des biens » (renvoi aux § 198-199
    du MBP5). Le même appendice range les « Services d'entretien et de réparation » dans les
    services, et non plus dans les biens, et y inclut les SIFIM, « avec une méthode de calcul
    fondée sur le taux de référence ».
  - SCN 2008, § 14.38 : « Si la transformation est effectuée à l'étranger, les exportations depuis
    le pays de transformation se résument uniquement au montant facturé pour la transformation. »
- Assurance : **tranché par la norme**. MBP6, appendice 8 : l'estimation des services d'assurance
  « est modifiée » (§ 10.111, renvoi au § 257 du MBP5). En MBP6, la BCT inscrit 15,5 MD
  d'« services d'assurance et de pension » en débit en 2023, et les primes (560,2) en revenu
  secondaire. Le segment MBP5 du cache compte l'assurance en brut (`qa-collecte-sources-diverses`,
  § 2.1). La rupture de 2019 (9 198,7 en MBP5 contre 8 651,7 en MBP6) mesure l'effet des
  changements de présentation : −547 MD.
- Écart restant : **pratique de l'INS en partie établie** par *Les comptes de la nation
  2021-2025*, p. 15 : la BdP en MBP6 était « non disponible pour la Tunisie au moment du
  rebasage », d'où des écarts dus « principalement aux : (i) traitement de la sous-traitance
  internationale, (ii) le commerce extérieur informel […], (iii) le reclassement de la redevance
  […], (iv) la révision du taux CAF/FAB et (v) l'utilisation des données comptables des entreprises
  pour estimer les exportations en services informatiques ». Pour P.72, seule la cause (iv) peut
  jouer. Les causes (i), (iii) et (v) concernent les exportations ou les biens. Le passage poste
  par poste est **à demander à l'INS**. Le rattachement de la cause (iv) à P.72 est une lecture
  de cette note, pas un énoncé de l'INS.

**Constat sur le travail à façon dans les biens (au-delà de la question).** Le texte de l'INS dit
du traitement de la sous-traitance internationale, p. 11 : « seul le résultat net des opérations
concernées sera enregistré, comme commerce de services (sous le libellé « Services industriels ») ».
Les chiffres des comptes du reste du monde montrent pourtant des biens comptés en brut :
- P.61 2023 : 62 824,1 pour l'INS ; BdP : biens 28 081,6 + exportations de produits transformés
  35 101 = 63 182,6.
- P.62 2023 : 16 593,8 pour l'INS ; BdP : services hors fabrication et hors redevance gaz 16 703,4.
  Les services de fabrication (14 427,8) n'y sont pas.
- P.71 2023 : 77 435,9 pour l'INS ; BdP : biens 56 181,8 + importations pour fabrication 20 673 =
  76 854,8.

Les comptes de l'INS semblent donc enregistrer le travail à façon en brut, dans les biens. C'est
une inférence tirée des égalités, non une description de méthode : il faut la poser à l'INS, car
elle contredit la p. 11. Elle ne change pas P.72.

**Rapprochement indicatif 2023.** Importations par produit (INS 2021-2025, p. 74) face aux débits
du tableau 19 de la BCT (*Balance des paiements 2023*, p. 41 ; 2024, p. 41). Les produits de l'INS
et les composantes du MBP6 ne se correspondent pas un à un : le regroupement est fait ici, à titre
indicatif.

| Poste | BCT, débits 2023 | INS, importations 2023 |
|---|---:|---:|
| Transports (INS : « Transport et entreposage ») | 6 316,7 | 5 939,8 |
| Voyages (INS : « correction terretoriale » [sic]) | 2 743,4 | 2 292,3 |
| Services financiers et d'assurance | 409,4 + 15,5 = 424,9 | 1 121,2 |
| Télécommunications, informatique, information | 542,5 | 611,0 |
| Reste : entretien 119,8, construction 395,6, propriété intellectuelle 77,5, autres services aux entreprises 597,9, services personnels 71,9, biens et services des administrations publiques 714,3 (INS : « Autres services marchands ») | 1 977,0 | 1 145,2 |
| Total services | 12 004,5 | 11 109,5 |

- L'équivalence entre la « correction territoriale » et les voyages est une **inférence** (les
  achats des résidents à l'étranger). Le terme n'a pas été trouvé dans un texte de méthode de l'INS
  lu.
- Le total par produit de l'INS (11 109,5) dépasse P.72 (11 041,1) de 68,4, et les biens par
  produit moins la correction CAF/FAB (77 367,2) sont inférieurs à P.71 (77 435,9) de 68,7. Il y a
  donc un reclassement de même montant entre biens et services que le tableau ne détaille pas. En
  2022, il vaut environ 116.
- Ligne « correction CAF/FAB » de l'INS (p. 74) : −3 260,0 (2021), −4 553,1 (2022), −4 385,5
  (2023). Elle ramène les biens CAF au FAB (SCN 2008, § 3.149 : « Les importations et les
  exportations totales de biens sont évaluées franco à bord » ; § 3.150 : les services de fret et
  d'assurance « doivent être adaptés »). Un taux CAF/FAB révisé par l'INS modifie le fret payé à
  des non-résidents, et donc P.72. Le transport est en effet le premier écart (−376,9).
- Les « biens et services des administrations publiques » (714,3 en 2023, dépenses à l'étranger
  des ambassades et des organismes publics) n'ont pas de contrepartie visible dans les produits de
  l'INS : la ligne « Administration publique et défense » est vide p. 74. Ils sont peut-être
  rangés ailleurs, ou exclus. **À demander à l'INS.**
- Rapport écart / transports maritimes débités, 2019-2024 : 20 %, 24 %, 16 %, 23 %, 22 %, 31 %.
  Le rapport n'est pas constant : pas d'approximation.

**Ce que la réponse change.**
- Le reconstruit P.72 ne gagne rien à un retraitement de la fabrication.
- Le segment MBP5 (2015-2018) ne se compare pas au segment MBP6 : la rupture de 2019 est de
  −547 MD. Seule la BCT pourrait fournir un MBP6 rétropolé avant 2019 ; la piste reste ouverte
  (`qa-collecte-sources-diverses`, § 2.1).
- En MBP6, l'écart de 7 à 11 % est un écart de méthode de l'INS (CAF/FAB, correction territoriale,
  administrations publiques, services financiers dont SIFIM). Il se déclare comme un écart sur
  l'axe « base » et ne se corrige pas sans la réponse de l'INS.
- Questions précises à l'INS : quelles composantes du tableau 19 entrent dans P.72 ; le taux
  CAF/FAB et le traitement du fret ; le sort des 714,3 MD de dépenses publiques à l'étranger ; le
  contenu des 1 121,2 MD de services financiers (SIFIM importés, assurance brute ou nette).

## Recherches négatives (procédure `affirmer-une-absence`)

Toutes ces recherches datent du 29/11/2026 et portent sur le texte extrait par `pdftotext` des
éditions 2013-2017, 2015-2020, 2017-2021, 2018-2022, 2019-2023, 2020-2024 et 2021-2025 des
*Comptes de la nation*, de la note de changement de base 2015 et de la présentation du SCNT 1997.
- Justification de la correction SIFIM limitée aux administrations publiques. Motifs : « intérêts
  bancaires », « intérêts du SCN », « taux de référence », « Correction SIFIM ». Seuls les libellés
  de tableaux répondent.
- Contenu des « revenus pétroliers » et place des redevances pétrolières. Motifs : « pétrol »,
  « hydrocarbure ». Il n'y a que des intitulés de branches et de produits (« Pétrole et gaz
  naturel », raffinage).
- Valorisation de la redevance gaz. Motifs : « redevance », « gazoduc », « gaz algérien ». Seules
  la p. 15 et les libellés « Loyers nets des terres et redevances » répondent.
- Sens de « correction territoriale ». Il n'a été trouvé que comme libellé de tableau.
- Note méthodologique plus complète de la base 2015, annoncée en note 1, p. 3, de la note de
  changement de base : absente de `data/raw/ins-publications/comptes-de-la-nation/`. Recherche web
  du 29/11/2026 (« ins.tn note méthodologique comptes nationaux base 2015 SCN 2008 changement de
  base PDF ») : seuls le « Document synthese » du 15/08/2021
  (https://www.ins.tn/sites/default/files-ftp1/files/publication/pdf/15082021%20SCNT%20Base%202015%20Document%20synthese.pdf),
  téléchargé et identique à la note déjà entreposée (SHA-256 `499e5197…0de34`, même empreinte), et
  les éditions des *Comptes de la nation* déjà entreposées sont sortis. Note complète non trouvée.
- Note de la BCT sur le passage de la balance des paiements au MBP6 : recherche web du 29/11/2026
  (« bct.gov.tn balance des paiements sixième édition MBP6 note méthodologique passage MBP5
  Tunisie ») : rapports annuels et articles de presse seulement ; CEIC annonce une série MBP6
  trimestrielle depuis 2018 (agrégateur, non vérifié). Note non trouvée.
- Contrats de partage de production : aucune occurrence dans le SCN 2008, le MBP6 et le MSFP 2014
  (motifs ci-dessus, QC24).

Rien de cela ne prouve que l'INS ne publie pas l'information. Les points restent des TODO ou des
questions à l'INS.

## Pour le cahier de l'expert (`questions-expert-comptabilite-nationale.md`, à verser par l'auteur)

1. Pourquoi la « Correction SIFIM » n'existe-t-elle que pour les administrations publiques ? Les
   intérêts des administrations sont-ils repris en intérêts bancaires ?
2. Redevance gazoduc, 2018 (624,7) et 2022 (1 572,0) : quelle source, et quel secteur reçoit en
   2022 le solde des 2 397,9 versés par le reste du monde ?
3. Où sont rangées les redevances pétrolières, reclassées en recettes fiscales du budget en 2012,
   et le produit de la commercialisation des hydrocarbures de l'État (LFC 2015) ?
4. Le travail à façon est-il compté en brut dans P.61 et P.71, malgré la p. 11 ?
5. Passage du tableau 19 de la BCT à P.72 : taux CAF/FAB, correction territoriale, dépenses
   publiques à l'étranger, services financiers.

## À verser à `tunisia-data`

Rien à verser. Un seul téléchargement, de contrôle : le « Document synthese » de l'INS
(15/08/2021), identique octet pour octet à
`data/raw/ins-publications/comptes-de-la-nation/INS_2021-08-15_note_changement_de_base_2015.pdf`
(SHA-256 `499e51976ec5bce54cac0b4ddd0bbd09706787a6b7943f73d79dde325490de34`), donc déjà en place ;
la copie reste dans le répertoire temporaire de la session.
Le fichier `docs/notes/qa-versements-tunisia-data.md` cité dans la consigne n'existe pas dans ce
worktree (branche `qa/reponses-propriete`). Pistes de collecte, non faites :
- la note méthodologique complète de la base 2015 de l'INS ;
- un MBP6 rétropolé avant 2019 auprès de la BCT ;
- la loi de règlement 2022, article de la redevance gazoduc.

## Sources web (données non fiables)

- *L'Economiste maghrébin*, 3/10/2025, https://www.leconomistemaghrebin.com/?p=645276, consulté
  le 29/11/2026 : répartition 2022-2024 de la redevance gaz entre espèces et nature, sans source ;
  total égal à la somme de la BCT.
- *Webmanagercenter*, 28/04/2026,
  https://www.webmanagercenter.com/2026/04/28/565589/gaz-naturel-quel-avenir-pour-le-transmed/,
  consulté le 29/11/2026 : taux et paiement en gaz ou en devises, sans source.
- *La Presse*, 25/10/2026,
  https://www.lapresse.tn/2026/10/25/budget-2027-les-recettes-fiscales-prevues-estimees-a-49-6-milliards-de-dinars/ :
  non lue (connexion refusée le 29/11/2026) ; non utilisée.
- Moteur de recherche, 29/11/2026, deux requêtes sur le contenu des « revenus pétroliers » : aucune
  source primaire ; résumés non utilisés.
