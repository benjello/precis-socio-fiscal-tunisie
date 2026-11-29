# Questions pour le comptable national : reconstruction QA des comptes

Statut : 29 novembre 2026. Liste unique, tirée de la sonde (`scripts/qa_tout.py`), de la note des choix
(`docs/notes/qa-choix-pour-le-comptable-national.md`) et des quatre notes de collecte
(`qa-collecte-*-2026-11-29.md`). Chaque question dit ce qui a été mesuré et ce que la réponse changerait.
Les questions de fond déjà dans le cahier `docs/notes/questions-expert-comptabilite-nationale.md` y
gardent leur numéro (A22 à A26 ajoutées le 29/11). Montants en millions de dinars (MD) courants, base 2015
sauf mention. Priorité : 1 = bloque la reconstruction, 2 = change un chiffre, 3 = précision.

## Statut au 29 novembre 2026 (fin de journée)

| Statut | Questions |
|---|---|
| **Tranchées par la lecture des PDF de l'INS** (note `qa-reponses-lecture-2026-11-29.md`, pages imprimées) | QC1 (attendu concordant avec les totaux imprimés pour D.211, D.61, D.62, P.6 ; D.41 corrigé) ; QC2 (la ligne 1 est une composante qui épuise son parent) ; QC3 (la Correction SIFIM fait partie des intérêts, ajoutée) ; QC8 (aucune des 11 variantes de la base 2015 ne change de contenu) ; QC9 (le libellé « Compte de production » est imprimé par l'INS dans cinq éditions, corrigé en 2021-2025 : ce n'est pas une erreur d'extraction ; le cache garde deux lignes périmées pour F.5 des SNF, défaut de dédoublonnage à signaler à tunisia-data) ; QC31 (non établi : les 10,4 MD égalent à l'arrondi les pensions des chantiers et des artistes, aucune page de la CNSS ne le dit) |
| **Tranchées par la norme** (note `qa-reponses-cotisations-2026-11-29.md`, citations recopiées du SCN 2008, du SCN 1993 et du MSFP 2014) | QC18 (assistance sociale en espèces = D.623, donc D.62 ; § 8.110-8.111) ; QC14 (le critère est la nature de la dépense : actions sanitaires en nature, D.63 ; protection sociale des travailleurs en espèces, D.62 ; la variante conforme couvre 97,4 à 97,6 %, moins de 0,3 point d'écart) ; QC10 (D.632 change de contenu entre 1993 et 2008 mais la frontière D.62 / D.63 ne bouge pas : le choix C9 tient ; l'INS publie D.63 avec les libellés du SCN 1993, p. 114 de l'édition 2021-2025) |
| **Partiellement tranchées** | QC11 : la norme admet de mesurer les cotisations imputées par les prestations directes d'employeur (SCN 2008 § 7.69, SCN 1993 § 8.73) et c'est l'égalité publiée par l'INS ; **sa méthode n'est décrite nulle part** après deux recherches, à lui demander. QC12 : la part du retraité se lit en D.613 ; la part de l'employeur n'a aucun traitement écrit, à demander à l'INS (C8 inchangé). QC16 : la règle n'existe que pour les pénalités sur les impôts ; environ 20 MD, aucun changement |
| **Tranchées ou précisées par la norme et les publications** (note `qa-reponses-propriete-2026-11-29.md`) | QC3 (la Correction SIFIM fait partie de D.41 : SCN 2008 § 6.164-6.165 et 7.116 ; emplois plus correction égalent les ressources à 0,1 près de 2015 à 2025) ; QC28 (le reconstruit de dette publique couvre 99,4 à 100,5 % des intérêts des administrations nets de la correction sur 2019-2023, 106 % en 2018 : les 26 % de couverture sont un écart de périmètre, le reconstruit ne porte que le secteur des administrations ; banques, sociétés non financières et ménages n'ont pas de série compatible) ; QC23 (l'INS range la redevance de gazoduc en D.45 de l'administration centrale, édition 2021-2025 p. 15, ce que le MBP6 § 4.32 a) admet ; les valeurs 2018 : 624,7 et 2022 : 1 572,0 n'ont jamais été révisées ; la cause de l'écart reste à demander à l'INS) ; QC24 (la norme classe chaque composante : redevances en D.45, dividendes de l'ETAP en D.42, impôt en D.51 ; le contenu de la ligne du ministère et sa place chez l'INS sont inconnus) ; QC29 (le travail à façon n'explique pas l'excès de P.72, les débits de fabrication étant nuls à la BCT ; l'excès vient du segment MBP5 en brut, puis d'un écart MBP6 de 500 à 1 400 MD situé surtout dans les transports, les voyages, 714,3 MD de dépenses publiques à l'étranger et les services financiers ; l'INS compte le travail à façon en brut dans les biens, ce qui contredit sa p. 11 : question pour l'INS) |
| **Principes tranchés par la norme, pratique de l'INS à lui demander** (note `qa-reponses-impots-2026-11-29.md`, quatre demandes groupées déjà rédigées) | QC19 (TVA nette des remboursements, enregistrée au fait générateur : MSFP § 5.27, SCN § 7.84 et 7.104 ; la TVA de l'INS est très probablement nette des restitutions, car elle suit le budget à 0,5 % près, contre des restitutions de 6 à 9 % des recettes en 2010-2014 ; période 2015-2023 non mesurée ; l'écart de +255,3 MD en 2022 reste non expliqué) ; QC20 (la rubrique « droits de douane » du budget contient déjà la redevance de prestations douanières, qui ne peut donc pas expliquer le surplus de D.212 de 213 à 445 MD ; les prélèvements qui le composent n'ont pas été trouvés ; test produit par produit proposé à partir du tableau des ressources et des emplois) ; QC21 et QC22 (l'écart du bloc « autres impôts indirects » est stable de 2015 à 2021, de −531 à −665, ce qui désigne un classement, puis saute en 2022-2023 ; la piste de la contribution sociale de solidarité est testée et non soutenue ; les droits constatés ne sont décrits que dans les éditions en base 1997) ; QC26 (décalage de calendrier en partie seulement : arriérés payés en 2020, 3 150 MD inscrits ; les subventions non réglées augmentent de 1 745,7 MD en 2022, soit 57 % de l'écart, mais en sens contraire en 2023 : aucune approximation du dû de l'exercice) |
| **Tranchées par l'auteur** | QC4 : verdict sur les années définitives seulement, les autres affichées avec une étoile (29/11) ; QC28 : comparaison par secteur (29/11), faite : intérêts de l'administration centrale 101 %, rémunérations de l'administration centrale 98 % |
| **À l'auteur** | aucune (toutes tranchées ou renvoyées) |
| **Nouvelles (rétropolation, 29/11)** | QC32 (D.62 entre les bases 1983 et 1997), QC33 (D.1, rupture de 2004-2005) ; QC34 à QC41 (passage du budget de l'État aux comptes des APU, 29/11) |
| **Au comptable ou à l'INS seulement** (information interne que ni les normes ni les publications ne donnent) | QC5, QC7, QC17, QC25, QC30 ; QC11 (méthode des cotisations imputées) ; QC13 (autres régimes hors CNSS, CNRPS et CNAM ; l'auteur n'en connaît pas, 29/11) ; QC15 (part des remboursements et transferts de cotisations dans les dépenses du régime général de la CNRPS en 2019-2020 ; l'auteur ne corrige pas par hypothèse, 29/11) ; QC27 (rubriques du titre II retenues en FBCF de l'administration centrale ; en attendant la FBCF reste en périmètre partiel) ; QC6 (méthode de rétropolation : recherche du CD de la base 1997 et du tableau 4.1 d'UNdata en cours, puis décision avec le comptable) ; QC12 (part de l'employeur de la péréquation) ; QC23 (cause des écarts de 2018 et 2022 de la redevance de gazoduc) ; QC24 (place des revenus pétroliers du ministère chez l'INS) ; QC29 (travail à façon en brut dans les biens) ; QC19 à QC22, QC26 (pratique d'enregistrement des impôts et des subventions) ; plus, après le retour des agents, les questions qu'ils n'auront pas pu trancher |

Règle : une question quitte cette liste quand une norme ou une publication la tranche, avec la citation
dans la note de l'agent. Ce qui reste à la fin va au comptable, groupé par thème.

## A. Lecture de l'attendu

| N° | Question | Mesuré | Ce que la réponse change | Prio |
|---|---|---|---|---|
| QC1 | Une opération est-elle bien la somme des secteurs de premier rang (`snf`, `sf`, `apu`, `menages`, `rdm`), côté dominant ? (A22) | Reproduit à 0,00 MD le pipeline `reconstruire_comptes.py` pour la TVA 2015-2023 | Valide la comparaison pour toutes les opérations | 1 |
| QC2 | La ligne `sous_ligne` 1 de l'INS est-elle une ligne d'opération, ou un « dont » ? | 49 cases sur 280 en 2023 n'ont que la ligne 1 (intérêts des administrations et des ménages, exportations) ; jamais les deux lignes pour une même case ; intérêts : emplois 22 554,1 contre ressources 22 461 | Si « dont », l'attendu D.41, P.61, P.62 est faux | 1 |
| QC3 | La « Correction SIFIM » (−92,1 en 2023 pour les administrations) s'ajoute-t-elle aux intérêts D.41 ? | Opération distincte dans le cache, non ajoutée | Attendu D.41 : 22 554,1 ou 22 462,0 | 2 |
| QC4 | ~~Les années provisoires entrent-elles dans le verdict ?~~ **Tranchée par l'auteur le 29/11 : non, années définitives seulement.** (A26) | Mesuré : une année définitive ne bouge plus ; révisions maximales sur S13 : D.62 12,9 % puis 7,2 %, D.61 8,1 % puis 3,9 %, TVA, D.5, D.1, FBCF au plus 2,7 % | Seuil d'âge d'une année pour conclure | 2 |
| QC5 | Quelle est la source de la révision de S1314 en 2022-2023 dans l'édition 2020-2024 ? | Les plus fortes révisions de D.61 et D.62 sont toutes dans les comptes de la sécurité sociale, avec les mêmes libellés | Savoir si c'est une révision ou une rupture | 2 |
| QC6 | Les bases 2015, 1997 et 1983 se raccordent-elles, et avec quel coefficient ? (A25) | Aucun raccord fait ; recouvrement 2015-2017 des bases 2015 et 1997 non comparé | Séries longues reconstruites | 3 |
| QC7 | L'INS a-t-il publié les comptes des secteurs 2016-2018 en base 1997 ? | Éditions 2014-2018, 2015-2019 et 2016-2020 de la base 1997 absentes en PDF sur ins.tn (catalogue, requêtes directes, archive Wayback) | Années 2016-2018 en base 1997 | 3 |

## B. Nomenclature

| N° | Question | Mesuré | Ce que la réponse change | Prio |
|---|---|---|---|---|
| QC8 | Quand le libellé d'une opération change, le contenu change-t-il ? | 43 couples (base, opération) à libellés INS différents « à examiner » (11 sur 17 en base 2015) ; codes SCN stables. Cas : « Aides à l'investissement » devenues « Subventions d'investissement » (D.92) ; « Loyers des terrains et gisements » / « Loyers nets des terres et redevances » (D.45) ; « Impôts directs » / « Impôts courants sur les revenus et le patrimoine » (D.5) | Quelles années se comparent sans rupture | 2 |
| QC9 | Le libellé « Compte de production » rattaché à l'opération de titres (`actions_opc`, F.5) en base 2015 est-il une erreur de la publication ? | Une ligne, années 2015-2024 | Correction du cache | 3 |
| QC10 | D.632 (prestations sociales en nature) a-t-il le même contenu en SCN 1993 et en SCN 2008 ? | La CNAM est exclue de D.62 pour cette raison (soins en nature) | Frontière D.62 / D.632 par période | 2 |
| QC32 | Le rapport base 1997 / base 1983 de D.62 vaut 0,88 en 1999 puis 0,83 en 2005-2006 : les deux bases ne mesurent-elles pas la même chose ? | Série 30 en SCN 1968 recodée par le questionnaire des Nations unies, série 100 en SCN 1993 ; rapports calculés sur huit années définitives (1999-2006), recoupés avec les éditions de l'INS en 2005-2006 | Raccord de D.62 entre 1983 et 1997 | 2 |
| QC33 | D.1 change de niveau entre 2004 et 2005 dans le rapport base 1997 / base 1983 (1,10 puis 1,02) : est-ce la jonction des années rétropolées (1999-2004) et compilées (2005 et suite) de la base 1997 ? | Rapport 1,093 à 1,105 de 1999 à 2004, 1,020 et 1,010 en 2005-2006 | Raccord de D.1 ; méthode de la rétropolation de l'INS | 2 |

## C. Cotisations et prestations sociales (D.61, D.62)

| N° | Question | Mesuré | Ce que la réponse change | Prio |
|---|---|---|---|---|
| QC11 | Comment l'INS estime-t-il les cotisations sociales imputées (D.612) et leur répartition par secteur ? (A23) | Publiées pour l'économie totale : 680,1 (2015) à 1 692,3 (2023), 7 à 10 % de D.61 ; égales aux prestations directes d'employeur ; répartition par secteur estimée ici par identité comptable (3 à 4 % de D.61 des administrations) ; méthode non trouvée après deux recherches | Statut de la part imputée dans D.61 | 1 |
| QC12 | La péréquation de la CNRPS (contributions « des affiliés » et des employeurs au titre de la majoration des pensions) est-elle une cotisation effective (D.61) ? | Cotisations seules = 78,5 % des recettes techniques en 2020 ; sans la péréquation D.61 couvert à 91-96 %, avec elle à 101-106 % | D.61 de la CNRPS de 21,5 % en plus ou en moins | 1 |
| QC13 | Quels régimes hors CNSS, CNRPS et CNAM (mutuelles, assurances de personnes, régimes d'entreprise) entrent dans D.61 et D.62 ? (A23) | Les régimes de la CNSS (RSNA, RSA, RTNS agricole et non agricole, faibles revenus, etc.) sont déjà dans le total CNSS : dix régimes, 4 024,1 MD de pensions en 2020 contre 4 013,6 MD au total CNSS, 10,5 MD inexpliqués ; hors CNSS : assurance sociale des assureurs 204,0 (2015) à 457,7 (2023), assurance directe d'employeur 680,1 à 1 692,3 ; mutuelles et régimes spéciaux non isolables | Périmètre de l'écart résiduel de 2,4 % sur D.62 | 2 |
| QC14 | Les actions sociales et sanitaires de la CNSS (18 à 32 MD par an) et la protection sociale des travailleurs entrent-elles en D.62 ? | Variante large contre stricte : 0,3 à 0,5 point de couverture | Définition de D.62 pour la CNSS | 3 |
| QC15 | Les dépenses du régime général de la CNRPS sont-elles toutes des prestations en espèces ? | Dépenses totales 5 489,0 (2019), 5 849,3 (2020) ; la part de pensions et d'allocations n'est pas isolée | Couverture de D.62 | 2 |
| QC16 | Les pénalités comprises dans les produits techniques de la CNSS entrent-elles en D.61 ? | Environ 20 MD en 2017 (note 5 des états financiers) | Majorant de D.61 | 3 |
| QC17 | Comment s'explique l'écart entre les recettes techniques du ministère et les recettes du régime de la CNRPS ? | +138 à +197 MD en 2016-2020, non décomposé | Choix de la série de référence | 3 |
| QC18 | Comment l'INS classe-t-il l'assistance sociale en espèces de l'État (programmes sociaux, Amen social, transferts non contributifs) : D.62 ou D.7 ? | Crédits Amen social 2021-2023 en cache, non câblés ; autres prestations sociales en espèces de l'INS : 533,1 (2015) à 690,8 (2023) | Bloc d'environ 5 % de D.62 | 2 |

## D. Fiscalité

| N° | Question | Mesuré | Ce que la réponse change | Prio |
|---|---|---|---|---|
| QC19 | La TVA des comptes (D.211) est-elle nette des restitutions de crédits, et quel décalage de calendrier ? (A4) | Bouclée à 98-101 % sur 2015-2025, base 1997 à 99 % ; écart maximal +255,3 en 2022 | Part du décalage caisse / droits constatés | 2 |
| QC20 | Que contient D.212 au-delà des droits de douane du budget ? (A1) | Couverture stable à 80 % (2 293,5 contre 1 849,0 en 2023) | Rattachement de D.212 à ses dispositifs | 1 |
| QC21 | Comment les « autres impôts indirects » du budget se répartissent-ils entre D.214, D.29 et D.2 ? (A2) | D.2 : couverture de 27 % ; D.214 : 65 % ; instable | Lignes à ajouter | 2 |
| QC22 | Les impôts courants (D.5) sont-ils en droits constatés ? (A3) | Couverture de 91 à 111 % ; l'écart change de signe | Chiffrage du décalage | 2 |

## E. Revenus de la propriété, subventions, capital

| N° | Question | Mesuré | Ce que la réponse change | Prio |
|---|---|---|---|---|
| QC23 | Pourquoi la redevance de gazoduc du ministère diffère-t-elle du D.45 de l'administration centrale en 2018 et 2022 ? | Égalité au dixième près neuf années sur onze (2018, 2022 écartés) ; en 2022 l'INS ne reprend ni le réalisé (1 828,7), ni la loi de finances complémentaire (1 527), ni la balance des paiements (1 807,4) | Série D.45 de l'administration centrale | 2 |
| QC24 | D.45 de l'administration centrale contient-il les « revenus pétroliers » ? | Non, d'après l'égalité ; ces revenus font 150,0 (2015), 609,5 (2017), 922,0 (2022) | Où les ranger (D.45, D.4 ou ailleurs) | 2 |
| QC25 | Quel est le D.45 des administrations locales, et comment passer des articles budgétaires au D.45 ? | Attendu 246 (2015) puis 84, 93, 103, 114, 97, 110, 151, 163 (2023) : le saut de 2015 est une anomalie à confirmer ; aucune combinaison des candidats de la DGCT ne retrouve 246 | D.45 des collectivités locales | 2 |
| QC26 | La compensation (D.31) couvre 80 à 121 % de l'attendu : est-ce un décalage de calendrier ? | 11 479,5 contre 11 926,3 en 2023 (96 %) | Rapprochement des subventions | 2 |
| QC27 | Quelles rubriques du titre II du budget passent en P.51g de l'administration centrale ? | Investissements directs seuls : 54 à 69 % ; avec emprunts extérieurs : 68 à 109 %, instable ; FBCF centrale INS : 4 156 à 5 086 | Composantes de la FBCF de l'État | 2 |
| QC28 | Les intérêts (D.41) : le reconstruit ne porte que la dette de l'État, quels autres composants ajouter ? | Couverture de 26 % de 22 554,1 ; intérêts versés par les banques (sf crédit : 10 888,0), les ménages (1 419,2) et les sociétés non financières (3 566,1) non reconstruits | Périmètre de D.41 | 2 |

## F. Opérations extérieures

| N° | Question | Mesuré | Ce que la réponse change | Prio |
|---|---|---|---|---|
| QC29 | Pourquoi les importations de services dépassent-elles l'attendu (108 à 120 %) ? | Présentation MBP5 puis MBP6 de la balance des paiements ; règles par base pour P.62 et P.72 | Passage de la balance des paiements à P.72 | 2 |
| QC30 | Pourquoi la rémunération reçue du reste du monde est-elle cinq fois plus faible dans les comptes que dans la balance des paiements ? (A17) | Voir le cahier | Poste D.1 reçu | 3 |

| QC31 | Que recouvre l'écart de 10,5 MD entre la somme des pensions des dix régimes de la CNSS (4 024,1 MD en 2020) et le total de la planche de la CNSS (4 013,6 MD) ? | Même ordre de grandeur en 2019 et 2020 d'après l'agent de collecte | Précision du total CNSS | 3 |

## G. À ne pas poser au comptable (pour mémoire)

- « RNSA », cité dans la demande initiale, était une faute de frappe pour RSNA (régime des salariés non agricoles de la CNSS, déjà compté). Un second sigle, « CRCD », y figurait par erreur : l'auteur ne le connaît pas et il ne sert à aucun calcul ; retiré (29/11). Régimes de la CNSS rappelés par l'auteur : RTNS secteur agricole (décret n° 95-1166 du 3 juillet 1995) ; régime des catégories à faibles revenus (loi n° 2002-32 : exploitants d'au plus 5 ha en sec ou 1 ha en irrigué, cotisation de 7,5 % des deux tiers du SMIG ou du SMAG).
- Registre `postes-comptables.csv` : aucune correction nécessaire (le `facteur` est déjà dans le registre ; l'année 2020 est l'année de référence décidée par l'auteur).
- Accès à l'information auprès de la CNRPS (cotisations et prestations seules 2021-2023) : démarche à décider.

## H. Passage du budget de l'État aux comptes des administrations publiques

Origine : fiche `eco-passage-budget-scn.md (branche budget/bouclage-solde, PR #923) § 5`. Les questions A5 à A10 de `questions-expert-comptabilite-nationale.md` ne sont pas répétées.

| N° | Question | Mesuré | Ce que la réponse change | Prio |
|---|---|---|---|---|
| QC34 | Quelle table de conversion l'INS utilise-t-il du budget de l'État vers S1311 : celle de la direction des statistiques du ministère des Finances (DGRE) ou la sienne, et à quel niveau de la nomenclature (partie, article, paragraphe) ? | FMI 2016 (évaluation de la transparence budgétaire) : la DGRE a une table de conversion ; l'INS n'en publie aucune | Table de passage budget ↔ SCN par opération | 1 |
| QC35 | La note technique sur le passage de la caisse aux droits constatés, citée dans les « Comptes de la nation 2005-2009 » (p. 23), est-elle communicable, et vaut-elle encore en base 2015 ? | Citation p. 23 de l'édition 2005-2009 | Ajustement caisse → droits constatés | 2 |
| QC36 | Comment les comptes spéciaux du Trésor, les fonds spéciaux, les fonds de concours et la partie 9 (ressources extérieures affectées) entrent-ils dans l'administration centrale (S1311) ? | Inventaire de la fiche économiste, § 3 | Périmètre S1311 contre budget de l'État | 2 |
| QC37 | Les « interventions » versées aux établissements publics à caractère administratif de S1311 (hôpitaux) sont-elles remplacées par la consommation intermédiaire et la rémunération propres de ces établissements ? | Candidat pour l'excédent de 40 à 105 % de P.2 sur les moyens des services (2017-2024) ; voir aussi A10 | Explication de l'écart P.2 | 1 |
| QC38 | D.1 de l'administration centrale concorde à 0,5-4 % avec la masse salariale budgétaire, qui ne comprend pas les agents des établissements publics à caractère administratif : comment l'expliquer ? | Écart D.1 central contre masse salariale budgétaire : 0,5 à 4 % (2017-2024) | Validité du seul rapprochement qui concorde | 2 |
| QC39 | Les versements de l'État à la CNRPS et à la CNSS sont-ils classés en D.73 (entre unités des administrations publiques) ou en D.62, et la contribution employeur en D.121 ? | SCN 2008 et MSFP 2014 : le classement dépend de la nature du versement ; pratique de l'INS inconnue ; voir aussi QC12 | Cotisations et prestations : double compte ou non | 1 |
| QC40 | Les prêts et participations de la partie 7 et les prêts rétrocédés sont-ils traités en F.4 et F.5, et à quel moment deviennent-ils des transferts en capital (arriérés jugés irrécouvrables) ? | MSFP 2014 § A3.72-A3.73, A1.181 ; voir aussi QC27 | Équipement budgétaire contre FBCF (−17 à −50 %) | 2 |
| QC41 | Les arriérés de paiement de l'État envers les fournisseurs et les entreprises publiques sont-ils estimés pour passer à des charges en droits constatés ? | Cour des comptes, clôture du budget 2023 (lecture partielle) | Ajustement caisse → droits constatés | 3 |

## Où trouver les chiffres

`precis/fr/_dev/qa-annees.csv` (couverture par opération et année), `qa-attendu-decompose.csv`,
`qa-d61.csv`, `qa-d62.csv`, `qa-d62-fin.csv`, `qa-nomenclatures.csv`, `qa-sources-collectees.csv` ;
bilan en huit lignes : `uv run python scripts/qa_tout.py --bilan`.
