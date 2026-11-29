# Plan — deux sondes priorisées (reconstruction comptable, puis arc juridique)

> Statut : plan, non engagé. Deux faits réordonnent tout :
> (1) le « comptable national », c'est **toi, maintenant** → 1ʳᵉ question = *les comptes se
> font-ils ?*, sans attendre personne ;
> (2) **Nejla est juriste protection sociale**, pas fiscalité → son axe juridique ne peut pas
> porter sur la TVA ; il doit porter sur un dispositif de protection sociale.

## Garde-fous (non négociables)

- **Vertical** (un cas, toutes ses couches), jamais horizontal : pas de dispositif suivant
  avant la réaction sur le courant.
- Vue **rugueuse, jetable, masquable** ; le précis *lu* reste intact.
- **Falsifiable** : la vue affiche des affirmations rejetables (montants, écarts, dates, textes).
- Métadonnées en **sidecar ancré**, jamais en dur (pour rester masquables).
- **Honnêteté avant esthétique** : une vue de QA qui ment est pire que rien.

---

## Décisions tranchées (auteur)

- **Worktree** : on continue dans `precis-wt-integration` (A1).
- **Périmètre** : TVA = **D.211 cœur** seul (B2).
- **Attendu** : `cnat-secteurs.csv`, **2023**, **résidents** (B3).
- **Registre TVA complet ?** inconnu (B4) → le diagnostic le dira ; compléter au besoin depuis
  **compta nat / lois de finances / JORT**, mais **diagnostiquer d'abord, chasser ensuite**.
- **Critère** (C5) : **tolérance très faible, les comptes doivent se boucler**.
- **Hypothèse 69 %** (C6) : viser ~100 % (retrouver les lignes manquantes, **même de simples
  lignes compta-nat**) ; là où c'est **impossible**, **bien documenter** le résidu — le
  diagnostic sera transmis à des experts, donc **lisible**.
- **Vue** (Q7) : **page `.qmd` dédiée en mode dev**, hors flux de lecture.
- **Contenu minimal** (Q8) : tableau **attendu | reconstruit | écart | nature de l'écart** ;
  cascade plus tard.
- **Masquage** (Q9) : page dev **non reliée au menu de lecture** (masquage propre au Chantier 2).
- **Chantier 2** (Q10) : **une retraite** ; **finir Chantier 1 avant** d'ouvrir le 2.

→ **Toutes les décisions sont tranchées. Prêt à démarrer Chantier 1.**

---

## Chantier 1 — TVA : « est-ce que les comptes se font ? » (toi, maintenant) · PRIORITÉ

But étroit : tester la **faisabilité** de la reconstruction sur le **cas le plus propre** (D.211).

- **Données** : attendu INS (D.211, 2023, résidents) / reconstruit (**mesuré chez nous**) /
  écart, **périmètres explicites**, ancres vérifiées.
- **Objectif de bouclage** : écart ramené à **~0** (tolérance très faible). Chaque part d'écart
  doit être **classée** — soit **ligne manquante retrouvable** (à sourcer : compta nat / LF /
  JORT), soit **différence irréductible de base/périmètre** (à **documenter**, pas à forcer).
  **Cette classification EST le diagnostic.**
- **Vue** : tableau **attendu | reconstruit | écart | nature de l'écart** — le **diagnostic
  lisible** destiné aux experts. (Cascade en option, plus tard.)
- **Pas** de Nejla, **pas** d'openfisca ici. Une seule question : *la méthode tient-elle ?*
- **Verdict** : TVA boucle → machinerie bonne. TVA ne boucle pas mais l'écart est **classé et
  documenté** → déjà un livrable transmissible à un expert. Écart ni bouclé ni explicable →
  problème de méthode/données, su **avant** d'investir ailleurs.
- **Garde-fou de périmètre** : diagnostiquer (mesurer + classer l'écart avec le registre
  existant) **avant** d'ouvrir une chasse aux lignes dans le JORT — borner l'effort à la taille
  réelle du trou.

> Garde-fou : TVA prouve la **méthode**, pas qu'elle marche sur les comptes plus sales de la
> protection sociale (cotisations D.61 ~74 %, prestations D.62 ~64 %). **Ne pas surconclure.**

## Chantier 2 — un dispositif de protection sociale (toi + Nejla + toi-dev) · ENSUITE

De préférence une **retraite** (CNRPS/CNSS) : les trois casquettes convergent sur un seul cas —

- **toi, comptable** : reconstruction cotisations/prestations = cas **dur**, le vrai test de la
  méthode ;
- **Nejla, juriste PS** : l'**arc des textes** du dispositif — son domaine, elle peut réagir ;
- **toi, dev** : openfisca **modélise les retraites** (≥ 0.93) → le **renvoi mince**
  précis↔openfisca a enfin un vrai cas.

Commencer par **une conversation avec Nejla** pour qu'elle choisisse le dispositif qu'elle juge
le mieux. La vue juridique = frise/arc des textes, rugueuse, en mode dev.

---

## Premiers pas — Chantier 1 (pour le fil neuf)

Dans `precis-wt-integration` :
1. Lire `precis/fr/postes-comptables.csv` → isoler les lignes **TVA** (operation `tva` /
   `code_scn` D.211).
2. Lire `precis/_seriescache/cnat-secteurs.csv` → valeur **attendue** D.211, **2023, résidents**.
3. Calculer **reconstruit** = somme des lignes TVA du registre ; **écart** = attendu − reconstruit.
4. **Classer** l'écart : part « ligne manquante retrouvable » vs part « différence irréductible
   de base/périmètre ». (Diagnostiquer **avant** de chasser dans le JORT.)
5. Écrire la **page dev `.qmd`** (hors menu de lecture) : tableau *attendu | reconstruit |
   écart | nature*. Rugueux, masquable.
6. **Verdict** : boucle / documenté / ni l'un ni l'autre.

> Garde-fou de départ : rester **additif** et **isolé** du gros travail non committé déjà
> présent dans ce worktree (comparaison des 3 plans, `vues.py`, etc.) — fichiers propres au
> Chantier 1, pour rester relisible et committable séparément.

## Résultat Chantier 1 (exécuté — diagnostic TVA)

> Exécuté dans `precis-wt-integration`, additif/isolé. Livrables neufs :
> `scripts/qa_reconstruction_tva.py`, `precis/fr/dev-qa-tva.qmd` (+ `.html` rendu),
> sidecar `precis/fr/_dev/qa-tva.csv`. Aucun fichier de lecture ni du fil non committé touché.

**Verdict : les comptes TVA se bouclent.** À l'année de l'attendu INS (2023), écart irréductible
**−59,3 MD = −0,6 %** de l'attendu (10 404,7). Sur 2019-2024, |écart| < 2,5 % chaque année, de
signe alternant (−2,4 % à +0,4 %) : décalage de calendrier droits-constatés/caisse, pas un trou.

**Le « 69 % de couverture » était un faux.** Il venait de `montant_reference = 7200,9` dans la
ligne `tva` du registre — qui est la valeur **2020** de la série minfin, comparée à l'attendu INS
**2023**. Décomposition de l'écart apparent (3 203,8 MD = +30,8 %) :
- **artefact de millésime** = +3 263,1 MD (+31,4 %) → **retrouvable**, bug de pin, pas de ligne manquante ;
- **résidu irréductible** = −59,3 MD (−0,6 %) → base compta-nat (accruals) vs budgétaire (caisse), documenté.

Les deux sources sont **indépendantes** (INS comptes nationaux D.211 ⟂ minfin recettes budgétaires) :
leur accord année après année est la preuve du bouclage. Reconstruit aligné 2023 = 10 464,0 MD.

**Garde-fou (ne pas surconclure) :** TVA = cas le plus propre (1 ligne budgétaire ↔ 1 opération SCN,
l'INS bâtit D.211 *à partir* des recettes budgétaires → bouclage facile par construction). Ne prouve
**rien** sur les comptes sales (cotisations D.61 ~74 %, prestations D.62 ~64 %). La sonde valide la
**méthode** (résoudre à la bonne année, décomposer, classer), et attrape un **vrai défaut** du registre.

**Backlog / reports (à trancher par l'auteur) :**
1. **Corriger le registre** : `montant_reference` de la ligne `tva` figé sur 2020 (7 200,9) ;
   valeur 2023 = 10 464,0. À réaligner, OU faire calculer `vues.py` le reconstruit à l'année de
   l'attendu plutôt que sur un montant figé. **La sonde ne modifie rien — elle diagnostique.**
2. **Défaut systémique probable** : le même gel de `montant_reference` fausse sûrement d'autres
   couvertures de `vue-comptes.qmd` (D.212 54 %, D.214 51 %, D.5, D.61…). À vérifier au Chantier 2
   ou en passe dédiée : la vraie question n'est pas « couvre-t-on ? » mais « compare-t-on la bonne année ? ».
3. Page dev `dev-qa-tva.qmd` laissée **hors menu** ; masquage propre repoussé au Chantier 2 (décision Q9).

## Suite du chantier 1 (29/11/2026, autonomie) — les comptes « sales »

Sondes `scripts/qa_reconstruction_d61.py` et `qa_reconstruction_d62.py` (pages `dev-qa-d61`,
`dev-qa-d62`, hors menu). Lecture à l'année de l'attendu, trois caisses (CNSS, CNRPS, CNAM),
2020-2023, source `minfin-ep-caisses` :
- **D.61** : recettes techniques = 91,5 à 95,9 % de l'attendu INS, stable ; majorant (la CNRPS
  y inclut la péréquation, cotisations seules = 83 % en 2020). Écart de **périmètre** (autres
  régimes, cotisations imputées). Ne boucle pas à tolérance faible ; part restante à classer.
- **D.62** : proxy (charges d'exploitation hors personnel) = 106 à 113 % ; non concluant, les
  prestations seules des caisses manquent (rapports d'activité à lire).
- **Lecture** : la méthode (lire à la bonne année, décomposer, classer) tient sur le cas sale,
  mais ne livre pas de bouclage : le chantier 2 (une retraite) a besoin des prestations seules
  et des cotisations seules, caisse par caisse. À soumettre à l'auteur avant d'ouvrir le 2.

## Go / no-go

- **Go** Chantier 1 : les comptes TVA se reconstruisent sans fausse précision → méthode validée.
- **Go** Chantier 2 : Nejla corrige un texte/une date **et** la reconstruction ne ment pas.
- **No-go** : les comptes ne se font pas / haussement d'épaules / fausse précision irréparable
  → on jette la ligne (coût : une sonde), le précis est intact.

## Hors périmètre (explicite)

Matrice de vues · graphe/ontologie · méta-protocole · moteur de vues · jauge · linter de
fiches · dispositif suivant. Rien tant qu'une réaction d'expert (ou un échec de reconstruction)
ne le réclame.
