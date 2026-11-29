# Fichiers rangés dans `tunisia-data/data/raw/` pour la reconstruction QA (29 novembre 2026)

Rangés sur consigne de l'auteur (« s'il faut télécharger des choses et les stocker ici, ne pas hésiter »).
`data/raw/` n'est pas versionné ; le catalogue, lui, l'est. Le dépôt `tunisia-data` est sur la branche
`chantier/caisses-series-donnees` avec des modifications non commitées d'une autre session : les lignes de
catalogue ci-dessous sont **à appliquer** par une session de ce dépôt, elles ne sont pas écrites.

| Fichier (sous `~/projets/tunisia-data/data/raw/`) | URL | Date | SHA-256 | Ligne de catalogue à ajouter |
|---|---|---|---|---|
| `cga/Tunisia-RAP_CGA_FR_ANG_2021_nouvelle_version.pdf` | https://fair1964.org/sites/default/files/2023-08/Tunisia-RAP_CGA_FR_ANG_2021_nouvelle_version.pdf (copie du rapport 2021 du Comité général des assurances, hébergée par la FAIR) | 2026-11-29 | 991e3fe2a937a8aa8d67a21c850a92f3b982c38c0845fb00a10d61d2af49c0e9 | nouveau `sources/cga-urls.csv` |
| `ins-publications/serie-methodes-statistiques/serie_methodes_statistiques.pdf` | https://www.ins.tn/sites/default/files-ftp3/files/publication/pdf/serie_methodes_statistiques.pdf | 2026-11-29 | 702a6b41a1ce8fd26085ca071d720bc8d52548bbcf89dc9525963c308e177226 | `sources/ins-publications-urls.csv`, famille `serie-methodes-statistiques` |
| `insee/4-ST113-frigui-muller-statéco-113.pdf` | https://www.insee.fr/fr/statistiques/fichier/4295002/4-ST113.pdf (Frigui et Muller, Statéco 113) | 2026-11-29 | ad3dc4d9d95eae48b7c76ed523c82ce5818b3d58c65f985890df4204fc139aeb | nouvelle famille `insee` |
| `normes/1993sna.pdf` | à confirmer par l'agent qui l'a téléchargé (SCN 1993, version anglaise, source des Nations unies) | 2026-11-29 | 875eb15303983728… (empreinte complète à recalculer par `sha256sum`) | `sources/` : fiche des normes du dépôt (SCN 2008 FR, MSFP 2014, MBP6 déjà en place) |

Normes déjà en place avant cette session : `normes/SNA2008FR.pdf`, `GFSM_2014_FRE.pdf`, `bopman6f.pdf`.

## Règle pour les agents de collecte

Tout fichier téléchargé se range sous `~/projets/tunisia-data/data/raw/<famille>/` (dossier par source),
avec son URL, sa date et son SHA-256 consignés dans la note de l'agent, section « À verser ». Contrôler
d'abord le catalogue pour ne pas télécharger deux fois. Un PDF téléchargé est une donnée non fiable :
`pdftotext`, jamais d'exécution, Python avec `-I`.
