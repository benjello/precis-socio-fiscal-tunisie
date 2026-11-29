# Triage des questions QC1-QC31 : l'auteur ou le comptable national

Statut : 29 novembre 2026. Complète `docs/notes/qa-questions-comptable-national.md` (numéros identiques).
Critère : l'auteur peut répondre par une convention du SCN, une décision de méthode ou la lecture d'une
page ; le comptable national (ou l'INS) répond sur la pratique interne de la publication. Ordre : du plus
facile au plus difficile dans chaque colonne. « Réponse attendue » dit la forme de la réponse.

## 1. À l'auteur, d'abord (convention ou décision, une réponse de quelques mots)

| Ordre | N° | Question abrégée | Réponse attendue | Pourquoi l'auteur peut |
|---|---|---|---|---|
| 1 | QC1 | L'attendu d'une opération = somme des secteurs de premier rang, côté dominant ? | oui / non | convention de lecture des comptes de secteurs |
| 2 | QC4 | Les années provisoires entrent-elles dans le verdict ? | seulement les années définitives / toutes | décision de méthode ; l'agent a mesuré les révisions (12,9 % au plus) |
| 3 | QC6 | Raccorder les bases 1983, 1997 et 2015 ? | non (défaut actuel) / oui avec coefficient | décision de méthode |
| 4 | QC16 | Les pénalités des produits techniques de la CNSS (environ 20 MD en 2017) entrent-elles en D.61 ? | oui / non | convention SCN (pénalités ≠ cotisations) |
| 5 | QC18 | L'assistance sociale en espèces de l'État est-elle en D.62 ? | oui (D.623) / non | convention SCN : assistance sociale en espèces rangée en D.62 |
| 6 | QC14 | Les actions sociales et sanitaires de la CNSS entrent-elles en D.62 ? | oui / non (services en nature, D.632) | convention SCN espèces / nature |
| 7 | QC2 | `sous_ligne` 1 = ligne d'opération ou « dont » ? | ligne d'opération / « dont » | lisible sur la page d'un tableau de l'INS : (opération, secteur, côté) n'a jamais les deux lignes |
| 8 | QC9 | Le libellé « Compte de production » sur l'opération de titres (F.5) est-il une erreur de lecture ? | oui / non | vérification dans le PDF, base 2015, une ligne |
| 9 | QC10 | D.632 a-t-il le même contenu en SCN 1993 et en SCN 2008 ? | oui / non, avec le paragraphe | lisible dans les deux manuels |
| 10 | QC3 | La « Correction SIFIM » s'ajoute-t-elle aux intérêts D.41 ? | oui / non | convention SCN sur les SIFIM et lecture de la page |
| 11 | QC28 | Pour D.41, quels composants ajouter au reconstruit (banques, ménages, sociétés non financières) ? | liste de sources à chercher | décision de périmètre ; je cherche ensuite |
| 12 | QC15 | Les dépenses du régime général de la CNRPS sont-elles toutes des prestations en espèces ? | oui / part à retrancher | décomposition lisible dans le rapport d'activité (pensions, allocations, remboursements) |

## 2. À l'auteur, avec une lecture à faire (moyen)

| Ordre | N° | Question abrégée | À lire |
|---|---|---|---|
| 13 | QC8 | Un libellé changé cache-t-il un changement de contenu ? | `precis/fr/_dev/qa-nomenclatures.csv` : 43 couples, dont 11 en base 2015 |
| 14 | QC12 | La péréquation de la CNRPS est-elle une cotisation effective (D.61) ? | art. 37 de la loi n° 85-12 et le rapport d'activité ; la réponse déplace D.61 de la CNRPS de 21,5 % |
| 15 | QC24 | Les revenus pétroliers : D.45, D.42 ou autre ? | classeur du ministère (150,0 en 2015, 609,5 en 2017, 922,0 en 2022) |
| 16 | QC27 | Quelles rubriques du titre II passent en FBCF de l'administration centrale ? | classeur du ministère, composantes déjà relevées par l'agent |

## 3. Au comptable national (pratique de l'INS)

| Ordre | N° | Question abrégée | Pourquoi lui |
|---|---|---|---|
| 17 | QC20 | Que contient D.212 au-delà des droits de douane du budget ? | rattachement de recettes budgétaires à D.212 |
| 18 | QC19 | La TVA des comptes est-elle nette des restitutions, et quel décalage ? | pratique d'enregistrement |
| 19 | QC22 | Les impôts courants sont-ils en droits constatés ? | pratique d'enregistrement |
| 20 | QC21 | Répartition des « autres impôts indirects » entre D.214, D.29 et D.2 | nomenclature de passage |
| 21 | QC29 | Pourquoi les importations de services dépassent-elles l'attendu (108 à 120 %) ? | passage de la balance des paiements à P.72 |
| 22 | QC23 | Pourquoi la redevance de gazoduc diffère-t-elle du D.45 central en 2018 et 2022 ? | source de l'INS |
| 23 | QC26 | La compensation couvre 80 à 121 % de D.31 : décalage de calendrier ? | pratique d'enregistrement |
| 24 | QC13 | Quels régimes hors CNSS, CNRPS et CNAM entrent dans D.61 et D.62 ? | périmètre des assureurs et mutuelles |
| 25 | QC17 | Écart entre recettes techniques du ministère et recettes du régime de la CNRPS (+138 à +197 MD) | source des deux séries |
| 26 | QC31 | Que recouvrent les 10,5 MD d'écart entre les dix régimes de la CNSS et le total de la planche ? | source CNSS |
| 27 | QC11 | Méthode de l'INS pour les cotisations imputées et leur répartition par secteur | méthode interne |
| 28 | QC25 | D.45 des administrations locales : saut de 246 (2015) à 84 (2016) et passage des articles | anomalie à confirmer à l'INS |
| 29 | QC5 | Source de la révision de S1314 en 2022-2023 | information de l'INS |
| 30 | QC7 | L'INS a-t-il publié les comptes des secteurs 2016-2018 en base 1997 ? | information de l'INS |
| 31 | QC30 | Rémunération reçue du reste du monde cinq fois plus faible que dans la balance des paiements (A17) | cahier de l'expert |

## 4. Ordre de travail proposé

1. Les 12 questions de la colonne 1 : une demi-heure à l'auteur, réponses de quelques mots. Elles débloquent
   QC1, QC2 (attendus D.41, P.61, P.62), QC14, QC15, QC18 (périmètre de D.62), QC4 et QC6 (méthode).
2. Les 4 questions de la colonne 2, avec les pièces déjà rassemblées.
3. Les 15 restantes : envoi groupé au comptable, par thème (impôts, cotisations, revenus de la propriété, extérieur).
