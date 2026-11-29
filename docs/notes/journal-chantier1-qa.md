# Journal de décisions — Chantier 1 (QA reconstruction comptable)

> But du fichier : garder trace des choix faits en autonomie pendant une session longue, pour
> pouvoir **rembobiner**. Chaque décision porte sa justification et l'alternative écartée.
> Branche de travail : `integration/option-d` dans le worktree `precis-wt-integration`.
> Tous les ajouts sont **additifs** (fichiers neufs) ; aucun fichier de lecture ni du fil non
> committé n'est modifié. Le précis *lu* reste intact.

## Décisions

**D1 — « reconstruit » = série résolue à l'année de l'attendu, pas le `montant_reference` figé.**
La vue de couverture (`vues.py`) somme des `montant_reference` mis en cache. On a montré qu'ils
sont périmés. Décision : la sonde QA recalcule le reconstruit en résolvant chaque ligne sur SA
série à l'année de l'attendu INS (2023). *Alternative écartée* : garder le figé et déclarer « ne
boucle pas » — ce serait mentir sur la nature de l'écart (millésime, pas manque).

**D2 — ne modifier ni `postes-comptables.csv` ni `vues.py`.** Ce sont du travail non committé
d'un autre fil et ils relèvent d'une revue de l'auteur. La sonde **diagnostique**, elle ne
corrige pas. *Alternative écartée* : réaligner le registre tout de suite — rejeté (isolation,
réversibilité, revue humaine due).

**D3 — page dev hors menu.** `dev-qa-tva.qmd` et `dev-qa-couverture.qmd` ne sont reliées à aucun
`_quarto`/menu. Masquage propre repoussé au Chantier 2 (décision Q9 de la note de plan).

**D4 — tenir deux axes de « nature de l'écart » séparés : MILLÉSIME et BASE.** Le millésime
(figé sur une vieille année) est réalignable ; la base (budgétaire/caisse vs comptabilité
nationale INS) ne l'est pas et se documente. Les confondre donnerait de fausses conclusions.
*Choix fait car l'auteur a demandé de « garder un œil sur l'aspect budgétaire ».*

**D5 — commits multiples, staging sélectif.** Sur consigne explicite de l'auteur (« multiplie
les commits »), on commite par incréments, en ne stageant QUE les fichiers neufs de la sonde,
jamais les `M`/`??` de l'autre fil. Rembobinage = `git revert`/`reset` des commits ciblés.

**D6 — `vues.py` lit le reconstruit à l'année de l'attendu** (feu vert de l'auteur le 29/11).
Importe `charger_annuel` de la sonde ; série non résolue → `montant_reference` conservé, marqué
« figé ». Le registre n'est pas modifié. Commits `fa6e08d8` (rembobinable par `git revert`).

**D7 — les fichiers du fil non commité (plans, `vues.py`, `parties.yml`, annexe) sont commités**
(`577d0ec8`, `fa6e08d8`, `2407086b`), sur consigne « commite régulièrement pour rembobiner ».

**D8 — résolveur de séries au format long** (`63c74f73`) : 18 → 4 lignes « non résolu ».

## Constats chiffrés (vérifiés par le calcul)

- **TVA (D.211), 2023** : attendu INS 10 404,7 MD ; reconstruit aligné 10 464,0 MD ; écart
  irréductible **−59,3 MD (−0,6 %)** = base compta-nat vs budgétaire. **Les comptes se bouclent.**
  Le « 69 % » était un `montant_reference` figé sur **2020** (7 200,9).
- **Défaut systémique** : **12 des 31 lignes chiffrées** du registre figent la valeur 2020.
  Réalignées à 2023, les couvertures affichées par `vue-comptes.qmd` changent fortement :
  TVA 69→101 %, D.5 72→96 %, D.2 18→28 %, D.212 54→81 %, D.214 51→68 %, D.41 25→38 %,
  D.1 35→39 %, P.51g 31→39 %. (D.61/D.62 : réalignement partiel, autres lignes non résolues.)
- **18 lignes « non résolu »** (colonne à sélecteur `|` ou série sans axe annuel simple) : la
  sonde ne tranche pas leur millésime — honnêteté, pas bug.

- **D.61 (cas sale), 2020-2023** (`scripts/qa_reconstruction_d61.py`, `dev-qa-d61.qmd`) :
  somme des recettes techniques CNSS+CNRPS+CNAM = 91,5 à 95,9 % de l'attendu INS (95,0 % en 2023),
  stable d'une année à l'autre alors que le reconstruit est un MAJORANT (CNRPS : cotisations
  seules = 83 % des recettes en 2020). Écart de périmètre (autres régimes, cotisations imputées),
  pas de millésime. **Ne boucle pas à tolérance faible**, part restante à classer.

- **Affinage (autonomie, 29/11)** : D.61 ramené aux cotisations seules du CNRPS = 83-87 % (2020
  mesuré, 2021-2023 sous hypothèse de part constante de 2020) ; D.62 hors CNAM (soins en nature =
  D.632) = 86-92 %. Les deux restent sous l'attendu : blocs à chiffrer = autres régimes,
  cotisations imputées, IJ de la CNAM, assistance sociale en espèces.

- **Toutes les années (`scripts/qa_reconstruction_annees.py`, `dev-qa-annees.qmd`, 2015-2025,
  lignes complètes seulement)** : TVA bouclée sur 11 ans (98-101 %) ; importations de biens 96-99 % ;
  impôts courants 91-111 % (instable) ; droits sur les importations stables à ~80 % (périmètre) ;
  prestations en espèces ~80 % et cotisations ~65 % sur les seules années où les deux lignes se
  recoupent (2019-2020) ; **consommation finale ≈ 1 800 % : anomalie d'unité** (la série CNAM est en
  milliers de dinars, le registre en MD) ; consommation intermédiaire 2 % et autres transferts
  courants 4 % : lignes qui ne couvrent qu'un sous-secteur. Exportations et transferts entre
  administrations : pas d'attendu côté dominant (consolidation).

- **Bases 1997 et 1983 (même sonde)** : base 1997 (2005-2017) : TVA 99 % en moyenne, un creux à 92 %
  en 2009 ; importations de biens 99 % ; impôts courants 87-112 %. Base 1983 (2001-2008) : impôts
  courants 97-98 %. Bases non raccordées. La ligne d'unité de la consommation finale est la même.

- **D.61 / D.62 décomposés (agent de collecte S5-S6, 29/11)** : l'INS publie la ventilation de
  l'attendu (tableau « Opérations agrégées (suite) », p. 36-38, `ins-cnat-2015`). Les 13-17 % de
  D.61 non couverts étaient en grande partie des cotisations imputées (680 à 1 692 MD, 7 à 10 %),
  qui n'ont pas de caisse ; les caisses couvrent les effectives à 91-106 %. D.62 : les trois caisses
  sont au-dessus de la ligne « sécurité sociale » (103-111 %), pas en dessous. Valeurs dans
  `precis/fr/_dev/qa-attendu-decompose.csv`, identités contrôlées par `--verifier`. Corrige la
  lecture du bilan du 29/11 matin (« blocs manquants ») : le manque était de périmètre de l'attendu.

- **Éditions antérieures et révisions (agent S9, 29/11)** : note `qa-collecte-editions-anterieures-2026-11-29.md`.
  Réponse à A26 : une année définitive (colonne n-2 de l'édition « …-n ») ne bouge plus. Révisions
  maximales observées sur S13, base 2015 : provisoire → semi-définitif 12,9 % (D.62) et 8,1 % (D.61) ;
  semi-définitif → définitif 7,2 % (D.62) et 3,9 % (D.61) ; TVA, D.5, D.1 et FBCF au plus 2,7 %.
  Conséquence pour le verdict : ne pas conclure sur D.61 et D.62 à partir d'années non définitives.
  Deux défauts du cache `cnat-secteurs-base1997.csv` signalés (en-tête d'années mal imprimé p. 101 de
  l'édition 2009-2013, ressources des APU décalées d'un an ; colonne 2010 reprise de 2007-2011) ; ils
  expliquent très probablement le creux de la TVA en base 1997 en 2008-2009 (E18). Cache non modifié.

- **Défaut de la sonde corrigé (signalé par l'agent S7-S10, vérifié le 29/11)** : le filtre
  `sous_ligne == "0"` retirait de l'attendu les cases qui n'ont que la ligne 1 (49 sur 280 en 2023).
  D.41 passe de 15 215,0 à 22 554,1 MD et s'équilibre (emplois 22 554 / ressources 22 461) ; les
  exportations de biens et de services deviennent reconstruites à 100 %. La couverture des intérêts
  baisse de 38 % à 26 % : le reconstruit ne porte que la dette de l'État (périmètre partiel). Le même
  filtre était dans `vues.py` d'origine : `vue-comptes` corrigée en même temps. Les conclusions
  d'avant le 29/11 sur D.41, P.61, P.62, D.73 et D.75 sont à lire avec ce correctif.

- **Caisses (agent S1-S4, 29/11)** : `qa-collecte-caisses-2026-11-29.md`. S1 introuvable : la CNRPS
  ne publie rien de ventilé après 2020, l'hypothèse C8 (part constante de 2020) reste une hypothèse ;
  S2 partiel (prestations par régime 2019-2020, charges techniques par branche 2018-2020, charges
  techniques 2021 calculées 4 694,4 MD = 4 184,0 + 510,4, à 0,6 % de la prévision du budget) ;
  S3 : indemnités de maladie et de couches 2008-2021 trouvées (hors cache) ; S4 : crédits Amen
  social 2021-2023 en cache, non câblés. Ambiguïtés à trancher : actions sociales et sanitaires
  de la CNSS en D.62 ; péréquation CNRPS en D.61 ; pénalités dans les produits techniques CNSS ;
  contenu de D.632 entre SCN 1993 et 2008.

- **Rétropolation (agent, 29/11)** : `qa-retropolation-methodes-2026-11-29.md` (FMI 2017 chap. 5-6, FMI 2001, projet ONU 2018, SCN 2008 § 18, DQAF 2012, ESS 2018, INSEE, ANSD Sénégal, Statistique Canada ; 14 fichiers rangés sous `tunisia-data/data/raw/`). Constats : la rétropolation 2010-2014 de l'INS n'est pas à coefficient constant ; sa méthode n'est décrite nulle part ; aucune rétropolation de l'INS dans l'entrepôt pour D.1, D.5, D.61, D.62 ; pistes : suite du tableau 4.1 d'UNdata (séries 30 et 100, 1997-2008) et CD de la base 1997. Ma première mesure de l'écart entre bases était faussée par les années provisoires : corrigée (C21, E31).

- **Correction de deux constats (29/11, en préparant le correctif du registre)** : (1) « 26 montants figés sur 2020 »
  n'est pas un défaut du registre : `reconstruire_comptes.py` écrit `montant_reference` à l'année de
  `annee-reference.yml` (2020, décision de l'auteur du 25/11) ; le défaut était dans la vue d'origine, qui comparait
  2020 à 2023 ; (2) « consommation finale mal câblée » est un défaut de ma sonde : le registre porte `facteur`
  = 0,001, que `reconstruire_comptes.py` applique et que ma sonde ignorait. Sonde corrigée (`charger_poste`).
  **Aucune correction du registre n'est nécessaire.**

## Reports / à trancher par l'auteur (backlog)

1. **Correctif de fond** (hors sonde) : soit faire calculer `vues.py` le reconstruit à l'année
   de l'attendu, soit réaligner les `montant_reference` du registre. Préférence de l'analyste :
   **calcul à l'année** (un `montant_reference` restera toujours une photo qui vieillit).
2. **Vérifier les 18 lignes non résolues** : certaines cachent peut-être un millésime périmé
   derrière un sélecteur de colonne.
3. **Base budgétaire** : documenter, dispositif par dispositif, l'écart irréductible caisse vs
   droits constatés (fait pour la TVA ; à étendre).
4. **Ne pas surconclure** : TVA = cas le plus propre. Le bouclage n'est pas prouvé sur les
   comptes sales (cotisations D.61, prestations D.62) au mapping multi-lignes.

## Livrables (fichiers neufs)

- `scripts/qa_reconstruction_tva.py` → `precis/fr/dev-qa-tva.qmd` (+ `.html`), `_dev/qa-tva.csv`.
- `scripts/qa_reconstruction_couverture.py` → `precis/fr/dev-qa-couverture.qmd` (+ `.html`),
  `_dev/qa-couverture-lignes.csv`, `_dev/qa-couverture-operations.csv`.
