# Diagnostic budgétaire : que peut-on reconstruire aujourd'hui ?

Note du 29 novembre 2026. Instruit le point « Vue budget » du backlog. Lecture des séries du cache, aucune
donnée nouvelle, aucune modification des chapitres. Base budgétaire (caisse), distincte de la base des comptes
de la nation.

## 1. Ce qui est en cache (`precis/_seriescache/`)

| Série | Contenu | Années |
|---|---|---|
| `budget-recettes-totales` | recettes fiscales, non fiscales, dons extérieurs, privatisation, total | 1986-2025 |
| `budget-desagregation-nature` / `budget-vote-realise` | dépenses hors dette : rémunérations, moyens, interventions, équipement, prêts | 1986-2025 (rémunérations dès 1990, moyens et interventions dès 1996) |
| `budget-service-dette` | service de la dette, principal, intérêts | 1986-2025 |
| `budget-solde-dette` | déficit, déficit en % du PIB, pression fiscale, dette | 1986-2025 |
| `budget-missions-vote` | PLF et LF par mission | 2021-2025 |
| `budget-missions-execute` | payé par mission (rapports annuels de performance) | 2016-2023, 140 lignes |
| `budget-chapitres-paye` | payé et voté par chapitre | 2008-2014 |
| `bct-ra-recettes-ordinaires` | recettes ordinaires par poste (rapports annuels BCT) | 1960-1984 |
| `jort-lf-budget-ordinaire` | budget ordinaire voté par les lois de finances | 1959-1986 |
| `budget-comptanat-apu` | agrégats comptabilité nationale des APU | 2012-2024 |

## 2. Test de bouclage du solde

Identité testée : `recettes totales − dons − privatisation − dépenses hors dette − intérêts = déficit`.

- Écart nul (arrondi) sur **1986-2011** et **2023-2025** : 29 années sur 40.
- Écart non nul sur **2012-2022** : 194, 479, 96, 70, 130, 145, 137, 300, 50, 50, 45 MD (2012 à 2022).
  Les dons et la privatisation ne l'expliquent pas dans ces années ; il faut chercher une autre ligne
  (autres recettes de trésorerie, définition du déficit après 2011, ou ligne de dépense hors du total).
  Cause non établie : hypothèse, non vérifiée.

## 3. Ce qui manque pour une vue « budget » comme la vue par les comptes

1. **Recettes par nature fine** (impôt par impôt) : la série BCT s'arrête en 1984 ; après 1984 le cache n'a que
   fiscal / non fiscal. Les lois de règlement et les rapports de la Cour des comptes sont des pistes (à chercher
   d'abord dans l'entrepôt `tunisia-data`).
2. **Dépenses par mission** : 2016-2023 seulement, et 2021-2025 pour le voté ; avant 2008, rien. Ruptures de
   nomenclature à documenter (chapitres jusqu'en 2014, missions ensuite).
3. **Rattachement section du précis → ligne budgétaire** : n'existe pas comme registre. Le registre des postes
   comptables (`postes-comptables.csv`) porte la comptabilité nationale, pas la nomenclature de la loi de finances.
4. **Attendu à comparer** : lois de règlement par exercice (recettes et dépenses exécutées) ; une seule source par
   année pour éviter de mélanger prévu, voté et réalisé.
5. **Raccord caisse / comptabilité nationale** : `budget-comptanat-apu` (2012-2024) est la seule passerelle ; le
   périmètre (État, APU) diffère. À traiter comme un axe distinct (journal du chantier 1, D4).

## 4. Proposition de cadrage (à valider)

Réutiliser le moteur existant (`vues.py`, `qa_reconstruction_couverture.py`) avec :

- un registre `postes-budgetaires.csv` (ligne de nomenclature, nature, section du précis, série, facteur) ;
- un attendu par exercice (lois de règlement), avec le statut de l'exercice (voté, exécuté) ;
- une première livraison **limitée au bouclage du solde** (section 2) : déjà possible, un seul test à ajouter à
  `qa_tout.py --verifier` ; les écarts 2012-2022 deviennent la première question budgétaire à instruire.

## 5. Décisions pour l'auteur

- Lancer ou non la première livraison (bouclage du solde, quelques heures de travail).
- Chercher en priorité la cause de l'écart 2012-2022 (recherche dans l'entrepôt avant tout web).
- La vue « budget » reste « à plus tard » dans le backlog tant que le chantier 1 n'est pas clos.
