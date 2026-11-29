# Note de reprise — réorganisation / vues / dogfooding

> Mémoire durable d'une longue session de conception. À lire en premier pour reprendre le
> chantier dans un fil neuf. Le **plan d'action** est dans `docs/notes/plan-tranche-tva.md` ;
> cette note garde le **contexte, le pourquoi, et ce qu'on a écarté** (pour ne pas re-débattre).

## 1. But réel (north star, révisé)

- **Pas** le plus grand nombre de lecteurs maintenant : construire **l'outil dont l'auteur a
  besoin**, en gardant l'**optionalité** future.
- Les « vues » ne sont pas des produits de masse : ce sont des **sondes de dogfooding** —
  des artefacts concrets et **falsifiables** qu'on montre à des experts réels pour récolter
  une **correction**.
- Cible d'architecture : **un précis propre** (mode lecture, par défaut, pour tous y compris
  l'auteur-lecteur) **+ un mode dev/validateur opt-in et masquable** (métadonnées en sidecar :
  QA de reconstruction + renvois openfisca). **Deux modes, pas une matrice.**

## 2. Consommateurs réels (nommés) et ce qu'il faut à chacun

| Consommateur | Besoin | Servi par | Statut |
|---|---|---|---|
| **Toi** (éco + cadre compta-nat + regard citoyen) | comprendre, cadrer, analyser | **l'écriture** : chapitres + annexe + « Dans les comptes » | existe déjà |
| **Toi, comptable national** (pour l'instant) | *les comptes se font-ils ?* | **reconstruction QA** (self-dogfood) | **PRIORITÉ (Chantier 1)** |
| **Nejla, juriste protection sociale** (pas fiscalité) | l'arc des textes d'un dispositif **de protection sociale** | frise/arc juridique sur **une retraite**, pas la TVA | Chantier 2, après conversation |
| **Toi, dev openfisca** | comprendre ce qu'il encode | **renvoi mince** précis↔openfisca, **masqué en lecture** | Chantier 2 |
| praticiens / étudiants | imaginés | — | pas urgent ; optionalité via contenu propre |

**Contrainte openfisca décisive** : openfisca ne doit **jamais apparaître** pour les autres,
ni pour toi hors mode dev. → preuve que les métadonnées doivent vivre en **sidecar masquable**,
jamais en dur dans le texte. openfisca porte déjà les paramètres datés/sourcés (retraites ≥
v0.93) → **ne pas dupliquer**, seulement **relier**.

## 3. Garde-fous (durement acquis — non négociables)

- **Tiré par la demande** : on ne construit que ce qu'un consommateur réel et nommé réclame
  maintenant.
- **Additif / non destructif / réversible** : le précis *lu* reste toujours intact ; les
  artefacts dev sont **jetables**.
- **Sidecar ancré, jamais inline** : parce que tout l'appareil technique doit être **masquable**.
- **Structure la moins expressive** : liste < table < **schéma en étoile (tables + clés)** <
  graphe typé. Défaut = étoile. Une **arête de graphe** seulement pour une relation qu'un
  produit **parcourt** réellement (seul candidat : la **généalogie des textes**). **« Pas
  d'ontologie ouverte. »**
- **Grain = le bloc** (en-bref, mise-en-place, ruptures, état du droit, fiches, longue période,
  « Dans les comptes », « Ce qu'en dit l'économie »), déjà typé par le plan-type des agents.
- **Tranche verticale, en profondeur pas en largeur** : un dispositif de bout en bout, jamais
  tous les dispositifs sur une couche. **Ne pas construire la 2ᵉ tranche avant la réaction
  d'expert sur la 1ʳᵉ.**
- **Sonde falsifiable** : elle affirme des choses rejetables (montants, écarts, dates, textes).
- Le « tout » dont un expert a besoin = le **tout de SA dimension sur UN cas**, pas toutes les
  dimensions.
- **Honnêteté avant esthétique** : une vue de QA qui ment est **pire que rien** — critique,
  car l'axe comptable sert à *ne pas se tromper*.
- **L'avenir se paie en simplicité**, pas en structure pré-bâtie. « Pouvoir le faire à l'avenir »
  est la phrase à **ne pas croire sur parole**.
- **Un seul contrôle CI mérite son pain** : vérifier que les **renvois sidecar résolvent**
  (ancres, ids openfisca) — *l'invisible pourrit*.

## 4. Écarté / hors périmètre (pour ne pas y revenir)

- **Matrice de vues** (lentille × public) → effondrée en **deux modes**.
- **Graphe / ontologie** → au plus une arête (généalogie des textes), demande-gatée.
- **Méta-protocole + fiches + linter + jauge** → rejeté : sur-engineering, méta plus lourd que
  ce qu'il gouverne, risque de procrastination intelligente.
- **Construire pour les praticiens/étudiants imaginés** maintenant.
- **Ledger de reconstruction comme produit de lecture publié** → c'est un **outil de QA interne**.
- **Dupliquer le modèle de paramètres d'openfisca**.

## 5. Faits techniques à retenir

- **Worktrees** : `precis-wt-integration` (branche `integration/option-d`, **le plus à jour**,
  travail non committé : `parties.yml`, `engendrer_plans.py`, `vues.py`, `plan-*.qmd`,
  `vue-comptes.qmd`, `build.sh` tableau `PAGES`, `annexe-comptes-nation.qmd`) ;
  `precis-archi-option-d` ; `precis-wt-rfc`.
- **Sous-jacent existant** : `precis/fr/postes-comptables.csv` (~43 lignes, clé `ancre` ;
  colonnes : poste, compte, code_scn, operation, cote, secteur_verse, secteur_recoit, volume,
  chapitre, ancre, montant_reference, source…).
- **Attendu INS** : `precis/_seriescache/cnat-secteurs.csv` (base 2015, éd. 2021-2025, année **2023**).
- **Correspondance** : `docs/rfc/correspondance-plans.csv` (979 sections, 385 avec code SCN,
  238 « à déterminer ») — dans `precis-wt-rfc`.
- **Secteurs 1er rang disjoints** : `{snf, sf, apu, menages, rdm}` (apu = centrale+locale+secu) ;
  **résidents = sans rdm** pour les soldes nationaux.
- **Cascade soldes 2023 (résidents)** : B.1g 143296 → B.2g/B.3g 74990 → B.5g 145834 →
  B.6g 156421 → B.8g 9911 → B.9 −1254 → B.9f −8875.
- **Couvertures** : cotisations D.61 74 %, impôts revenu D.5 75 %, **TVA D.211 69 %**,
  prestations D.62 64 %, rémunérations D.1 35 %, consommation P.3 1–2 % (trous réels),
  **D.75 536 % ⚠ base différente** (c'est D.75, *pas* la TVA, l'exemple de fausse précision).
- **Deux vocabulaires d'opération à réconcilier** : `tva` (registre) ↔ `D.211` (correspondance).
- **Nomenclature SCN** : lettre = type de flux (P produits, D répartition, B soldes, F financier,
  K) ; chiffres = hiérarchie décimale. **Compte et opération = deux axes orthogonaux.**
- **openfisca-tunisia** porte les retraites depuis **v0.93**.
- **Plan-type des agents** : `.claude/agents/redacteur.md` et `architecte.md`.
- **Annexe déjà améliorée** : section « Lire un compte : emplois, ressources et solde »
  (ancre `#sec-cn-compte`, tableau `#tbl-cn-compte`) dans `annexe-comptes-nation.qmd`.
- **Erreur 429** = limite de débit API due au **contexte énorme** du fil ; repartir d'un fil neuf.

## 6. Plan d'action en cours

Voir `docs/notes/plan-tranche-tva.md`. En bref, **deux chantiers priorisés** :
- **Chantier 1 (toi, maintenant)** : TVA, *« les comptes se font-ils ? »* — reconstruction
  honnête + vue ledger/cascade. Cas propre, teste la **méthode**. Ni Nejla ni openfisca.
- **Chantier 2 (ensuite)** : une **retraite** — reconstruction (toi) + arc juridique (Nejla,
  son domaine) + renvoi openfisca. **Commencer par parler à Nejla.**

## 7. Décisions (auteur) et questions restantes

**Tranché** (voir aussi `plan-tranche-tva.md`) :
- Worktree : `precis-wt-integration` (A1).
- TVA = **D.211 cœur** seul (B2) ; attendu = `cnat-secteurs.csv` **2023 résidents** (B3).
- Registre TVA : complétude **inconnue** (B4) → compléter au besoin depuis compta nat / LF /
  JORT, mais **diagnostiquer d'abord**.
- Critère : **tolérance très faible, les comptes doivent se boucler** (C5).
- 69 % : **viser ~100 %** (retrouver les lignes, même de simples lignes compta-nat) ; si
  impossible, **documenter** le résidu — diagnostic **lisible** pour experts (C6).
- Principe directeur confirmé : chaque part d'écart est **classée** (ligne manquante
  retrouvable *vs* différence irréductible de base/périmètre) ; cette classification **est** le
  diagnostic.

**Tranché (suite)** : vue = **page `.qmd` mode dev hors menu** (Q7) ; contenu = tableau
*attendu | reconstruit | écart | nature*, cascade plus tard (Q8) ; masquage simple, page non
reliée au menu (Q9) ; Chantier 2 = **une retraite**, **finir 1 avant 2** (Q10).

**→ Toutes les décisions sont tranchées. Prêt à démarrer Chantier 1** (voir « Premiers pas »
dans `plan-tranche-tva.md`).
