# Itérations de la reconstruction QA : règle de tenue et points de retour

Statut : 29 novembre 2026. La reconstruction est en itération : on cherche les bonnes sources et les
bonnes méthodes. Rien ne se perd, tout se rembobine.

## Règles

1. **On ajoute, on n'écrase pas.** Un essai abandonné reste dans le registre
   `precis/fr/_dev/qa-essais.csv` avec son résultat et la raison de l'abandon. Une méthode qui en
   remplace une autre la cite (colonne `remplace`).
2. **Chaque essai a un commit.** Le commit est le point de retour : `git revert <commit>` annule
   un essai, `git checkout <étiquette> -- <fichier>` restitue un état.
3. **Un résultat dit sa nature** : mesuré, hypothèse, proxy, majorant. Une hypothèse est étiquetée
   dans la page et dans le registre.
4. **Les séries lues ne sont pas modifiées.** Le registre `postes-comptables.csv` n'est corrigé
   que sur décision de l'auteur ; la sonde diagnostique.
5. **Un essai qui élargit ne remplace pas ce qu'il élargit.** Les bases 1997 et 1983 s'ajoutent à la
   base 2015 ; les variantes D.61 et D.62 s'ajoutent aux sommes d'origine.
6. **Une source écartée est consignée avec sa raison**, pour ne pas la reprendre sans nouvelle
   information (colonne `a_revoir_si`).
7. **Une rupture de nomenclature se consigne, elle ne se raccorde pas.** SCN 1993 / 2008, bases
   INS 1983 / 1997 / 2015, MBP5 / MBP6, présentation budgétaire de l'État, périmètre des caisses :
   avant d'additionner deux séries ou deux années, vérifier que libellé et périmètre sont les mêmes ;
   sinon noter la rupture (`precis/fr/_dev/qa-nomenclatures.csv`, section « Nomenclatures » des notes
   de collecte) et ne pas conclure à travers elle.

## Points de retour (étiquettes git locales, non poussées)

| Étiquette | Contenu | Commit |
|---|---|---|
| `qa-it1-tva` | sonde TVA, premier diagnostic | 4b22d536 |
| `qa-it2-format-long` | résolveur au format long | 63c74f73 |
| `qa-it3-vue-a-l-annee` | vue-comptes lue à l'année de l'attendu | fa6e08d8 |
| `qa-it4-d61-d62` | D.61 et D.62, variantes cotisations seules et hors CNAM | 02dd9feb |
| `qa-it5-toutes-annees` | toutes années, bases 2015, 1997, 1983 | 7fed174e |

Revenir à un point : `git checkout qa-it3-vue-a-l-annee -- scripts/vues.py precis/fr/vue-comptes.qmd`.

## Où lire

- Choix à relire par le comptable national : `docs/notes/qa-choix-pour-le-comptable-national.md`.
- Journal des décisions et constats : `docs/notes/journal-chantier1-qa.md`.
- Essais, un par ligne : `precis/fr/_dev/qa-essais.csv`.
- Calculs : `scripts/qa_reconstruction_*.py`, pages `precis/fr/dev-qa-*.qmd`, chiffres `precis/fr/_dev/qa-*.csv`.
