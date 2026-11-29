# Du budget de l'État aux comptes des administrations publiques (SCN 2008 / MSFP 2014)

Fiche économiste, 29/11/2026. Objet : la méthode de passage, pas un chiffrage. Les manuels
servent à définir, jamais à chiffrer. Constat de départ (sondage 2017-2024, base 2015,
`docs/notes/annexe-budget-desagregation.md`, « Réconciliation central ↔ budget… NON retenue » ;
`precis/_seriescache/budget-comptanat-apu.csv`) : la rémunération des salariés de
l'administration centrale (S1311) et la masse salariale budgétaire concordent à 0,5-4 % près ;
la consommation intermédiaire de S1311 dépasse les « moyens des services » de 40 à 105 % ; la
FBCF de S1311 est inférieure à l'« équipement » de 17 à 50 %.

## 1. La question : trois différences, pas une

- **Base d'enregistrement.** Le budget et la comptabilité publique tunisiens sont tenus en base
  caisse, en partie simple, sans estimation des flux non monétaires (arriérés, intérêts courus,
  transferts en nature) (FMI, *Tunisia: Fiscal Transparency Evaluation*, CR 16/339, 2016, § 11,
  p. 21 ; § 17-18, p. 25). Le SCN et le MSFP enregistrent en droits constatés : au moment où la
  valeur économique est créée, transformée, échangée ou éteinte (SCN 2008, § 3.166, p. 55 ;
  MSFP 2014, § 3.67-3.70, p. 52). Le SCN décrit les moments successifs d'une dépense publique
  (vote, autorisation, engagement, livraison, ordonnancement, paiement) (§ 3.162, p. 55).
- **Périmètre.** Le budget couvre l'« administration centrale budgétaire » (MSFP 2014, § 2.81,
  p. 24) ; les entités à budget distinct sont « extrabudgétaires » (§ 2.82, p. 24 ; SCN 2008,
  § 22.20, p. 451). En 2014 l'administration centrale tunisienne comptait 27 ministères,
  36 comptes spéciaux du Trésor, 2 500 EPA, 99 EPNA (dont 22 établissements de santé) et
  22 fonds spéciaux (FMI 2016, § 8, p. 18) ; les entités extrabudgétaires représentaient 2,1 %
  du PIB en 2013 (estimation de la mission, p. 8) et les subventions aux EPNA 1,6 % du PIB
  (§ 7, p. 18). L'INS range dans S1311 « l'État (au sens de la comptabilité nationale) et les
  EPNA à compétence nationale, en particulier les hôpitaux publics » (*Comptes de la nation
  2021-2025*, p. 15) ; ses sources sont le budget général, les fonds spéciaux et les bordereaux
  des EPA (*Comptes de la nation 2005-2009*, p. 25).
- **Classification.** La nomenclature budgétaire est administrative et par nature de crédit
  (régime 67-53 : parties 1 à 10 ; LOB 2019, art. 15 : rémunération, gestion, interventions,
  investissement, opérations financières, charges de financement, imprévus ;
  `docs/notes/annexe-budget-etat-documentaire.md`). Le FMI la juge non conforme aux normes
  internationales (FMI 2016, § 28, p. 29). Le SCN classe par opération et par secteur de
  contrepartie.
- **Consolidation.** Les SFP consolident les flux entre unités publiques ; le SCN, en principe,
  non (MSFP 2014, § 3.167, p. 67 ; § A7.11-A7.12, p. 359).

## 2. Ce que dit la méthode : deux étapes, jamais une seule

1. **Budget → SFP.** Le *GFS Compilation Guide for Developing Countries* (FMI, 2011, calé sur le
   MSFP 2001) distingue les *tables de dérivation* (agrégats nationaux → agrégats SFP, avec
   tous les ajustements, refaites chaque année) et les *tables de passage* (chaque poste du plan
   comptable national → code SFP à 4-5 chiffres) (§ 236, p. 92 ; § 250, p. 102). Une table de
   passage relie en pratique 200 à 500 postes par sous-secteur ; le libellé peut tromper, il faut
   vérifier poste par poste ce qui est imputé (§ 246-248, p. 99) ; un code national trop agrégé
   ou mêlant plusieurs opérations doit être éclaté (§ 249, p. 99). Pour la Tunisie, la DGRE
   dispose d'une table de conversion pour les collectivités locales (FMI 2016, § 29, p. 30) ;
   les statistiques sont publiées mensuellement au format MSFP 1986 et annuellement au format
   MSFP 2001 (p. 15).
2. **SFP → SCN.** Appendice 7 du MSFP 2014 : tableau A7.1 (différences, p. 360), A7.3 (recettes,
   p. 364-365), A7.4 (charges, p. 367-368). Le besoin de financement est conceptuellement le même
   dans les deux cadres (tableau A7.2, p. 362). La table SFP ↔ SCN est déjà transcrite dans
   `tunisia-data/sources/normes/passages-officiels.csv` (36 lignes ; branche `donnees/cnat-textes`,
   non fusionnée).

Conséquence : au niveau de la *partie* budgétaire, la correspondance est plusieurs-à-plusieurs
par construction. Le tableau ci-dessous donne les opérations possibles et ce qui les départage.

| Ligne budgétaire | Opérations SCN possibles | Ce qui départage | Références |
|---|---|---|---|
| P1 Rémunérations | D.11 ; D.121 (cotisations employeur) ; D.122 (imputées) | formation de capital pour compte propre exclue des charges SFP ; agents des EPNA payés sur subvention | MSFP tab. A7.4 (21 ~ D1), A7.1 ; SCN § 7.41, p. 140 |
| P2 Moyens des services | P.2 ; P.51g (armement, gros équipement) | petit outillage en P.2 (MSFP § 6.43, p. 128) ; systèmes d'armes en FBCF (§ 6.49, p. 128 ; INS 2021-2025, p. 11) | MSFP tab. A7.4 (22 ~ P2) ; SCN § 6.213, p. 120 |
| P3 Interventions | D.31/D.39 ; D.62 (D.621, D.623) ; D.632 ; D.73 ; D.74 ; D.75 ; D.92/D.99 | secteur bénéficiaire et motif : subvention liée à la production (MSFP § 6.84, p. 135) ; couverture de pertes cumulées = transfert en capital (§ 6.91 et encadré 6.3, p. 137-138) ; transfert à une autre unité publique = D.73 (SCN § 8.126, p. 180) ; aux EPNA de S1311 : intra-sous-secteur | SCN § 7.98, p. 149 ; § 8.17, p. 161 ; § 22.138, p. 464 |
| P5 Intérêts | D.41 | payé (caisse) contre couru (MSFP § 6.64-6.65, p. 130-132) ; SIFIM séparés dans le SCN (tab. A7.1) | SCN § 7.113-7.114, p. 151 |
| P6 Investissements directs | P.51g ; NP (terrains) ; P.2 | acquisition d'actif fixe ou non produit ; entretien courant | SCN § 10.32, p. 202 ; MSFP tab. A7.5, p. 377 |
| P7 Financement public | D.92 ; D.99 ; F.5 (participations) ; F.4 (prêts) | aide à l'investissement (SCN § 10.208, p. 222) ; rendement attendu ou non (encadré 6.3 ; § A3.47, p. 308) | SCN § 10.200, p. 221 ; § 10.210, p. 222 |
| P9 Ressources extérieures affectées | P.51g ; D.92 ; F.4 (rétrocession) | rétrocession = créance effective sur l'emprunteur final (MSFP § A3.72, p. 314) | — |
| P10 Principal de la dette ; prêts et avances | F.3/F.4 (hors charges) | opérations financières, sous la ligne | MSFP § 4.30, p. 74 ; § A1.181, p. 281 |

Le tableau 12 du guide de 2011 (p. 96-98) illustre le cas « équipement → acquisition nette
d'actifs non financiers » : on retire des dépenses en capital les prêts, les prises de
participation, les apports aux entreprises publiques et les transferts aux ISBL pour
investissement, et on ajoute les paiements couvrant des pertes passées.

## 3. Les ajustements habituels

- **Caisse → droits constatés.** Comptes à payer/recevoir pour combler l'écart entre l'événement
  et le paiement (guide 2011, § 296-297, p. 138-140) ; rémunération due et non versée (MSFP
  § 6.10, p. 119). Un arriéré sur la dette reste dans l'instrument d'origine (SCN 2008, repris par le guide 2011,
  § 373, p. 176). En Europe, le passage du solde budgétaire national (*working balance*) au besoin de
  financement (B.9) se fait par sept postes : opérations financières incluses dans le solde ;
  opérations non financières hors solde ; écart entre intérêts payés et courus (D.41) ; autres
  comptes à recevoir/à payer ; solde d'entités hors administration centrale ; capacité ou besoin
  de financement des autres organismes centraux ; autres ajustements (Eurostat, métadonnées
  `gov_10dd`, tableaux de notification 2A-2D, page consultée le 29/11/2026).
- **Intérêts.** Approche du débiteur, intérêts courus en continu (MSFP § 6.64-6.66, p. 130-132).
- **Prêts nets.** Le MSFP 1986 plaçait les « prêts moins recouvrements » avec les dépenses ; le
  MSFP 2014 les range dans les opérations financières (§ 4.30, p. 74 ; § A1.181, p. 281). Le
  tableau des opérations de l'administration centrale de l'article IV de 2021 garde le format
  1986 (« Total expenditure and net lending », base caisse) (FMI, CR 21/44, tableau 4, p. 32).
- **Rétrocessions et entreprises publiques.** Prêt rétrocédé : actif financier (§ A3.72-A3.73,
  p. 314) ; injection de capital : prêt, transfert en capital ou participation selon l'arbre du
  graphique A3.2 (p. 309) ; si la créance devient irrécouvrable, transfert en capital. La Cour
  des comptes relève la hausse en 2023 des arriérés des entreprises publiques sur les prêts
  extérieurs rétrocédés (rapport sur la clôture du budget de l'État 2023, p. 55 et p. 95).
- **Subventions et compensation.** Une subvention est liée au niveau de production ou aux
  quantités vendues (SCN § 7.98, p. 149) ; les versements irréguliers importants aux sociétés
  publiques n'en sont pas (§ 22.138, p. 464). Couverture régulière d'un déficit d'exploitation :
  subvention ; de pertes accumulées sur deux ans ou plus : transfert en capital (MSFP,
  encadré 6.3, p. 138).
- **Consolidation interne à S1311.** Les transferts du budget aux EPNA de S1311 disparaissent ;
  restent les charges des EPNA par nature (D.1, P.2…).

## 4. Ce qui est établi pour la Tunisie, ce qui ne l'est pas

**Établi.** Base caisse et partie simple du budget (FMI 2016, p. 21, 25) ; nomenclature
économique hors norme (p. 29) ; seule réconciliation publiée : solde et financement (§ 30,
p. 30) ; S1311 = État + EPNA nationaux (INS 2021-2025, p. 15) ; armement reclassé de la CI vers
la FBCF en base 2015 (p. 11) ; l'INS a rédigé une note technique sur le passage de la caisse aux
droits constatés pour impôts et cotisations (*Comptes de la nation 2005-2009*, p. 23) ;
FBCF + D.9 de S1311 couvrent 0,98 à 1,12 de l'équipement en 2015-2020, 0,77 à 0,89 depuis 2021
(`docs/notes/questions-expert-comptabilite-nationale.md`, A6).

**Non établi.** La table de passage effectivement utilisée par l'INS (aucune publiée) ; la
version conforme au MSFP 2014 des statistiques de la DGRE ; le traitement des comptes spéciaux
du Trésor, des fonds de concours et de la partie 9 ; l'ampleur des arriérés de paiement de
l'État (« no information available », FMI 2016, p. 21). Les rapports de clôture de la Cour des
comptes (2009-2024, `tunisia-data/data/raw/cour-des-comptes/18/`) n'ont été sondés que pour
2023, par mots-clés (arriérés, comptes spéciaux) ; ils ne contiennent pas de passage vers le SCN
dans ce que j'ai lu.

## 5. Questions pour le comptable national

Déjà posées, à ne pas répéter : A5 (D.31 et compensation), A6 (équipement → FBCF, rupture 2021),
A7 (D.122), A8 (intérêts) et A10 (P.2) du fichier `questions-expert-comptabilite-nationale.md`.

1. L'INS utilise-t-il la table de conversion de la DGRE ou sa propre table, et à quel niveau de
   la nomenclature (partie, article, paragraphe) ?
2. La note technique sur le passage de la caisse aux droits constatés (citée dans les *Comptes de
   la nation 2005-2009*, p. 23) est-elle communicable ? Vaut-elle encore en base 2015 ?
3. Comment les comptes spéciaux du Trésor, les fonds spéciaux, les fonds de concours et la
   partie 9 (ressources extérieures affectées) entrent-ils dans S1311 ?
4. Les « interventions » versées aux EPNA de S1311 (hôpitaux) sont-elles remplacées par la CI et
   la rémunération propres de ces EPNA ? C'est un candidat pour l'excédent de 40 à 105 % de P.2.
5. Si oui, pourquoi D.1 concorde-t-il encore à 0,5-4 % avec la masse salariale budgétaire, qui
   ne comprend pas les agents des EPNA ?
6. Les versements de l'État à la CNRPS et à la CNSS sont-ils classés en D.73 (entre unités des
   administrations publiques) ou en D.62, et la contribution employeur en D.121 ?
7. Les prêts et participations de la partie 7 et les prêts rétrocédés sont-ils traités en F.4/F.5,
   et quand deviennent-ils des transferts en capital (arriérés jugés irrécouvrables) ?
8. Les arriérés de paiement de l'État envers les fournisseurs et les entreprises publiques
   sont-ils estimés pour passer à des charges en droits constatés ?

## 6. Références

Clés présentes : `imfgfsm2014`, `sna2008`, `ins-cnat-2015`, `ins-2021-scnt-base-2015`,
`loi-67-53-lob`, `loi-org-2019-15-lob`, `cdc-rapport-budget-2023`.

Entrées CSL-JSON à créer :
- `fmi-2016-cr16339-fte` — report ; *Tunisia: Fiscal Transparency Evaluation* ; FMI, Country
  Report 16/339 ; novembre 2016 ; copie `tunisia-data/data/raw/fmi/imf_2016_cr16339_tunisia_fiscal_transparency_evaluation.pdf`.
- `fmi-2021-cr2144-article-iv` — report ; *Tunisia: 2021 Article IV Consultation* ; FMI, Country
  Report 21/44 ; février 2021 ; copie `tunisia-data/data/raw/entreprises-publiques/fmi_2021_cr2144_article_iv.pdf`.
- `fmi-2011-gfs-compilation-guide` — book ; *Government Finance Statistics: Compilation Guide for
  Developing Countries* ; FMI ; septembre 2011 ; DOI 10.5089/9781463903022.069 ; récupéré le
  29/11/2026 sur le miroir britannique
  `https://assets.publishing.service.gov.uk/media/57a08ad4e5274a31e00007d2/compil-manual-financialdata.pdf` ;
  rangé `tunisia-data/data/raw/fmi-normes/imf_2011_gfs_compilation_guide_developing_countries.pdf` ;
  SHA-256 `ce76d5be6db658514a2bd3def4953dc80d0e714e69fe2ef67dac8c068c4d31fc`. Ligne de catalogue
  non écrite (consigne : un seul fichier) : à ajouter à `sources/fmi-normes-urls.csv` ou équivalent.
- `eurostat-gov-10dd-metadonnees` — webpage ; Eurostat, métadonnées « Government deficit/surplus,
  debt » (`gov_10dd_esms`) ; `https://ec.europa.eu/eurostat/cache/metadata/en/gov_10dd_esms.htm` ;
  consultée le 29/11/2026, non stockée.

Manuels lus dans l'entrepôt : `data/raw/normes/GFSM_2014_FRE.pdf`, `SNA2008FR.pdf` (pages
imprimées citées). Le SCN 1993 (`1993sna.pdf`) n'a pas été mobilisé.

## 7. Notions à glossaire

Droits constatés / base caisse (MSFP 2014, § 3.67-3.70) ; administration centrale budgétaire,
unité extrabudgétaire (§ 2.81-2.82) ; consolidation (§ 3.167) ; table de passage, table de
dérivation (guide 2011, § 236) ; prêts nets / prêts moins recouvrements (§ A1.181) ;
rétrocession (§ A3.72) ; injection de capital (§ A3.43-A3.49) ; capacité/besoin de financement
(tableau A7.2).

## 8. Littérature arrêtée en novembre 2026

À revoir : la refonte du MSFP en consultation (notes de discussion du FMI, 2026) et la mise à jour
du SCN (SCN 2025), qui peuvent déplacer les paragraphes cités ; la publication éventuelle par le
ministère des Finances de statistiques au format MSFP 2014 ; la mise en œuvre de la comptabilité
générale de la LOB 2019 (art. 72) ; la lecture complète des rapports de clôture de la Cour des
comptes.
