# QA, lot S9 : éditions antérieures des comptes de la nation et révisions des années (29/11/2026)

Question A26 (`docs/notes/questions-expert-comptabilite-nationale.md`) : de combien l'INS révise-t-il une
année d'une édition à l'autre, et à partir de quand une année ne bouge plus ? Lot S9 de
`docs/notes/qa-sources-manquantes.md` (non modifiée ici ; la ligne S9 est à mettre à jour par celui qui
la tient).

**État de S9 : partiel.** Base 2015, S13 : mesuré (6 éditions, 6 opérations). Base 2015, S1 : mesuré
pour 5 opérations (la TVA n'a pas de ligne en S1, voir § 3). Base 1997, S13 : mesuré (9 éditions),
avec une anomalie d'édition et un en-tête mal imprimé. Base 1983 : 3 éditions sur 4 lues, à l'état de
brouillon. Il manque trois éditions de la base 1997 (2014-2018, 2015-2019, 2016-2020) : l'INS n'a mis
en ligne aucun PDF pour ces années (§ 5).

## 1. Inventaire des éditions entreposées

Toutes les éditions sont sous `~/projets/tunisia-data/data/raw/ins-publications/comptes-de-la-nation/`.
Les URL d'origine sont dans `sources/ins-publications-urls.csv` et la fiche est
`sources/ins-comptes-nationaux-publications.md`. Les copies de `data/raw/ins-comptes-nationaux-publications/`
(collecte du 08/06/2026) sont **identiques octet pour octet** aux fichiers de même millésime :
2012-2016, 2013-2017, 2017-2021 à 2020-2024, et `CNAT_VolA_2015-2020.pdf` = `2015-2020-base-2015.pdf`.
Il n'existe donc **qu'une seule** édition 2015-2020.

| Édition | Base (couverture) | Nomenclature | SHA-256 (12 premiers) | Compte APU, p. | TEE, p. | Années (\* semi-déf., \*\* prov.) |
|---|---|---|---|---|---|---|
| 2001-2005 | 1983 | SCN 1968 | e635b9b44de3 | 60-61 | non lu | 2001-2003, 2004\*, 2005\*\* |
| 2002-2006 | 1983 | SCN 1968 | 926f147f6881 | 60-61 | non lu | 2002-2004, 2005\*, 2006\*\* |
| 2003-2007 | 1983 | SCN 1968 | 2ebbe9fffae3 | **non lu** (couche texte à police décalée) | non lu | 2003-2005, 2006\*, 2007\*\* |
| 2004-2008 | 1983 | SCN 1968 | a380f15e41f1 | 60-61 | non lu | 2004-2006, 2007\*, 2008\*\* |
| 2005-2009 | 1997 | SCN 1993 | 03293dd829c0 | 106-107 | non lu | 2005-2007, 2008\*, 2009\*\* |
| 2006-2010 | 1997 | SCN 1993 | cf898806b53b | 100-101 | non lu | 2006-2008, 2009\*, 2010\*\* |
| 2007-2011 | 1997 | SCN 1993 | 68c7aa63ad77 | 100-101 | non lu | 2007-2009, 2010\*, 2011\*\* |
| 2008-2012 | 1997 | SCN 1993 | 539534401e3c | 100-101 | non lu | 2008-2010, 2011\*, 2012\*\* |
| 2009-2013 | 1997 | SCN 1993 | 3978ef325003 | 100-101 (ressources : en-tête faux, § 4) | non lu | 2009-2011, 2012\*, 2013\*\* |
| 2010-2014 | 1997 | SCN 1993 | c738d56d2666 | 100-101 | non lu | 2010-2012, 2013\*, 2014\*\* |
| 2011-2015 | 1997 | SCN 1993 | f547a0ee9588 | 100-101 | 124-131 (partiel) | 2011-2013, 2014\*, 2015\*\* |
| 2012-2016 | 1997 | SCN 1993 | 7f89a62cf6f9 | 100-101 | 122-129 (partiel) | 2012-2014, 2015\*, 2016\*\* |
| 2013-2017 | 1997 | SCN 1993 | bc73a4733bbb | 100-101 | 122-131 (partiel) | 2013-2015, 2016\*, 2017\*\* |
| 2015-2020 | 2015 | SCN 2008 | 9b1ece3d2868 | 96-97 | 118-129 | 2015-2018, 2019\*, 2020\*\* |
| 2017-2021 | 2015 | SCN 2008 | 9a7af171b256 | 94-95 | 116-125 | 2017-2019, 2020\*, 2021\*\* |
| 2018-2022 | 2015 | SCN 2008 | 180da43edbf7 | 94-95 | 116-125 | 2018-2020, 2021\*, 2022\*\* |
| 2019-2023 | 2015 | SCN 2008 | 10d4e0ece703 | 94-95 | 116-125 | 2019-2021, 2022\*, 2023\*\* |
| 2020-2024 | 2015 | SCN 2008 | 6fda458240ef | 94-95 | 116-125 | 2020-2022, 2023\*, 2024\*\* |
| 2021-2025 | 2015 | SCN 2008 | b2fc75fd73ec | 94-95 | 116-125 | 2021-2023, 2024\*, 2025\*\* |

Les pages sont des folios imprimés. Pour la base 1997 et la base 2015, le folio est égal à la page du
fichier. Pour la base 1983, folio = page du fichier − 2 : les pages 62-63 du fichier portent les folios
60-61. Chaque folio a été lu au pied de la page par script. La base est celle imprimée en couverture
ou en page 2, relevée par `pdftotext` le 29/11/2026 :
- 2004-2008 : « Base 1983 » ;
- 2005-2009 : « Base 1997 », avec « concepts et définitions du SCN93 » ;
- 2009-2013 : « Nouveau système - Base 1997 » ;
- 2013-2017 : « Base 1997 » ;
- 2015-2020 : « Base 2015 ».

**Années présentes dans plusieurs éditions d'une même base.** On parle ici de révision mesurable.
- Base 1983 : 2002 à 2006. 2004 et 2005 sont dans les trois éditions lues.
- Base 1997 : 2006 à 2016. 2009 à 2013 sont dans cinq éditions ; 2008 est dans quatre (2005-2009 à 2008-2012).
- Base 2015 : 2017 à 2024. 2020 et 2021 sont dans cinq éditions.

Plusieurs années ne sont lues que dans **une seule** édition :
- base 2015 : 2015, 2016 et 2025 ;
- base 1997 : 2005 et 2017.

Les années 2015-2017 sont publiées en base 1997 (édition 2013-2017) et en base 2015. Ces deux lectures
ne se comparent **pas** : changement de base, voir § 2.

**Fichiers lus.** Les valeurs ne sont jamais recalculées.
- Base 2015 : `data/processed/ins-comptes-nationaux/cnat_secteurs.csv` de l'entrepôt, branche `main`,
  commit 14e1d94, SHA-256 05380de86a7a….
- Base 1997 : `cnat_secteurs_base1997.csv`, SHA-256 3bdb3ad21491….
- Base 1983 : `cnat_secteurs_base1983.csv`, SHA-256 7e39ab56299b….
- Ces deux derniers fichiers **ne sont que sur la branche non fusionnée** `donnees/cnat-textes` (commit
  a146002), et le catalogue les dit « BROUILLON ».
- TEE : `precis/_seriescache/cnat-tee.csv` de ce worktree, commit 1facb1e9, SHA-256 186235606121….
- **Relecture.** Chaque valeur retenue, soit 2 205 cases, a été relue dans le PDF par script. Le script
  découpe la boîte de la valeur (`*_positions.csv`) avec `pdftotext -x -y -W -H`. Les 2 205 cases sont
  conformes à 0,05 MD près, aucune n'est en échec.
- **Recoupement.** Les 192 cases communes au compte des APU et à la colonne S13 du TEE sont égales.

## 2. Nomenclatures et ruptures

| Base INS | Nomenclature | Éditions | Libellés des opérations suivies (compte des APU) |
|---|---|---|---|
| 1983 | SCN 1968 | 2001-2005 à 2004-2008 | « Impôts directs » (≈ D.5) ; « Cotisations sociales » ; « Prestations sociales » (≈ D.62, en espèces non distinguées) ; « Rémunération des salariés » ; « Formation brute de capital fixe » ; **pas de ligne TVA** dans le compte des APU ; comptes « COMPTE D'EXPLOITATION », « COMPTE DE REVENU », « COMPTE DE CAPITAL » |
| 1997 | SCN 1993 | 2005-2009 à 2013-2017 | « TVA non déductible » (compte d'affectation des revenus primaires) ; « Impôts courants sur les revenus et le patrimoine » ; « Cotisations sociales » ; « Prestations sociales en espece » ; « Rémunération des salariés » (compte d'exploitation) ; « Formation Brute de capitale Fixe » (compte de capital) |
| 2015 | SCN 2008 | 2015-2020 à 2021-2025 | mêmes libellés qu'en base 1997, aux mêmes comptes |

Contrôles faits avant de chiffrer une révision, à base égale :
- **Libellé.** Pour chaque couple (secteur, opération), une seule valeur de `libelle_ins` et
  d'`operation` sur toutes les éditions de la base. Aucune rupture de libellé dans une base. Seul le
  titre du compte des prestations varie en base 1983 (« COMPTE DU REVENU » / « COMPTE DE REVENU ») :
  c'est une coquille, sans effet sur le libellé de la ligne.
- **Périmètre sectoriel.** Le découpage en sous-secteurs est le même dans toutes les éditions d'une
  base :
  - bases 1997 et 2015 : apu, apu_centrale, apu_locale, apu_secu ;
  - base 1983 : apu, apu_locale, apu_secu, le compte de l'administration centrale n'étant pas lu ;
  - les opérations portées sont stables : 6 pour apu et apu_centrale, 5 pour apu_locale (pas de TVA),
    4 pour apu_secu (pas de TVA ni d'impôts courants).
- **Reclassements d'unités entre sous-secteurs.** Le test : comparer chaque année définitive d'une
  édition à la suivante, sous-secteur par sous-secteur.
  - Bases 1997 et 2015 : aucune des six opérations ne bouge, pour apu, apu_centrale, apu_locale et
    apu_secu. On compte 84 / 84 / 70 / 56 couples en base 1997, hors aller-retour de 2010, et
    60 / 60 / 50 / 40 en base 2015.
  - Aucun reclassement entre sous-secteurs n'a donc touché les années définitives à base égale.
  - Base 1983 : 3 couples bougent en apu_secu, de −1,2 à +2,7 MD, alors que apu ne bouge pas.
  - Les notes de méthode n'ont pas été dépouillées pour un reclassement des années non définitives
    (TODO, § 8).
- **Correspondance des codes.** Les rattachements SCN 1968 → SCN 2008 de la base 1983 sont « à
  valider » (catalogue `cnat-secteurs-base1983`). « Impôts directs » et « Prestations sociales » ne
  sont donc pas lus comme D.5 et D.62 au sens strict.
- **Bases.** Aucune révision n'est calculée entre deux bases : 2013-2017 (base 1997) face à 2015-2020
  (base 2015) pour 2015-2017, ou 2004-2008 (base 1983) face à 2005-2009 (base 1997) pour 2005-2008.
  Ce sont des ruptures, pas des révisions.

## 3. Périmètre de la mesure

- S13 : on prend le côté où les APU sont l'acteur principal.
  - Ressources : D.211, D.5, D.61.
  - Emplois : D.62, D.1, P.51g.
  - On ne lit que la ligne d'opération (sous_ligne 0) du compte des administrations publiques
    (secteur `apu`). Les sous-secteurs sont dans la table longue, pas dans les tableaux ci-dessous.
- Total (S1, économie totale) : colonne S1 du TEE, même côté. En S1, D.61 et D.62 comprennent les
  régimes hors APU, comme les sociétés et les ménages.
- **Le TEE de la base 1997 n'est lu qu'en partie** dans `cnat-tee.csv` : une ou deux années par
  édition et par opération. Ses tableaux S1 ne sont pas donnés.
- **TVA, total.** Le TEE ne porte que « Impôts moins subventions sur les produits » (D.21-D.31, net).
  La D.211 n'a de ligne que dans le compte des APU, seules unités qui la reçoivent. Le total de la TVA
  est donc la ligne S13. D.21-D.31 ne lui a pas été substitué.
- Une variation de 0,1 MD ou moins en valeur absolue est un arrondi, noté « (=) ».

## 4. Ambiguïtés relevées dans les éditions (à porter au dépôt de données)

1. **2009-2013, compte des APU, ressources (p. 101) : en-tête d'années mal imprimé.** La page porte
   « 2008 2009 2010 2011\* 2012\*\* », alors que la page des emplois (p. 100) et les sous-secteurs
   (p. 102-107) portent 2009 … 2013\*\*. Preuve tirée de la page même : « Valeur ajoutée brute » vaut
   8 855,8 en 1re colonne des ressources et 8 855,8 sous « 2009 » aux emplois. Les ressources des
   éditions voisines le confirment : la TVA de la colonne « 2011\* » (4 285,3) est celle de 2012 en
   2010-2014.
   - Ici, ces valeurs ont été **décalées d'un an**. L'extraction de l'entrepôt les range, elle, sous
     2008-2012 : statut « definitif » pour 2008-2010, alors que les vrais statuts sont 2012\* et 2013\*\*.
   - L'erreur se propage dans `precis/_seriescache/cnat-secteurs-base1997.csv`, qui garde toutes les
     éditions. Tout choix de « l'édition la plus récente » y prendrait pour 2008-2012 les valeurs de
     l'année suivante.
   - À corriger dans `scripts/extraire_cnat_secteurs.py` (tunisia-data) ; à router au backlog des
     données.
2. **2009-2013 : colonne 2010 reprise de 2007-2011.** Sur les deux pages (emplois et ressources), les
   valeurs de 2010 sont celles de l'édition 2007-2011, où 2010 était semi-définitif. Elles diffèrent de
   2008-2012 et de 2010-2014, qui sont égales entre elles. Exemple, D.1 : 7 527,8 en 2008-2012,
   7 519,4 en 2009-2013, 7 527,8 en 2010-2014. Exemple, TVA : 3 750,6, 3 681,3, 3 750,6.
   - C'est un aller-retour, pas une révision. Les deux couples qui en sortent sont **exclus** du résumé
     (§ 5) et restent visibles dans les tableaux.
3. **2019-2023 : statut des années.** L'en-tête imprime « 2022 \* » et « 2023 \*\* » avec une espace.
   L'extraction de l'entrepôt les a classées « definitif » (colonne `statut_annee`). Ici, le statut est
   repris de l'en-tête : avant-dernière année semi-définitive, dernière provisoire, et dans 2015-2020
   2019\* et 2020\*\*.
   - Sans effet sur `precis/_seriescache/cnat-secteurs.csv`, qui lit 2022-2023 dans des éditions plus
     récentes.
   - À corriger dans l'extraction.
4. **Base 1983, 2005, D.5 « Impôts directs ».** La valeur provisoire de 2001-2005 (2 947,3) est révisée
   à 2 955,5 en 2002-2006, puis **revient à 2 947,3** en 2004-2008. Relu sur les trois pages, c'est
   conforme. Il pourrait s'agir d'un aller-retour du même type que le point 2.
5. Le **« Comptes de la Nation en 2018 »** (classeur, § 6) ne contient pas les comptes des secteurs.
6. **Base des éditions 2005-2009 à 2013-2017 dans la fiche de l'entrepôt.**
   - L'index S1314 de `sources/ins-comptes-nationaux-publications.md` les range en « Base 1983 ».
   - Les pages de couverture lues disent « Base 1997 » et « SCN93 » (§ 1), et le catalogue
     `cnat-secteurs-base1997` les traite en base 1997.
   - La colonne « Base » de cet index est à corriger dans tunisia-data.
7. **Révision de 2022-2023 par l'édition 2020-2024 (D.61, D.62), entièrement dans S1314.**
   - Entre 2019-2023 et 2020-2024, apu_centrale et apu_locale ne bougent pas (écart nul).
   - Toute la variation est dans les comptes des organismes de sécurité sociale (p. 100-101) :
     - cotisations sociales : 2022, 12 754,8 → 13 300,8 ; 2023, 12 985,6 → 14 098,7 ;
     - prestations en espèces : 2022, 10 831,5 → 11 704,5 ; 2023, 11 035,8 → 12 602,5.
   - Les autres transferts courants bougent peu (2022, ressources : 1 706,3 → 1 583,7). Rien ne
     compense ces hausses : ce n'est pas un reclassement entre lignes.
   - Le libellé et le découpage sont identiques : on la compte comme une **révision**, pas comme une
     rupture.
   - Les pages 1 à 14 de 2020-2024 n'annoncent aucune révision particulière. On n'y lit que le texte
     général du changement de base. Hypothèse, non vérifiée : nouvelles données des caisses (CNSS,
     CNRPS). À rapprocher de `s1314_toutes_editions.csv` et de la question à l'expert.
   - Même profil en base 1997 : D.61 2009, +427,8 MD, entre 2005-2009 et 2006-2010, dont +428,8 en
     apu_secu. La relecture du PDF est conforme ; la réserve sur l'extraction de 2005-2009 (9 pages de
     secteur sur 24 reconnues) ne touche pas ces cases.

## 5. Révisions mesurées

Les cellules se lisent ainsi :
- forme : valeur en MD courants, statut de l'édition (\* semi-déf., \*\* prov.), puis variation par
  rapport à l'édition précédente qui porte l'année, en MD et en % ;
- « (=) » : écart de 0,1 MD ou moins ;
- les colonnes sont les éditions, dans l'ordre de parution.

### 5.1 Résumé par transition de statut (S13, compte des APU)

`n` = nombre de couples d'éditions successives ; `inchanges` = couples dont l'écart est de 0,1 MD ou
moins ; `med_pct` et `max_pct` = valeur absolue de la variation en % ; `max_md` = plus grand écart
absolu en MD. Base 1997 : l'aller-retour de 2010 (§ 4, point 2) est exclu.

|   base | operation             | trans             |   n |   inchanges |   med_pct |   max_pct |   max_md |
|-------:|:----------------------|:------------------|----:|------------:|----------:|----------:|---------:|
|   1997 | cotisations_sociales  | déf. > déf.       |  14 |          14 |      0    |      0    |      0   |
|   1997 | cotisations_sociales  | prov. > semi-déf. |   8 |           3 |      0.74 |     10.89 |    427.8 |
|   1997 | cotisations_sociales  | semi-déf. > déf.  |   8 |           3 |      0.06 |      3.04 |    132.3 |
|   1997 | fbcf                  | déf. > déf.       |  14 |          14 |      0    |      0    |      0   |
|   1997 | fbcf                  | prov. > semi-déf. |   8 |           1 |      3    |      7.55 |    287   |
|   1997 | fbcf                  | semi-déf. > déf.  |   8 |           3 |      0.36 |      6.62 |    195.3 |
|   1997 | impots_courants       | déf. > déf.       |  14 |          14 |      0    |      0    |      0   |
|   1997 | impots_courants       | prov. > semi-déf. |   8 |           1 |      1.7  |      3.93 |    237.7 |
|   1997 | impots_courants       | semi-déf. > déf.  |   8 |           3 |      0.06 |      0.52 |     30.9 |
|   1997 | prestations_especes   | déf. > déf.       |  14 |          14 |      0    |      0    |      0   |
|   1997 | prestations_especes   | prov. > semi-déf. |   8 |           2 |      0.7  |      2.47 |    101.8 |
|   1997 | prestations_especes   | semi-déf. > déf.  |   8 |           3 |      0.2  |      1.39 |     58.5 |
|   1997 | remuneration_salaries | déf. > déf.       |  14 |          14 |      0    |      0    |      0   |
|   1997 | remuneration_salaries | prov. > semi-déf. |   8 |           3 |      0.03 |      0.96 |     71.6 |
|   1997 | remuneration_salaries | semi-déf. > déf.  |   8 |           5 |      0    |      1.46 |    100.3 |
|   1997 | tva                   | déf. > déf.       |  14 |          14 |      0    |      0    |      0   |
|   1997 | tva                   | prov. > semi-déf. |   8 |           1 |      0.46 |      3.99 |    153.1 |
|   1997 | tva                   | semi-déf. > déf.  |   8 |           5 |      0    |      1.88 |     69.3 |
|   2015 | cotisations_sociales  | déf. > déf.       |  10 |          10 |      0    |      0    |      0   |
|   2015 | cotisations_sociales  | prov. > semi-déf. |   5 |           2 |      1.62 |      8.1  |   1113.1 |
|   2015 | cotisations_sociales  | semi-déf. > déf.  |   5 |           3 |      0    |      3.92 |    546   |
|   2015 | fbcf                  | déf. > déf.       |  10 |          10 |      0    |      0    |      0   |
|   2015 | fbcf                  | prov. > semi-déf. |   5 |           2 |      0.05 |      2.74 |    164.9 |
|   2015 | fbcf                  | semi-déf. > déf.  |   5 |           3 |      0    |      0.13 |      6.7 |
|   2015 | impots_courants       | déf. > déf.       |  10 |          10 |      0    |      0    |      0   |
|   2015 | impots_courants       | prov. > semi-déf. |   5 |           3 |      0    |      1.01 |    173.5 |
|   2015 | impots_courants       | semi-déf. > déf.  |   5 |           4 |      0    |      0.41 |     47.3 |
|   2015 | prestations_especes   | déf. > déf.       |  10 |          10 |      0    |      0    |      0   |
|   2015 | prestations_especes   | prov. > semi-déf. |   5 |           2 |      0.97 |     12.92 |   1566.7 |
|   2015 | prestations_especes   | semi-déf. > déf.  |   5 |           3 |      0    |      7.18 |    872.9 |
|   2015 | remuneration_salaries | déf. > déf.       |  10 |          10 |      0    |      0    |      0   |
|   2015 | remuneration_salaries | prov. > semi-déf. |   5 |           2 |      0.3  |      1.3  |    270.6 |
|   2015 | remuneration_salaries | semi-déf. > déf.  |   5 |           3 |      0    |      0.41 |     74.3 |
|   2015 | tva                   | déf. > déf.       |  10 |          10 |      0    |      0    |      0   |
|   2015 | tva                   | prov. > semi-déf. |   5 |           3 |      0    |      2.33 |    170.8 |
|   2015 | tva                   | semi-déf. > déf.  |   5 |           5 |      0    |      0    |      0   |

### 5.2 Résumé par transition de statut (S1, économie totale, TEE, base 2015)

|   base | operation             | trans             |   n |   inchanges |   med_pct |   max_pct |   max_md |
|-------:|:----------------------|:------------------|----:|------------:|----------:|----------:|---------:|
|   2015 | cotisations_sociales  | déf. > déf.       |  10 |          10 |      0    |      0    |      0   |
|   2015 | cotisations_sociales  | prov. > semi-déf. |   5 |           0 |      1.42 |      7.75 |   1193.1 |
|   2015 | cotisations_sociales  | semi-déf. > déf.  |   5 |           0 |      0.31 |      3.59 |    548.7 |
|   2015 | fbcf                  | déf. > déf.       |  10 |          10 |      0    |      0    |      0   |
|   2015 | fbcf                  | prov. > semi-déf. |   5 |           0 |      0.19 |      0.33 |     63.1 |
|   2015 | fbcf                  | semi-déf. > déf.  |   5 |           2 |      0.04 |      0.11 |     26.2 |
|   2015 | impots_courants       | déf. > déf.       |  10 |          10 |      0    |      0    |      0   |
|   2015 | impots_courants       | prov. > semi-déf. |   5 |           3 |      0    |      1.01 |    173.5 |
|   2015 | impots_courants       | semi-déf. > déf.  |   5 |           4 |      0    |      0.41 |     47.3 |
|   2015 | prestations_especes   | déf. > déf.       |  10 |          10 |      0    |      0    |      0   |
|   2015 | prestations_especes   | prov. > semi-déf. |   5 |           0 |      0.8  |     11.95 |   1646.8 |
|   2015 | prestations_especes   | semi-déf. > déf.  |   5 |           0 |      0.34 |      6.48 |    875.6 |
|   2015 | remuneration_salaries | déf. > déf.       |  10 |          10 |      0    |      0    |      0   |
|   2015 | remuneration_salaries | prov. > semi-déf. |   5 |           0 |      1.02 |      3.44 |   2187.3 |
|   2015 | remuneration_salaries | semi-déf. > déf.  |   5 |           0 |      0.18 |      0.48 |    287.4 |

### 5.3 Lecture pour A26

- **Une année définitive ne bouge plus** dans aucune base. Une année devient définitive dans l'édition
  qui finit deux ans après elle : la colonne n-2 de l'édition « …-n ». On compte 10 couples
  définitif → définitif par opération en base 2015 et 14 en base 1997, aux arrondis près, et 3 en base
  1983. Seule exception : l'aller-retour de 2010 en 2009-2013 (§ 4, point 2).
- **Les révisions se font aux deux premiers passages** :
  - prov. → semi-déf. (édition suivante) ;
  - semi-déf. → déf. (deux éditions plus tard).
- **Base 2015, médianes et plus grands écarts, S13.**
  - Médianes faibles : 0 à 1,6 % selon l'opération.
  - Les plus grands écarts sont concentrés dans l'édition 2020-2024, qui révise 2022 et 2023.
  - D.62 2023 : +1 566,7 MD (+12,92 %) au passage prov. → semi-déf. ; D.62 2022 : +872,9 MD (+7,18 %)
    au passage semi-déf. → déf.
  - D.61 2023 : +1 113,1 MD (+8,10 %) ; D.61 2022 : +546,0 MD (+3,92 %).
  - En S13, la TVA ne bouge qu'une fois de plus de 0,1 % : 2020, −170,8 MD (−2,33 %), entre 2015-2020 et 2017-2021. Elle bouge aussi de +1,1 MD en 2024 (+0,01 %).
  - D.5 et D.1 bougent de 1,3 % au plus, la FBCF de 2,7 % au plus.
- Souvent, l'édition suivante ne révise pas une année provisoire, qui n'est révisée qu'une édition
  plus tard. Exemple, D.62 2022 : 12 161,3 en 2018-2022\*\* et en 2019-2023\*, puis 13 034,2 en 2020-2024.
- **Base 1997, S13 :** médianes de 0 à 3 %. Plus grands écarts :
  - D.61 2009 : +10,89 % (prov. → semi-déf.), puis −3,04 % (semi-déf. → déf.) ;
  - FBCF 2013 : −7,55 %, puis −2,17 % ;
  - FBCF 2009 : +6,27 %, puis −6,62 %.
- **Pour la sonde :** dans l'édition 2021-2025, seules les années 2024 (\*) et 2025 (\*\*) peuvent
  encore bouger. Révisions observées en base 2015, S13 :
  - semi-déf. → déf. (cas de 2024) : jusqu'à 7,2 % (D.62) et 3,9 % (D.61), médiane 0 ; jusqu'à 0,4 %
    pour D.5 et D.1 ; 0 pour la TVA ; 0,1 % pour la FBCF ;
  - prov. → semi-déf. (cas de 2025) : jusqu'à 12,9 % (D.62) et 8,1 % (D.61) ; 2,3 % pour la TVA ;
    2,7 % pour la FBCF ; 1,3 % pour D.1 ; 1,0 % pour D.5.
  - Les écarts extrêmes de D.61 et D.62 viennent tous de S1314 (§ 4, point 7).
  - On n'observe que cinq couples par transition en base 2015 : ces bornes sont des maxima observés,
    pas des intervalles.

### 5.4 Tableaux année × éditions, base 2015 (S13 puis S1)

#### Base 2015 — S13, compte des administrations publiques — TVA non déductible (D.211), ressources

Libellé INS : « TVA non déductible ».

|   Année | 2015-2020   | 2017-2021                   | 2018-2022    | 2019-2023     | 2020-2024     | 2021-2025                  |
|--------:|:------------|:----------------------------|:-------------|:--------------|:--------------|:---------------------------|
|    2015 | 5 020,5     |                             |              |               |               |                            |
|    2016 | 5 148,2     |                             |              |               |               |                            |
|    2017 | 6 128,6     | 6 128,6 (=)                 |              |               |               |                            |
|    2018 | 7 534,5     | 7 534,5 (=)                 | 7 534,5 (=)  |               |               |                            |
|    2019 | 7 927,8*    | 7 927,8 (=)                 | 7 927,8 (=)  | 7 927,8 (=)   |               |                            |
|    2020 | 7 345,2**   | 7 174,4* (-170,8 ; -2,33 %) | 7 174,4 (=)  | 7 174,4 (=)   | 7 174,4 (=)   |                            |
|    2021 |             | 8 745,0**                   | 8 745,0* (=) | 8 745,0 (=)   | 8 745,0 (=)   | 8 745,0 (=)                |
|    2022 |             |                             | 10 429,3**   | 10 429,3* (=) | 10 429,3 (=)  | 10 429,3 (=)               |
|    2023 |             |                             |              | 10 404,7**    | 10 404,7* (=) | 10 404,7 (=)               |
|    2024 |             |                             |              |               | 11 380,2**    | 11 381,3* (+1,1 ; +0,01 %) |
|    2025 |             |                             |              |               |               | 11 746,7**                 |

#### Base 2015 — S13, compte des administrations publiques — Impôts courants sur les revenus et le patrimoine (D.5), ressources

Libellé INS : « Impôts courants sur les revenus et le patrimoine ».

|   Année | 2015-2020   | 2017-2021                   | 2018-2022     | 2019-2023     | 2020-2024     | 2021-2025                    |
|--------:|:------------|:----------------------------|:--------------|:--------------|:--------------|:-----------------------------|
|    2015 | 8 046,5     |                             |               |               |               |                              |
|    2016 | 7 613,7     |                             |               |               |               |                              |
|    2017 | 8 650,1     | 8 650,1 (=)                 |               |               |               |                              |
|    2018 | 9 943,9     | 9 943,9 (=)                 | 9 943,9 (=)   |               |               |                              |
|    2019 | 11 539,2*   | 11 491,9 (-47,3 ; -0,41 %)  | 11 491,9 (=)  | 11 491,9 (=)  |               |                              |
|    2020 | 11 596,9**  | 11 634,5* (+37,6 ; +0,32 %) | 11 634,5 (=)  | 11 634,5 (=)  | 11 634,5 (=)  |                              |
|    2021 |             | 12 089,5**                  | 12 089,5* (=) | 12 089,5 (=)  | 12 089,5 (=)  | 12 089,5 (=)                 |
|    2022 |             |                             | 13 622,3**    | 13 622,3* (=) | 13 622,3 (=)  | 13 622,3 (=)                 |
|    2023 |             |                             |               | 16 774,9**    | 16 774,9* (=) | 16 774,9 (=)                 |
|    2024 |             |                             |               |               | 17 248,3**    | 17 421,8* (+173,5 ; +1,01 %) |
|    2025 |             |                             |               |               |               | 17 455,8**                   |

#### Base 2015 — S13, compte des administrations publiques — Cotisations sociales (D.61), ressources

Libellé INS : « Cotisations sociales ».

|   Année | 2015-2020   | 2017-2021                    | 2018-2022     | 2019-2023     | 2020-2024                      | 2021-2025                    |
|--------:|:------------|:-----------------------------|:--------------|:--------------|:-------------------------------|:-----------------------------|
|    2015 | 7 738,0     |                              |               |               |                                |                              |
|    2016 | 8 773,4     |                              |               |               |                                |                              |
|    2017 | 9 345,4     | 9 345,4 (=)                  |               |               |                                |                              |
|    2018 | 9 954,6     | 9 954,6 (=)                  | 9 954,6 (=)   |               |                                |                              |
|    2019 | 11 389,3*   | 11 258,8 (-130,5 ; -1,15 %)  | 11 258,8 (=)  | 11 258,8 (=)  |                                |                              |
|    2020 | 12 516,9**  | 12 313,6* (-203,3 ; -1,62 %) | 12 313,6 (=)  | 12 313,6 (=)  | 12 313,6 (=)                   |                              |
|    2021 |             | 12 887,5**                   | 12 887,5* (=) | 12 887,5 (=)  | 12 887,5 (=)                   | 12 887,5 (=)                 |
|    2022 |             |                              | 13 945,4**    | 13 945,4* (=) | 14 491,4 (+546,0 ; +3,92 %)    | 14 491,4 (=)                 |
|    2023 |             |                              |               | 13 742,1**    | 14 855,2* (+1 113,1 ; +8,10 %) | 14 855,2 (=)                 |
|    2024 |             |                              |               |               | 15 366,6**                     | 15 781,7* (+415,1 ; +2,70 %) |
|    2025 |             |                              |               |               |                                | 15 997,2**                   |

#### Base 2015 — S13, compte des administrations publiques — Prestations sociales en espèces (D.62), emplois

Libellé INS : « Prestations sociales en espece ».

|   Année | 2015-2020   | 2017-2021                    | 2018-2022     | 2019-2023     | 2020-2024                       | 2021-2025                    |
|--------:|:------------|:-----------------------------|:--------------|:--------------|:--------------------------------|:-----------------------------|
|    2015 | 6 484,9     |                              |               |               |                                 |                              |
|    2016 | 7 504,0     |                              |               |               |                                 |                              |
|    2017 | 8 147,7     | 8 147,7 (=)                  |               |               |                                 |                              |
|    2018 | 9 208,5     | 9 208,5 (=)                  | 9 208,5 (=)   |               |                                 |                              |
|    2019 | 10 764,4*   | 10 627,4 (-137,0 ; -1,27 %)  | 10 627,4 (=)  | 10 627,4 (=)  |                                 |                              |
|    2020 | 11 546,2**  | 11 434,6* (-111,6 ; -0,97 %) | 11 434,6 (=)  | 11 434,6 (=)  | 11 434,6 (=)                    |                              |
|    2021 |             | 11 752,7**                   | 11 752,7* (=) | 11 752,7 (=)  | 11 752,7 (=)                    | 11 752,7 (=)                 |
|    2022 |             |                              | 12 161,3**    | 12 161,3* (=) | 13 034,2 (+872,9 ; +7,18 %)     | 13 034,2 (=)                 |
|    2023 |             |                              |               | 12 124,6**    | 13 691,3* (+1 566,7 ; +12,92 %) | 13 691,3 (=)                 |
|    2024 |             |                              |               |               | 13 778,2**                      | 14 255,7* (+477,5 ; +3,47 %) |
|    2025 |             |                              |               |               |                                 | 15 074,6**                   |

#### Base 2015 — S13, compte des administrations publiques — Rémunération des salariés (D.1), emplois

Libellé INS : « Rémunération des salariés ».

|   Année | 2015-2020   | 2017-2021                    | 2018-2022     | 2019-2023     | 2020-2024                   | 2021-2025                    |
|--------:|:------------|:-----------------------------|:--------------|:--------------|:----------------------------|:-----------------------------|
|    2015 | 12 427,2    |                              |               |               |                             |                              |
|    2016 | 14 049,0    |                              |               |               |                             |                              |
|    2017 | 15 368,7    | 15 368,7 (=)                 |               |               |                             |                              |
|    2018 | 16 176,1    | 16 176,1 (=)                 | 16 176,1 (=)  |               |                             |                              |
|    2019 | 18 008,2*   | 18 082,5 (+74,3 ; +0,41 %)   | 18 082,5 (=)  | 18 082,5 (=)  |                             |                              |
|    2020 | 20 779,2**  | 20 508,6* (-270,6 ; -1,30 %) | 20 508,6 (=)  | 20 508,6 (=)  | 20 508,6 (=)                |                              |
|    2021 |             | 21 710,6**                   | 21 710,6* (=) | 21 710,6 (=)  | 21 710,6 (=)                | 21 710,6 (=)                 |
|    2022 |             |                              | 22 607,3**    | 22 607,3* (=) | 22 629,9 (+22,6 ; +0,10 %)  | 22 629,9 (=)                 |
|    2023 |             |                              |               | 23 015,1**    | 22 945,6* (-69,5 ; -0,30 %) | 22 945,6 (=)                 |
|    2024 |             |                              |               |               | 23 733,8**                  | 23 838,2* (+104,4 ; +0,44 %) |
|    2025 |             |                              |               |               |                             | 24 834,3**                   |

#### Base 2015 — S13, compte des administrations publiques — FBCF (P.51g), emplois

Libellé INS : « Formation Brute de capitale Fixe ».

|   Année | 2015-2020   | 2017-2021                  | 2018-2022    | 2019-2023    | 2020-2024                 | 2021-2025                   |
|--------:|:------------|:---------------------------|:-------------|:-------------|:--------------------------|:----------------------------|
|    2015 | 4 622,0     |                            |              |              |                           |                             |
|    2016 | 5 009,7     |                            |              |              |                           |                             |
|    2017 | 5 302,7     | 5 302,7 (=)                |              |              |                           |                             |
|    2018 | 5 198,7     | 5 198,7 (=)                | 5 198,7 (=)  |              |                           |                             |
|    2019 | 4 974,9*    | 4 981,6 (+6,7 ; +0,13 %)   | 4 981,6 (=)  | 4 981,6 (=)  |                           |                             |
|    2020 | 5 412,4**   | 5 479,1* (+66,7 ; +1,23 %) | 5 479,1 (=)  | 5 479,1 (=)  | 5 479,1 (=)               |                             |
|    2021 |             | 5 052,6**                  | 5 052,6* (=) | 5 052,6 (=)  | 5 052,6 (=)               | 5 052,6 (=)                 |
|    2022 |             |                            | 4 649,7**    | 4 649,7* (=) | 4 653,3 (+3,6 ; +0,08 %)  | 4 653,3 (=)                 |
|    2023 |             |                            |              | 5 343,2**    | 5 346,0* (+2,8 ; +0,05 %) | 5 346,0 (=)                 |
|    2024 |             |                            |              |              | 6 025,8**                 | 6 190,7* (+164,9 ; +2,74 %) |
|    2025 |             |                            |              |              |                           | 5 769,2**                   |

#### Base 2015 — S1, économie totale (TEE) — Impôts courants sur les revenus et le patrimoine (D.5), ressources

Libellé INS : « Impôts courants sur les revenus et le patrimoine ».

|   Année | 2015-2020   | 2017-2021                   | 2018-2022     | 2019-2023     | 2020-2024     | 2021-2025                    |
|--------:|:------------|:----------------------------|:--------------|:--------------|:--------------|:-----------------------------|
|    2015 | 8 046,5     |                             |               |               |               |                              |
|    2016 | 7 613,7     |                             |               |               |               |                              |
|    2017 | 8 650,1     | 8 650,1 (=)                 |               |               |               |                              |
|    2018 | 9 943,9     | 9 943,9 (=)                 | 9 943,9 (=)   |               |               |                              |
|    2019 | 11 539,2*   | 11 491,9 (-47,3 ; -0,41 %)  | 11 491,9 (=)  | 11 491,9 (=)  |               |                              |
|    2020 | 11 596,9**  | 11 634,5* (+37,6 ; +0,32 %) | 11 634,5 (=)  | 11 634,5 (=)  | 11 634,5 (=)  |                              |
|    2021 |             | 12 089,5**                  | 12 089,5* (=) | 12 089,5 (=)  | 12 089,5 (=)  | 12 089,5 (=)                 |
|    2022 |             |                             | 13 622,3**    | 13 622,3* (=) | 13 622,3 (=)  | 13 622,3 (=)                 |
|    2023 |             |                             |               | 16 774,9**    | 16 774,9* (=) | 16 774,9 (=)                 |
|    2024 |             |                             |               |               | 17 248,3**    | 17 421,8* (+173,5 ; +1,01 %) |
|    2025 |             |                             |               |               |               | 17 455,8**                   |

#### Base 2015 — S1, économie totale (TEE) — Cotisations sociales (D.61), ressources

Libellé INS : « Contributions sociales distribution ».

|   Année | 2015-2020   | 2017-2021                    | 2018-2022                   | 2019-2023                    | 2020-2024                      | 2021-2025                    |
|--------:|:------------|:-----------------------------|:----------------------------|:-----------------------------|:-------------------------------|:-----------------------------|
|    2015 | 8 312,9     |                              |                             |                              |                                |                              |
|    2016 | 9 441,6     |                              |                             |                              |                                |                              |
|    2017 | 10 176,9    | 10 176,9 (=)                 |                             |                              |                                |                              |
|    2018 | 10 870,3    | 10 870,3 (=)                 | 10 870,3 (=)                |                              |                                |                              |
|    2019 | 12 358,6*   | 12 228,1 (-130,5 ; -1,06 %)  | 12 228,1 (=)                | 12 228,1 (=)                 |                                |                              |
|    2020 | 13 505,2**  | 13 314,1* (-191,1 ; -1,42 %) | 13 272,2 (-41,9 ; -0,31 %)  | 13 272,2 (=)                 | 13 272,2 (=)                   |                              |
|    2021 |             | 13 939,6**                   | 13 964,5* (+24,9 ; +0,18 %) | 13 970,4 (+5,9 ; +0,04 %)    | 13 970,4 (=)                   | 13 970,4 (=)                 |
|    2022 |             |                              | 15 184,0**                  | 15 291,2* (+107,2 ; +0,71 %) | 15 839,9 (+548,7 ; +3,59 %)    | 15 839,9 (=)                 |
|    2023 |             |                              |                             | 15 400,2**                   | 16 593,3* (+1 193,1 ; +7,75 %) | 16 594,3 (+1,0 ; +0,01 %)    |
|    2024 |             |                              |                             |                              | 17 155,9**                     | 17 650,1* (+494,2 ; +2,88 %) |
|    2025 |             |                              |                             |                              |                                | 17 941,5**                   |

#### Base 2015 — S1, économie totale (TEE) — Prestations sociales en espèces (D.62), emplois

Libellé INS : « distribution Prestations sociales en espece ».

|   Année | 2015-2020   | 2017-2021                   | 2018-2022                   | 2019-2023                    | 2020-2024                       | 2021-2025                    |
|--------:|:------------|:----------------------------|:----------------------------|:-----------------------------|:--------------------------------|:-----------------------------|
|    2015 | 7 059,8     |                             |                             |                              |                                 |                              |
|    2016 | 8 172,2     |                             |                             |                              |                                 |                              |
|    2017 | 8 979,1     | 8 979,1 (=)                 |                             |                              |                                 |                              |
|    2018 | 10 124,3    | 10 124,3 (=)                | 10 124,3 (=)                |                              |                                 |                              |
|    2019 | 11 733,7*   | 11 596,7 (-137,0 ; -1,17 %) | 11 596,7 (=)                | 11 596,7 (=)                 |                                 |                              |
|    2020 | 12 534,6**  | 12 435,2* (-99,4 ; -0,79 %) | 12 393,3 (-41,9 ; -0,34 %)  | 12 393,3 (=)                 | 12 393,3 (=)                    |                              |
|    2021 |             | 12 804,8**                  | 12 829,7* (+24,9 ; +0,19 %) | 12 835,6 (+5,9 ; +0,05 %)    | 12 835,6 (=)                    | 12 835,6 (=)                 |
|    2022 |             |                             | 13 399,9**                  | 13 507,1* (+107,2 ; +0,80 %) | 14 382,7 (+875,6 ; +6,48 %)     | 14 382,7 (=)                 |
|    2023 |             |                             |                             | 13 782,6**                   | 15 429,4* (+1 646,8 ; +11,95 %) | 15 430,4 (+1,0 ; +0,01 %)    |
|    2024 |             |                             |                             |                              | 15 567,5**                      | 16 124,0* (+556,5 ; +3,57 %) |
|    2025 |             |                             |                             |                              |                                 | 17 019,0**                   |

#### Base 2015 — S1, économie totale (TEE) — Rémunération des salariés (D.1), emplois

Libellé INS : « Rémunération des salariés ».

|   Année | 2015-2020   | 2017-2021                      | 2018-2022                    | 2019-2023                    | 2020-2024                      | 2021-2025                    |
|--------:|:------------|:-------------------------------|:-----------------------------|:-----------------------------|:-------------------------------|:-----------------------------|
|    2015 | 35 572,6    |                                |                              |                              |                                |                              |
|    2016 | 38 048,0    |                                |                              |                              |                                |                              |
|    2017 | 41 892,0    | 41 892,0 (=)                   |                              |                              |                                |                              |
|    2018 | 44 982,5    | 44 982,5 (=)                   | 44 982,5 (=)                 |                              |                                |                              |
|    2019 | 47 604,5*   | 47 687,9 (+83,4 ; +0,18 %)     | 47 687,9 (=)                 | 47 687,9 (=)                 |                                |                              |
|    2020 | 50 242,1**  | 51 561,2* (+1 319,1 ; +2,63 %) | 51 558,5 (-2,7 ; -0,01 %)    | 51 558,5 (=)                 | 51 558,5 (=)                   |                              |
|    2021 |             | 55 116,8**                     | 55 567,5* (+450,7 ; +0,82 %) | 55 588,7 (+21,2 ; +0,04 %)   | 55 588,7 (=)                   | 55 588,7 (=)                 |
|    2022 |             |                                | 59 588,7**                   | 59 736,2* (+147,5 ; +0,25 %) | 60 023,6 (+287,4 ; +0,48 %)    | 60 023,6 (=)                 |
|    2023 |             |                                |                              | 63 648,1**                   | 65 835,4* (+2 187,3 ; +3,44 %) | 66 060,3 (+224,9 ; +0,34 %)  |
|    2024 |             |                                |                              |                              | 69 234,9**                     | 69 941,0* (+706,1 ; +1,02 %) |
|    2025 |             |                                |                              |                              |                                | 73 201,8**                   |

#### Base 2015 — S1, économie totale (TEE) — FBCF (P.51g), emplois

Libellé INS : « Formation Brute de capitale Fixe ».

|   Année | 2015-2020   | 2017-2021                   | 2018-2022                   | 2019-2023                   | 2020-2024                   | 2021-2025                   |
|--------:|:------------|:----------------------------|:----------------------------|:----------------------------|:----------------------------|:----------------------------|
|    2015 | 18 841,8    |                             |                             |                             |                             |                             |
|    2016 | 19 531,5    |                             |                             |                             |                             |                             |
|    2017 | 20 449,5    | 20 449,5 (=)                |                             |                             |                             |                             |
|    2018 | 22 146,1    | 22 146,1 (=)                | 22 146,1 (=)                |                             |                             |                             |
|    2019 | 23 898,7*   | 23 898,7 (=)                | 23 898,7 (=)                | 23 898,7 (=)                |                             |                             |
|    2020 | 18 890,4**  | 18 953,5* (+63,1 ; +0,33 %) | 18 935,8 (-17,7 ; -0,09 %)  | 18 935,8 (=)                | 18 935,8 (=)                |                             |
|    2021 |             | 20 838,8**                  | 20 857,6* (+18,8 ; +0,09 %) | 20 857,6 (=)                | 20 857,6 (=)                | 20 857,6 (=)                |
|    2022 |             |                             | 22 787,2**                  | 22 741,9* (-45,3 ; -0,20 %) | 22 750,1 (+8,2 ; +0,04 %)   | 22 750,1 (=)                |
|    2023 |             |                             |                             | 23 542,6**                  | 23 563,4* (+20,8 ; +0,09 %) | 23 537,2 (-26,2 ; -0,11 %)  |
|    2024 |             |                             |                             |                             | 24 302,2**                  | 24 348,5* (+46,3 ; +0,19 %) |
|    2025 |             |                             |                             |                             |                             | 26 456,8**                  |

### 5.5 Tableaux année × éditions, base 1997 (S13)

L'année 2010 de l'édition 2009-2013 est un aller-retour (§ 4, point 2). Les ressources de 2009-2013 sont
rangées sous leurs vraies années (§ 4, point 1).

#### Base 1997 — S13, compte des administrations publiques — TVA non déductible (D.211), ressources

Libellé INS : « TVA non déductible ».

|   Année | 2005-2009   | 2006-2010                  | 2007-2011                   | 2008-2012                  | 2009-2013                   | 2010-2014                 | 2011-2015                  | 2012-2016                  | 2013-2017    |
|--------:|:------------|:---------------------------|:----------------------------|:---------------------------|:----------------------------|:--------------------------|:---------------------------|:---------------------------|:-------------|
|    2005 | 2 307,5     |                            |                             |                            |                             |                           |                            |                            |              |
|    2006 | 2 486,6     | 2 486,6 (=)                |                             |                            |                             |                           |                            |                            |              |
|    2007 | 2 659,3     | 2 659,3 (=)                | 2 659,3 (=)                 |                            |                             |                           |                            |                            |              |
|    2008 | 3 331,3*    | 3 331,3 (=)                | 3 331,3 (=)                 | 3 331,3 (=)                |                             |                           |                            |                            |              |
|    2009 | 3 399,7**   | 3 419,2* (+19,5 ; +0,57 %) | 3 419,2 (=)                 | 3 419,2 (=)                | 3 419,2 (=)                 |                           |                            |                            |              |
|    2010 |             | 3 834,4**                  | 3 681,3* (-153,1 ; -3,99 %) | 3 750,6 (+69,3 ; +1,88 %)  | 3 681,3 (-69,3 ; -1,85 %)   | 3 750,6 (+69,3 ; +1,88 %) |                            |                            |              |
|    2011 |             |                            | 3 815,2**                   | 3 891,6* (+76,4 ; +2,00 %) | 3 891,6 (=)                 | 3 891,6 (=)               | 3 891,6 (=)                |                            |              |
|    2012 |             |                            |                             | 4 423,6**                  | 4 285,3* (-138,3 ; -3,13 %) | 4 285,3 (=)               | 4 285,3 (=)                | 4 285,3 (=)                |              |
|    2013 |             |                            |                             |                            | 4 457,2**                   | 4 459,8* (+2,6 ; +0,06 %) | 4 515,6 (+55,8 ; +1,25 %)  | 4 515,6 (=)                | 4 515,6 (=)  |
|    2014 |             |                            |                             |                            |                             | 5 116,1**                 | 5 128,7* (+12,6 ; +0,25 %) | 5 109,0 (-19,7 ; -0,38 %)  | 5 109,0 (=)  |
|    2015 |             |                            |                             |                            |                             |                           | 5 003,2**                  | 5 020,5* (+17,3 ; +0,35 %) | 5 020,5 (=)  |
|    2016 |             |                            |                             |                            |                             |                           |                            | 5 148,2**                  | 5 148,2* (=) |
|    2017 |             |                            |                             |                            |                             |                           |                            |                            | 6 176,8**    |

#### Base 1997 — S13, compte des administrations publiques — Impôts courants sur les revenus et le patrimoine (D.5), ressources

Libellé INS : « Impôts courants sur les revenus et le patrimoine ».

|   Année | 2005-2009   | 2006-2010                   | 2007-2011                   | 2008-2012                   | 2009-2013                   | 2010-2014                  | 2011-2015                  | 2012-2016                 | 2013-2017    |
|--------:|:------------|:----------------------------|:----------------------------|:----------------------------|:----------------------------|:---------------------------|:---------------------------|:--------------------------|:-------------|
|    2005 | 2 960,7     |                             |                             |                             |                             |                            |                            |                           |              |
|    2006 | 3 210,3     | 3 210,3 (=)                 |                             |                             |                             |                            |                            |                           |              |
|    2007 | 3 823,3     | 3 823,3 (=)                 | 3 823,3 (=)                 |                             |                             |                            |                            |                           |              |
|    2008 | 4 280,2*    | 4 280,2 (=)                 | 4 280,2 (=)                 | 4 280,2 (=)                 |                             |                            |                            |                           |              |
|    2009 | 4 724,2**   | 4 902,4* (+178,2 ; +3,77 %) | 4 904,0 (+1,6 ; +0,03 %)    | 4 904,0 (=)                 | 4 904,0 (=)                 |                            |                            |                           |              |
|    2010 |             | 5 135,6**                   | 5 327,4* (+191,8 ; +3,73 %) | 5 323,3 (-4,1 ; -0,08 %)    | 5 327,4 (+4,1 ; +0,08 %)    | 5 323,3 (-4,1 ; -0,08 %)   |                            |                           |              |
|    2011 |             |                             | 6 077,6**                   | 5 919,6* (-158,0 ; -2,60 %) | 5 888,7 (-30,9 ; -0,52 %)   | 5 888,7 (=)                | 5 888,7 (=)                |                           |              |
|    2012 |             |                             |                             | 6 049,0**                   | 6 286,7* (+237,7 ; +3,93 %) | 6 312,8 (+26,1 ; +0,42 %)  | 6 312,8 (=)                | 6 312,8 (=)               |              |
|    2013 |             |                             |                             |                             | 6 958,2**                   | 6 932,5* (-25,7 ; -0,37 %) | 6 951,8 (+19,3 ; +0,28 %)  | 6 951,8 (=)               | 6 951,8 (=)  |
|    2014 |             |                             |                             |                             |                             | 7 841,6**                  | 7 778,6* (-63,0 ; -0,80 %) | 7 778,6 (=)               | 7 778,6 (=)  |
|    2015 |             |                             |                             |                             |                             |                            | 8 049,1**                  | 8 046,5* (-2,6 ; -0,03 %) | 8 046,5 (=)  |
|    2016 |             |                             |                             |                             |                             |                            |                            | 7 613,7**                 | 7 613,7* (=) |
|    2017 |             |                             |                             |                             |                             |                            |                            |                           | 7 650,1**    |

#### Base 1997 — S13, compte des administrations publiques — Cotisations sociales (D.61), ressources

Libellé INS : « Cotisations sociales ».

|   Année | 2005-2009   | 2006-2010                    | 2007-2011                   | 2008-2012                  | 2009-2013                 | 2010-2014                   | 2011-2015    | 2012-2016    | 2013-2017    |
|--------:|:------------|:-----------------------------|:----------------------------|:---------------------------|:--------------------------|:----------------------------|:-------------|:-------------|:-------------|
|    2005 | 2 646,4     |                              |                             |                            |                           |                             |              |              |              |
|    2006 | 2 858,3     | 2 858,3 (=)                  |                             |                            |                           |                             |              |              |              |
|    2007 | 2 995,5     | 2 995,5 (=)                  | 2 995,5 (=)                 |                            |                           |                             |              |              |              |
|    2008 | 3 772,0*    | 3 813,8 (+41,8 ; +1,11 %)    | 3 813,8 (=)                 | 3 813,8 (=)                |                           |                             |              |              |              |
|    2009 | 3 929,9**   | 4 357,7* (+427,8 ; +10,89 %) | 4 225,4 (-132,3 ; -3,04 %)  | 4 225,4 (=)                | 4 225,4 (=)               |                             |              |              |              |
|    2010 |             | 4 856,6**                    | 4 738,9* (-117,7 ; -2,42 %) | 4 733,5 (-5,4 ; -0,11 %)   | 4 738,9 (+5,4 ; +0,11 %)  | 4 733,5 (-5,4 ; -0,11 %)    |              |              |              |
|    2011 |             |                              | 5 252,5**                   | 5 329,9* (+77,4 ; +1,47 %) | 5 329,6 (-0,3 ; -0,01 %)  | 5 329,6 (=)                 | 5 329,6 (=)  |              |              |
|    2012 |             |                              |                             | 5 885,1**                  | 5 884,7* (-0,4 ; -0,01 %) | 5 954,5 (+69,8 ; +1,19 %)   | 5 954,5 (=)  | 5 954,5 (=)  |              |
|    2013 |             |                              |                             |                            | 6 371,7**                 | 6 630,9* (+259,2 ; +4,07 %) | 6 630,9 (=)  | 6 630,9 (=)  | 6 630,9 (=)  |
|    2014 |             |                              |                             |                            |                           | 7 041,1**                   | 7 041,1* (=) | 7 041,1 (=)  | 7 041,1 (=)  |
|    2015 |             |                              |                             |                            |                           |                             | 7 738,0**    | 7 738,0* (=) | 7 738,0 (=)  |
|    2016 |             |                              |                             |                            |                           |                             |              | 8 773,4**    | 8 773,4* (=) |
|    2017 |             |                              |                             |                            |                           |                             |              |              | 9 345,4**    |

#### Base 1997 — S13, compte des administrations publiques — Prestations sociales en espèces (D.62), emplois

Libellé INS : « Prestations sociales en espece ».

|   Année | 2005-2009   | 2006-2010                  | 2007-2011                  | 2008-2012                   | 2009-2013                  | 2010-2014                  | 2011-2015    | 2012-2016                 | 2013-2017    |
|--------:|:------------|:---------------------------|:---------------------------|:----------------------------|:---------------------------|:---------------------------|:-------------|:--------------------------|:-------------|
|    2005 | 1 942,4     |                            |                            |                             |                            |                            |              |                           |              |
|    2006 | 1 960,0     | 1 960,0 (=)                |                            |                             |                            |                            |              |                           |              |
|    2007 | 2 120,5     | 2 120,5 (=)                | 2 120,5 (=)                |                             |                            |                            |              |                           |              |
|    2008 | 3 014,4*    | 3 056,2 (+41,8 ; +1,39 %)  | 3 056,2 (=)                | 3 056,2 (=)                 |                            |                            |              |                           |              |
|    2009 | 3 327,3**   | 3 274,4* (-52,9 ; -1,59 %) | 3 270,4 (-4,0 ; -0,12 %)   | 3 270,4 (=)                 | 3 270,4 (=)                |                            |              |                           |              |
|    2010 |             | 3 720,7**                  | 3 682,1* (-38,6 ; -1,04 %) | 3 666,0 (-16,1 ; -0,44 %)   | 3 682,1 (+16,1 ; +0,44 %)  | 3 666,0 (-16,1 ; -0,44 %)  |              |                           |              |
|    2011 |             |                            | 4 125,0**                  | 4 226,8* (+101,8 ; +2,47 %) | 4 238,9 (+12,1 ; +0,29 %)  | 4 238,9 (=)                | 4 238,9 (=)  |                           |              |
|    2012 |             |                            |                            | 4 811,9**                   | 4 828,8* (+16,9 ; +0,35 %) | 4 770,3 (-58,5 ; -1,21 %)  | 4 770,3 (=)  | 4 770,3 (=)               |              |
|    2013 |             |                            |                            |                             | 5 115,5**                  | 5 171,6* (+56,1 ; +1,10 %) | 5 171,6 (=)  | 5 171,6 (=)               | 5 171,6 (=)  |
|    2014 |             |                            |                            |                             |                            | 5 708,9**                  | 5 708,9* (=) | 5 708,9 (=)               | 5 708,9 (=)  |
|    2015 |             |                            |                            |                             |                            |                            | 6 482,9**    | 6 484,9* (+2,0 ; +0,03 %) | 6 484,9 (=)  |
|    2016 |             |                            |                            |                             |                            |                            |              | 7 504,0**                 | 7 504,0* (=) |
|    2017 |             |                            |                            |                             |                            |                            |              |                           | 8 147,7**    |

#### Base 1997 — S13, compte des administrations publiques — Rémunération des salariés (D.1), emplois

Libellé INS : « Rémunération des salariés ».

|   Année | 2005-2009   | 2006-2010                 | 2007-2011                  | 2008-2012                  | 2009-2013                  | 2010-2014                | 2011-2015                  | 2012-2016                 | 2013-2017     |
|--------:|:------------|:--------------------------|:---------------------------|:---------------------------|:---------------------------|:-------------------------|:---------------------------|:--------------------------|:--------------|
|    2005 | 5 017,2     |                           |                            |                            |                            |                          |                            |                           |               |
|    2006 | 5 370,3     | 5 370,3 (=)               |                            |                            |                            |                          |                            |                           |               |
|    2007 | 5 832,9     | 5 832,9 (=)               | 5 832,9 (=)                |                            |                            |                          |                            |                           |               |
|    2008 | 6 297,2*    | 6 297,2 (=)               | 6 297,2 (=)                | 6 297,2 (=)                |                            |                          |                            |                           |               |
|    2009 | 6 885,8**   | 6 881,6* (-4,2 ; -0,06 %) | 6 981,9 (+100,3 ; +1,46 %) | 6 981,9 (=)                | 6 981,9 (=)                |                          |                            |                           |               |
|    2010 |             | 7 447,8**                 | 7 519,4* (+71,6 ; +0,96 %) | 7 527,8 (+8,4 ; +0,11 %)   | 7 519,4 (-8,4 ; -0,11 %)   | 7 527,8 (+8,4 ; +0,11 %) |                            |                           |               |
|    2011 |             |                           | 8 487,1**                  | 8 512,8* (+25,7 ; +0,30 %) | 8 499,9 (-12,9 ; -0,15 %)  | 8 499,9 (=)              | 8 499,9 (=)                |                           |               |
|    2012 |             |                           |                            | 9 514,8**                  | 9 501,5* (-13,3 ; -0,14 %) | 9 501,5 (=)              | 9 501,5 (=)                | 9 501,5 (=)               |               |
|    2013 |             |                           |                            |                            | 10 424,7**                 | 10 424,7* (=)            | 10 424,8 (=)               | 10 424,8 (=)              | 10 424,8 (=)  |
|    2014 |             |                           |                            |                            |                            | 11 409,7**               | 11 409,4* (-0,3 ; -0,00 %) | 11 409,3 (-0,1 ; -0,00 %) | 11 409,3 (=)  |
|    2015 |             |                           |                            |                            |                            |                          | 12 427,2**                 | 12 427,2* (=)             | 12 427,2 (=)  |
|    2016 |             |                           |                            |                            |                            |                          |                            | 14 049,0**                | 14 049,0* (=) |
|    2017 |             |                           |                            |                            |                            |                          |                            |                           | 15 368,7**    |

#### Base 1997 — S13, compte des administrations publiques — FBCF (P.51g), emplois

Libellé INS : « Formation Brute de capitale Fixe ».

|   Année | 2005-2009   | 2006-2010                   | 2007-2011                   | 2008-2012                  | 2009-2013                  | 2010-2014                   | 2011-2015                   | 2012-2016                 | 2013-2017    |
|--------:|:------------|:----------------------------|:----------------------------|:---------------------------|:---------------------------|:----------------------------|:----------------------------|:--------------------------|:-------------|
|    2005 | 1 706,4     |                             |                             |                            |                            |                             |                             |                           |              |
|    2006 | 1 801,9     | 1 801,9 (=)                 |                             |                            |                            |                             |                             |                           |              |
|    2007 | 1 949,9     | 1 949,9 (=)                 | 1 949,9 (=)                 |                            |                            |                             |                             |                           |              |
|    2008 | 2 254,2*    | 2 254,2 (=)                 | 2 254,2 (=)                 | 2 254,2 (=)                |                            |                             |                             |                           |              |
|    2009 | 2 776,1**   | 2 950,2* (+174,1 ; +6,27 %) | 2 754,9 (-195,3 ; -6,62 %)  | 2 754,9 (=)                | 2 754,9 (=)                |                             |                             |                           |              |
|    2010 |             | 3 136,6**                   | 2 984,4* (-152,2 ; -4,85 %) | 3 002,9 (+18,5 ; +0,62 %)  | 2 984,4 (-18,5 ; -0,62 %)  | 3 002,9 (+18,5 ; +0,62 %)   |                             |                           |              |
|    2011 |             |                             | 3 252,1**                   | 3 194,4* (-57,7 ; -1,77 %) | 3 197,2 (+2,8 ; +0,09 %)   | 3 197,2 (=)                 | 3 197,2 (=)                 |                           |              |
|    2012 |             |                             |                             | 3 639,4**                  | 3 674,1* (+34,7 ; +0,95 %) | 3 558,5 (-115,6 ; -3,15 %)  | 3 558,5 (=)                 | 3 558,5 (=)               |              |
|    2013 |             |                             |                             |                            | 3 801,6**                  | 3 514,6* (-287,0 ; -7,55 %) | 3 438,2 (-76,4 ; -2,17 %)   | 3 438,2 (=)               | 3 438,2 (=)  |
|    2014 |             |                             |                             |                            |                            | 3 659,9**                   | 3 505,1* (-154,8 ; -4,23 %) | 3 505,1 (=)               | 3 505,1 (=)  |
|    2015 |             |                             |                             |                            |                            |                             | 3 983,9**                   | 3 981,5* (-2,4 ; -0,06 %) | 3 981,5 (=)  |
|    2016 |             |                             |                             |                            |                            |                             |                             | 4 361,6**                 | 4 361,6* (=) |
|    2017 |             |                             |                             |                            |                            |                             |                             |                           | 4 529,0**    |

### 5.6 Tableaux année × éditions, base 1983 (S13, brouillon)

L'édition 2003-2007 n'est pas lue. Le couple 2002-2006 → 2004-2008 enjambe donc une édition : ce sont
les transitions « prov. → déf. » de la base 1983. Les libellés sont ceux du SCN 1968, et leur
rattachement aux codes du SCN 2008 est à valider.

#### Base 1983 — S13, compte des administrations publiques — « Impôts directs » (SCN 1968, ≈ D.5, à valider), ressources

Libellé INS : « Impôts directs ».

|   Année | 2001-2005   | 2002-2006                 | 2004-2008                |
|--------:|:------------|:--------------------------|:-------------------------|
|    2001 | 1 877,1     |                           |                          |
|    2002 | 2 078,5     | 2 078,5 (=)               |                          |
|    2003 | 2 230,2     | 2 230,2 (=)               |                          |
|    2004 | 2 449,7*    | 2 449,7 (=)               | 2 449,7 (=)              |
|    2005 | 2 947,3**   | 2 955,5* (+8,2 ; +0,28 %) | 2 947,3 (-8,2 ; -0,28 %) |
|    2006 |             | 3 204,7**                 | 3 204,7 (=)              |
|    2007 |             |                           | 3 771,5*                 |
|    2008 |             |                           | 4 630,8**                |

#### Base 1983 — S13, compte des administrations publiques — « Cotisations sociales » (SCN 1968, ≈ D.61, à valider), ressources

Libellé INS : « Cotisations sociales ».

|   Année | 2001-2005   | 2002-2006                  | 2004-2008                 |
|--------:|:------------|:---------------------------|:--------------------------|
|    2001 | 1 947,3     |                            |                           |
|    2002 | 2 095,2     | 2 095,2 (=)                |                           |
|    2003 | 2 269,1     | 2 269,1 (=)                |                           |
|    2004 | 2 478,9*    | 2 478,9 (=)                | 2 478,9 (=)               |
|    2005 | 2 702,4**   | 2 633,0* (-69,4 ; -2,57 %) | 2 623,5 (-9,5 ; -0,36 %)  |
|    2006 |             | 2 785,7**                  | 2 822,1 (+36,4 ; +1,31 %) |
|    2007 |             |                            | 2 983,2*                  |
|    2008 |             |                            | 3 121,1**                 |

#### Base 1983 — S13, compte des administrations publiques — « Prestations sociales » (SCN 1968, ≈ D.62, espèces non distinguées, à valider), emplois

Libellé INS : « Prestations sociales ».

|   Année | 2001-2005   | 2002-2006                  | 2004-2008                  |
|--------:|:------------|:---------------------------|:---------------------------|
|    2001 | 1 652,1     |                            |                            |
|    2002 | 1 802,8     | 1 802,8 (=)                |                            |
|    2003 | 2 000,3     | 2 000,3 (=)                |                            |
|    2004 | 2 245,7*    | 2 245,7 (=)                | 2 245,7 (=)                |
|    2005 | 2 474,4**   | 2 416,6* (-57,8 ; -2,34 %) | 2 409,9 (-6,7 ; -0,28 %)   |
|    2006 |             | 2 561,3**                  | 2 417,8 (-143,5 ; -5,60 %) |
|    2007 |             |                            | 2 620,0*                   |
|    2008 |             |                            | 2 768,3**                  |

#### Base 1983 — S13, compte des administrations publiques — « Rémunération des salariés » (SCN 1968, ≈ D.1), emplois

Libellé INS : « Rémunération des salariés ».

|   Année | 2001-2005   | 2002-2006                  | 2004-2008                 |
|--------:|:------------|:---------------------------|:--------------------------|
|    2001 | 3 815,9     |                            |                           |
|    2002 | 4 070,8     | 4 070,8 (=)                |                           |
|    2003 | 4 328,7     | 4 328,7 (=)                |                           |
|    2004 | 4 616,3*    | 4 659,7 (+43,4 ; +0,94 %)  | 4 659,7 (=)               |
|    2005 | 4 985,8**   | 5 004,8* (+19,0 ; +0,38 %) | 5 017,2 (+12,4 ; +0,25 %) |
|    2006 |             | 5 329,0**                  | 5 370,3 (+41,3 ; +0,78 %) |
|    2007 |             |                            | 5 795,4*                  |
|    2008 |             |                            | 6 247,5**                 |

#### Base 1983 — S13, compte des administrations publiques — « Formation brute de capital fixe » (SCN 1968, ≈ P.51g), emplois

Libellé INS : « Formation brute de capital fixe ».

|   Année | 2001-2005   | 2002-2006                  | 2004-2008                 |
|--------:|:------------|:---------------------------|:--------------------------|
|    2001 | 1 699,3     |                            |                           |
|    2002 | 1 654,6     | 1 654,6 (=)                |                           |
|    2003 | 1 669,9     | 1 669,9 (=)                |                           |
|    2004 | 1 724,7*    | 1 794,7 (+70,0 ; +4,06 %)  | 1 794,7 (=)               |
|    2005 | 1 692,1**   | 1 676,4* (-15,7 ; -0,93 %) | 1 676,4 (=)               |
|    2006 |             | 1 718,0**                  | 1 771,9 (+53,9 ; +3,14 %) |
|    2007 |             |                            | 1 868,0*                  |
|    2008 |             |                            | 2 222,7**                 |

## 6. Éditions manquantes ou non lues

L'ordre de recherche, le 29/11/2026, a été le suivant :
1. le catalogue de l'entrepôt (`sources/ins-publications-urls.csv`, `ins-portal-manifest.csv`,
   `ins-comptes-nationaux-portail.md`, `ins-comptes-nationaux-publications.md`, `chercher-des-donnees-tunisie.md`) ;
2. les pages de l'INS ;
3. Wayback CDX.

| Manque | Statut | Recherches |
|---|---|---|
| **2014-2018, 2015-2019, 2016-2020 (base 1997), en PDF** | **Pas de PDF en ligne à l'INS.** À la place, la page « Les comptes de la Nation en 2018 » met en ligne un classeur, téléchargé (ligne suivante) | Catalogue : aucune ligne. `https://www.ins.tn/publication/les-comptes-de-la-nation-2014-2018`, `…-2015-2019`, `…-2016-2020` renvoient HTTP 500, comme `…-2015-2020`, page que le catalogue sait exister : le 500 ne prouve donc rien seul. Wayback CDX `ins.tn/publication/les-comptes-de-la-nation*` (29/11/2026) : aucune capture de ces trois adresses ; les pages capturées sont 2001-2005 à 2013-2017, 2015-2020-base-2015, 2017-2021 à 2020-2024, et `…-en-2018`. Le CDX de `ins.tn/publication/les-comptes-nationaux*` ne donne que `…-changent-de-base` |
| **« Les comptes de la Nation en 2018 »** (`https://www.ins.tn/publication/les-comptes-de-la-nation-en-2018`) | **Téléchargé ce jour.** Le catalogue n'en contenait aucune trace : `ins-publications-urls.csv` donne la page « sans PDF », et la pièce est un `.xls`. Fichier : `~/projets/tunisia-data/data/raw/ins-publications/comptes-de-la-nation-en-2018/site_2018_1.xls`, depuis `https://www.ins.tn/sites/default/files-ftp3/files/publication/pdf/site%202018%20_1.xls`, collecté le 29/11/2026, 111 104 octets, SHA-256 `d439fd0e9b9b4f13d57124bed10f7d489c27fe757eaa54a0aa482efc66fe5bcf`. Le fichier est ignoré par git (`.git/info/exclude`) | Résumé de la page : « l'INS a publié les comptes révisés pour l'année 2016 (résultats définitifs), l'année 2017 (résultats semi-définitifs) et 2018 (résultats provisoires) ». Contenu : une feuille, 420 lignes, 2014-2018 — PIB et emplois en prix courants et en prix de l'année précédente, VA par secteur d'activité, FBCF par domaine. **Pas de compte des secteurs institutionnels.** Il ne mesure donc aucune des six opérations en S13 |
| Édition 2003-2007 (base 1983) | Entreposée, **non lue** (couche texte à police décalée) | Lacune de lecture, pas d'édition manquante. Elle donnerait la transition prov. → semi-déf. de 2006 et semi-déf. → déf. de 2005 en base 1983 |
| Éditions avant 2001-2005 (base 1983) | Non trouvées en ligne | Le CDX ne capture aucune page `les-comptes-de-la-nation-` antérieure à 2001-2005 ; aucune ligne au catalogue. Elles seraient à chercher en version papier (bibliothèque de l'INS) |
| Seconde édition 2015-2020 | N'existe pas dans l'entrepôt | Les deux fichiers 2015-2020 ont la même empreinte. La page `…-2015-2020`, distincte de `…-2015-2020-base-2015`, n'expose aucun PDF (catalogue) |

**Ligne de catalogue à ajouter** dans `~/projets/tunisia-data/sources/ins-publications-urls.csv`. Elle
n'a pas été écrite : le dépôt principal est sur une autre branche (`chantier/caisses-series-donnees`),
et la consigne était de n'écrire dans aucun autre worktree que le téléchargement autorisé.

La ligne existante `comptes-de-la-nation,en-2018,les-comptes-de-la-nation-en-2018,,0,` est à
**remplacer** par :

```
comptes-de-la-nation,en-2018,les-comptes-de-la-nation-en-2018,https://www.ins.tn/sites/default/files-ftp3/files/publication/pdf/site%202018%20_1.xls,111104,
```

Le fichier est à déplacer dans `comptes-de-la-nation/` si le script de téléchargement attend ce
répertoire.

Il faudrait aussi une ligne dans la fiche `sources/ins-comptes-nationaux-publications.md`, avec
l'empreinte ci-dessus, et une ligne au playbook. La technique : une page de publication « sans PDF »
peut porter un `.xls`, et le motif de recherche `href=…\.(pdf|xlsx?)` est à employer.

**Mesure de complément tirée du classeur « en 2018 »** (base 1997, total de l'économie, pas S13). La
référence est l'édition 2013-2017. La FBCF y est donnée par `precis/_seriescache/cnat-fbcf.csv`,
« TOTAL GENERAL » par secteur institutionnel, tableau de la FBCF à la p. 72 de l'édition. Le PIB y est
au tableau des ressources et emplois, p. 30. Ces deux pages ont été trouvées par recherche des valeurs
dans le texte de l'édition. Le pied de page n'imprime pas de folio chiffré ; aux p. 100-101, le folio
est égal à la page du fichier. Classeur « en 2018 », feuille Feuil1 : ligne 4 (PIB), ligne 10 (FBCF),
ligne 333 (équipements collectifs des APU), en numérotant les lignes à partir de 0.
- FBCF totale 2016 : 17 366,5\* (2013-2017) → 17 366,54 (« en 2018 », déf.), soit (=) ;
- FBCF totale 2017 : 18 138,7\*\* → 18 138,70 (semi-déf.), soit (=) ;
- PIB 2016 : 89 792,2\* → 89 789,16, soit −3,0 MD ; PIB 2017 : 96 324,7\*\* → 96 298,30, soit −26,4 MD
  (−0,03 %). Source de 2013-2017 : `pib_nominal_editions.csv` de l'entrepôt.

Le classeur donne aussi « Équipements collectifs des administrations publiques » par domaine :
2 788,6 pour 2016 et 2 941,28 pour 2017, contre 2 788,9\* et 3 000,9\*\* en 2013-2017, soit −0,3 et
−59,6 MD (−1,99 %). C'est une FBCF par domaine, pas la FBCF du secteur S13 : elle n'entre pas dans les
tableaux du § 5.

## 7. Recherches (fiches)

Aucune fiche `docs/recherches.yml` n'a été créée : le registre vise les textes du JORT. Fiche proposée,
au format libre, pour le cahier ou le registre :
- **id** : `r-cnat-editions-base1997-2014-2018`.
- **objet** : éditions « Les comptes de la nation » 2014-2018, 2015-2019 et 2016-2020 (base 1997), en
  PDF, avec les comptes des secteurs.
- **où** : catalogue tunisia-data, pages `ins.tn/publication/les-comptes-de-la-nation-AAAA-AAAA`,
  Wayback CDX.
- **requêtes** : `grep -i -E "2014-2018|2015-2019|2016-2020|en-2018"` sur les fichiers du catalogue
  cités au § 6 ; `curl` sur les trois adresses (HTTP 500) ; CDX `ins.tn/publication/les-comptes-de-la-nation*`
  et `ins.tn/publication/les-comptes-nationaux*`.
- **passe 29/11/2026, résultat : aucun PDF**. Seul le classeur « en 2018 » existe, sans comptes des
  secteurs.
- **lacunes** : fichiers `files-ftp*` non énumérés (pas d'index public), recherche INS interne non
  essayée. À demander à l'INS après épuisement des archives.

Absence à reporter au cahier `questions-expert-comptabilite-nationale.md` (A26), sans l'écrire comme un
fait : l'INS a-t-il publié les comptes des secteurs de 2016 (déf.), 2017 (semi-déf.) et 2018 (prov.) en
base 1997 ?

## 8. Lacunes et TODO

- Le TEE de la base 1997 n'est lu qu'en partie : 1 ou 2 années par édition. Le total S1 en base 1997
  n'est donc pas mesuré ici. Deux sources déjà extraites le permettraient, pour toutes les éditions de
  la base 1997, après relecture des pages :
  - D.1 total : `data/processed/ins-comptes-nationaux/remuneration_salaries_editions.csv` ;
  - P.51g total : `precis/_seriescache/cnat-fbcf.csv`, « TOTAL GENERAL » par secteur institutionnel.
  - Pour D.5, D.61 et D.62 en S1 : TODO, extraction du TEE dans l'entrepôt.
- Le TEE de la base 1983 n'est pas lu, et les comptes de l'administration centrale de la base 1983 ne
  le sont pas non plus.
- Les notes de méthode des éditions d'une même base n'ont pas été dépouillées pour un reclassement
  d'unités entre sous-secteurs. Aucun signal dans les tableaux, mais l'absence n'est pas prouvée.
- Les deux erreurs d'extraction du § 4 (points 1 et 3) sont à corriger dans tunisia-data
  (`scripts/extraire_cnat_secteurs.py`), puis à reporter dans `precis/_seriescache/cnat-secteurs-base1997.csv`.
  Les deux fichiers sont interdits à ce lot.
- La ligne S9 de `qa-sources-manquantes.md` est à passer en « partiel », par celui qui la tient.

## 9. Reproduire

Scripts de travail, non versionnés, dans le répertoire scratchpad de la session :
- `revisions.py` : sélection des six opérations, côté APU, plus les colonnes S13 et S1 du TEE ;
  relecture de chaque case par sa boîte (`pdftotext -r 72 -x -y -W -H -layout`) ; folio lu au pied de
  page ;
- `calc.py` : décalage des ressources de 2009-2013, statut repris de l'en-tête, couples d'éditions
  successives ;
- `md.py` : tableaux.

Entrées : les fichiers et empreintes du § 1. À reprendre en script versionné dans tunisia-data si la
mesure doit être rejouée à chaque nouvelle édition. Le cas se présentera à la parution de 2022-2026,
qui révisera 2024 et 2025.

## 10. Backlog (à router par le parent, destination : notes de `tunisia-data`, selon `docs/backlog-routage.md`)

- `extraire_cnat_secteurs.py` doit corriger trois choses, puis régénérer
  `precis/_seriescache/cnat-secteurs-base1997.csv` et le statut de `cnat_secteurs.csv` :
  - les années des ressources APU de 2009-2013 (p. 101), décalées d'un an ;
  - le statut des années de 2019-2023 (« 2022 \* » avec espace) ;
  - le marquage de l'aller-retour de 2010 en 2009-2013.
- `sources/ins-publications-urls.csv` : ligne `en-2018` à remplacer (§ 6). La fiche
  `ins-comptes-nationaux-publications.md` doit gagner le classeur et corriger sa colonne « Base » de
  l'index S1314 (§ 4, point 6).
- Playbook `chercher-des-donnees-tunisie.md` : une page de publication de l'INS « sans PDF » peut porter
  un `.xls` ; chercher `href` en `.pdf|.xls|.xlsx`.
- Lecture de l'édition 2003-2007 (base 1983) et du TEE en bases 1997 et 1983.
- Question à l'expert (A26) : quelle est la source de la révision S1314 de 2022-2023 dans l'édition
  2020-2024 ? L'INS a-t-il publié les comptes des secteurs 2016-2018 en base 1997 ?
