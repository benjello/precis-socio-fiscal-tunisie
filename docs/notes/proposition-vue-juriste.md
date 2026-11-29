# Proposition : une vue pour la juriste (non implémentée)

Statut : proposition du 29/11/2026, à valider avant toute implémentation. Elle prolonge le chantier 2 de
`docs/notes/plan-tranche-tva.md` (« l'arc des textes d'un dispositif de protection sociale ») et le tableau
`precis/fr/correspondance-instruments.qmd`.

## 1. Ce qui existe

- **Le tableau** `correspondance-instruments` (version de travail du 4/11/2026) : 37 instruments en familles (fiscal 9,
  sécurité sociale 8, enseignement 11, assistance 3, travail 3, publiques 2, prix 1). Colonnes : instrument, catégorie,
  institution, fondateur, modificatifs, application, statut, chapitres. Il renvoie à 264 clés de textes. La page
  `comment-lire` y mène (« Si vous êtes juriste »).
- **Les données dessous** : 5 726 références, dont **3 200 textes juridiques datés, 3 089 avec lien, 3 087 sur `pist.tn`**
  (`references.json`, clés `loi*`, `decret*`, `arrete*`). Le titre d'un texte dit souvent ce qu'il fait : « Décret n° 96-1797
  du 30 septembre 1996, portant amendement du décret n° 95-1166 du 3 juillet 1995… ».
- **Les registres de textes** par chapitre (états du droit, dates) et le corpus du *Journal officiel*.

## 2. Pourquoi une table n'est pas une vue

Le tableau se lit ligne par ligne, et chaque ligne est figée à la date de rédaction. Une **vue** répond à la question
que la juriste se pose : *quel texte s'applique à ce dispositif, à telle date, d'où vient-il, qu'a-t-il modifié, qu'est-ce qui
l'a remplacé ?* Elle ajoute trois choses que le tableau n'a pas : l'**ordre dans le temps**, la **relation entre textes**
(modifie, abroge, remplace) et la **date de lecture**.

## 3. La vue proposée : « l'arc des textes d'un dispositif »

Une page, trois niveaux :

1. **Choisir** : liste des dispositifs, filtrable par famille, institution, statut (en vigueur, abrogé, remplacé).
2. **Lire un dispositif** : une frise horizontale des textes (fondateur → modificatifs → application → abrogation ou
   remplacement), et dessous la liste dépliable : numéro, date, objet, article visé, lien `pist.tn`, chapitre du précis.
3. **Choisir une date** : un sélecteur « état du droit au… » grise ce qui n'était pas encore en vigueur ou était abrogé.

```
Pensions civiles et militaires (CNRPS)         état du droit au [ 01/01/2026 v ]
1959 ─ loi 59-18 ─────────── abrogée par la loi 85-12 (sauf art.…)
1985 ───── loi 85-12 ─────────●────●──────●───────────●──── en vigueur
                              1989 décret…  1996 décret 96-…  2003 loi…  (modificatifs, liens pist.tn)
▸ loi n° 85-12 du 5 mars 1985 …  art. 37 (péréquation)   [pist.tn]   chapitre « La CNRPS » §…
```

Ce qu'on reprend du tableau : ses colonnes, ses familles, ses notes de statut, ses clés de textes. Ce qu'on ajoute :
la date de chaque texte, le rôle (fondateur, modificatif, application, abrogation) et la relation vers un autre texte.

## 4. Les données : un fichier à côté, ancré, jamais dans le texte

`precis/fr/_dev/textes.csv` (une ligne par couple dispositif et texte) :
`dispositif, texte (clé de references.json), rôle, relation (modifie | abroge | remplace | complète), cible (clé), article,
statut, source de la relation`.

- Amorcé automatiquement depuis le tableau (fondateur, modificatifs, application) et depuis les **titres** des textes
  (« portant amendement du décret n° … ») ; chaque relation déduite porte sa source (« titre ») et reste **vérifiable**
  par la juriste, qui corrige.
- **Un contrôle de CI** : toute clé citée existe dans `references.json`, toute cible de relation existe, toute date est
  parsable. C'est le seul contrôle indispensable (les renvois qui ne résolvent pas pourrissent).
- Le sidecar reste masquable : le précis lu n'est pas modifié, et rien ne mentionne le modèle de calcul.

## 5. Deux réalisations possibles

| | **A. Page statique dans le site** | **B. Page autonome interactive** |
|---|---|---|
| Forme | page Quarto engendrée, une section par dispositif, frise en SVG, état du droit à une date fixe | un fichier HTML (comme la page des questions), filtres, sélecteur de date |
| Pour | dans le site, cherchable, traduisible, aucun JavaScript, durable | la date de lecture se choisit ; navigation rapide entre dispositifs |
| Contre | pas de sélecteur de date (une seule date) | à intégrer au site, hors recherche du site, à tenir |
| Recommandation | **version de repli** : la page statique est engendrée du même fichier | **version de départ**, pour la relecture par la juriste |

## 6. Tranche verticale : un seul dispositif d'abord

Un dispositif de protection sociale, de bout en bout, pour qu'une juriste le corrige : par défaut **le régime général de
la CNRPS** (loi n° 85-12 et textes qui la modifient), ou le dispositif qu'elle choisit. Pas de deuxième dispositif avant sa
réaction. Étapes : (1) extraire les textes et les relations du dispositif (tableau, titres, registres du chapitre) ;
(2) vérifier à la main chaque texte (date, article, lien) contre le *Journal officiel* ; (3) engendrer la page ;
(4) la montrer, recueillir ses corrections, et seulement ensuite généraliser.

## 7. Garde-fous

Falsifiable (chaque ligne dit sa source et peut être jugée fausse) ; additif (aucun chapitre ne change) ; honnêteté avant
esthétique (une relation non établie est marquée « à confirmer », jamais dessinée comme sûre) ; pas d'ontologie ouverte :
une seule relation parcourue, la généalogie des textes ; état du droit toujours daté.

## 8. Décisions attendues

1. **Dispositif de la première tranche** : le régime général de la CNRPS (défaut), ou un autre ?
2. **Réalisation** : B (page autonome) pour commencer, avec A comme repli ?
3. **Avant ou après la conversation avec la juriste ?** Je propose de bâtir d'abord une tranche rugueuse : une sonde
   falsifiable est plus facile à corriger qu'une page blanche, mais rien n'est montré avant qu'elle ne l'ait vue.
