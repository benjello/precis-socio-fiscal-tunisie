# Reconstruction QA : sources manquantes à collecter

Statut : 29 novembre 2026. Liste tenue par la sonde (`scripts/qa_tout.py`, `precis/fr/_dev/qa-essais.csv`).
Chaque ligne dit ce qui manque, pourquoi cela compte et où chercher d'abord. **Avant toute collecte
web : interroger le catalogue de `tunisia-data` (`sources/`, `data/raw/`, `*-catalog.csv`) et
`jort_cache.db`** (AGENTS.md). Colonne « état » à tenir par le collecteur : à faire, trouvé (clé et
chemin), introuvable (recherches faites, `docs/procedures/affirmer-une-absence.md`).

| N° | Manque | Pourquoi | Où chercher d'abord | Priorité | État |
|---|---|---|---|---|---|
| S1 | **CNRPS : cotisations seules et prestations seules, 2021-2023** (rapports d'activité, états financiers) | D.61 : l'hypothèse de part constante de 2020 (C8) remplacée par des mesures | `cnrps-regime-general-finances` (2014-2020 déjà lu), rapports CNRPS, `tunisia-data/data/raw/caisses` | 1 | introuvable 2021-2023 (recherches citées ; seules les recettes techniques MinFin sans ventilation), `docs/notes/qa-collecte-caisses-2026-11-29.md` § S1 |
| S2 | **CNSS : cotisations seules et prestations seules par régime, 2019-2023** (rapport annuel, chiffres clés) | D.61 et D.62 : sortir des « recettes techniques » et des « charges hors personnel » | `cnss-cotisations`, `cnss-pensions-versees`, `cnss-produits-charges-techniques` (jusqu'en 2020) | 1 | partiel : prestations par régime 2019-2020, charges techniques par branche 2018-2020, total 2021 dérivé ; cotisations par régime 2019-2023 et prestations 2022-2023 introuvables, `docs/notes/qa-collecte-caisses-2026-11-29.md` § S2 |
| S3 | **CNAM : indemnités journalières et prestations en espèces, 2016-2023** | frontière D.62 / D.632 (A24) | `cnam-comptes-2016-2021`, rapports CNAM | 2 | partiel : indemnités de maladie et de couches 2008-2021 trouvées ; AT-MP en espèces et 2022-2023 non trouvés, `docs/notes/qa-collecte-caisses-2026-11-29.md` § S3 |
| S4 | **Assistance sociale en espèces de l'État** (PNAFN, programmes sociaux, allocations, 2015-2023) | bloc de D.62 absent du reconstruit | lois de règlement, budget de l'État par nature, `annexe-budget-desagregation` | 2 | partiel : crédits affectés Amen social 2021-2023 déjà en cache (`mas-amen-social-2023-credits-bruts`), 2015-2020 à faire, `docs/notes/qa-collecte-caisses-2026-11-29.md` § S4 |
| S5 | **Autres régimes et assurances** (cotisations et prestations : régimes spéciaux, mutuelles, assurances de personnes ; hors CNSS, CNRPS, CNAM. Correction 29/11 : « RNSA » était une faute de frappe pour RSNA, régime de la CNSS déjà compté ; « CRCD » est sans source, à retirer si l'auteur ne le reconnaît pas) | bloc de D.61 et D.62 absent | annuaires et rapports du CGA (comité général des assurances), ministère des Affaires sociales | 2 | partiel : régimes d'assurance sociale (204 à 458 MD) et directs d'employeur (680 à 1 692 MD) publiés par l'INS 2015-2023 ; mutuelles, régimes spéciaux et caisses complémentaires non isolables ; « CRCD » et « RNSA » introuvables, sens à préciser (`qa-collecte-autres-regimes-2026-11-29.md`) |
| S6 | **Cotisations imputées des employeurs publics** (méthode INS) | bloc de D.61 | notes méthodologiques INS, comptes nationaux base 2015 | 2 | partiel : cotisations effectives et imputées publiées par l'INS 2015-2023 (`qa-attendu-decompose.csv`) ; ventilation par secteur estimée par identité ; méthode de l'INS non trouvée (`qa-collecte-autres-regimes-2026-11-29.md`) |
| S7 | **Loyers (D.45), subventions (D.31)** : séries annuelles chiffrées compatibles avec l'attendu | opérations sans année reconstruite | recettes non fiscales (redevance gaz), comptes de la compensation | 3 | trouvé sauf D.45 local, ambigu ; redevance gazoduc et compensation lisibles mais résolveur à adapter (`qa-collecte-sources-diverses-2026-11-29.md`) |
| S8 | **Exportations et importations de biens et de services en MD, séries longues** pour les années avant 2015 | opérations extérieures non reconstruites faute d'attendu côté dominant | BCT, balance des paiements (`bct-bdp-postes-s2`) | 3 | trouvé 1994-2024 (P.71 2022 : 79 892,8 MD, MBP6, valeur nouvelle) ; partiel avant 1994 (branche 1965-1977 en milliers de dinars) (`qa-collecte-sources-diverses-2026-11-29.md`) |
| S9 | **Éditions antérieures des comptes de la nation** (révisions des années provisoires) | A26 : mesurer l'effet des révisions sur TVA, D.5, D.61 | INS, `tunisia-data/data/raw/ins-comptes-nationaux` | 3 | partiel : 18 éditions sur 19, révisions mesurées à base égale ; éditions 1997 de 2014-2018 à 2016-2020 inexistantes en PDF ; 2003-2007 non lue (`qa-collecte-editions-anterieures-2026-11-29.md`) |
| S10 | **Compte des administrations locales et des entreprises publiques pour D.41, P.51g, D.1** | périmètres partiels (intérêts 35 %, FBCF 33 %, rémunérations 38 %) | `finances-locales-communes-agregats`, rapports sur les entreprises publiques | 3 | partiel : gain de quelques points au plus ; le filtre `sous_ligne` de la sonde était en cause (corrigé, E19) ; composantes de la FBCF à ne pas additionner (`qa-collecte-sources-diverses-2026-11-29.md`) |

## Règles pour le collecteur

- Sources tunisiennes d'abord (INS, BCT, ministère des Finances, caisses) ; UNdata, FMI, Banque
  mondiale ne servent qu'au contrôle ou à combler un manque nommé.
- Aucune valeur, date ni URL sans source vérifiée ; page et tableau cités (« p. 34 », jamais « du PDF »).
- Ne modifie ni `postes-comptables.csv` ni une série du cache : tu déposes la note de collecte
  (`docs/notes/qa-collecte-<sujet>-2026-11-29.md`) et mets à jour la colonne « état » ci-dessus.
- Un résultat négatif se consigne avec les recherches faites ; il n'est jamais écrit « n'existe pas ».
