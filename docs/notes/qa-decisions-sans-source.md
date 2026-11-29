# Décisions et choix sans source

État au 29 novembre 2026. Registre des choix de la reconstruction des comptes de la nation dont aucune source publiée (norme, publication INS, ministère ou caisse) ne soutient la décision. Origine : `docs/notes/qa-choix-sources.md`, section « À corriger ou à justifier ». Les compléments de recherche (`qa-choix-sources-complement-a.md`, `-b.md`, `-c.md`) sont en cours ; ce registre est mis à jour à leur retour, une ligne n'est retirée que lorsqu'une source relue la soutient.

| N° | Décision | Ce qui la soutient aujourd'hui | Manque | Complément en cours |
|---|---|---|---|---|
| C3 | Résidents seulement pour les soldes, reste du monde inclus pour les opérations extérieures | SCN 2008 § 4.13 définit la résidence ; rien sur les soldes | Passage du SCN sur les soldes nationaux, ou statut de convention du projet | a |
| C7 | D.61 : somme des recettes techniques CNSS, CNRPS, CNAM | Rapport du ministère sur les entreprises publiques (LF 2024 et 2025) | Norme ; nature des recettes techniques (transferts hors D.61 possibles) | b |
| C8 | CNRPS cotisations seules : part de 78,5 % de 2020 reprise pour 2021-2023 | Part mesurée en 2019-2020 (`qa-d61.csv`) | Source pour 2021-2023 ; la CNRPS ne publie rien après 2020 | b |
| C9 | D.62 : proxy = charges d'exploitation moins charges de personnel, sans la CNAM | SCN 2008 § 8.104 (exclusion des remboursements de soins) | Source de la règle du proxy | a |
| C10 | Cotisations imputées, régimes hors CNSS-CNRPS-CNAM et assistance sociale en espèces absents du reconstruit | Constat d'absence de série | Seconde recherche ; ordre de grandeur | a, b |
| C11 | Lignes non résolues exclues, non devinées | `qa-couverture-lignes.csv` | Aucune norme ne dit d'exclure ; DQAF 3.3.1 ii demande d'imputer les observations manquantes des enquêtes (complément c) | c, fait |
| C13 | Passage par les trois bases de l'INS, sans raccord | Années des éditions (`qa-annees.csv`) | Confirmation par les pages de méthodologie de l'INS | b |
| C20 | Comparaison par secteur et côté (payeur, bénéficiaire) | `qa-secteurs.csv`, pages de secteurs INS 2021-2025 | Note méthodologique de l'INS sur la lecture des emplois et ressources | b |
| C21, C22 | Comparaison de bases limitée aux années définitives ; pas de raccord entre 1997 et 2015 | SCN 2008 § 18.11 (ajuster toute la série) ; annuaires de l'ONU | Aucune norme ne fixe de seuil de stabilité d'un rapport. Complément c : C22 s'écarte du SCN 2008 § 18.11, du DQAF 4.2.2, d'Eurostat chap. 5 et de l'AEG 2019, qui demandent de rétropoler toute la série et de documenter les ruptures ; C21 concorde avec l'INSEE (année de raccrochage définitive) ; l'ONU 2018 § 2.17 déconseille le raccord par coefficient | c, fait |
| QC27 | Rubriques du titre II passées en P.51g de l'administration centrale | Mesure : FBCF 32 à 39 % de l'attendu | Rubriques retenues par l'INS inconnues | b |
| C16, QC15 | Dépenses du régime général de la CNRPS comptées comme prestations en espèces (97,3 à 97,6 %) | SCN 2008 § 8.103 | Le périmètre peut inclure des remboursements (§ 8.104) ; couverture peut-être surestimée | — |
| C17 | Écart de 10,5 MD entre la somme des dix régimes et le total CNSS | Somme relue | Origine de l'écart | b |

Règle : toute nouvelle décision s'ajoute ici tant qu'elle n'a pas de source relue.
