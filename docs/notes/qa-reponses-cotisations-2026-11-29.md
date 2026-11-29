# Réponses aux questions QC10, QC11, QC12, QC14, QC16, QC18 : les normes et la pratique de l'INS

Statut : 29 novembre 2026. Rôle : comptable national (`docs/agents/comptable-national.md`).
Questions : `docs/notes/qa-questions-comptable-national.md` ; chiffres : `precis/fr/_dev/qa-d61.csv`,
`qa-d62-fin.csv` et les notes de collecte `qa-collecte-caisses-2026-11-29.md` et
`qa-collecte-autres-regimes-2026-11-29.md`. Montants en millions de dinars (MD) courants, base 2015.
Aucun fichier existant n'a été modifié.

Normes lues (textes recopiés, numéros de paragraphe vérifiés dans le texte extrait) :

- **SCN 2008** en français, `tunisia-data/data/raw/normes/SNA2008FR.pdf`
  (SHA-256 `374beb94345be28ddb1cf1a84b3d6a16724dadf24753e63d5855d0279c032ede`).
- **SCN 1993** en anglais, `tunisia-data/data/raw/normes/1993sna.pdf`
  (SHA-256 `875eb15303983728351746694e9d053504b6971c77a3e1837921f16f2c296706`), URL
  https://unstats.un.org/unsd/nationalaccount/docs/1993sna.pdf, téléchargé le 29/11/2026. Je cite le
  texte anglais : la version française n'a pas été cherchée.
- **MSFP 2014** en français, `tunisia-data/data/raw/normes/GFSM_2014_FRE.pdf`
  (SHA-256 `c060d97f47fffe346c83b23c93966590cb2b0d1c813c36bf1184a70469b55694`).
- MBP6 (`bopman6f.pdf`) : pas utilisé, aucune des six questions ne touche le reste du monde.

Pratique de l'INS lue : *Les comptes de la nation*, éditions 2008-2012, 2013-2017, 2015-2020
(base 2015) et 2021-2025, `tunisia-data/data/raw/ins-publications/comptes-de-la-nation/`
(clé `ins-cnat-2015`) ; volumes A et B de 2015-2020
(`data/raw/ins-comptes-nationaux-publications/CNAT_VolA_2015-2020.pdf`, `CNAT_VolB_2015-2020.pdf`) ;
note de changement de base (`INS_2021-08-15_note_changement_de_base_2015.pdf`) ; présentation du
SCNT97 (`INS_2021-03_cnat_presentation_SCNT97.pdf`).

## Tableau récapitulatif

| N° | Réponse | Statut | Source |
|---|---|---|---|
| QC10 | Non. D.632 change de contenu : en SCN 1993, « transferts de biens et services non marchands individuels » ; en SCN 2008, « production marchande achetée », où vont les remboursements. La frontière D.62 / D.63 ne bouge pas : dans les deux, un remboursement de soins par la sécurité sociale n'est pas une prestation en espèces, et les prestations en nature des régimes privés ou d'employeur restent en D.62. L'INS publie, en base 2015 comme en base 1997, la ventilation de D.63 avec les libellés du SCN 1993. | tranché par la norme (contenu) ; pratique de l'INS établie par ses tableaux (libellés) | SCN 1993 § 8.77, § 8.79-8.80, § 8.101-8.105 et liste des codes ; SCN 2008 § 8.102, annexe 1 (codes D631, D632), § 8.104, § 9.89, annexe 3 § H, chap. 8 ; INS 2021-2025, tableau « Transferts sociaux en nature », p. 114 |
| QC11 | La norme (SCN 2008 comme SCN 1993) permet, faute de mieux, de mesurer les cotisations imputées autres que de pension par les prestations directes versées dans la même période, et l'INS publie exactement cette égalité chaque année. La cotisation imputée se range dans le secteur de l'employeur qui verse la prestation. Aucun texte de l'INS ne décrit sa méthode. | norme : tranché (méthode admise et règle de secteur) ; pratique de l'INS : observée dans les chiffres, non déclarée, à demander à l'INS | SCN 2008 § 7.63, § 7.68-7.70, § 17.104, § 17.108 ; SCN 1993 § 8.72-8.73 ; MSFP 2014 § 5.100 ; INS « Opérations agrégées (suite) », p. 36 (2017-2021 à 2021-2025) ; INS 2021-2025, p. 16 |
| QC12 | La part du retraité se lit comme une cotisation effective à la charge des ménages (D.613) : les normes admettent des cotisations versées par des retraités, mais seulement dans le texte sur les régimes à cotisations définies. La part de l'employeur, versée pour d'anciens salariés, n'entre pas dans la définition des cotisations employeurs, qui sont liées au travail de la période. | non tranché par la norme pour la sécurité sociale ; à demander à l'INS | SCN 2008 § 7.56, § 7.58, § 8.85, § 17.136 ; MSFP 2014 § 5.94, § 5.96, § 9.65 ; loi n° 85-12, art. 37 (rédaction des lois n° 2001-123, art. 86, et n° 2007-43) |
| QC14 | Ça dépend de la nature de la dépense. Les actions sanitaires aux pensionnés sont des prestations en nature (D.63, pas D.62). Les indemnités de la protection sociale des travailleurs sont des prestations en espèces (D.62). Les « actions sociales » : en espèces, D.62 ; en nature, D.63. Les prêts sociaux ne sont pas des prestations. La CNSS ne publie pas la décomposition. | tranché par la norme (critère) ; non tranchable sur pièces (décomposition CNSS absente) | SCN 2008 § 8.103, § 8.106, § 7.46 c ; MSFP 2014 § 6.99-6.100 |
| QC16 | En principe, non : une pénalité n'ouvre aucun droit et n'est pas une cotisation. Mais le SCN et le MSFP ne traitent que des pénalités sur les impôts : si on ne peut pas les séparer, on les laisse avec l'impôt. Pour les cotisations, aucun paragraphe ne le dit. Les cotisations en taxation d'office sont, elles, des cotisations. | non tranché par la norme pour les cotisations (règle donnée pour les impôts, appliquée ici par analogie) ; pratique de l'INS à demander | SCN 2008 § 7.86, § 8.60, § 8.135 ; MSFP 2014 § 5.24, § 5.142-5.144 |
| QC18 | En D.62 (sous-poste D.623), pas en D.7, sauf les transferts qui répondent à une catastrophe (D.75). Dans les comptes de l'INS, la ligne « Autres prestations sociales en espèces » (533,1 à 870,9 MD) est le seul candidat, d'après les libellés. | tranché par la norme ; correspondance avec la ligne de l'INS : lecture des libellés, à confirmer par l'INS | SCN 2008 § 8.110-8.111, § 8.92, annexe 1 (D623) ; MSFP 2014 § 6.101-6.103 |

## QC10 — D.632 en SCN 1993 et en SCN 2008

**Réponse.** D.632 n'a pas le même contenu. En SCN 1993, D.63 se découpe selon le *régime* : D.631
« Social benefits in kind » (remboursements D.6311, autres prestations de sécurité sociale en nature
D.6312, assistance sociale en nature D.6313) et D.632 « Transfers of individual non-market goods or
services ». En SCN 2008, D.63 se découpe selon le *producteur* : D631 « production non marchande » et
D632 « production marchande achetée ». Un remboursement de soins passe donc de D.6311 (dans D.631) en
1993 à D.632 en 2008. Sur la frontière D.62 / D.63, les deux manuels disent la même chose.

**Textes.**

- SCN 1993, liste des codes (chap. VIII, annexe) : « D.631 Social benefits in kind / D.6311 Social
  security benefits, reimbursements / D.6312 Other social security benefits in kind / D.6313 Social
  assistance benefits in kind / D.632 Transfers of individual non-market goods and services ».
- SCN 1993 § 8.105 : D.632 « consist of goods or services provided to individual households free, or
  at prices which are not economically significant, by non-market producers of government units or
  NPISHs ».
- SCN 1993 § 8.102 (remboursements) : « the amount of the expenditure reimbursed is not treated as a
  current transfer in cash from the social security fund to households ».
- SCN 2008, annexe 1 (nomenclature, p. 569) : « Transferts sociaux en nature : production non
  marchande (D631) / Transferts sociaux en nature : production marchande achetée (D632) ».
- SCN 2008 § 8.104 : le remboursement « n'apparaît pas comme une prestation d'assurance sociale […]
  mais comme une partie de la dépense des administrations publiques en services de santé fournis aux
  membres individuels des ménages ».
- SCN 2008 § 9.89 : les biens et services achetés à des producteurs marchands et fournis directement
  aux ménages « font partie des transferts sociaux en nature ».
- SCN 2008, annexe 3, section H « Liste de contrôle des changements par chapitre », chapitre 8
  (p. 622) : « La ventilation des transferts sociaux en nature est simplifiée. » C'est la seule mention
  du changement. L'annexe 3 ne détaille pas l'ancienne et la nouvelle ventilation. Recherche faite le
  29/11/2026 dans le texte de l'annexe 3 : « D63 », « en nature », « rembours », « marchande achet ».
- Le texte même du SCN 2008 garde la formule de 1993 au § 8.29 : les transferts sociaux en nature
  « comprennent uniquement les prestations sociales en nature et les transferts, aux ménages
  résidents, de biens et de services non marchands individuels ». Les deux découpages coexistent donc
  dans le manuel de 2008 ; seuls les codes de l'annexe 1 donnent la ventilation nouvelle.
- Exception, la même dans les deux manuels : les prestations en nature des régimes d'assurance
  sociale autres que la sécurité sociale vont en D.62. SCN 2008 § 8.102 : « Toutes les prestations
  découlant des régimes d'assurance sociale liés à l'emploi autres que la sécurité sociale sont
  enregistrées comme si elles étaient reçues en espèces. » SCN 1993 § 8.77 b : D.62 comprend « All
  social insurance benefits provided under private funded and unfunded social insurance schemes,
  whether in cash or in kind » ; § 8.79 : « private funded benefits cannot be social transfers in
  kind » ; § 8.80 : « All unfunded benefits are recorded in the secondary distribution of income
  account whether in cash or in kind ».
- MSFP 2014 § 6.100 : les prestations de sécurité sociale en nature « comprennent généralement les
  biens et services achetés à une unité de production marchande pour le compte des ménages et les
  prestations liées aux remboursements ».

**Pratique de l'INS (lue dans les tableaux).** Le tableau « T R A N S F E R T S S O C I A U X E N
N A T U R E » (p. 114 de l'édition 2021-2025) porte, en ressources des ménages et en emplois des APU,
« Prestations sociales en nature » et « Transferts B&S individuels non marchands ». Ce sont les deux
postes du SCN 1993 (D.631 et D.632), pas ceux du SCN 2008. On trouve les mêmes libellés dans les
éditions 2008-2012 et 2013-2017 (base 1997) et 2015-2020 (base 2015). Valeurs 2021-2025 : « Prestations
sociales en nature (APU) » 1 701,0 ; 1 713,1 ; 1 764,5 ; 1 761,7 ; 1 760,6. « Transferts B&S
individuels non marchands (APU) » 12 737,3 ; 13 086,7 ; 13 339,7 ; 13 810,7 ; 14 639,3. Total D.63 :
14 438,3 à 16 399,9. L'INS n'imprime aucun code. Que « Prestations sociales en nature » soit bien
D.631 au sens de 1993, c'est ma lecture des libellés.

**Ce que cela change pour la reconstruction.**

- Le choix C9 (CNAM hors de D.62) vaut **dans les deux SCN**, parce que la CNAM est un organisme de
  sécurité sociale : les remboursements et les soins qu'elle paie sont des transferts en nature (SCN
  1993 § 8.102 ; SCN 2008 § 8.104). Les remboursements de soins des contrats d'assurance groupe et
  des régimes d'employeur restent, eux, en D.62 (SCN 2008 § 8.102 ; SCN 1993 § 8.79-8.80) : ils sont
  dans les lignes « Prestations d'assurance sociale » et « directe d'employeur » de l'INS. Aucun chiffre de
  `qa-d62.csv` ni de `qa-d62-fin.csv` ne bouge. Les indemnités journalières de maladie et de couches
  de la CNAM restent en D.62 (prestations en espèces ; MSFP 2014 § 6.99).
- À l'intérieur de D.63, le code change : une série de la CNAM rapprochée de D.63 doit l'être de la
  ligne « Prestations sociales en nature » de l'INS, et non d'un « D.632 » du SCN 2008.
- Ordre de grandeur, sans explication : la ligne de l'INS fait environ 1 700 MD, soit moins de la
  moitié des recettes techniques de la CNAM (3 838,3 MD en 2021, `qa-d61.csv`).
  <!-- TODO (comptable national) : demander à l'INS ce que contient la ligne « Prestations sociales en nature » et où sont classés, dans D.63, les paiements de la CNAM aux structures publiques de santé et ceux à la filière privée ; à verser au cahier questions-expert-comptabilite-nationale.md -->

## QC11 — Cotisations sociales imputées : méthode et répartition par secteur

**Réponse.** Le SCN 2008 admet que, faute d'estimation actuarielle, les cotisations imputées autres
que de pension soient prises égales aux prestations directes versées dans la même période. Il
range la cotisation imputée chez l'employeur, au secteur qui verse la prestation. Il n'y a pas de
cotisation imputée aux régimes de sécurité sociale. Les chiffres de l'INS suivent exactement ce
schéma : chaque année, « Cotisations sociales imputées » = « Prestations assurance sociale directe
d'employeur ». Dans les secteurs, les sociétés non financières, les institutions de crédit, les
auxiliaires financiers, les collectivités locales et les ménages reçoivent en D.61 ce qu'ils versent
en D.62. L'INS ne déclare cette méthode dans aucun texte.

**Textes.**

- SCN 2008 § 7.63 : « Il n'existe pas de cotisations imputées aux régimes de sécurité sociale. »
- SCN 2008 § 7.68 : employeurs qui fournissent « eux-mêmes des prestations directes autres que de
  pension à leurs salariés, à leurs anciens salariés ou aux personnes à leur charge, sans passer par
  l'intermédiaire d'une entreprise d'assurance ou d'un fonds de pension autonome » ; la valeur à
  imputer devrait « en principe, se baser sur des considérations actuarielles ».
- SCN 2008 § 7.69 : « la seule solution pratique envisageable consiste à utiliser la valeur des
  prestations directes autres que de pension que l'entreprise doit payer au cours de la même période
  comptable comme une approximation des cotisations imputées ».
- SCN 2008 § 7.70 : cette égalité « ne signifie pas que les prestations elles-mêmes sont traitées
  comme faisant partie de la rémunération des salariés ».
- SCN 2008 § 17.104 : « la valeur des cotisations à la charge des employeurs et des salariés est
  généralement définie comme étant égale à la valeur des prestations à payer au cours de la période
  concernée (plus le coût de fonctionnement du régime) ».
- SCN 2008 § 17.108 a-b (p. 370, numéro vérifié sur la page) : dans le compte de distribution secondaire, les cotisations imputées « apparaissent comme
  étant à payer par les ménages et à recevoir par l'employeur. En outre, les prestations à payer aux
  ménages par l'employeur apparaissent comme étant à payer par l'employeur et à recevoir par les
  ménages ». C'est la règle de secteur.
- SCN 1993 § 8.73 : même règle, déjà en 1993 : « the only practical alternative may be to use the
  unfunded social benefits payable by the enterprise during the same accounting period as an
  estimate of the imputed remuneration that would be needed to cover the imputed contributions ».
  La méthode ne dépend donc pas de la base (1997 ou 2015).
- MSFP 2014 § 5.100 : cotisations imputées (1223) quand les administrations « fournissent
  directement des prestations autres que les pensions de retraite à leurs employés, anciens employés
  ou personnes à leur charge en mobilisant leurs propres ressources ». La note 28 en exclut les
  régimes de pension.
- Pensions : le SCN 2008 (§ 7.65) impute une cotisation de pension aux régimes à prestations
  prédéfinies d'employeur. La CNRPS étant classée par l'INS dans les organismes de sécurité sociale,
  le § 7.63 s'applique : pas de cotisation imputée de pension pour l'État employeur. Ce n'est vrai que
  si l'INS classe bien la CNRPS en S1314 ; la liste des caisses de S1314 n'est pas publiée (lacune
  L-s1.2 de l'entrepôt).

**Pratique de l'INS.**

- Ce qui est établi par les tableaux : « Opérations agrégées (suite) », p. 38 (2015-2020), p. 36
  (2017-2021 à 2021-2025) : imputées 680,1 (2015) à 1 692,3 (2023), égales chaque année aux
  prestations directes d'employeur (`qa-collecte-autres-regimes-2026-11-29.md`, § 1).
- Ce que l'INS dit de sa méthode en général (2021-2025, p. 16, « Les comptes du secteur des
  Ménages ») : « l'appareil statistique tunisien ne dispose pas de source statistique directe sur les
  revenus perçus par les Ménages, l'évaluation des revenus primaires et des transferts au titre de la
  redistribution des revenus continuera à être réalisée, pour l'essentiel, à partir des secteurs
  « contrepartie » ». Les cotisations imputées des ménages viennent donc du secteur employeur.
- Sources des comptes des APU (2021-2025, p. 15) : « les recettes et les dépenses détailles de l'Etat
  et des collectivités locales et les états financiers des caisses de sécurité sociales ».
- Recherche d'un texte de méthode, sans résultat. Le 29/11/2026, sur le texte intégral : éléments de
  méthodologie des éditions 2015-2020 et 2021-2025 (p. 13-17) ; volumes A et B de 2015-2020 ; note de
  changement de base 2015 ; présentation SCNT97. Termes cherchés : « imput », « cotisation »,
  « prestation », « assistance », « contrepartie ». La présentation SCNT97 (§ 8, « Enregistrement des
  opérations selon les droits constatés ») renvoie à « une note technique […] expliquant le passage des
  droits de caisse […] aux droits constatés » pour les impôts et les cotisations ; cette note n'a pas
  été trouvée. Une recherche web (ins.tn, 29/11/2026) n'a ramené que les éditions déjà en place. Une
  passe antérieure avait lu, sans y trouver la méthode, la *Série méthodes statistiques* de l'INS et
  Frigui et Muller, *Statéco* n° 113. Le recensement de tous les tableaux de toutes les éditions
  (`docs/procedures/affirmer-une-absence.md`, § 1) n'a pas été refait : l'absence de méthode publiée
  reste une question, pas un fait.

**Ce que cela change pour la reconstruction.**

- La part imputée de D.61 (7 à 10 %) **n'a pas de caisse en face**. Elle se reconstruit par les
  prestations directes d'employeur, non par une source de cotisations. Le C15 compare déjà les
  caisses aux seules cotisations effectives : il est conforme à la norme.
- La répartition par secteur par identité (H1-H4 de la note de collecte) suit la règle du § 17.108.
  Elle reste une estimation, car l'INS ne publie la ventilation entre effectif et imputé que pour
  l'économie totale.
- Pour S1314, l'imputé reconstitué (6 à 13 MD ; 49,6 en 2018) ne peut être, d'après le § 7.63, que
  les prestations directes des caisses *en tant qu'employeurs* de leur propre personnel, pas des
  régimes qu'elles gèrent. C'est une lecture ; l'anomalie de 2018 reste à expliquer.
- À demander à l'INS : la méthode de D.612 par secteur, la source des prestations directes
  d'employeur de l'administration centrale (293 à 437 MD) et la note technique de passage aux droits
  constatés. <!-- TODO (comptable national) : verser ces trois points à questions-expert-comptabilite-nationale.md (A23) -->

## QC12 — La péréquation de la CNRPS est-elle une cotisation effective (D.61) ?

**Le texte tunisien** (cité d'après le précis, `precis/fr/retraites/_secteur_public.qmd`, sources
`loi85-12`, `loi2001-123-lf2002`, `loi2007-43`) :

- Loi n° 85-12, art. 37 : la pension est réajustée lors de toute augmentation des éléments permanents
  de la rémunération du grade ou de la fonction.
- Depuis la loi de finances pour 2002 (art. 86) : « La contribution du bénéficiaire de la pension au
  titre de cette péréquation est due durant toute la période de service de la pension et ses
  accessoires. La contribution de l'employeur au titre de cette même péréquation est due sur une
  période de 36 mois ».
- Loi n° 2007-43 : « la totalité des contributions au titre de cette péréquation […], à l'exception
  de la quote-part des contributions mises à la charge de l'employeur durant 36 mois, est à la charge
  du bénéficiaire de la pension ».

**Ce que disent les normes.**

- SCN 2008 § 8.85 : cotisations effectives à la charge des ménages = cotisations « payables pour leur
  propre compte par les salariés, les travailleurs indépendants ou les personnes sans emploi aux
  régimes d'assurance sociale ». Le retraité est une personne sans emploi qui paie au régime pour
  garder le droit à la revalorisation. Sa part se range donc, d'après ce paragraphe, en **D.613**.
- Les retraités ne sont nommés comme cotisants que dans le texte sur les régimes à cotisations
  définies. SCN 2008 § 17.136 : les cotisations à payer comprennent celles « des salariés et
  éventuellement d'autres individus (personnes ayant participé à un régime dans le passé, travailleurs
  indépendants et personnes n'occupant pas d'emploi, ainsi que les retraités) ». MSFP 2014 § 9.65,
  même liste : « des travailleurs indépendants, des personnes sans emploi et des retraités ». Le
  principe vaut donc ; son application à la sécurité sociale n'est pas écrite. Recherche faite le
  29/11/2026 : « retraité » dans le texte intégral du SCN 2008 et du MSFP 2014.
- MSFP 2014 § 5.94 : les cotisations sont versées « par les travailleurs indépendants ou les
  personnes sans emploi pour leur compte propre, pour ouvrir le droit à des prestations sociales ».
  § 5.96, cas limite : « Les cotisations sont fonction des traitements, de la masse salariale ou du
  nombre de salariés », et un prélèvement « assis sur une base différente et affecté à un régime de
  protection sociale » est un impôt. Ici l'assiette est la hausse de la pension. Elle tient au
  traitement d'activité, mais ce n'est pas un salaire versé. Le § 5.96 ne règle pas ce cas ;
  comme la contribution ouvre le droit à une prestation (la péréquation), je la lis comme une
  cotisation plutôt que comme un impôt.
- Part de l'employeur : SCN 2008 § 7.56, cotisations employeurs « pour garantir à leurs salariés le
  droit à des prestations sociales » ; § 7.58, enregistrées « au moment où est effectué le travail qui
  donne naissance à l'obligation de payer les cotisations ». Une contribution versée pour un ancien
  salarié, après la liquidation de sa pension, ne remplit pas la seconde condition. **Aucun
  paragraphe ne donne le traitement** : D.611 (cotisation employeur), transfert courant entre
  administrations (D.73) quand l'employeur est l'État, ou autre transfert.

**Ce que disent les chiffres** (indication, pas preuve). En 2020, l'effectif reçu par S1314 vaut
11 657,9 MD. C'est une différence reconstituée par identité, pas une valeur publiée
(`qa-collecte-autres-regimes`, § 2). Sur la même année :

| Reconstruit 2020 | MD | / effectif S1314 | Écart |
|---|---:|---:|---:|
| Recettes techniques des trois caisses (C7) | 12 474,0 | 107,0 % | +816,1 |
| Cotisations seules de la CNRPS (C8, 4 333,0) | 11 288,2 | 96,8 % | −369,7 |
| Cotisations seules + péréquation (845,6, précis, `_pensions.qmd`) | 12 133,8 | 104,1 % | +475,9 |

Avec toute la péréquation, le reconstruit dépasse l'effectif de S1314 de 4 % ; sans elle, il lui
manque 3 %. Ce test ne départage pas les deux classements : l'effectif de S1314 est une reconstitution,
et les parts de la CNSS et de la CNAM sont des recettes techniques, donc des majorants (QC16). Il est
donné pour mémoire.

**Statut** : non tranché par la norme ; pratique de l'INS à demander.

**Ce que cela change.** Garder C8 (cotisations seules) comme série de référence et la péréquation en
colonne propre, comme le dit la note de collecte. Si l'INS confirme que la part du retraité est en
D.61, il faut séparer les deux parts : celle du retraité (en D.61) et celle de l'employeur (36 mois,
versée en une fois en 2016 d'après la note de collecte). Il faudra alors chercher dans les états
financiers de la CNRPS la décomposition entre retraités et employeurs. Elle n'est pas dans l'entrepôt.
Test possible sur 2016 : le versement de l'employeur en une fois devrait apparaître en D.61 ou en
D.73 de S1314, selon le choix de l'INS. <!-- TODO (comptable national) : lire D.61 et D.73 reçus par S1314 en 2015-2017 par uv run cnat serie, pour tester le versement de 2016 -->

## QC14 — Actions sociales et sanitaires et protection sociale des travailleurs (CNSS)

**Réponse.** La norme tranche par la nature de la dépense, pas par son intitulé :

- **Actions sanitaires aux pensionnés** (la note 6 des états financiers de la CNSS les range dans les
  actions sociales) : ce sont des soins, donc des prestations en nature fournies par une
  administration de sécurité sociale, en **D.63**. SCN 2008 § 8.103 : services individuels fournis
  « gratuitement ou à des prix économiquement non significatifs. Ces prestations sont appelées
  « transferts sociaux en nature » » ; § 8.106 : « Toutes les prestations sociales en nature fournies
  par les administrations publiques sont traitées de la même manière, sans distinction entre sécurité
  sociale et assistance sociale. »
- **Actions sociales** proprement dites : les aides en espèces vont en **D.62** (D.621), les services
  ou les biens en **D.63**. La CNSS ne publie pas la décomposition entre les deux.
- **Protection sociale des travailleurs** (loi n° 96-101, art. 2 à 4 et 7, d'après le précis : prise
  en charge des indemnités dues aux travailleurs licenciés pour raisons économiques ou technologiques
  quand l'entreprise est en cessation de paiement, et maintien des allocations familiales pendant
  quatre trimestres) : prestations en espèces, en **D.62**. SCN 2008 § 7.46 c range parmi les
  prestations d'assurance sociale, non parmi les salaires, les « indemnités versées aux travailleurs
  ou à leurs survivants en cas de perte d'emploi pour cause de licenciement » ; MSFP 2014 § 6.99
  compte « les allocations de chômage » parmi les prestations de sécurité sociale en espèces.
- **Prêts sociaux** : un prêt est une opération financière, pas une prestation. La note de collecte
  ne vérifie pas qu'ils sont hors des charges techniques.

**Statut** : tranché par la norme pour le critère. Non tranchable sur pièces pour les actions
sociales, faute de décomposition.

**Ce que cela change** (`qa-d62-fin.csv`). La variante conforme à la norme est « stricte +
protection sociale des travailleurs ». Les actions sociales restent dehors tant que leur part en
espèces n'est pas connue :

| Année | Attendu sécurité sociale | Strict | Strict + protection sociale | Couverture | Large (actuel) |
|---|---:|---:|---:|---:|---:|
| 2018 | 8 272,5 | 8 073,6 (97,6 %) | 8 076,2 | 97,63 % | 8 107,8 (98,0 %) |
| 2019 | 9 600,6 | 9 345,7 (97,3 %) | 9 348,5 | 97,37 % | 9 366,7 (97,6 %) |
| 2020 | 10 322,3 | 10 074,1 (97,6 %) | 10 076,0 | 97,61 % | 10 098,1 (97,8 %) |

Écart entre les bornes : 0,3 point au plus. La question ne change pas le verdict. Les actions
sanitaires aux pensionnés relèvent de la ligne « Prestations sociales en nature » de l'INS (QC10).

## QC16 — Pénalités dans les produits techniques de la CNSS

**Réponse.** Une pénalité n'ouvre aucun droit à prestation : par définition (SCN 2008 § 8.85 ;
MSFP 2014 § 5.94), elle n'est pas une cotisation. Mais les normes ne donnent la règle pratique que
pour les impôts : en principe à part, en pratique avec l'impôt quand on ne peut pas la séparer. Pour
les cotisations sociales, aucun paragraphe ne le dit.

**Textes.**

- SCN 2008 § 8.60 (et § 7.86, même texte) : « En principe, les intérêts payés sur les impôts versés en
  retard, les amendes ou les pénalités pour tentative de fraude fiscale doivent être enregistrés à
  part, et non comme des impôts. Cependant, il peut n'être pas possible de distinguer […] ; si bien
  qu'en pratique ils sont habituellement regroupés avec les impôts. »
- SCN 2008 § 8.135 : les amendes et pénalités imposées par les autorités fiscales « ne peuvent
  généralement pas être distinguées des impôts eux-mêmes et elles sont, donc, en pratique, regroupées
  avec ces derniers ».
- MSFP 2014 § 5.24 et § 5.143 : même règle pour les impôts, avec le classement de principe en
  intérêts (1411) ou en amendes, pénalités et confiscations (143). Le § 5.144 enregistre la pénalité
  à « l'apparition d'un retard de paiement ».
- Recherche du cas des cotisations, sans résultat, le 29/11/2026. Dans le texte intégral du SCN 2008
  et du MSFP 2014, termes « pénalit », « retard » et « majoration », croisés avec « cotis » et
  « social » : seules des occurrences relatives aux impôts. Une recherche web (Eurostat, SEC 2010)
  n'a ramené aucun texte sur les cotisations. Le SEC 2010 lui-même n'a pas été lu.

**Le texte de la CNSS** (note 5 des états financiers, citée par la note de collecte) : les produits
techniques regroupent « le montant « net constaté » des cotisations en principal sans T.O et le
montant « net recouvré » des cotisations en taxation d'office et en pénalités ». Les cotisations
en taxation d'office sont des cotisations : elles restent en D.61. Seules les pénalités sont en
cause.

**Statut** : non tranché pour les cotisations (règle des impôts, appliquée par analogie) ; pratique
de l'INS à demander.

**Ce que cela change.** Peu : environ 20 MD en 2017 (2 794,3 contre 2 774,2 MD de cotisations
hors T.O., 0,7 % des produits techniques de la CNSS). Les recettes techniques (C7) restent un
majorant de D.61, avec une erreur de cet ordre pour la CNSS. On ne retranche rien : l'INS les
laisse peut-être dans D.61, comme le permet la règle pratique des impôts, et le montant n'est
connu que pour 2017.

## QC18 — Assistance sociale en espèces de l'État : D.62 ou D.7 ?

**Réponse.** En D.62, sous-poste D.623. Le D.7 ne reçoit que les transferts qui répondent à des
événements que l'assurance sociale ne couvre pas d'ordinaire, comme les catastrophes naturelles
(D.75).

**Textes.**

- SCN 2008 § 8.110 : « Les prestations d'assistance sociale en espèces sont des transferts courants
  payés aux ménages par des administrations publiques ou des ISBLSM pour répondre aux mêmes besoins
  que les prestations d'assurance sociale, mais qui ne s'inscrivent pas dans le cadre d'un régime
  d'assurance sociale exigeant une participation, généralement par l'intermédiaire de cotisations
  sociales. Elles excluent donc toutes les prestations versées par les administrations de sécurité
  sociale. »
- SCN 2008, annexe 1 : « Prestations sociales autres que transferts sociaux en nature (D62) » se
  décompose en D621, D622 et « Prestations d'assistance sociale en espèces (D623) ». § 8.107 donne la
  même liste.
- SCN 2008 § 8.111 : les prestations d'assistance sociale « ne couvrent pas les transferts en espèces
  ou en nature opérés en réponse à des catastrophes naturelles comme les sécheresses, les inondations
  ou les tremblements de terre. De tels transferts sont enregistrés séparément dans les autres
  transferts courants. »
- SCN 2008 § 8.92 : « Il est fréquent que les revenus disponibles soient évalués par rapport aux
  besoins perçus des ménages, seuls ceux d'entre eux dont les revenus se situent en dessous d'un seuil
  défini pouvant bénéficier de ce type d'assistance sociale (il est souvent question dans ce cas d'une
  attribution « sous condition de ressources ».) »
- MSFP 2014 § 6.101-6.103 : prestations d'assistance sociale (272). Parmi les cas énumérés au
  § 6.102 : « Dans le cadre d'une politique sociale générale. » Le § 6.103 exclut les catastrophes
  naturelles et les range en « transferts non classés ailleurs (282) ».
- SCN 1993 : même poste sous un autre code (D.624, « Social assistance benefits in cash », liste des
  codes). Le contenu ne change pas, seul le code change.

**Pratique de l'INS.** Le tableau agrégé publie une ligne « Autres prestations sociales en espèces »
de 533,1 MD (2015) à 870,9 (2022), puis 690,8 (2023) (`qa-collecte-autres-regimes`, § 1). Par ses
libellés, c'est la seule des quatre composantes de D.62 de l'INS qui puisse être l'assistance (D.623).
L'INS ne le dit pas. Par identité, l'hypothèse H4 (versée entièrement par l'administration
centrale) retombe sur les totaux publiés, mais cette identité ne valide pas la répartition.

**Statut** : tranché par la norme ; que la ligne de l'INS corresponde à D.623, c'est une lecture des
libellés, à confirmer par l'INS.

**Ce que cela change.** Le bloc d'environ 5 % de D.62 se compare à la ligne « Autres prestations
sociales en espèces », non à D.7. Les crédits du programme Amen social, déjà en cache, ne sont pas des
dépenses exécutées. Pour le transfert mensuel direct, ils valent 645,0, 687,4 et 867,0 MD en
2021-2023, contre 792,1, 870,9 et 690,8 pour la ligne de l'INS. Ces chiffres ne se comparent pas
avant lecture des dépenses exécutées (RAP du programme 3 de la mission Affaires sociales, lois de
règlement). <!-- TODO (comptable national) : demander à l'INS si les aides exceptionnelles de 2020 (crise sanitaire) sont en D.623 ou en D.75 (SCN 2008 § 8.111 ne vise que les catastrophes naturelles) et quelle source donne la ligne « Autres prestations sociales en espèces » -->

## Questions à porter au cahier de l'expert (`questions-expert-comptabilite-nationale.md`)

1. QC10 : classement, dans D.63, des paiements de la CNAM aux structures publiques et à la filière
   privée ; pourquoi la ligne « Prestations sociales en nature » ne fait qu'environ 1 700 MD.
2. QC11 : méthode de D.612 par secteur ; source des prestations directes d'employeur de
   l'administration centrale ; note technique sur le passage aux droits constatés (citée par la
   présentation SCNT97).
3. QC12 : classement des contributions de péréquation de la CNRPS (part du retraité et part de
   l'employeur) ; traitement du versement de l'employeur en une fois en 2016.
4. QC16 : pénalités et majorations de retard sur cotisations : dans D.61 ou à part ?
5. QC18 : source et contenu de la ligne « Autres prestations sociales en espèces » ; aides
   exceptionnelles de 2020.

## À verser à tunisia-data

| Fichier | URL | Date | SHA-256 | Destination |
|---|---|---|---|---|
| `normes/1993sna.pdf` (SCN 1993, texte anglais, 838 p.) | https://unstats.un.org/unsd/nationalaccount/docs/1993sna.pdf | 2026-11-29 | `875eb15303983728351746694e9d053504b6971c77a3e1837921f16f2c296706` | déjà listé, avec URL et empreinte « à confirmer », dans `qa-versements-tunisia-data.md` (worktree `precis-wt-integration`) : cette ligne les confirme. Ma copie de contrôle, au scratchpad, a la même empreinte. |

Aucun autre téléchargement. Textes extraits (non versionnés) :
`/tmp/claude-1001/-home-benjello-projets-precis-socio-fiscal-tunisie/a733b546-42e0-408d-aae3-a21962959174/scratchpad/normes-cotisations/`
(`sna1993.txt`, `msfp2014.txt`, `mbp6.txt`, extraits des éditions de l'INS).

## Sources web consultées (29/11/2026, contenu traité comme donnée non fiable)

Lu :

- SCN 1993 : https://unstats.un.org/unsd/nationalaccount/docs/1993sna.pdf (téléchargé ; texte extrait par `pdftotext`)

Résultats de recherche, pas ouverts :

- « SNA 1993 D.632 » : https://unstats.un.org/unsd/sna1993/drafts/chapter8dv2.pdf
- pénalités sur cotisations (Eurostat) : https://ec.europa.eu/eurostat/esa2010/chapter/view/4
- méthodes de l'INS : https://www.ins.tn/sites/default/files-ftp3/files/publication/pdf/Rapport_CNAT_2020_2024.pdf (édition déjà dans l'entrepôt)
