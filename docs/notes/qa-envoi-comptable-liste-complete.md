# Questions ouvertes sur les comptes de la nation et le budget

Document engendré par `scripts/qa_questions_html.py --liste` : ne pas modifier à la main. Sans destinataire ni signature, à adapter à l'envoi. Les questions de comptabilité nationale et de budget sont toutes posées au comptable national ; l'auteur n'en tranche aucune seul. Priorité : 1 = bloque la reconstruction, 2 = change un chiffre, 3 = précision. Les cinq points de la feuille d'une page (`qa-envoi-comptable-cinq-questions.md`) en sont un sous-ensemble.

30 questions ouvertes. Suivi et réponses déjà établies : `precis/fr/_dev/qa-questions.html`.

## A. Lecture de l'attendu

**QC5** (priorité 2) Quelle est la source de la révision de S1314 en 2022-2023 dans l'édition 2020-2024 ?

- Déjà établi : Information non trouvée dans les publications entreposées.
- Ce que la réponse change : Savoir si c'est une révision ou une rupture

**QC6** (priorité 3) Les bases 2015, 1997 et 1983 se raccordent-elles, et avec quel coefficient ? (A25)

- Déjà établi : Les annuaires de l'ONU (tableaux 4.x, séries 30 et 100) donnent huit années définitives communes aux bases 1983 et 1997 (1999-2006), recoupées avec les éditions de l'INS sur 2005-2006 (mêmes rapports). Rapport base 1997 / base 1983 : D.61 stable à 1 % près (1,006 à 1,014), D.5 et D.21 proches de 1 à partir de 2002-2003, D.62 dérive (0,88 puis 0,83), D.1 change de niveau entre 2004 et 2005 (1,10 puis 1,02), à la jonction des années rétropolées et des années compilées de la base 1997. Entre 1997 et 2015, une seule année définitive commune (2015) : aucun test de stabilité possible pour les opérations de répartition. Le CD de la base 1997 est introuvable avec les recherches faites (non vu). Décision de méthode à prendre avec le comptable.
- Ce que la réponse change : Séries longues reconstruites

**QC7** (priorité 3) L'INS a-t-il publié les comptes des secteurs 2016-2018 en base 1997 ?

- Déjà établi : Les éditions 2014-2018, 2015-2019 et 2016-2020 de la base 1997 n'existent pas en PDF sur ins.tn (catalogue, requêtes directes, archive Wayback).
- Ce que la réponse change : Années 2016-2018 en base 1997

## B. Nomenclature

**QC32** (priorité 2) Le rapport base 1997 / base 1983 de D.62 vaut 0,88 en 1999 puis 0,83 en 2005-2006 : les deux bases ne mesurent-elles pas la même chose ?

- Déjà établi : Le rapport base 1997 / base 1983 de D.62 vaut 0,88 en 1999 et 0,83 en 2005-2006, stable ensuite : un changement de contenu (SCN 1968 recodé par le questionnaire des Nations unies, contre SCN 1993) est probable, non établi. Série 30 en SCN 1968 : le contenu de D.62 et de D.7 n'est pas forcément celui du SCN 1993.
- Ce que la réponse change : Raccord de D.62 entre 1983 et 1997

**QC33** (priorité 2) D.1 change de niveau entre 2004 et 2005 dans le rapport base 1997 / base 1983 (1,10 puis 1,02) : est-ce la jonction des années rétropolées (1999-2004) et compilées (2005 et suite) de la base 1997 ?

- Déjà établi : D.1 change de niveau entre 2004 et 2005 dans le rapport base 1997 / base 1983 (1,10 puis 1,02), à la jonction entre les années rétropolées de la base 1997 (1999-2004) et ses années compilées (2005 et suite). Les deux années de recouvrement de la sonde (2005-2006) ne montraient pas cette rupture.
- Ce que la réponse change : Raccord de D.1 ; méthode de la rétropolation de l'INS

## C. Cotisations et prestations sociales (D.61, D.62)

**QC11** (priorité 1) Comment l'INS estime-t-il les cotisations sociales imputées (D.612) et leur répartition par secteur ? (A23)

- Déjà établi : La norme admet de mesurer les cotisations imputées par les prestations directes d'employeur (SCN 2008 § 7.69 ; SCN 1993 § 8.73), et c'est l'égalité que publie l'INS. Sa méthode n'est décrite nulle part.
- Ce que la réponse change : Statut de la part imputée dans D.61

**QC12** (priorité 1) La péréquation de la CNRPS (contributions « des affiliés » et des employeurs au titre de la majoration des pensions) est-elle une cotisation effective (D.61) ?

- Déjà établi : La part du retraité se lit en D.613. La part de l'employeur n'a aucun traitement écrit. L'hypothèse C8 (part des cotisations seules constante) reste une hypothèse.
- Ce que la réponse change : D.61 de la CNRPS de 21,5 % en plus ou en moins

**QC13** (priorité 2) Quels régimes hors CNSS, CNRPS et CNAM (mutuelles, assurances de personnes, régimes d'entreprise) entrent dans D.61 et D.62 ? (A23)

- Déjà établi : Les régimes de la CNSS (RSNA, RSA, RTNS, faibles revenus…) sont déjà dans le total CNSS. Hors CNSS, l'INS publie les assurances de personnes (204 à 458 MD) et l'assurance directe d'employeur (680 à 1 692 MD) ; mutuelles, régimes spéciaux et régimes d'entreprise ne sont pas isolables. L'auteur n'en connaît pas d'autre (29/11) : à demander au comptable.
- Ce que la réponse change : Périmètre de l'écart résiduel de 2,4 % sur D.62

**QC15** (priorité 2) Les dépenses du régime général de la CNRPS sont-elles toutes des prestations en espèces ?

- Déjà établi : Le rapport d'activité de la CNRPS ne décompose pas les dépenses du régime général en 2019 (5 489,0 MD) et 2020 (5 849,3 MD). Pour 2014-2018 la série en cache distingue pensions, allocations familiales, remboursements et transferts de cotisations. Les remboursements ne sont pas des prestations en espèces au sens du SCN : la couverture de D.62 à grain fin (97,3 à 97,6 %) peut être légèrement surestimée. L'auteur laisse la question au comptable, sans correction par hypothèse.
- Ce que la réponse change : Couverture de D.62

**QC17** (priorité 3) Comment s'explique l'écart entre les recettes techniques du ministère et les recettes du régime de la CNRPS ?

- Déjà établi : Écart de +138 à +197 MD entre les recettes techniques du ministère et les recettes du régime, non décomposé.
- Ce que la réponse change : Choix de la série de référence

**QC31** (priorité 3) Que recouvre l'écart de 10,5 MD entre la somme des pensions des dix régimes de la CNSS (4 024,1 MD en 2020) et le total de la planche de la CNSS (4 013,6 MD) ?

- Déjà établi : Les 10,4 MD égalent à l'arrondi les pensions des chantiers et des artistes, seule combinaison des dix régimes qui ferme les deux années ; aucune page de la CNSS ne le dit.
- Ce que la réponse change : Précision du total CNSS

## D. Fiscalité

**QC20** (priorité 1) Que contient D.212 au-delà des droits de douane du budget ? (A1)

- Déjà établi : Le surplus de D.212 (213 à 445 MD) n'est pas la redevance de prestations douanières, déjà dans la rubrique « droits de douane ». Prélèvements non trouvés ; test produit par produit proposé.
- Ce que la réponse change : Rattachement de D.212 à ses dispositifs

**QC19** (priorité 2) La TVA des comptes (D.211) est-elle nette des restitutions de crédits, et quel décalage de calendrier ? (A4)

- Déjà établi : Norme : TVA nette des remboursements, enregistrée au fait générateur (MSFP § 5.27 ; SCN § 7.84 et 7.104). L'INS est très probablement net (suit le budget à 0,5 %). L'écart de +255,3 MD en 2022 reste inexpliqué.
- Ce que la réponse change : Part du décalage caisse / droits constatés

**QC21** (priorité 2) Comment les « autres impôts indirects » du budget se répartissent-ils entre D.214, D.29 et D.2 ? (A2)

- Déjà établi : L'écart des « autres impôts indirects » est stable de 2015 à 2021 (−531 à −665), ce qui désigne un classement ; il saute en 2022-2023. La piste de la contribution sociale de solidarité est écartée.
- Ce que la réponse change : Lignes à ajouter

**QC22** (priorité 2) Les impôts courants (D.5) sont-ils en droits constatés ? (A3)

- Déjà établi : Les droits constatés ne sont décrits que dans les éditions en base 1997 ; la base 2015 n'en dit rien.
- Ce que la réponse change : Chiffrage du décalage

## E. Revenus de la propriété, subventions, capital

**QC23** (priorité 2) Pourquoi la redevance de gazoduc du ministère diffère-t-elle du D.45 de l'administration centrale en 2018 et 2022 ?

- Déjà établi : L'INS range la redevance de gazoduc en D.45 de l'administration centrale (p. 15), ce que le MBP6 § 4.32 a) admet. Les valeurs 2018 (624,7) et 2022 (1 572,0) n'ont jamais été révisées ; la cause de l'écart reste à demander.
- Ce que la réponse change : Série D.45 de l'administration centrale

**QC24** (priorité 2) D.45 de l'administration centrale contient-il les « revenus pétroliers » ?

- Déjà établi : Norme : redevances en D.45, dividendes de l'ETAP en D.42, impôt en D.51. Le contenu de la ligne du ministère et sa place chez l'INS sont inconnus.
- Ce que la réponse change : Où les ranger (D.45, D.4 ou ailleurs)

**QC25** (priorité 2) Quel est le D.45 des administrations locales, et comment passer des articles budgétaires au D.45 ?

- Déjà établi : Le saut de 246 (2015) à 84 (2016) est une anomalie à confirmer ; aucune combinaison des candidats de la DGCT ne retrouve 246.
- Ce que la réponse change : D.45 des collectivités locales

**QC26** (priorité 2) La compensation (D.31) couvre 80 à 121 % de l'attendu : est-ce un décalage de calendrier ?

- Déjà établi : Décalage de calendrier en partie seulement : arriérés payés en 2020 (3 150 MD inscrits), subventions non réglées +1 745,7 MD en 2022 (57 % de l'écart), sens contraire en 2023.
- Ce que la réponse change : Rapprochement des subventions

**QC27** (priorité 2) Quelles rubriques du titre II du budget passent en P.51g de l'administration centrale ?

- Déjà établi : Investissements directs : 54 à 69 % de la FBCF de l'administration centrale ; avec les emprunts extérieurs : 68 à 109 %, instable ; aucune combinaison de rubriques du titre II n'est stable. La FBCF de l'administration centrale de l'INS inclut celle des établissements publics administratifs financée par le « financement public ». Les rubriques retenues par l'INS sont à demander ; en attendant, la FBCF reste en périmètre partiel (32 à 39 %).
- Ce que la réponse change : Composantes de la FBCF de l'État

## F. Opérations extérieures

**QC29** (priorité 2) Pourquoi les importations de services dépassent-elles l'attendu (108 à 120 %) ?

- Déjà établi : Le travail à façon n'explique pas l'excès de P.72. Il vient du segment MBP5 puis d'un écart MBP6 de 500 à 1 400 MD (transports, voyages, 714,3 MD de dépenses publiques à l'étranger, services financiers). L'INS compte le travail à façon en brut dans les biens, ce qui contredit sa p. 11.
- Ce que la réponse change : Passage de la balance des paiements à P.72

**QC30** (priorité 3) Pourquoi la rémunération reçue du reste du monde est-elle cinq fois plus faible dans les comptes que dans la balance des paiements ? (A17)

- Déjà établi : Question A17 de `questions-expert-comptabilite-nationale.md`.
- Ce que la réponse change : Poste D.1 reçu

## H. Passage du budget de l'État aux comptes des administrations publiques

**QC34** (priorité 1) Quelle table de conversion l'INS utilise-t-il du budget de l'État vers S1311 : celle de la direction des statistiques du ministère des Finances (DGRE) ou la sienne, et à quel niveau de la nomenclature (partie, article, paragraphe) ?

- Déjà établi : Le FMI indique que la direction des statistiques du ministère des Finances (DGRE) tient une table de conversion ; l'INS n'en publie aucune. Aucune table de passage budget ↔ SCN n'est publiée.
- Ce que la réponse change : Table de passage budget ↔ SCN par opération

**QC37** (priorité 1) Les « interventions » versées aux établissements publics à caractère administratif de S1311 (hôpitaux) sont-elles remplacées par la consommation intermédiaire et la rémunération propres de ces établissements ?

- Déjà établi : Hypothèse de la fiche économiste, non vérifiée.
- Ce que la réponse change : Explication de l'écart P.2

**QC39** (priorité 1) Les versements de l'État à la CNRPS et à la CNSS sont-ils classés en D.73 (entre unités des administrations publiques) ou en D.62, et la contribution employeur en D.121 ?

- Déjà établi : Principe fixé par la norme ; pratique de l'INS inconnue.
- Ce que la réponse change : Cotisations et prestations : double compte ou non

**QC35** (priorité 2) La note technique sur le passage de la caisse aux droits constatés, citée dans les « Comptes de la nation 2005-2009 » (p. 23), est-elle communicable, et vaut-elle encore en base 2015 ?

- Déjà établi : Citée p. 23 des Comptes de la nation 2005-2009 ; communicabilité et validité en base 2015 inconnues.
- Ce que la réponse change : Ajustement caisse → droits constatés

**QC36** (priorité 2) Comment les comptes spéciaux du Trésor, les fonds spéciaux, les fonds de concours et la partie 9 (ressources extérieures affectées) entrent-ils dans l'administration centrale (S1311) ?

- Déjà établi : Non établi dans les publications lues.
- Ce que la réponse change : Périmètre S1311 contre budget de l'État

**QC38** (priorité 2) Si oui, pourquoi D.1 concorde-t-il à 0,5-4 % avec la masse salariale budgétaire, qui ne comprend pas les agents de ces établissements ?

- Déjà établi : Concordance mesurée ; explication non établie.
- Ce que la réponse change : Validité du seul rapprochement qui concorde

**QC40** (priorité 2) Les prêts et participations de la partie 7 et les prêts rétrocédés sont-ils traités en F.4 et F.5, et à quel moment deviennent-ils des transferts en capital (arriérés jugés irrécouvrables) ?

- Déjà établi : Principe fixé par la norme ; pratique de l'INS inconnue.
- Ce que la réponse change : Équipement budgétaire contre FBCF (−17 à −50 %)

**QC41** (priorité 3) Les arriérés de paiement de l'État envers les fournisseurs et les entreprises publiques sont-ils estimés pour passer à des charges en droits constatés ?

- Déjà établi : Non établi.
- Ce que la réponse change : Ajustement caisse → droits constatés

