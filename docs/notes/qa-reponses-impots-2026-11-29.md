# Réponses du comptable national sur les impôts et la compensation (QC19 à QC22, QC26)

Statut : 29 novembre 2026, document de travail. Les questions viennent de
`docs/notes/qa-questions-comptable-national.md` ; elles reprennent A1 à A5 du cahier
`docs/notes/questions-expert-comptabilite-nationale.md`, dont les tests déjà faits ne sont pas refaits
ici (périmètre S13 = S1311, signe de l'écart). Montants en millions de dinars (MD) courants, base 2015.

Sources normatives, lues dans l'entrepôt (`tunisia-data/data/raw/normes/`) :
- SCN 2008, édition française (`SNA2008FR.pdf`). Pages imprimées. Décalage du fichier : page imprimée + 63.
- MSFP 2014 (`GFSM_2014_FRE.pdf`). Pages imprimées. Décalage du fichier : page imprimée + 25.

Sources tunisiennes :
- INS, *Les comptes de la nation*, 19 éditions de 2001-2005 à 2021-2025
  (`ins-publications/comptes-de-la-nation/`).
- Classeur des recettes fiscales du ministère des Finances (`minfinances/recettes_fiscales.xls`, SHA-256
  `251c5aa8…`, fiche `sources/minfinances-recettes-fiscales.md`), lignes 12, 18, 27, 30, 33, 36, 39 à 41,
  47 et 48.
- Cache des comptes des secteurs (`precis/_seriescache/cnat-secteurs.csv`), dernière édition de chaque année.

Les écarts du § 0 sont **des calculs de cette note**. Ils ont été refaits par un script jetable, à partir
des deux fichiers ci-dessus. Les valeurs de 2023 retombent sur celles du cahier : +664,4 (A3), −1 626,6 (A2).

## Tableau récapitulatif

| N° | Réponse en une phrase | Statut | Source principale |
|---|---|---|---|
| QC19 | La norme veut une TVA nette des remboursements, enregistrée au fait générateur. La TVA de l'INS suit le budget à 0,5 % près en moyenne (2015-2023), alors que les restitutions pesaient 6 à 9 % des recettes de TVA en 2010-2014 : on en infère fortement que la TVA des comptes est nette des restitutions, comme le budget, si ces restitutions sont restées du même ordre après 2014. L'écart de +255,3 en 2022 ne s'explique ni par un brut/net ni par un simple décalage d'un mois. | Tranché par la norme pour le principe (MSFP 2014 § 5.27 ; SCN 2008 § 7.84, 7.104 et 3.171). Le caractère net de la TVA de l'INS est une inférence forte, pas un texte de l'INS ; la série des restitutions 2015-2023 la confirmerait. La méthode de passage aux droits constatés est à demander à l'INS. | MSFP § 5.27, p. 92 ; SCN § 7.84, p. 145 ; CDPF art. 35 ; rapport du MF sur le contrôle fiscal, p. 11 |
| QC20 | Par la norme, D.212 réunit les droits de douane et tous les impôts dus au passage de la frontière, sauf la TVA : taxes sur les ventes, accises, impôts sur services, profits de monopoles d'importation (§ 7.93-7.94). Un droit d'accise perçu plus tard, dans la distribution, relève de D.214 (§ 7.91). La rubrique « Droits de Douanes » du budget comprend déjà la redevance de prestations douanières. Le surplus de D.212 (213 à 445 MD) vient donc d'autres prélèvements perçus en douane, non identifiés. | Tranché par la norme pour la définition. Le contenu retenu par l'INS n'est pas tranché : à demander à l'INS. | SCN § 7.91, 7.93, 7.94, p. 146-147 ; Cour des comptes (redevance) ; classeur MF, « Régime douanier » |
| QC21 | La norme répartit les « autres impôts indirects » du budget selon la nature du prélèvement et l'unité qui paie. Les impôts sur des produits ou des transactions vont en D.214 (§ 7.96). Les prélèvements sur salaires, sur bâtiments d'entreprise et sur licences d'entreprise vont en D.29 (§ 7.97). Ce que paient les ménages pour leurs véhicules va en D.59 (§ 8.64 c). Les droits de succession vont en D.91 (§ 8.63). Les droits proportionnés au coût d'un service sont des ventes, les amendes des D.759. L'écart de −531 à −665 MD par an (2015-2021), puis de −1 360 et −1 567 MD (2022-2023), dit qu'une part de la rubrique sort de D.2. Aucune ventilation par prélèvement n'a été trouvée dans l'inventaire des tableaux des comptes de la nation (recherche du 29/11/2026) ; TODO. | Tranché par la norme pour les règles de classement. La répartition de l'INS n'est pas tranchée : à demander à l'INS. | SCN § 7.96, 7.97, 8.63, 8.64, p. 148-149 et 168-169 ; MSFP § 5.74, p. 101 |
| QC22 | La norme met D.5 en droits constatés. Elle permet expressément d'enregistrer les retenues à la source et les acomptes au moment du paiement, et le solde à l'année de sa liquidation. L'INS a déclaré enregistrer les impôts en droits constatés à partir d'une note technique (éditions en base 1997, 2005-2009 à 2013-2017, p. 23). Les éditions en base 2015 ne le disent plus, et la note technique est introuvable. | Tranché par la norme : droits constatés, avec la souplesse pour les retenues à la source. La pratique de l'INS est déclarée pour la base 1997, non documentée pour la base 2015 : à demander à l'INS. | SCN § 3.171, p. 56 ; § 8.58 et 8.61, p. 167-168 ; MSFP § 3.82, p. 54, et § 5.15, p. 89 ; INS, éd. 2005-2009, p. 23 |
| QC26 | Par la norme, une subvention sur les produits s'enregistre quand le produit subventionné est vendu, quelle que soit la date de paiement. Un impayé de l'État ne retire rien à la subvention : il s'inscrit en autre compte à payer. La compensation du budget est une donnée de caisse : elle comprend des règlements d'années antérieures (3 150 MD inscrits en 2020) et laisse de côté le dû non réglé. Le stock de subventions non réglées aux entreprises publiques passe de 5 934,8 (2021) à 7 680,5 (2022) puis 6 956,8 MD (2023). Le calendrier explique au plus 57 % de l'écart de 2022, et ne va pas dans le bon sens en 2023. | Tranché par la norme : moment de la vente ; arriérés hors de la subvention. Le décalage est établi par les documents du MF pour 2020 et 2022, en partie seulement. La méthode de l'INS est à demander à l'INS. | SCN § 3.171 et 7.100, p. 56 et 149 ; MSFP § 3.71, p. 52 ; MF, rapport sur le budget 2021, p. 17 ; rapport sur les entreprises publiques, LF 2025, p. 121 |

## 0. Écarts mesurés : comptes de l'administration centrale contre le budget

Calcul de la note. Pour les comptes : S1311, ressources, dernière édition de chaque année. Pour le
budget : réalisations du classeur des recettes fiscales du MF (DD : droits de douane ; DC : droits de
consommation ; AII : autres impôts indirects ; IR et IS : impôt sur le revenu et impôt sur les sociétés).

| Année | D.211 − TVA | (D.212+D.213+D.214+D.29) − (DD+DC+AII) | D.5 − (IR+IS) | D.212 − DD | D.214 − DC | AII (budget) | D.91 (INS) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | −37,7 | −553,9 | 162,2 | 213,0 | 1 135,3 | 3 060,1 | 54,8 |
| 2016 | 10,2 | −531,2 | −30,3 | 232,3 | 1 240,8 | 3 173,3 | 62,3 |
| 2017 | 36,6 | −629,0 | 19,8 | 211,4 | 1 276,2 | 3 299,7 | 33,7 |
| 2018 | 109,7 | −566,6 | 804,4 | 214,9 | 1 435,1 | 3 941,4 | 65,3 |
| 2019 | 130,4 | −664,6 | −1 266,6 | 298,3 | 1 487,8 | 4 298,5 | 63,0 |
| 2020 | −26,5 | −561,9 | −498,3 | 276,8 | 1 398,6 | 3 760,3 | 52,3 |
| 2021 | −20,0 | −603,1 | −665,0 | 360,4 | 1 494,8 | 4 335,9 | 74,0 |
| 2022 | 255,3 | −1 360,3 | −855,7 | 414,2 | 1 623,5 | 5 497,2 | 80,7 |
| 2023 | −59,3 | −1 567,4 | 664,4 | 444,5 | 1 695,9 | 5 884,0 | 50,1 |

Lecture : le bloc des impôts indirects hors TVA a un écart stable de 2015 à 2021, puis un saut en
2022. Ce profil désigne un classement, puis une rupture. L'écart de D.5 change de signe : il désigne un
calendrier, ou des reclassements qui varient d'une année à l'autre.

## QC19 — La TVA des comptes est-elle nette des restitutions ? Quel moment d'enregistrement ?

**Réponse.** La norme demande une TVA nette des remboursements, attribuée à la période du fait
générateur. La TVA de l'INS est, selon une inférence forte, nette des restitutions, comme le budget.
L'écart de 2022 (+255,3) n'est pas expliqué.

**Ce que dit la norme.**
- MSFP 2014, § 5.27, p. 92 : « Les remboursements d'impôts […] viennent en déduction de la catégorie
  d'impôt correspondante. Dans l'enregistrement en droits constatés, les remboursements sont attribués
  à la période au cours de laquelle est intervenu l'événement qui a généré les surévaluations ou les
  trop-perçus. » Sur la TVA : « Si, en l'occurrence, le remboursement est supérieur aux impôts à payer
  par un contribuable, la différence est comptabilisée comme une réduction de la catégorie d'impôt
  correspondante. »
- MSFP 2014, § 3.104, p. 57, en base caisse : les recettes sont « les rentrées fiscales de l'État, nettes
  des remboursements effectués pendant la période couverte ».
- SCN 2008, § 7.84, p. 145 : « Tous les impôts doivent être enregistrés dans le SCN sur la base des droits
  constatés » ; « un impôt sur la vente, le transfert ou l'utilisation d'un produit doit être enregistré au
  moment de cette vente […] moment qui ne coïncide pas nécessairement avec celui […] auquel le paiement a
  effectivement lieu ».
- SCN 2008, § 7.89, p. 145-146 : la TVA est « déductible » ; D.211 est la TVA nette des déductions.
  L'INS l'intitule « TVA non déductible ».
- SCN 2008, § 7.104, p. 150 : les subventions sur les exportations « ne comprennent pas le
  remboursement aux frontières douanières des impôts sur les produits acquittés précédemment sur des
  biens ou des services alors qu'ils étaient sur le territoire économique ». Un remboursement d'impôt
  sur les produits n'est donc pas une subvention (D.3) : il vient en déduction de l'impôt.
- Une passe sur le texte extrait du SCN 2008 avec les mots « rembours » et « restitu » n'a pas trouvé
  de règle propre aux remboursements de crédits de TVA. La règle vient donc du MSFP, que le SCN 2008
  reconnaît comme couvrant les mêmes recettes fiscales (§ 7.81, p. 145).

**Ce que mesurent les sources tunisiennes.**
- Le budget est tenu en caisse : « Revenue is recorded as it is collected » (FMI, *Tunisia: Fiscal
  Transparency Evaluation*, CR 16/339, novembre 2016, § 17, p. 25). C'est un rapport extérieur, cité en
  contrôle.
- La restitution « s'effectue par prélèvement direct sur les recettes » de l'impôt en cause. C'est
  l'article 35 du code des droits et procédures fiscaux, loi n° 2000-82, JORT n° 64 du 11 août 2000,
  p. 1879, déjà relevé dans `docs/notes/fiscalite-tva-deductions-documentation.md`, § d. Les recettes
  de TVA du budget sont donc nettes des restitutions de l'année de paiement.
- Ordre de grandeur des restitutions de TVA en 2010-2014 : 349,9 ; 268,3 ; 287,7 ; 402,3 ; 307,2 MD,
  soit 6,0 à 9,3 % des recettes de TVA. Source : MF, *Rapport d'activité : le contrôle fiscal*, p. 11,
  même note.
- D.211 − TVA du budget, 2015-2023 (§ 0) : de −59,3 à +255,3. En moyenne +44,3 MD, soit +0,5 % des
  recettes.

**Raisonnement.** Si l'INS partait d'une TVA brute, et si les restitutions étaient restées de 6 à 9 %
des recettes après 2014, D.211 dépasserait le budget de 600 à 900 MD en 2022. L'écart moyen est de
0,5 %. On en infère que la TVA des comptes est nette des restitutions, au même titre que la série du
budget. L'hypothèse porte sur le niveau des restitutions de 2015 à 2023, qui n'a pas été mesuré. Source
qui la confirmerait : la série des restitutions de TVA de la direction générale des impôts, ou les
rapports du MF sur le contrôle fiscal après 2014. Une seule autre lecture reste ouverte, et elle
donne le même résultat : un brut diminué des restitutions rattachées en droits constatés. Les deux
séries ne permettent pas de trancher entre elles.

**Moment d'enregistrement.** Deux tests de décalage d'un mois ont été faits sur la série de TVA du
budget. La corrélation avec la croissance de l'année est de 0,52 ; avec la croissance de l'année
suivante, de −0,51. Ni l'un ni l'autre ne reproduit les écarts : en 2022, le décalage d'un mois
prédit +117,4 ou +24,2, contre +255,3 observé. Le décalage d'un mois est donc un facteur possible,
non suffisant. L'écart de 2022 reste à expliquer : rattrapage de restitutions, ajustement de droits
constatés, ou révision.

**Statut.**
- Le principe (net, droits constatés) est tranché par la norme : MSFP § 5.27 ; SCN § 7.84.
- Le caractère net de D.211 est une inférence forte, qui repose sur le niveau supposé des
  restitutions après 2014. Ce n'est pas un texte de l'INS.
- La méthode de passage de la caisse aux droits constatés est à demander à l'INS. Pièce à demander :
  la note technique annoncée dans les éditions en base 1997 (voir QC22).

**Ce que cela change pour la reconstruction.** D.211 se reconstruit sur la TVA du budget, sans
ajouter les restitutions. La couverture de 98 à 101 % est la bonne mesure. L'écart résiduel reste sur
l'axe « base » (caisse contre droits constatés, choix C6) et ne se corrige pas. Pour 2022, le résidu
se garde affiché avec la mention « non expliqué ». Aucune ligne « restitutions » n'est à ajouter au
registre.

## QC20 — Que contient D.212 au-delà des droits de douane du budget ?

**Réponse.** Par définition, D.212 réunit les droits de douane et tous les impôts dus au passage de la
frontière, sauf la TVA. Le budget met déjà la redevance de prestations douanières dans ses « droits de
douane ». Le surplus de D.212, de 213 à 445 MD selon l'année, vient donc d'autres prélèvements perçus
en douane. Ils n'ont pas été trouvés dans les publications de l'INS (recherche du 29/11/2026, voir
la section « Recherches faites ») ; TODO.

**Ce que dit la norme.**
- SCN 2008, § 7.90, p. 146 : les droits et impôts sur les importations « deviennent payables quand ces
  biens franchissent les frontières nationales ou douanières du territoire économique ».
- SCN 2008, § 7.93, p. 147 : les droits sur les importations sont « les droits de douane ou […] autres
  prélèvements à l'importation qui sont payables sur certains types de biens à leur entrée sur le
  territoire économique ».
- SCN 2008, § 7.94, p. 147 : les autres impôts sur les importations sont « tous les impôts (à
  l'exception de la TVA et des droits sur les importations) […] qui deviennent payables quand des biens
  entrent sur le territoire économique ». Ils comprennent :
  - a, « Les impôts généraux sur les ventes » dus sur les importations ;
  - b, « Les droits d'accise : […] ils peuvent s'ajouter aux droits sur les importations quand les biens
    pénètrent sur le territoire économique » ;
  - c, les impôts sur des services spécifiques fournis par des non-résidents ;
  - d, « Les profits des monopoles d'importation » ;
  - e, les impôts résultant de taux de change multiples.
- SCN 2008, § 7.91, p. 146 : les impôts payés ensuite, dans les circuits de distribution, sur des biens
  déjà importés « ne sont pas enregistrés comme des impôts sur les importations mais comme des impôts sur
  les produits, à l'exclusion de la TVA ». Le même droit d'accise peut donc aller en D.212 ou en D.214,
  selon le moment où il devient dû (§ 7.83, p. 145).
- Le MSFP 2014 a la même frontière : codes 11412.1, 1142.1 et 1144.1, tableau A7.3, p. 364, déjà
  relevés dans `docs/notes/ecarts-2023-definitions-2026-11-25.md`.

**Ce que mesurent les sources tunisiennes.**
- La rubrique « Droits de Douanes » du budget comprend déjà la redevance de prestations douanières, à
  l'importation et à l'exportation (Cour des comptes, rapports sur les lois de règlement 2018-2024 ;
  tableau dans `docs/notes/fiscalite-droits-douane-chiffres.md`, § 2.2). Pour 2023 : 1 519,7 de droits,
  290,7 de redevance à l'importation et 38,6 de redevance à l'exportation, soit 1 849,0. La redevance
  ne peut donc pas expliquer l'excédent de D.212 sur cette rubrique, puisqu'elle y est déjà.
- Une partie de la redevance, celle perçue à l'exportation, relèverait selon la norme des impôts à
  l'exportation (D.213). Or D.213 vaut 104,4 en 2023 (S1311), plus que les 38,6 de redevance à
  l'exportation. D.212 + D.213 dépassent donc les « droits de douane » du budget de 548,9 en 2023.
- Les recettes du « Régime douanier » (classeur du MF, ligne 48 : tout ce que la douane perçoit, TVA et
  droits de consommation compris) valent 4 273,1 en 2015 et 9 591,6 en 2023. Le rapport semestriel du
  MF à fin décembre 2023 (tableau 5, p. 19) donne 9 605 pour le régime douanier et 28 422 pour le
  régime intérieur. D.212 n'en prend qu'une petite part. L'INS n'y range donc ni la TVA à l'importation
  (en D.211), ni l'essentiel du droit de consommation perçu en douane.
- Le tableau des ressources et des emplois de l'INS donne D.212 par produit (colonne « Droits de
  douane »). En 2021, édition 2021-2025, p. 151 et suivantes, sur un total de 1 780,5 :
  - produits des industries mécaniques et électriques : 745,7 ;
  - produits pétroliers raffinés : 266,6 ;
  - produits de l'agriculture : 253,6 ;
  - produits agro-alimentaires : 157,0 ;
  - produits des industries diverses : 137,4 ;
  - produits chimiques : 102,9 ;
  - textile, habillement et cuir : 96,0 ;
  - autres produits minéraux non métalliques : 20,5.

  Ces lignes somment à 1 780,3.
- Recherche d'une note de l'INS qui donnerait le contenu de D.212 : « douan » et « importation » dans
  les 19 éditions et la note de changement de base. Seul résultat : la phrase de méthode « impôts sur les
  importations qui sont les droits de douane » (éd. 2005-2009, p. 16 ; présentation du SCNT97, mars 2021).
  Elle ne nomme aucun autre prélèvement, alors que les chiffres en montrent.

**Statut.**
- La définition est tranchée par la norme : SCN § 7.91, 7.93, 7.94.
- Le contenu retenu par l'INS n'est pas tranché : à demander à l'INS (question A1, inchangée sur le
  fond).
- Hypothèse éliminée ce jour : la redevance de prestations douanières. Elle est déjà dans les « droits
  de douane » du budget.
- Candidats restants, non vérifiés : les droits de consommation perçus en douane sur les produits de
  l'accise (tabacs, alcools, véhicules, produits pétroliers), au sens du § 7.94 b ; les taxes au profit
  de fonds spéciaux perçues à l'importation ; le prélèvement à l'importation du FODEC. Aucune série
  budgétaire publiée ne ventile ces prélèvements entre régime douanier et régime intérieur.

**Test proposé, non fait.** Comparer, produit par produit, D.212 du tableau des ressources et des
emplois aux droits de douane par chapitre tarifaire. La source serait les statistiques de la douane ou
la Cour des comptes. Un excédent concentré sur les produits soumis à l'accise désignerait le droit de
consommation à l'importation.

**Ce que cela change pour la reconstruction.**
- D.212 ne se couvre pas par la seule rubrique « droits de douane ». Ajouter la redevance compterait
  deux fois un montant déjà inclus.
- Tant que l'INS ne répond pas, la couverture stable de 80 % reste un écart de périmètre nommé. Le
  manque de 213 à 445 MD est à porter, dans `postes-comptables.csv`, comme « autres prélèvements à
  l'importation, non identifiés ». C'est une décision de Mahdi, qui n'est pas prise ici.
- Une correction croisée est attendue : tout droit de consommation que l'INS range en D.212 sort de
  D.214. QC20 et QC21 se règlent donc ensemble.

## QC21 — Répartition des « autres impôts indirects » entre D.214, D.29 et D.2

**Réponse.** La norme dit où va chaque prélèvement, selon sa nature et l'unité qui paie. Les chiffres
montrent qu'une part de la rubrique sort de D.2. La répartition faite par l'INS n'a pas été trouvée
dans les tableaux publiés (inventaire, voir « Recherches faites ») ; TODO.

**Ce que dit la norme.**
- D.214 (SCN 2008, § 7.96, p. 148) reçoit les impôts sur les produits autres que la TVA et les impôts
  à l'importation :
  - a, impôts généraux sur les ventes ;
  - b, droits d'accise ;
  - c, impôts sur des services spécifiques (« transports, communications, assurances […] hôtels […]
    paris et loteries ») ;
  - d, impôts sur les opérations mobilières et immobilières, « à acquitter sur les achats et sur les
    ventes d'actifs non financiers et financiers » ;
  - e, profits des monopoles fiscaux.
- D.29 (§ 7.97, p. 149) reçoit :
  - a, les impôts sur les salaires ou la main-d'œuvre « à acquitter par les entreprises déterminés en
    proportion des salaires » (cas de la taxe de formation professionnelle et du FOPROLOS, question A9) ;
  - b, les impôts périodiques sur les terrains et bâtiments des entreprises ;
  - c, les autorisations commerciales et professionnelles ;
  - d, l'utilisation d'actifs fixes par les entreprises ;
  - e, les droits de timbre qui ne frappent pas des catégories d'opérations déjà identifiées.
- Hors de D.2 :
  - D.59, pour les paiements des ménages « pour avoir le droit de détenir ou d'utiliser des
    véhicules » (§ 8.64 c, p. 169) ;
  - D.59 encore, pour les impôts courants sur le patrimoine des ménages (§ 8.63, p. 168) ;
  - D.91 pour les droits de succession (§ 8.63) ;
  - ventes de services quand le paiement est proportionné au service : « Le paiement n'est enregistré
    comme un impôt que s'il est disproportionné par rapport aux coûts de production des services »
    (MSFP 2014, § 5.73-5.74, p. 101) ;
  - amendes et pénalités, à enregistrer à part « et non comme des impôts », bien qu'« en pratique ils
    sont habituellement regroupés avec les impôts » (SCN § 7.86, p. 145).
- Un même prélèvement change de case selon qui le paie : impôt annuel sur les automobiles, en D.29 pour
  une entreprise, en D.5 pour un ménage (§ 7.83, p. 145).

**Ce que mesurent les sources tunisiennes.**
- « Autres impôts indirects » du budget, 2023 : 5 884,0. Ce total réunit les fonds spéciaux du Trésor
  (3 246,2), les fonds de concours (montant faible) et les « Autres » (2 637,8). Classeur du MF,
  lignes 36, 39, 40 et 41.
- Écart du bloc hors TVA (§ 0) : de −531 à −665 de 2015 à 2021, puis −1 360,3 (2022) et −1 567,4
  (2023). Les fonds spéciaux du Trésor passent de 2 125,6 (2021) à 3 001,0 (2022), puis 3 246,2 (2023).
  La rupture de l'écart coïncide avec ce saut.
- Piste repérée, non vérifiée.
  - Le rapport semestriel du MF à fin décembre 2023 range la hausse de la contribution sociale de
    solidarité des sociétés (LF 2023, art. 22) dans les « recettes affectées », à l'intérieur des
    hausses des « autres impôts et taxes » : « المداخيل الموظفة: 245 م د بالعلاقة مع الترفيع في
    المساهمة التضامنية الاجتماعية بالنسبة للشركات حسب ما جاء في الفصل 22 من قانون المالية لسنة
    2023 » (p. 23, texte arabe lu à l'image).
  - Assise sur les bénéfices et les revenus, cette contribution relève, par la norme, de D.51 (§ 8.61).
  - Si l'INS l'y range, elle quitte le bloc D.2 du budget pour D.5. Le signe va dans le sens des deux
    écarts de 2023 : −1 567,4 sur D.2 et +664,4 sur D.5.
  - Test de la rupture. La contribution est née de la loi de finances pour 2018 (art. 53), et le
    tableau A de la loi de finances pour 2019 la range parmi les impôts directs, ligne 13-08
    (`precis/fr/fiscalite/_taxes_fonds_speciaux.qmd`, `r-fst-css-2019` ; `_impot_revenu.qmd`). Si le
    reclassement expliquait les résidus, les deux écarts devraient rompre la même année en sens
    contraires. Ce n'est pas le cas :
    - en 2018, l'écart de D.5 saute (+19,8 à +804,4), mais celui du bloc D.2 ne se creuse pas
      (−629,0 à −566,6) ;
    - en 2022, le bloc D.2 se creuse (−603,1 à −1 360,3), mais l'écart de D.5 reste négatif (−855,7).
  - La piste n'est donc pas soutenue par les chiffres. Le chapitre des fonds spéciaux du précis
    écarte déjà la contribution comme cause du saut de 2022. Le classement de la hausse de 2023 parmi
    les « recettes affectées » du rapport semestriel ne s'accorde pas non plus avec la ligne 13-08 de
    2019. C'est un point à faire préciser par le MF.
- Les impôts en capital de l'INS (D.91, de 33,7 à 80,7 MD) peuvent venir des droits de succession du
  budget. Ils n'expliquent qu'une petite part de l'écart.
- La ligne « Autres impôts directs » de l'INS (opérations agrégées, éd. 2021-2025, p. 36) vaut 1 946,6
  (2021), 2 451,8 (2022) et 3 328,7 (2023). Elle est assez grande pour recevoir des prélèvements que le
  budget range en impôts indirects, comme les vignettes des ménages, qui relèvent de D.59. Ce n'est pas
  établi.

**Statut.**
- Les règles de classement sont tranchées par la norme : SCN § 7.96, 7.97, 8.63, 8.64 ; MSFP § 5.74.
- La répartition faite par l'INS n'est pas tranchée : à demander à l'INS.
- Pièce à demander : la table de passage des articles du tableau A (titre I, recettes fiscales, et
  fonds spéciaux du Trésor) aux opérations D.212, D.213, D.214, D.29, D.5, D.91 et aux ventes.

**Ce que cela change pour la reconstruction.**
- D.214 ne se couvre pas par les seuls droits de consommation : il les dépasse de 1 135 à 1 696 MD.
  Les autres impôts sur les produits (assurances, enregistrement des mutations, timbres sur produits,
  monopoles) sont dans les « autres impôts indirects » du budget.
- D.29 n'a pas de série. Ses candidats sont la taxe de formation professionnelle, le FOPROLOS, la
  taxe sur les établissements et les licences.
- Ajouter toute la rubrique « autres impôts indirects » à D.2 surestimerait D.2 de 531 à 1 567 MD.
  Il faut ventiler article par article avant d'ajouter des lignes au registre. Tant que la table n'est
  pas obtenue, D.214 et D.29 restent « instables » et l'écart reste affiché, non comblé.
- Une partie du résidu de D.5 (QC22) vient sans doute du même reclassement. Les deux écarts se lisent
  ensemble.

## QC22 — Les impôts courants (D.5) sont-ils en droits constatés ? Retenues à la source ?

**Réponse.** La norme met D.5 en droits constatés et permet d'enregistrer les retenues à la source au
paiement. L'INS a déclaré appliquer les droits constatés aux impôts en base 1997, d'après une note
technique qui n'est pas publiée. La base 2015 ne dit rien.

**Ce que dit la norme.**
- SCN 2008, § 3.171, p. 56 : « Les impôts courants sur le revenu sont enregistrés au moment où est
  perçu le revenu sur lequel ils portent, même s'il est possible que les impôts prélevés à la source
  doivent être enregistrés au moment où ils sont retenus. »
- SCN 2008, § 8.61, p. 168 : « Les impôts sur le revenu retenus à la source (prélèvement fiscal à la
  source) et les versements anticipés réguliers d'impôts sur le revenu peuvent être enregistrés dans les
  périodes au cours desquelles ils sont payés, toute créance fiscale finale sur le revenu étant
  enregistrée dans la période au cours de laquelle elle est déterminée. »
- SCN 2008, § 8.58-8.59, p. 167 : les montants sont ceux qu'attestent avis, déclarations et documents
  fiscaux, sans compter les impôts qui ne seront vraisemblablement jamais recouvrés. Quand l'écart entre
  dû et payé est systématique, « il peut être préférable […] de limiter la mesure des impôts […] à ceux
  qui sont effectivement payés », enregistrés au moment du fait générateur.
- MSFP 2014, § 3.82, p. 54, et § 5.15, p. 89. Même souplesse : « Une exception de fait au principe
  général concerne les impôts retenus à la source ou les acomptes provisionnels au titre de l'impôt sur
  le revenu qui peuvent être enregistrés durant la période où ils sont versés ».
- MSFP 2014, § 3.80, p. 53-54, donne deux méthodes :
  - les montants exigibles, corrigés de coefficients de non-recouvrement ;
  - les montants encaissés, qui « font l'objet d'un ajustement dans le temps de sorte qu'ils sont
    attribués à la période durant laquelle l'activité a eu lieu pour faire naître le passif ».

**Pratique de l'INS.**
- Éditions en base 1997, de 2005-2009 à 2013-2017 (9 éditions), même texte, p. 23 de l'édition
  2005-2009, § « Enregistrement des opérations selon les droits constatés » : « Le SCNT97 préconise la
  mise en œuvre du principe des droits constatés (les impôts, les subventions, les intérêts, les
  cotisations et prestations sociales…). […] Une note technique a été rédigée expliquant le passage des
  droits de caisse (montant effectivement reçu au cours de l'exercice) aux droits constatés. » Texte
  identique dans la présentation du SCNT97 de l'INS (`INS_2021-03_cnat_presentation_SCNT97.pdf`).
- Éditions 2001-2005 à 2004-2008 : le paragraphe n'y est pas.
- Éditions en base 2015 (2015-2020 ; volumes A et B de 2015-2020 ; 2017-2021 à 2021-2025) et note de
  changement de base du 15/08/2021 : aucune occurrence de « constat », « exigib », « encaiss » ni
  « base caisse » dans ce sens. Les trois occurrences du volume B portent sur des « écarts constatés »
  du TOF. La méthode des APU (éd. 2021-2025, p. 15) dit seulement : « Les sources statistiques
  mobilisées s'articulent sur des données budgétaires : les recettes et les dépenses détailles de l'Etat
  et des collectivités locales et les états financiers des caisses de sécurité sociales. »
- Recherche de la note technique : texte de toutes les éditions locales, par script, le 29/11/2026 ;
  recherche web sur ins.tn et dans les rapports du FMI, le 29/11/2026. Aucun résultat. La note n'est
  pas dite inexistante : elle n'est pas publiée dans ce qui a été parcouru.

**Ce que mesurent les chiffres.** D.5 − (IR + IS) change de signe quatre fois (§ 0). Le cahier
l'avait vu (A3).
- Le couple 2018-2019 (+804,4 puis −1 266,6) a le profil d'un report d'une année sur l'autre, ou d'une
  rupture de la série budgétaire. Le cahier relève la hausse de 43 % des impôts sur les salaires en
  2019 (A15).
- La souplesse permise pour les retenues à la source explique que la part sur salaires puisse rester
  en caisse. Les impôts sur les salaires font 7 905 MD sur 11 373 d'impôt sur le revenu en 2023, soit 70 % (rapport semestriel
  du MF, tableau 5, p. 19).
- Elle n'explique pas les à-coups.
- Le reclassement de la contribution sociale de solidarité vers D.5 a été testé (QC21) : il ne
  reproduit pas les ruptures.

**Statut.**
- La norme est tranchée : droits constatés, retenues à la source enregistrables au paiement. SCN
  § 3.171 et 8.61 ; MSFP § 3.82 et 5.15.
- La pratique de l'INS est établie pour la base 1997 par le texte cité, sans la méthode. Pour la base
  2015, elle n'est pas documentée : à demander à l'INS.
- Pièces à demander : la note technique (base 1997), et son équivalent en base 2015 s'il existe ; la
  liste des prélèvements comptés en D.5 en plus de l'impôt sur le revenu et de l'impôt sur les sociétés.

**Ce que cela change pour la reconstruction.**
- La couverture de 91 à 111 % ne se corrige pas par une règle de décalage unique : les tests de
  décalage d'un an sont déjà écartés dans le cahier.
- L'écart est à garder sur l'axe « base » (C6), plus un reclassement possible (QC21).
- Une ligne D.5 « autres impôts directs » ne peut être ajoutée qu'avec la table de passage de l'INS.

## QC26 — La compensation couvre 80 à 121 % de D.31 : calendrier ?

**Réponse.** Oui, en partie. Par la norme, D.31 s'enregistre quand le produit subventionné est vendu,
et un impayé de l'État ne retire rien à la subvention. La compensation du budget est une donnée de
caisse : elle comprend des règlements d'années antérieures et laisse de côté le dû non réglé. Les
documents du MF chiffrent ces deux mouvements. Ils expliquent le sens des écarts de 2020 et 2022, pas
leur montant entier, et pas 2023.

**Ce que dit la norme.**
- SCN 2008, § 7.100, p. 149-150 : « Une subvention sur un produit est généralement payable quand le
  bien ou le service est produit, vendu ou importé ».
- SCN 2008, § 7.105, p. 150 : les autres subventions sur les produits comprennent b, les pertes des
  organismes publics de commercialisation, pour lesquels « les subventions sont enregistrées au moment
  où les biens sont vendus ». Elles comprennent aussi c, les transferts réguliers à des sociétés publiques « dans le
  but de couvrir les pertes permanentes […] parce que, dans le cadre d'une politique économique et
  sociale délibérée, elles font payer des prix qui sont inférieurs à leurs coûts moyens de production ».
  C'est le cas de la compensation versée à l'Office des céréales (b), à la STEG et à la STIR (c).
- SCN 2008, § 3.171, p. 56 : les opérations de répartition « sont enregistrées au moment où naît la
  créance qui s'y rapporte ».
- SCN 2008, § 3.168, p. 56 : « certains agents, les administrations publiques notamment, ne
  comptabilisent pas leurs achats sur la base des droits constatés. Dans ce cas, […] il convient de
  s'attacher à corriger les statistiques de base des écarts et des défauts principaux. »
- MSFP 2014, § 3.71, p. 52 : « L'enregistrement en droits constatés rend en outre entièrement compte de
  tous les montants à recevoir ou à payer en arriérés. Les arriérés sont définis comme les montants
  échus et non réglés. » La contrepartie d'un dû non payé est un autre compte à payer (SCN § 11.127,
  catégorie « Autres comptes à recevoir/à payer »). Elle ne réduit pas la subvention de l'année.
- MSFP 2014, § 6.89, p. 136 : même définition, transferts réguliers aux sociétés publiques compris.

**Ce que mesurent les sources tunisiennes.**
- Le budget est en caisse et ne suit pas les arriérés : « there is no information available for total
  payment arrears or accounts receivable » (FMI, CR 16/339, § 11, p. 21). Rapport extérieur, cité en
  contrôle.
- 2020. La loi de finances complémentaire porte la compensation à 6 236 MD. Ce montant comprend
  « 1600 MD : pour la régularisation des dépenses de compensation des années antérieures au titre des
  carburants », « 1550 MD : pour la régularisation des dépenses de compensation des années antérieures
  au titre des produits de base » et « 100 MD : au titre de la régularisation d'une partie des arriérés
  des sociétés de transport ». Source : MF, *Rapport sur le budget de l'État 2021*, traduction
  française, p. 17 (`compensation-produits-base/minfin_2021_rapport_budget_etat_2021_fr.pdf`, SHA-256
  `d6079fc0…`).
  - La compensation réalisée de 2020 (4 486, BCT) contient donc des règlements d'années antérieures.
    Le montant réglé n'est pas connu : la note d'exécution de décembre 2020 ne les ventile pas.
  - Cela va dans le sens d'une couverture supérieure à 100 % (120,8 %).
- 2023. La loi de finances prévoit, dans les 5 669 MD de carburants et d'électricité, « 220 م د لخلاص
  قسط من متخلدات الشركة التونسية للتكرير » (lu à l'image). Ce sont 220 MD pour régler une tranche des arriérés de la
  STIR. Source : MF, *Rapport sur le budget de l'État 2023*, texte arabe, p. 53
  (`minfin_2022-12_rapport_budget_etat_2023_ar.pdf`).
- Stock des subventions non réglées. Le rapport du MF sur les entreprises publiques (projet de LF 2025)
  donne le poste « تسوية منح » (subventions à régulariser) des créances des entreprises publiques sur
  l'État : 5 934,8 (2021), 7 680,5 (2022), 6 956,8 (2023) (p. 121, graphique 5, valeurs imprimées ;
  `entreprises-publiques/rapports-ep-loi-finances/annexe9_LF2025_entreprises_publiques_ar.pdf`, SHA-256
  `eba1e36e…`).
  - En 2023, il réunit surtout la STEG (3 151,6), l'Office des céréales (2 185,3), la STIR (762) et
    l'Office national de l'huile (512,6) (p. 120).
  - Le rapport du projet de LF 2024 travaille sur un échantillon de 43 entreprises et donne d'autres
    totaux (7 043,6 de créances en 2022). Les deux rapports ne se raccordent pas : seul celui de la LF
    2025 est retenu ici.

**Rapprochement**, calcul de la note. Variation du stock de subventions non réglées, face à D.31
(valeur absolue) moins la compensation du budget :

| Année | D.31 − compensation | Variation du stock non réglé | Part expliquée |
|---|---:|---:|---:|
| 2022 | +3 078,8 | +1 745,7 | 57 % |
| 2023 | +446,8 | −723,7 | signe contraire |

En 2022, une partie de l'écart vient de subventions dues et non payées. Si c'était tout, en 2023 la
baisse du stock (règlements d'arriérés) aurait dû faire passer le budget au-dessus de l'INS. C'est
l'inverse. D'autres facteurs jouent :
- D.31 comprend d'autres subventions sur les produits que la compensation ;
- le stock « à régulariser » n'est pas limité à la compensation ;
- le dû réel 2022 n'est connu que par ce stock, à périmètre d'entreprises non contrôlé ;
- l'INS peut avoir estimé le dû autrement (coûts de la STEG et de la STIR).

**Statut.**
- Le moment d'enregistrement et le traitement des arriérés sont tranchés par la norme : SCN § 7.100,
  7.105, 3.171 ; MSFP § 3.71.
- Le décalage caisse / droits constatés est établi, pour 2020 et 2022, par les documents du MF : son
  sens, pas son montant entier.
- La méthode de l'INS (source du dû de l'exercice) est à demander à l'INS.

**Ce que cela change pour la reconstruction.**
- La compensation du budget est un indicateur de caisse de D.31, pas une mesure. Le résidu de 2020 et
  de 2022 relève de l'axe « base » (C6), sans réalignement.
- Une meilleure approximation du dû serait la compensation payée moins la variation du stock non
  réglé. Le calcul n'est pas fait, et ne doit pas l'être tant que l'écart de 2023 ne se borne pas : il
  renverse le signe, ce qui est la condition de refus d'une approximation.
- Source cible qui rendrait l'approximation inutile : le dû de compensation par exercice, par
  entreprise (STEG, STIR, Office des céréales, Office de l'huile, sociétés de transport). On le
  trouverait dans le rapport annuel sur la compensation ou dans les états financiers des entreprises,
  au poste « subvention d'exploitation de l'exercice ».
- Rappel du § 0 de la collecte : le registre doit porter un facteur −1 (signe de l'INS) et le filtre
  `famille=budget`.

## Recherches faites, résultats négatifs

| Objet | Où | Termes | Date | Résultat |
|---|---|---|---|---|
| Note technique de l'INS, passage caisse → droits constatés | texte des 19 éditions locales, volumes A et B 2015-2020, note de changement de base, présentation SCNT97 | « passage des droits de caisse », « constat », « exigib », « encaiss », « base caisse » | 29/11/2026 | annoncée (9 éditions en base 1997, p. 23 en 2005-2009), non publiée dans ce corpus |
| Idem, en ligne | recherche web (ins.tn, FMI) | « droits constatés » INS Tunisie impôts ; « droits de caisse » « droits constatés » note technique | 29/11/2026 | aucun document |
| Note de l'INS sur le passage budget → impôts des comptes | mêmes éditions ; `serie_methodes_statistiques.pdf` | « budget », « administrations publiques », « recettes » | 29/11/2026 | seulement la phrase de méthode des APU (éd. 2021-2025, p. 15 ; éd. 2005-2009, p. 23-24) |
| Montant des restitutions de TVA après 2014 | web (presse, DGI) ; budget semestriel 2023 | « restitution crédit de TVA » montant | 29/11/2026 | aucune série ; chiffres de presse épars, non retenus |
| Rapport PEFA 2010 (Tunisie) | pefa.org | téléchargement | 29/11/2026 | refusé (HTTP 403) ; non collecté |
| Tableau des impôts par prélèvement, ou table de passage budget → comptes | inventaire des tableaux des comptes de la nation (`tunisia-data`, `sources/ins-comptes-nationaux/inventaire-tableaux.csv`, état du commit `8d6d8ed` du 25/11/2026, branches de données ; 2 473 pages, 18 éditions, 2003-2007 absente de l'inventaire) | titres contenant « IMPOT », « fiscal », « douan », « budg », « recette », « passage », « nature » | 29/11/2026 | trois familles seulement : « Impôts indirects nets de subventions sur la production par secteur d'activité » (15 éditions), « Autres impôts nets de subventions sur la production » (15), et, sans titre propre dans l'inventaire, « Impôts indirects nets de subventions sur les produits » (éd. 2021-2025, p. 112), qui ventile par opération (D.211, D.212, D.214, D.31), pas par prélèvement. Aucune table de passage. |

Le FMI (CR 16/339) a d'abord refusé le téléchargement direct (« Access Denied ») ; le fichier a été
obtenu par la lecture de la page, puis rangé (« À verser »).

## À verser à l'entrepôt `tunisia-data` (catalogue non modifié par cette session)

| Fichier | URL d'origine | Collecte | SHA-256 | Catalogue proposé |
|---|---|---|---|---|
| `data/raw/fmi/imf_2016_cr16339_tunisia_fiscal_transparency_evaluation.pdf` (74 p.) | https://www.imf.org/-/media/websites/imf/imported-full-text-pdf/external/pubs/ft/scr/2016/_cr16339.pdf | 29/11/2026 | `17f450f5436a060e28953049104a68c7bb1258ce637ce168e9971fff645e92d4` | une ligne dans un `sources/fmi-urls.csv` (rapport extérieur, contrôle) |
| `data/raw/minfinances/rapport_semestriel_budget_etat_fin_decembre_2023.pdf` (déjà présent) | non retrouvée dans `sources/` | — | `1c1976fadadc2c61be53bb727e9d5659c251058eaaa8fad2998984a53062539e` | absent des catalogues (recherche du nom de fichier dans `sources/`) : ligne à ajouter, URL à retrouver |

Données non fiables par principe (fichiers du web) : lus par `pdftotext` seulement.

## Pour l'INS (envoi groupé, thème « impôts »)

1. La note technique sur le passage des droits de caisse aux droits constatés, annoncée en base 1997,
   et son équivalent en base 2015.
2. La table de passage des articles budgétaires (titre I et fonds spéciaux du Trésor) aux opérations
   D.211 à D.214, D.29, D.5, D.91 et ventes. Elle répond à QC20, QC21 et en partie QC22.
3. Pour D.212 : la liste des prélèvements perçus en douane comptés en plus des droits et de la
   redevance (droits de consommation à l'importation ?).
4. Pour D.31 : la source du dû de compensation de l'exercice, et le traitement des règlements
   d'arriérés de 2020 et 2022.

Ces quatre demandes complètent E1 et E3 du cahier ; elles n'y sont pas recopiées ici (aucun fichier
existant modifié).
