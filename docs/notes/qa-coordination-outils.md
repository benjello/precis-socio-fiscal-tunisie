# Reconstruction QA : qui fait quoi, et comment économiser

Statut : 29 novembre 2026. Vaut pour tout outil (Claude Code, pi, herdr, opencode). Complète
`docs/conventions/economiser.md` et `docs/notes/qa-iterations.md`.

## 1. Un appel, pas une lecture

| Besoin | Commande | Sortie |
|---|---|---|
| Relancer toutes les sondes et lire l'état | `uv run python scripts/qa_tout.py` | huit lignes ; `precis/fr/_dev/qa-bilan.md` |
| Lire l'état sans relancer | `uv run python scripts/qa_tout.py --bilan` | huit lignes |
| Contrôler que rien n'est cassé | `uv run python scripts/qa_tout.py --verifier` | code 0, ou la liste des violations |
| Tests des garde-fous | `uv run pytest -q tests/test_qa_reconstruction.py` | six tests |

Lire une page `dev-qa-*.qmd` ou un CSV complet n'est utile que pour diagnostiquer une ligne précise.

## 2. Répartition des tâches

| Tâche | Qui | Pourquoi |
|---|---|---|
| Relancer, régénérer, rendre, contrôler | un script (aucun agent) | mécanique, résultat vérifiable par code de sortie |
| Rattacher les opérations aux volumes, juger un écart, choisir une méthode | rôle `comptable-national` (niveau raisonnement) | jugement ; consigne dans `docs/agents/comptable-national.md` |
| Lire un rapport d'activité de caisse pour une série | rôle `documentaliste` | collecte sourcée ; interroger d'abord `tunisia-data` et `jort_cache.db` |
| Corriger `postes-comptables.csv` | l'auteur décide, l'agent applique | le registre est relu par l'auteur |
| Renvoi vers openfisca | `modeliste` | hors chantier 1 |
| Tenir le backlog | `archiviste-backlog` | un seul écrivain du backlog |

Un seul fil de travail par défaut, pas de sous-agents en parallèle sans demande (AGENTS.md).

## 3. Ce qui existe déjà et qu'on ne double pas

| Existant | Rôle | Rapport avec la sonde |
|---|---|---|
| `scripts/reconstruire_comptes.py` | compte des administrations publiques reconstruit, toutes bases | même attendu et même reconstruit sur la TVA : écart 0,00 MD de 2015 à 2023 (contrôle `--verifier`) |
| `scripts/expliquer_residus.py` | teste les explications d'un résidu (périmètre, moment, classement, source) | prend la suite d'un écart que la sonde a repéré |
| `scripts/reconstruire_secteurs.py` | domiciles des autres secteurs | lecture de cases, sans comparaison de montants |
| `docs/notes/plan-par-operations.md` | plan cible par opération | la sonde dit quelles opérations sont reconstruites |
| `docs/notes/questions-expert-comptabilite-nationale.md`, `questions-mahdi.md` | questions ouvertes | y verser les 5 questions de `qa-choix-pour-le-comptable-national.md` |
| `tunisia_data.cnat`, `uv run cnat …` | porte d'entrée des comptes dans l'entrepôt | la sonde lit encore le cache `precis/_seriescache` ; à rapprocher |

La sonde apporte ce que ces scripts ne font pas : toutes les opérations, toutes les années de
chaque base, un classement automatique des sources (bouclée, stable, instable, anomalie) et le
registre des essais.

## 4. Robustesse

- `--verifier` contrôle : pas de lignes en double dans `qa-annees.csv`, pas de cellule complète
  sans couverture, recoupement de la TVA avec `reconstruire_comptes` à 0,2 MD, identifiants du
  registre des essais uniques, chaque commit cité existe, chaque `remplace` pointe un essai existant.
- Le résolveur de séries ne devine pas : un préfixe ambigu, un sélecteur `|`, une colonne absente ou
  une série absente donnent « non résolu », jamais une valeur.
- Une couverture n'est interprétée que si toutes les lignes résolubles de l'opération existent
  l'année comparée.
- Une hypothèse est étiquetée là où elle sert (D.61, 2021-2023).
- Incident noté : un contresens sur la colonne `rapport` (INS ÷ postes) a donné un écart de 4,9
  points entre deux pipelines qui concordent en réalité. Le contrôle compare maintenant les montants,
  pas des ratios.

## 5. À faire pour consolider

1. Brancher `qa_tout.py --verifier` dans `scripts/verifier.sh` (après décision de l'auteur : touche
   un fichier commun).
2. Lire les séries par `tunisia_data.cnat` plutôt que par le cache.
3. Verser les cinq questions au comptable dans `questions-expert-comptabilite-nationale.md`.
