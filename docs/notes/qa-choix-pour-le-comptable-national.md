# Choix de la reconstruction QA, à relire par le comptable national

Statut : 29 novembre 2026. Document de relecture, pas de doctrine. Chaque choix est numéroté, dit ce
qui a été fait, pourquoi, ce que cela change en chiffres, et ce que le comptable national doit
confirmer ou corriger. Les pages de calcul sont dans `precis/fr/` (`dev-qa-*.qmd`, hors menu), les
scripts dans `scripts/qa_reconstruction_*.py`, les chiffres dans `precis/fr/_dev/qa-*.csv`.

## 1. Ce que la sonde compare

- **Attendu** : les comptes des secteurs institutionnels de l'INS, base 2015, tableau
  `precis/_seriescache/cnat-secteurs.csv`. Une opération (D.211, D.61, P.51g…) est la somme des
  secteurs de premier rang `snf, sf, apu, menages, rdm`, du côté dominant (emplois ou ressources).
- **Reconstruit** : somme des lignes du registre `precis/fr/postes-comptables.csv` rattachées à
  l'opération, chacune lue sur sa série à l'année comparée.
- **Couverture** : reconstruit / attendu. Une couverture stable proche de 100 % désigne une source
  bonne ; stable mais éloignée, un écart de périmètre ; qui varie, un problème de série.

## 2. Choix, un par un

| N° | Choix | Raison | Effet | À confirmer par le comptable |
|---|---|---|---|---|
| C1 | Le reconstruit est lu à l'année de l'attendu, non sur le `montant_reference` du registre | 26 des 31 montants du registre sont des photos de 2020 ; comparés à l'attendu 2023 ils faussaient la couverture (TVA 69 % au lieu de 101 %) | TVA, D.5, D.212, D.214 gagnent 15 à 30 points | Oui : l'année de comparaison est l'année de l'attendu **Correction du 29/11 : le registre n'est pas fautif. `montant_reference` est écrit à l'année de référence fixée par l'auteur (`precis/fr/annee-reference.yml` : 2020, la dernière année où les comptes des caisses et le budget exécuté existent). Le défaut était dans la vue `vue-comptes` d'origine, qui comparait ces valeurs de 2020 à l'attendu 2023.** |
| C2 | Attendu = secteurs de premier rang, côté dominant | Évite le double compte des sous-secteurs ; les secteurs de premier rang sont disjoints et exhaustifs | Les opérations consolidées (transferts entre administrations, exportations) n'ont pas d'attendu | Les premiers rangs et le côté dominant sont-ils la bonne lecture d'une opération ? |
| C2 bis | Correction du 29/11 : l'attendu prend les lignes `sous_ligne` 0 ET 1 (jamais les deux pour une même case ; 49 cases sur 280 en 2023 n'ont que la ligne 1) | Le filtre « 0 seul », hérité de `vues.py`, retirait de l'attendu les intérêts versés par les administrations (5 919,9 MD) et les ménages (1 419,2), les exportations de biens et de services, et d'autres opérations (signalé par l'agent de collecte S10, vérifié dans `cnat-secteurs.csv`) | D.41 : attendu 15 215,0 → 22 554,1 MD (emplois 22 554 contre ressources 22 461 : s'équilibrent à 0,4 %) ; exportations de biens et de services : couvertures de 100 % ; D.75 : 10 827 → 13 549 MD | La ligne `sous_ligne` 1 est-elle bien une ligne d'opération, non un « dont » ? **Réponse (agent de lecture, p. 35 et 94 de l'édition 2021-2025) : la ligne `sous_ligne` 1 est une composante qui épuise son parent, ni « dont » ni ligne de même rang ; la « Correction SIFIM » (−92,1 MD en 2023) fait partie du total des intérêts, désormais ajoutée (C19).** |
| C3 | Résidents seulement pour les soldes, reste du monde inclus pour les opérations extérieures | Les soldes nationaux sont résidents | Cascade des soldes reprise dans `reprise-reorg-vues.md` | Confirmer |
| C4 | Dernière édition publiée pour chaque année | Les éditions révisent les années récentes | Années 2015-2025 en base 2015 | Faut-il garder l'édition d'origine pour mesurer les révisions ? |
| C5 | Une opération n'est comparée une année donnée que si toutes ses lignes résolubles existent cette année-là | Sinon la couverture mêle un manque de série et un manque de périmètre | 176 cellules complètes sur 231 en base 2015 (`qa-annees.csv`, 29/11) | Confirmer |
| C6 | Deux axes d'écart séparés : **millésime** (réalignable) et **base** (budgétaire/caisse contre comptabilité nationale, non réalignable) | Les confondre ferait conclure à un trou là où il y a un décalage de calendrier | TVA : écart irréductible −0,6 % en 2023 | Quels autres postes ont un décalage caisse / droits constatés notable ? |
| C7 | D.61 : somme des « recettes techniques » CNSS, CNRPS, CNAM (rapport du ministère sur les entreprises publiques) | Seule série commune aux trois caisses sur 2020-2023 | Majorant : couverture 92 à 96 % | Les recettes techniques contiennent-elles des transferts qui n'entrent pas dans D.61 ? |
| C8 | D.61 variante : CNRPS ramenée aux cotisations seules ; 2019-2020 mesurées, 2021-2023 **sous hypothèse** de part constante de 2020 (78,5 %) | La péréquation n'est pas une cotisation | Couverture 83 à 87 % | L'hypothèse de part constante est-elle acceptable, ou faut-il lire les rapports d'activité 2021-2023 ? |
| C9 | D.62 : proxy = charges d'exploitation moins charges de personnel, **sans la CNAM** | Les remboursements de soins de la CNAM sont des prestations en nature (D.632), pas D.62 | Couverture 86 à 92 % ; avec la CNAM 106 à 113 % | La frontière D.62 / D.632 pour les indemnités journalières de la CNAM |
| C10 | Les cotisations imputées, les régimes autres que CNSS-CNRPS-CNAM et l'assistance sociale en espèces ne sont pas dans le reconstruit | Aucune série disponible | Ils expliquent l'essentiel de l'écart restant de D.61 (13 à 17 %) et de D.62 | Quelles sources et quel ordre de grandeur attendre ? |
| C11 | Les lignes non résolues (sélecteur `|`, série hors format, unité) sont exclues, pas devinées | Une valeur devinée ferait mentir la vue | 4 lignes sur 31 | Voir C12 |
| C12 | ~~Une ligne en milliers de dinars mal câblée est signalée, pas corrigée~~ **Retiré le 29/11 : la ligne `soins-assurance-maladie` porte `facteur` = 0,001 dans le registre, que `reconstruire_comptes.py` applique ; c'est ma sonde qui l'ignorait (corrigé : `charger_poste`).** | Consommation finale ressortait à 1 800 % de l'attendu ; avec le facteur, 2 % : un périmètre partiel (une seule ligne, les soins remboursés), non une unité fausse | P.3 : 2 % | Rien |
| C13 | La sonde passe par les trois bases de l'INS (2015 : 2015-2025 ; 1997 : 2005-2017 ; 1983 : 2001-2008), sans raccord | Reconstruire toutes les années où un attendu existe ; l'enchaînement des bases est une décision de fond | Base 1997 : TVA 99 % en moyenne (92 % en 2009 seulement), importations de biens 99 %, impôts courants 87 à 112 % ; base 1983 : impôts courants 97-98 % ; peu d'opérations (le registre commence tard) | Raccorder les bases ou les garder séparées ? (question 4 ci-dessous) |
| C14 | Les changements de nomenclature sont repérés, jamais gommés : la sonde `qa_nomenclatures.py` liste, par base et par opération, les libellés INS multiples (typographie ou mots différents) ; les codes SCN sont stables mais les libellés changent | Un même code peut cacher un changement de contenu (aides à l'investissement devenues subventions d'investissement ; loyers des terrains et gisements / loyers nets des terres et redevances ; en base 2015 un libellé « Compte de production » rattaché à une opération de titres, anomalie de lecture probable) ; en outre SCN 1993 / 2008, MBP5 / MBP6, nomenclature budgétaire de l'État | 2015 : 11 opérations à examiner sur 17 à libellés multiples ; 1997 : 11 sur 19 ; 1983 : 21 sur 29 | Pour chaque opération « à examiner », le contenu est-il le même d'un libellé à l'autre ? |
| C15 | L'attendu D.61 et D.62 est décomposé selon la ventilation publiée par l'INS (cotisations effectives / imputées ; prestations de sécurité sociale / assurance sociale / directe d'employeur / autres), et les caisses se comparent aux lignes qui les concernent | L'attendu est l'économie totale ; les cotisations imputées (680 à 1 692 MD) et les prestations directes d'employeur n'ont aucune caisse. Valeurs relues dans l'INS (2015-2023), identités vérifiées (effectives + imputées = total ; composantes = total ; imputées = assurance directe d'employeur) | D.61 : recettes techniques = 101-106 % des cotisations effectives, cotisations seules 91-96 % ; D.62 : proxy hors CNAM = 103-111 % de la ligne sécurité sociale | Les cotisations imputées par secteur (identité comptable, estimation) sont-elles bien le reste de D.61 ? |
| C16 | D.62 à grain fin 2018-2020 : prestations par branche de la CNSS, dépenses du régime général de la CNRPS, indemnités de maladie et de couches de la CNAM, comparées à la ligne « prestations de sécurité sociale en espèces » de l'INS | Remplace le proxy « charges hors personnel », qui surestimait la CNSS de 315 à 350 MD ; valeurs lues dans les rapports des caisses (`qa-sources-collectees.csv`, source par ligne) | Couverture 97,3 à 97,6 % (CNSS stricte), 97,6 à 98,0 % (avec actions sociales et protection sociale des travailleurs) ; écart d'environ 2,4 % | Les actions sociales de la CNSS entrent-elles en D.62 ? Les dépenses du régime général de la CNRPS sont-elles toutes des prestations en espèces ? |
| C17 | Les régimes de la CNSS autres que le RSNA (RSA et RSAA, RTNS agricole et non agricole, faibles revenus, travailleurs tunisiens à l'étranger, artistes, chantiers, complémentaire) sont **déjà dans** les totaux CNSS de la sonde ; ils ne sont pas des « autres régimes » | `tunisia-data/data/processed/caisses/cnss_pensions_par_regime.csv`, dépenses de pensions 2020 : dix régimes, somme 4 024,1 MD, contre 4 013,6 MD pour le total CNSS (cache `cnss-pensions-versees`, planche de la CNSS) ; le RSNA fait 83 % ; les 10,5 MD d'écart sont inexpliqués (signalés par l'agent de collecte) | Les « autres régimes » du périmètre de l'écart de D.61 et D.62 se réduisent aux assurances de personnes, mutuelles et régimes d'entreprise, hors CNSS | Confirmer que la planche de la CNSS couvre bien tous ses régimes ; expliquer les 10,5 MD |
| C18 | Décision de l'auteur (29/11, QC4) : le verdict ne porte que sur les années **définitives** de l'INS ; les années semi-définitives et provisoires sont affichées avec une étoile et exclues du classement, avec la marge de révision mesurée | Révisions mesurées à base égale (agent S9) : D.62 jusqu'à 12,9 % puis 7,2 %, D.61 8,1 % puis 3,9 %, TVA, D.5, D.1, FBCF au plus 2,7 % ; une année définitive ne bouge plus | Classement de 21 opérations en base 2015 sur les seules années définitives | Rien : décision prise |
| C19 | Correction du 29/11 : la « Correction SIFIM » est comptée avec l'opération « interets » dans l'attendu | Le total imprimé par l'INS des intérêts versés (22 462,0 MD en 2023, p. 35) la contient ; emplois = ressources = 22 462,0 MD seulement avec elle (sans elle : 22 554,1 contre 22 462,0) ; réponse à QC3 | D.41 : attendu 22 554,1 → 22 462,0 MD ; couverture 26,1 % | Rien : établi par la page imprimée |
| C20 | Décision de l'auteur (29/11, QC28) : une opération propre à un secteur est comparée à l'attendu du **même secteur et du même côté** (payeur pour les emplois, bénéficiaire pour les ressources), au grain le plus fin du cache ; `scripts/qa_reconstruction_secteurs.py` | Comparer la dette de l'État à l'économie totale donnait 26 % ; l'agent a mesuré 99-100 % contre les seules administrations | Intérêts de l'administration centrale 101 % ; rémunérations de l'administration centrale 98 %, des collectivités 93 % ; prestations de la sécurité sociale 95 % ; loyers de l'État 101 % ; TVA 100 % ; importations de biens 98 % ; exportations de biens 100 % | Rien : décision prise ; les groupes restants (FBCF 148 %, consommation intermédiaire 59 %, rémunérations des entreprises publiques 9 %) sont des périmètres de lignes partiels ou surchargés |
| C21 | Correction du 29/11 (agent de rétropolation, vérifiée) : la comparaison des bases ne retient que les années définitives dans les deux bases | En base 1997, 2016 est semi-définitive et 2017 provisoire : les impôts courants 2017 valent 7 650,1 MD imprimés en base 1997 (provisoire) contre 8 650,1 en base 2015 ; le rapport « instable » de la première mesure (E29) venait de la révision, pas du changement de base | 2015 contre 1997 : une seule année définitive commune (2015) ; 1997 contre 1983 : deux (2005, 2006) ; stabilité d'un rapport non testable ; les reconstruits sont identiques d'une base à l'autre | Quelle méthode de rétropolation retenir : série par série puis rééquilibrage des soldes (littérature), ou rien tant que les tableaux des ressources et des emplois manquent ? |
| C22 | Rétropolation : test d'un raccord entre bases possible seulement entre 1983 et 1997 (huit années définitives communes, 1999-2006, par les annuaires de l'ONU) ; impossible entre 1997 et 2015 (une seule année définitive commune) | Agent de rétropolation, § 10 de sa note ; recoupé par mes sondes sur 2005-2006 | D.61 stable à 1 % (raccord par coefficient envisageable) ; D.5 et D.21 proches de 1 ; D.62 dérive (0,88 puis 0,83) ; D.1 change de niveau en 2004-2005 ; aucun raccord appliqué | Choisir la méthode avec le comptable (QC6, QC32, QC33) |

## 3. Lecture opération par opération (base 2015, 2015-2025)

Source : `precis/fr/dev-qa-annees.qmd`, classement automatique.

| Opération | Lecture | Couverture moyenne | À examiner |
|---|---|---:|---|
| D.211 TVA | bouclée | 99 % | rien : écart ≤ 3 points sur 11 ans |
| P.71 importations de biens | bouclée | 98 % | rien |
| D.212 droits sur importations | stable, écart de périmètre | 80 % | ce que D.212 contient en plus des droits de douane |
| D.2 impôts sur la production et les importations | stable, éloignée | 27 % | une seule ligne couvre une partie ; lignes à ajouter |
| D.61 cotisations | stable, éloignée | 65 % (2019-2020) | voir C7-C10 |
| D.62 prestations en espèces | stable, éloignée | 79 % (2019-2020) | voir C9 |
| D.1 rémunérations | stable, éloignée | 38 % | rémunérations des entreprises publiques et de l'administration locale sont partielles |
| D.5 impôts courants | instable | 102 % (91 à 111) | IRPP et IS : bases caisse et droits constatés |
| D.214 autres impôts sur produits | instable | 65 % (59 à 71) | série par groupes de taxes à compléter |
| P.51g FBCF | instable | 33 % (25 à 42) | seule la FBCF de l'État est lue |
| D.41 intérêts | instable | 35 % | dette de l'État seule ; collectivités et entreprises publiques absentes |
| D.75 transferts courants divers | instable | 72 % | transferts personnels du reste du monde (balance des paiements) |
| P.72 importations de services | instable | 113 % | présentation MBP5 / MBP6 |
| P.3 consommation finale | anomalie d'unité | ≈ 1 800 % | voir C12 |
| P.2, D.7 | périmètre | 2 % et 4 % | lignes d'un seul sous-secteur |
| D.45 loyers, D.31 subventions, P.61, P.62, D.73 | non reconstruites | — | série non résolue ou pas d'attendu côté dominant |

## 4. Questions pour le comptable national

1. L'attendu par premiers rangs et côté dominant (C2) est-il bien la lecture d'une opération, y
   compris pour les impôts sur les produits (D.2, D.211, D.212, D.214) ?
2. Quelles opérations ont, en Tunisie, un décalage connu entre le budget de l'État (caisse) et les
   comptes nationaux (droits constatés) ? Quel ordre de grandeur ?
3. Pour D.61 et D.62, quels régimes et quelles cotisations imputées faut-il ajouter, et dans quelle
   source les chercher ?
4. Les comptes de l'INS de plus de dix ans (bases 1997 et 1983) se comparent-ils à la base 2015 par
   enchaînement, ou séparément ? La sonde les traitera séparément tant que ce n'est pas tranché.
5. Les années provisoires (2023-2025) doivent-elles entrer dans le verdict, ou seulement les années
   définitives ?

## 5. Ce que la sonde ne fait pas

- Elle ne corrige ni le registre ni les séries. Elle diagnostique.
- Elle ne conclut rien sur les comptes que les séries disponibles ne reconstruisent pas.
- Une hypothèse est toujours étiquetée dans la page qui la porte (C8 : « hypothèse (part 2020) »).
