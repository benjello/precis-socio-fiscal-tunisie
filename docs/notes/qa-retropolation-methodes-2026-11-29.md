# Rétropolation et raccord des bases de comptes nationaux : ce qui existe déjà

Statut : note documentaire du 29 novembre 2026 (sonde QA, question QC6 « les bases 2015, 1997 et
1983 se raccordent-elles ? »). Elle recense les méthodes en usage et les textes qui les décrivent,
puis confronte la mesure de la sonde (`precis/fr/_dev/qa-raccord-bases.csv`,
`precis/fr/dev-qa-raccord-bases.qmd`) à ces textes. **Elle ne propose aucune méthode.** Les
documents cités sont déposés dans `~/projets/tunisia-data/data/raw/` (§ 8, « À verser »).

Conventions de lecture : **[lu]** = recopié du document ; **[calculé]** = calcul de cette note sur
des fichiers de l'entrepôt ou du dépôt, rejouable ; **[non établi]** = recherché, non trouvé.

---

## 1. Ce qu'il faut retenir

1. **Il existe une doctrine internationale, et elle est récente et explicite.** Trois textes
   suffisent à l'essentiel : le manuel des comptes trimestriels du FMI (2017), chap. 5 § 20-35
   (« Backcasting ») et chap. 6 (étalonnage) ; le *Handbook on Backcasting* de la Division de
   statistique de l'ONU (projet de septembre 2018, présenté au groupe consultatif d'experts, AEG) ;
   la fiche méthodologique n° 17 de l'INSEE sur la rétropolation de la base 2020 (juillet 2024).
   L'ANSD (Sénégal, 2020) et Statistique Canada (2017) décrivent pas à pas une mise en œuvre.
   Le SCN 2008 (§ 18.8-18.17) et le cadre d'évaluation de la qualité du FMI (DQAF 2012) en posent
   les principes.
2. **La méthode de base, partout, est le raccord des taux de l'ancienne base sur le niveau de la
   nouvelle à une année de recouvrement** (« retrapolation », « splicing », « rétropolation »).
   Il suffit d'**une** année commune (FMI 2017, chap. 5 § 25) ; l'INSEE en prend une seule, l'année
   de « raccrochage », **définitive dans les deux bases** (fiche 17, p. 1). La littérature dit
   aussi que l'hypothèse d'un rapport constant est forte, et qu'on la réserve au cas où aucune autre
   donnée n'existe (ONU 2018, § 1.27-1.28, § 2.17).
3. **Sur nos données, la sonde mesure moins de recouvrement qu'elle ne paraît.** Une fois
   appliquée la règle C18 (verdict sur les seules années définitives) : base 2015 contre base 1997,
   **une seule** année définitive commune (2015 ; en base 1997, 2016 est semi-définitive et 2017
   provisoire) ; base 1997 contre base 1983, **deux** (2005-2006 ; en base 1983, 2007 est
   semi-définitive et 2008 provisoire) **[calculé]** sur `qa-annees.csv`. Une partie de
   l'« instabilité » relevée par la page de développement compare donc un compte définitif à un
   compte provisoire : c'est de la révision courante, pas un changement de base (§ 6.2).
4. **La stabilité d'un rapport ne se teste pas sur une ou deux années.** Les années de recouvrement
   supplémentaires servent, dans la pratique documentée, à **vérifier** que le rapport persiste, non
   à l'estimer (Statistique Canada, 2017, § 2 ; ONU 2018, § 2.29). Aucun texte lu ne fixe de seuil
   chiffré de « stabilité » : les seuils 0,02 et 0,03 de la page de développement sont propres à la
   sonde.
5. **L'INS a publié sa propre rétropolation de la base 2015, de 2010 à 2014, pour le PIB et ses
   emplois** (classeur du 15 août 2021). Elle n'est **pas** un raccord par coefficient constant :
   le rapport base 2015 / base 1997 du PIB y monte de 1,049 (2010) à 1,055 (2014), puis 1,060 en
   2015 **[calculé]** (`docs/notes/annexe-pib.md`, § 2.2). Sa méthode n'est pas décrite
   (`annexe-pib.md`, § 1.4) **[non établi]**. Un raccord par le coefficient de 2015 s'en écarte, pour
   le PIB, de + 1,1 % en 2010 à + 0,5 % en 2014 (§ 6.4).
6. **Les soldes ne se raccordent pas : ils se déduisent.** Capacité de financement, épargne, soldes
   des comptes, variation de stocks, titres de créance changent de signe ou sont petits ; la
   pratique (FMI 2017, chap. 5 § 30 ; INSEE fiche 17, p. 2-3 et 8 ; ONU 2018, § 2.43-2.52 ;
   Statistique Canada 2017, § 9) rétropole les **composantes** et reconstitue les soldes par les
   identités comptables, avec un calage explicite.
7. **Seuls les attendus de l'INS portent une base** ; les reconstruits de la sonde (sources
   administratives) ont la même valeur dans les deux bases pour une même année : 110 couples
   (opération, année) communs à deux bases dans `qa-annees.csv`, 110 identiques **[calculé]**. Il
   n'y a rien à raccorder côté reconstruit. Côté attendu, la Banque mondiale ne raccorde pas les séries
   nominales à travers un changement de base si l'institut ne les a pas révisées lui-même (§ 4.4).

---

## 2. Catalogue des méthodes

Les noms varient d'un texte à l'autre : de la Fuente (2009, note 1) relève qu'« il n'y a pas de
terminologie établie » (*backcasting, backward projection, retropolation, back calculation*). Le
tableau suit la taxonomie du *Handbook on Backcasting* de l'ONU (chap. 2), complétée par le FMI et
l'INSEE.

| Méthode | Principe | Données nécessaires | Hypothèse | Limites, cas déconseillé | Références |
|---|---|---|---|---|---|
| **Recalcul complet** (*bottom-up*, approche « micro ») | Recompiler les années passées depuis les sources élémentaires, avec les concepts, nomenclatures et méthodes de la nouvelle base, puis rééquilibrer comme une année courante | Sources détaillées du passé (enquêtes, liasses fiscales, registres), sous forme exploitable | Aucune autre que celles de la compilation courante | La plus robuste, mais coûteuse ; « souvent faisable seulement sur une courte période » ; réservée en général au passé proche | ONU 2018, § 2.7-2.13 et § 2.44 ; FMI 2017, chap. 5 § 23 ; SCN 2008, § 18.11 ; INSEE ACN 2012, diapo 10 (« recalculer les anciens comptes selon la méthodologie de la nouvelle base ») |
| **Raccord par coefficient** (rétropolation pure, *retrapolation*, *splicing*) | Multiplier toute l'ancienne série par le rapport nouvelle / ancienne à la période de recouvrement : on garde les taux de l'ancienne base, on change le niveau | Au moins une période commune aux deux séries, qui mesurent « autant que possible le même concept » | Le phénomène à l'origine de l'écart existe sur tout le passé, en proportion constante de l'ancienne série | « Hypothèse forte […] à utiliser avec prudence » ; à réserver aux séries détaillées plutôt qu'aux agrégats ; déconseillée en cas de changement de nomenclature ; peut produire des niveaux sans réalité économique (INSEE, exemples p. 9-10) | ONU 2018, § 2.16-2.17, § 2.23 ; FMI 2017, chap. 5 § 25-26 et exemple 5.1 ; de la Fuente 2009, § 2 ; INSEE fiche 17, p. 1 |
| **Raccord par les taux** (chaînage) | Identique au précédent en logarithmes : la série nouvelle est prolongée vers le passé par les taux de variation de l'ancienne, à partir de la période de recouvrement (un trimestre ou une année pour le FMI ; une année de « raccrochage » pour l'INSEE et l'ANSD) | Une année commune ; les taux de l'ancienne base | Comme ci-dessus | Préserve la croissance, pas les niveaux ni les structures ; la Banque mondiale l'applique aux séries **à prix constants** seulement | FMI 2017, chap. 5 § 25-26 (raccord trimestriel ou annuel) ; Banque mondiale, Data Help Desk, art. 680284 ; INSEE fiche 17, p. 1 (« les taux de la base 2014 sont utilisés pour obtenir une première version dans le passé ») ; ANSD 2020, § II.2.2 |
| **Interpolation entre deux points de référence** (raccord progressif, *graduated splicing*) | Conserver le niveau de l'ancienne série à une date de référence passée et répartir l'écart entre cette date et l'année de recouvrement : les taux sont modifiés d'une fraction constante | Deux niveaux de référence : l'année de recouvrement et une année passée jugée exacte (recensement, enquête lourde) | L'écart s'est formé progressivement entre les deux dates | « Change l'histoire » des taux ; à vérifier contre les faits économiques ; le FMI la montre avec un étalonnage de Denton en seconde étape | ONU 2018, § 2.18-2.19 ; FMI 2017, chap. 5 § 27 et exemple 5.2 ; de la Fuente 2009, § 2 |
| **Raccord mixte** (*mixed splicing*) | Répartir la correction entre le niveau et les taux de l'ancienne série selon ce que l'on sait de la persistance de l'écart | Comme ci-dessus, plus une information ou une conjecture sur le profil de l'écart | L'écart vient d'activités émergentes mal couvertes, qui croissent plus vite que l'agrégat | Le profil de l'écart est une hypothèse ; méthode de chercheur plus que d'institut | de la Fuente 2009, § 3 ; ONU 2018, § 2.20-2.22 (moyenne pondérée des deux méthodes) |
| **Rétropolation par indicateur** (Chow-Lin, Fernández, Litterman ; Denton, Cholette-Dagum) | Estimer sur la période récente une relation entre la série cible et un indicateur disponible sur le passé, puis l'appliquer en arrière ; ou étalonner l'indicateur sur des points de référence (Denton) | Un indicateur apparenté couvrant toute la période à rétropoler ; des points de référence | La relation indicateur / cible est stable sur tout le passé | « Hypothèse qui peut être forte », testable seulement si la période de référence est assez longue ; Chow-Lin exige d'estimer des paramètres, et une mauvaise estimation donne des résultats faux. Conçue d'abord pour la désagrégation temporelle (annuel vers trimestriel) | ONU 2018, § 2.31-2.34 ; FMI 2017, chap. 6 § 16, § 62-63 ; FMI 2001, chap. VI, annexe 6.1, § 6.A1.1-6.A1.4 ; ESS 2018, § 1 et § 3.8 |
| **Reconstruction par le tableau des ressources et des emplois** (TRE / TES) | Rétropoler les ressources et les emplois produit par produit, puis rééquilibrer chaque année ; ou modéliser une partie de l'offre à partir des emplois | Des TRE (ou TES) pour tout ou partie de la période | La relation ressources / emplois tient sur toute la période | Lourd ; dépend de TRE passés | ONU 2018, § 2.35, § 2.44, § 2.52 ; INSEE ACN 2012, diapo 14 ; INSEE fiche 17, p. 2-3 |
| **Changement de nomenclature** (micro, macro, mixte) | Micro : double codage des unités et réagrégation. Macro : table de passage et coefficients de conversion estimés sur une période doublement codée. Mixte : plusieurs années de double codage pour vérifier la stabilité des coefficients | Registre doublement codé, ou TRE / TES aux deux nomenclatures | Macro : stabilité des coefficients de passage | Macro : « hypothèse forte […] peut-être utilisable seulement sur une courte période » ; si les coefficients dérivent sur la période doublement codée, un jeu unique de coefficients « n'est pas raisonnable » | ONU 2018, § 2.24-2.30 (d'après le manuel de rétropolation d'Eurostat pour la NACE) ; FMI 2017, chap. 5 § 28 ; Statistique Canada 2017, § 2 |
| **Estimation par solde** (identités comptables) | Déduire une variable ou un sous-secteur nouveau d'identités du système | Les autres termes de l'identité | Celles de l'identité (ex. capacité de financement nulle d'une administration sans pouvoir d'emprunt) | La qualité dépend du réalisme de l'hypothèse | ONU 2018, § 2.40-2.42 ; Statistique Canada 2017, § 2 (administrations autochtones, dépense déterminée par solde) |
| **Compte satellite** | Organiser le traitement d'un changement de frontière (production, actifs) qui touche toute la séquence des comptes | Données propres au phénomène (ex. R&D) | — | Démarche plus que méthode | ONU 2018, § 2.38-2.39 ; Statistique Canada 2017, § 2-3 |

**Intégrer les séries rétropolées dans une séquence de comptes** (ONU 2018, § 2.43-2.52) : recalcul
complet avec rééquilibrage ; approche macro qui garde l'intégration passée et superpose les
corrections ; approche macro qui contraint l'intégration à préserver les taux passés des grands
soldes ; points de référence intermittents (rééquilibrage à certaines années, interpolation entre
elles) ; rééquilibrage autour d'une mesure clé (par exemple le PIB optique dépenses, ou un TRE).

---

## 3. Références normatives et pratiques : ce que disent les textes

### 3.1 SCN 2008 (version française), chap. 18, section B « Séries chronologiques, révisions et écarts »

Fichier : `data/raw/normes/SNA2008FR.pdf`, p. 409-410 **[lu]**.

- § 18.9 : « Il est toutefois souhaitable de fournir au moins un lien vers les séries antérieures,
  de telle sorte que l'évolution à long terme de l'économie puisse être étudiée. »
- § 18.10 : les changements de régime (passage d'économies planifiées au marché) peuvent ôter tout
  intérêt analytique aux séries longues ; « les comparaisons sur de nombreuses années doivent être
  interprétées avec beaucoup de prudence ».
- § 18.11 : quand une source nouvelle montre que les évaluations antérieures étaient fausses, « il
  ne suffit pas de remplacer simplement les données pour la période la plus récente […] il faut
  ajuster l'intégralité de la série chronologique […]. Dans le cas contraire, des discontinuités
  inappropriées seraient introduites dans les séries ».
- § 18.13 renvoie aux *Guidelines on Revisions Policy and Analysis* de l'OCDE et d'Eurostat (2008).
  Ce document n'a pas été récupéré (§ 7) : il est cité ici de seconde main.
- § 18.17 : pour supprimer les écarts, « le cadre des ressources et des emplois […] constitue un
  outil extrêmement efficace ».

Le SCN ne décrit pas de technique de rétropolation. Le manuel de l'ONU le dit : le SCN 2008 donne
« peu d'indications sur les aspects séries chronologiques » (ONU 2018, § 1.2) **[lu]**.

### 3.2 FMI, *Data Quality Assessment Framework for National Accounts Statistics* (mai 2012)

Fichier : `data/raw/fmi-normes/imf_dqaf_national_accounts_2012.pdf` **[lu]**.

- Élément 4.2.2 : « Consistent time series data are available for an adequate period of time (at
  least five years). » ; « When changes in source data, methodology, and statistical techniques are
  introduced, historical series are reconstructed as far back as reasonably possible. » ;
  « Detailed methodological notes identify and explain the main breaks and discontinuities in time
  series, their causes, as well as adjustments made to maintain consistency over time. »
- Élément 3 (exactitude), point iv : « The reliance on fixed ratios derived from benchmarks or other
  sources is monitored. » ; l'usage de ratios fixes de plus de cinq ans dans la valeur ajoutée totale
  est jugé limité s'il reste « less than 20 percent ».

### 3.3 FMI, *Quarterly National Accounts Manual*, édition 2017

Fichier : `data/raw/fmi-manuel-cnt/QNAManual2017.pdf` (copie de la Division de statistique de
l'ONU ; le site du FMI renvoie un refus d'accès aux robots) **[lu]**.

- Chap. 5, § 21 (p. 81) : le *backcasting* désigne « all the steps undertaken to reconstruct
  backward data using current measurement standards ».
- § 23-24 (p. 81) : approche micro (recompiler depuis les sources élémentaires, « the best approach
  in the annual accounts ») et approche macro (techniques statistiques à des niveaux plus agrégés,
  qui reposent davantage sur des hypothèses).
- § 25 (p. 81-82) : « Splicing (or linking) is the simplest and most common backcasting method. […]
  The only requirement is to have an overlap between the old and new series for at least a period.
  The old and new series should measure as much as possible the same concept. […] The underlying
  assumption is that the impact of the changes in the overlap period remains the same in the
  backcasting period. »
- § 27 et exemple 5.2 (p. 82-83) : raccord progressif entre deux niveaux de référence, puis
  étalonnage de Denton ; « compilers should verify that revisions in the trend between benchmark
  periods accurately describe the true developments in the economy and are not generated by a pure
  statistical construct ».
- § 28 (p. 82-83) : en cas de changement de nomenclature, « assuming that the new series present the
  same movements of the old series may lead to incorrect results » ; tables de passage ; régressions
  sur indicateurs, « with caution ».
- § 30 (p. 83-84) : perte d'additivité entre composantes et agrégats ; elle se résout en rétropolant
  les composantes et en obtenant l'agrégat par somme, au prix d'une modification des taux de
  l'agrégat ; « When new methods are introduced, the aggregate changes should not be preserved. »
- § 32 (p. 84) : « Simplified approaches should be preferred over more sophisticated methods when
  the gain in quality is relatively small. »
- Chap. 6, § 16 (p. 89) : méthode de Cholette-Dagum à erreur AR(1) comme alternative au Denton
  proportionnel ; § 62-63 (p. 103) : Chow-Lin et ses variantes (Fernández 1981, Litterman 1983) sont
  des cas particuliers du cadre de Cholette-Dagum ; « Bad estimation of the parameters may lead to
  inaccurate QNA results » ; la méthode « requires expertise and statistical background ».
- Encadré 6.1 (p. 90) : logiciels XLPBM (FMI, macro Excel) et JDemetra+ (§ 5).

### 3.4 FMI, *Quarterly National Accounts Manual*, 2001 (Bloem, Dippelsman et Mæhle), chap. VI

Fichier : `data/raw/fmi-manuel-cnt/qna2001_ch6.pdf` (archive du web) **[lu]**.

- § 6.2 : l'étalonnage sert à construire les « back series » et à extrapoler les « forward series ».
- Annexe 6.1, § 6.A1.1-6.A1.4 (p. 97-98) : approche numérique (Denton) contre approche par modèle
  statistique (ARIMA, espace d'état, Chow-Lin) ; le manuel préfère alors le Denton proportionnel
  « relatively simple, robust, and well suited for large-scale applications » et note que les
  méthodes par modèle risquent de « over-adjusting the series by interpreting true irregular
  movements […] as errors ».
- Le manuel de 2001 traite de l'étalonnage infra-annuel. Le texte sur la rétropolation d'une base
  à l'autre est celui de l'édition 2017 (chap. 5).

### 3.5 ONU, Division de statistique, *Handbook on Backcasting*, projet de septembre 2018

Fichier : `data/raw/onu-backcasting/M12_8iiib_Backcasting.pdf`, document SNA/M1.18/8.iii.b de la 12e
réunion du groupe consultatif d'experts sur la comptabilité nationale (Luxembourg, 27-29 novembre
2018). **C'est un projet** ; une version définitive n'a pas été cherchée (§ 7) **[lu]**.

- § 1.20 : « it is highly unlikely that the necessary data are readily available to completely
  recompile the accounts » ; on assemble des périodes par des techniques de rétropolation.
- § 1.27 : le DQAF « explicitly directs the backcasting technique to attempt to limit the use of
  fixed ratios wherever possible » ; « The use a ratio at the last known data point to link R&D to
  total investment assumes that it occurred in the same proportion to other investment throughout
  history. This is a bold assumption ».
- § 1.28 : « ratios should only be used when no other corroborating data is available and that the
  assumptions underlying the ratio methodology are reasonable ».
- § 2.17 : le raccord par coefficient « assumes that the phenomenon leading to the discrepancy
  persists for the length of the historical time series in constant proportion to the old series.
  This is a strong assumption. It should be used with caution. »
- § 2.23 : « These mechanical approaches are recommended for lower level series as opposed to
  aggregates. »
- § 2.28-2.29 : conversion macro par coefficients de passage : « a strong assumption » ; « If the
  overlap of double coding shows a trend in changing weights […] the use of one set of factors for
  the whole back period is not reasonable. »
- § 3.4-3.10 : taxonomie des problèmes de cohérence (concepts et définitions ; champ ; frontières de
  la production et des actifs ; nomenclatures et sectorisation ; base d'enregistrement ; méthodes et
  sources). § 3.2 : la première étape est de comparer l'ancienne et la nouvelle base et d'énumérer
  les écarts — ce que fait la sonde.
- § 4.5-4.8 : révisions de type « bruit » (reclassement : ne doit changer ni niveau ni tendance de
  l'agrégat) et de type « nouvelle » (extension de frontière) ; « Changing the pattern of growth in
  the economy in history due to a technical issue […] is not credible. »
- § 4.18-4.20 : contrôle des identités comptables et des soldes après rétropolation.

### 3.6 Eurostat

- *ESS guidelines on temporal disaggregation, benchmarking and reconciliation*, édition 2018
  (KS-06-18-355). Fichier : `data/raw/eurostat-normes/KS-06-18-355-EN.pdf` **[lu]**. § 3.8 : avec
  indicateur, recommandation (A) d'une méthode de régression (Chow-Lin, Fernández, Litterman) ;
  « Use of non-regression-based methods » classé (C), « to be avoided ». § 1 : Fernández et
  Litterman pour les séries non stationnaires et non cointégrées, Chow-Lin pour les séries
  stationnaires ou cointégrées. Ce guide porte sur le passage de l'annuel à l'infra-annuel, pas sur le
  raccord de bases.
- Manuel de rétropolation pour la NACE Rév. 2 (Eurostat) : cité par le manuel de l'ONU (§ 2.24 ;
  références du chap. 2 : « Backcasting Handbook, Implementation of NACE rev.1 for EU », 2010) ; non
  récupéré **[non établi]**. Il porte sur les nomenclatures d'activités des statistiques
  d'entreprises.

### 3.7 Pratique d'instituts comparables

- **INSEE (France), base 2020** — *Fiche méthodologique n° 17 : la rétropolation des comptes
  nationaux en base 2020*, juillet 2024. Fichier :
  `data/raw/insee-retropolation/fichemethodo17_B2020_retropolation.pdf` **[lu]**.
  - p. 1 : une année de « raccrochage », 2019, « compte définitif » dans les deux bases ; « pour
    chaque série comptable, les taux de la base 2014 sont utilisés pour obtenir une première version
    dans le passé partant de la valeur 2019 base 2020 » ; une seconde version corrige les séries
    dont les nouvelles sources changent les évolutions passées.
  - p. 2-3 : les égalités comptables ne tiennent plus ; « des calages successifs sont réalisés pour
    chaque égalité » ; calage multiplicatif par un réel A tel que ressources × A = emplois / A ;
    chaque année se cale indépendamment des autres.
  - p. 4 : trois sources de révision des évolutions : effets de structure, informations nouvelles,
    calages.
  - p. 8 : rétropolation au niveau le plus fin, agrégats obtenus par somme ; contrôle par les modèles
    trimestriels et le modèle Mésange ; logiciel R (code non publié dans la fiche).
  - p. 9-10 : deux échecs de la méthode « classique » : une série dont le niveau 2019 est fortement
    relevé (de 0,03 % à 1,7 % du PIB après rétropolation spontanée : évolutions lissées pour
    retrouver le niveau de 1959) ; les prestations d'assistance sociale en espèces des organismes
    divers d'administration centrale (221 M€ en base 2014, 662 M€ en base 2020 pour 2019 ; la
    rétropolation par les taux donnait 8 à 14 Md€ sur 2006-2017 contre 2,5 à 5 Md€ : « les écarts de
    niveau de l'année 2019 ont été retenus pour rétropoler », c'est-à-dire un raccord additif).
- **INSEE, historique** — Bournay et Khélif, *Les séries longues des comptes nationaux. Retour sur
  la rétropolation des comptes*, diaporama du 14e colloque de l'Association de comptabilité nationale
  (2012, date déduite du colloque et de la mention « base 2010 (à venir en 2014) »). Fichier :
  `data/raw/insee-retropolation/acn14-session1-5-diaporama.pdf` **[lu]**. Diapo 4 : « Deux méthodes
  possibles : calcul direct ou rétropolation ». Diapo 10 : « recalculer les anciens comptes selon la méthodologie de la nouvelle base ». Diapo 11 : passage de la base 1980 à la base 1995
  (SCN 1993), « rétropolation intégrée au changement de base : méthode économétrique : filtres de
  Kalman ». Diapo 14 : « on raisonne série par série et en évolution […]. Les différents éléments
  étant rétropolés indépendamment les uns des autres, il faut ensuite procéder à des EQUILIBRAGES
  afin que : Total des ressources = Total des emplois. Ainsi que les égalités comptables internes du
  TES et du TEE ». Diapo 15 : la méthode vaut pour « les comptes de biens et services, les comptes de
  secteurs ou les comptes financiers ».
- **Statistique Canada** — *Revision to Quarterly Income and Expenditure Accounts: 1961 to 1980*,
  série 13-605-X, 31 août 2017. Fichier :
  `data/raw/statcan-methodes/statcan_13-605-x_2017001_14839-eng_wayback20181105.htm` (le site
  renvoie une page de contrôle aux robots ; copie de l'archive du web) **[lu]**. Le texte traite
  opération par opération, et c'est le seul document lu qui décrit une rétropolation **par secteur
  institutionnel** :
  - § 2 (nomenclatures) : coefficients de passage estimés sur 1981-2002 ; « An analysis of the
    conversion ratios for the period 1981 to 1985 revealed a significant stability through time. It
    was decided to apply the 1981 conversion ratios through the entire 1961 to 1980 time period. » —
    les années supplémentaires servent à vérifier la stabilité.
  - § 2 (secteurs) : passage de trois à cinq secteurs ; dons des ménages aux ISBLSM pris dans les
    statistiques fiscales, « linked to the 1981 levels » ; dépense de consommation des
    administrations autochtones « determined residually ».
  - § 5 : les intérêts de l'ancienne série, tous secteurs confondus, ont dû être répartis par
    secteur, avec des flux imputés (taux de marché × encours de dette tiré du bilan national).
  - § 7 : mise en œuvre du MSFP 2014 : reclassements de transactions des administrations (subventions,
    impôts, dépenses), sous-couverture corrigée et rétropolée « by level of government ».
  - § 9 : le raccord en 1981 des révisions statistiques a créé un déséquilibre entre PIB optique
    revenus et optique dépenses ; « The solution to balancing the revised accounts was done by adding
    an adjustment to net operating surplus including the statistical discrepancy of corporations ».
- **HCP (Maroc)** — Note « Changement de la base des comptes nationaux 2007 au lieu de 1998 »
  (fichier `data/raw/hcp-maroc/hcp_attachment_2233734.docx`) : « Une opération de rétropolation des
  comptes nationaux en base 2007 a été réalisée pour la période 1980-2012. » **[lu]**. La méthode
  n'est pas décrite dans la note. La note sur la base 2014 (`hcp_attachment_2305587.docx`) donne une
  série 2014-2019 et la révision de 2014 (+ 8,2 % du PIB) ; aucune rétropolation de la base 2014 n'y
  figure **[lu]**.
- **ANSD (Sénégal), base 2014** — *Comptes nationaux rétropolés sur la période 1999-2013 suivant
  l'année de base 2014 et le SCN 2008*, décembre 2020. Fichier :
  `data/raw/ansd-senegal/ansd_comptes_nationaux_retropoles_1999-2013_base2014.pdf` **[lu]**. Cas
  proche du nôtre (passage du SCN 1993 au SCN 2008, réévaluation du PIB de 29,4 % en 2014) :
  - § II.1 : « il s'agit de raisonner série par série et en évolution et de retenir comme évolutions
    des séries de la nouvelle base dans le passé les évolutions des séries correspondantes de
    l'ancienne base. Toutefois, il faudrait également veiller à prendre en compte les modifications
    importantes sur les concepts, les sources ou les méthodes » ;
  - § II.2.1 : matrices de passage entre nomenclatures, à structure fixe sur toute la période,
    « ce qui est une hypothèse très forte » ;
  - § II.2.2 : « val_b2014(t-1) = Val_b2014(t) / tx_cr_b1999 », raccord sur la seule année 2014 ;
    puis « rétropolations exogènes » pour les recommandations du SCN 2008 (SIFIM, banque centrale,
    assurance non-vie, R&D et armements) et les sources nouvelles ;
  - § II.2.3 : équilibrage des TRE, en soldant « sur la consommation intermédiaire (CI) ou sur la
    consommation finale (CF) ». Le document porte sur les biens et services et le PIB ; il ne décrit
    pas de rétropolation des comptes de secteurs.
- **Algérie (ONS), Égypte (CAPMAS)** : une recherche sur le web pour l'Algérie, aucune pour l'Égypte ;
  rien trouvé sur leurs pratiques. **Non cherché à fond**, ce n'est pas une absence établie (§ 7).
- **Logiciel ERETES** (INSEE, Eurostat, coopération) : la *Lettre de la coopération technique*
  n° 27 (février 2012, `data/raw/insee-retropolation/lettre27.pdf`, p. 4) **[lu]** annonce « le
  premier module de l'outil séries longues […] mis à disposition des utilisateurs depuis novembre
  2011 ». Que l'INS utilise ERETES n'est pas établi **[non établi]**.

### 3.8 Ce que font les organisations internationales des séries tunisiennes

- **Banque mondiale**, Data Help Desk, article 680284 « Why do countries revise their national
  accounts? » (copie de l'archive du web,
  `data/raw/banque-mondiale-methodes/wb_datahelpdesk_680284_why_countries_revise_wayback2025.html`)
  **[lu]** : « For constant price series, a break resulting from rebasing can be eliminated by
  linking the prior series to the new using historical growth rates. For nominal estimates a break in
  the time series is not adjusted unless the national statistics office revises the series back in
  time. » Le même texte note que les ratios de finances publiques en part du PIB baissent quand le
  PIB nominal est relevé.
- **Nations unies (UNdata)** : les séries 30 (base 1983), 100 (base 1997) et 1000 (base 2015) sont
  transmises par l'INS et ne sont pas raccordées par l'ONU (`annexe-pib.md`, § 2.1-2.3).

---

## 4. Pratique de l'INS Tunisie et des institutions tunisiennes

1. **Principe énoncé par l'INS** — note « Les Comptes Nationaux changent de base », 15 août 2021,
   p. 1 (`data/raw/ins-publications/comptes-de-la-nation/INS_2021-08-15_note_changement_de_base_2015.pdf`)
   **[lu]** : « Lorsque Statistiques Tunisie procède à un changement d'année de base, de nouvelles
   estimations sont publiées pour le passé. S'il n'y avait pas de changement de méthodologie ou
   d'utilisation de nouvelles sources statistiques, les évaluations des comptes en valeur […] ne
   seraient théoriquement pas modifiées. » ; « le passage de la base 1997 à la base 2015 se
   caractérise par peu de changements conceptuels, par le quasi maintien des nomenclatures, mais
   davantage par un effort particulier pour améliorer les méthodes d'évaluation ». La note annonce
   « une note méthodologique plus complète » (p. 3, note 1), qui n'a pas été trouvée **[non établi]**.
2. **Changements de contenu de la base 2015 dits par l'INS** (même note, p. 2-4) **[lu]** : FBCF
   élargie à la R&D et aux armements (+ 2 033 MD en 2015) ; SIFIM, Banque centrale et assurances
   recalculés ; échanges extérieurs au critère du transfert de propriété (travail à façon en net) ;
   production agricole (olives) répartie entre deux exercices ; sociétés non financières estimées
   avec le RNE et les liasses fiscales ; secteur informel intégré (27,4 % des revenus créés en 2015).
   Le volume A de l'édition 2015-2020 ajoute un changement de nomenclature : « l'évolution
   structurelle de l'activité économique de la troisième génération des comptes est présentée selon
   la nomenclature d'Activités Tunisienne de 2009 (NAT 2009) et la Classification Tunisienne de
   Produits de 2009 (CTP 2009) » (p. 12) **[lu]**. Ce sont, dans la taxonomie de l'ONU (§ 3.4-3.10),
   des changements de frontière, de base d'enregistrement, de nomenclature et de sources, que les
   textes ne traitent pas par un simple coefficient.
3. **Rétropolations publiées par l'INS** (`annexe-pib.md`, § 1.3-1.4 ; `registre-denominateurs-pib.yml`) :
   - base 1997 rétropolée jusqu'en 1997 (« le CD accompagnant ce volume contient la série des
     comptes 1997-2007 », édition 2005-2009, p. 3) ; le CD n'est pas dans l'entrepôt ; les années
     1997-2004 en sont connues par la série 100 transmise aux Nations unies ;
   - base 2015 rétropolée jusqu'en 2010, PIB et emplois aux prix courants et aux prix de l'année
     précédente (classeur du 15 août 2021) ; méthode non décrite.
   - **Aucune rétropolation des comptes de secteurs** (D.1, D.5, D.61, D.62, D.7 par secteur) n'a été
     trouvée dans les publications de l'INS lues **[non établi]**.
4. **Méthode d'étalonnage-calage décrite par l'INS** — *Série Méthodes statistiques* n° 6, février
   2009, chapitre « Les comptes nationaux trimestriels », p. 80-82
   (`data/raw/ins-publications/serie-methodes-statistiques/serie_methodes_statistiques.pdf`) **[lu]** :
   « L'étalonnage consiste ainsi à contingenter par trimestre les valeurs comptables annuelles
   observées sur les années passées » au moyen de la relation Gt = a + b It + ut estimée par les
   moindres carrés ; au calage, le résidu annuel « sera réparti sur les quatre trimestres par une
   procédure dite de lissage ». C'est la méthode d'étalonnage-calage de l'INSEE (régression sur
   indicateur, de la famille Chow-Lin). Elle porte sur la trimestrialisation, pas sur le raccord des
   bases, et « concerne à un degré secondaire les opérations de répartition » (p. 82).
5. **Ministère des Finances, BCT, FMI, Banque mondiale** : leurs PIB épousent une base INS donnée
   (base 1997 jusqu'en 2020, base 2015 ensuite, base 2015 rétropolée pour 2010-2014 dans les
   classeurs du ministère) ; aucune rétropolation propre des comptes de secteurs n'est connue
   (`annexe-pib.md`, § 3) **[non établi]**.

---

## 5. Outils existants (à ne pas réécrire)

Ces outils font de la **désagrégation temporelle et de l'étalonnage** (annuel vers trimestriel,
étalonnage d'un indicateur sur des points de référence). Le raccord d'une base sur l'autre par
coefficient ou par les taux est une opération arithmétique qui ne demande aucun paquet. Les outils
servent si l'on rétropole par indicateur (§ 2, ligne « par indicateur ») ou si l'on interpole entre
points de référence (Denton).

| Outil | Langage | Version (au 29/11/2026) | Licence | Méthodes | Source vérifiée |
|---|---|---|---|---|---|
| `tempdisagg` (Sax et Steiner) | R (CRAN) | 1.2.0, publié le 5/11/2025 | GPL-3 | Chow-Lin, Santos Silva-Cardoso, Fernández, Litterman, Denton, Denton-Cholette | fichier DESCRIPTION du CRAN ; Sax et Steiner, *R Journal* 2013, doi:10.32614/RJ-2013-028 |
| `rjd3bench` (JDemetra+ 3.x) | R (CRAN) | 3.2.0, publié le 26/11/2026 | EUPL | désagrégation et interpolation temporelles, étalonnage, réconciliation, désagrégation multivariée, calendarisation ; « méthodes décrites dans les lignes directrices ESS […] (édition 2018) » | DESCRIPTION du CRAN |
| JDemetra+ | Java (appli.) | non vérifiée | non vérifiée | Denton, Cholette-Dagum, Denton multivarié, Chow-Lin, Fernández, Litterman | FMI 2017, encadré 6.1 |
| `disaggR` (Feldmann, INSEE) | R (CRAN) | 1.0.5.4, publié le 4/11/2025 | MIT | `twoStepsBenchmark()`, `threeRuleSmooth()` : « French National Accounts methodology » (Insee Méthodes n° 126, 2012) | DESCRIPTION du CRAN |
| XLPBM (FMI) | macro Excel | non vérifiée | non vérifiée | Denton proportionnel (et version améliorée), Cholette-Dagum proportionnel AR(1) | FMI 2017, encadré 6.1 |
| `statsmodels` | Python | 0.15.0 | BSD modifiée (fichier LICENSE.txt du dépôt) | `statsmodels.tsa.interp.denton.dentonm` : Denton modifié (« Modified Denton's method ») | PyPI ; code source `statsmodels/tsa/interp/denton.py` |
| `tsdisagg` (Grabowski) | Python | 1.3.2 | MIT | Denton, Denton-Cholette, Chow-Lin, Litterman (d'après `tempdisagg`) ; fréquences annuelle, trimestrielle, mensuelle | PyPI ; README du dépôt |
| `tempdisagg` (Vera-Jaramillo) | Python | 0.6.6 | MIT (fichier LICENSE du dépôt) | Chow-Lin, Litterman, Fernández, Denton, Denton-Cholette | PyPI ; README du dépôt |
| ECOTRIM (Eurostat) | — | **non vérifié** | — | cité dans la consigne ; ni version ni disponibilité vérifiées | — |
| ERETES, « outil séries longues » | — | module 1 diffusé en novembre 2011 | logiciel de coopération (conditions non vérifiées) | non décrit | INSEE, *Lettre de la coopération technique* n° 27, 2012 |

Le code R de la rétropolation de l'INSEE (base 2020) n'est pas publié dans la fiche 17 ; elle dit
seulement que le processus a été automatisé « en utilisant le logiciel R » (p. 8).

---

## 6. Applicabilité à nos opérations

### 6.1 Ce que la sonde a mesuré

`qa-raccord-bases.csv` donne, par opération, le rapport attendu base récente / attendu base
ancienne sur les années communes : 2015-2017 (base 2015 contre 1997), 2005-2008 (base 1997 contre
1983). La page de développement classe les opérations en « quasi identiques », « coefficient
stable » et « instable », à des seuils propres à la sonde (écart à 1 et amplitude ≤ 0,02 ; amplitude
≤ 0,03).

### 6.2 Les années de recouvrement réellement comparables

Statut INS des années (`qa-annees.csv`, colonne `statut_annee_INS`) **[calculé]** :

| Paire | Années communes | Définitives dans les deux bases | Non définitives dans la base ancienne |
|---|---|---|---|
| 2015 / 1997 | 2015, 2016, 2017 | **2015** | 2016 semi-définitive, 2017 provisoire (base 1997) |
| 1997 / 1983 | 2005, 2006, 2007, 2008 | **2005, 2006** | 2007 semi-définitive, 2008 provisoire (base 1983) |

La pratique documentée prend l'année de raccord **définitive dans les deux bases** (INSEE, fiche 17,
p. 1). La décision C18 de l'auteur va dans le même sens. Conséquences :

- Une part de l'« instabilité » vient de la révision des années non définitives. Exemple : impôts
  courants, rapport 1,000 en 2015 et 2016, 1,131 en 2017. L'édition 2013-2017 de la base 1997 imprime
  bien 7 650,1 MD pour 2017** (provisoire), tableaux « Opérations agrégées (suite) » et « Compte des
  administrations publiques » **[lu]** ; la base 2015 donne 8 650,1 MD pour la même année,
  définitive. Ce n'est pas une erreur de lecture de la sonde ; l'écart, exactement 1 000,0 MD, est à
  signaler à l'INS (coquille possible de l'édition provisoire, non établie). Même profil pour les
  subventions (1,000 ; 1,000 ; 1,073).
- La colonne 2008 de la paire 1997 / 1983 (base 1983 provisoire) donne des rapports sans sens
  économique (valeur ajoutée 0,179 ; production de biens et services marchands 0,008 ; intérêts
  0,062) : c'est un défaut probable de l'attendu base 1983 pour 2008 (registre incomplet ou lecture),
  à vérifier au fascicule, pas un rapport entre bases.
- Avec une seule année définitive (2015 / 1997), la stabilité du rapport **ne peut pas** être
  testée sur le recouvrement. La littérature n'y voit pas d'obstacle au raccord (une période suffit,
  FMI 2017, chap. 5 § 25), mais l'hypothèse de persistance reste alors non vérifiée, ce que l'ONU
  demande de n'admettre qu'à défaut d'autre donnée (§ 1.28).

### 6.3 Lecture par opération, à la lumière des textes

Rapports sur les années définitives seulement **[calculé]** (`qa-raccord-bases.csv`). La colonne
« Ce que disent les textes » renvoie au § 2 ; elle ne décide pas.

Grille de lecture propre à cette note (aucun texte ne fixe de seuil) : A, rapport compris entre 0,99
et 1,01 l'année ou les années définitives ; B, rapport hors de cet intervalle pour un flux de signe
constant ; C, soldes et séries de signe variable.

**A. Niveau quasi inchangé par le changement de base.**

- 2015 / 1997 : TVA, autres impôts sur les produits, autres impôts sur la production, impôts sur
  les importations, impôts sur les exportations, impôts sur la production et les importations,
  impôts courants (8 046,5 MD dans les deux bases), impôts en capital, subventions et subventions sur
  les produits, autres subventions sur la production, aides à l'investissement, transferts en
  capital, autres transferts en capital, transferts entre administrations, exportations de biens,
  importations de services, revenus de la propriété attribués aux assurés (tous à 1,000) ;
  consommation intermédiaire (1,004), revenus de la propriété (0,998), indemnités
  d'assurance-dommages (1,006).
- 1997 / 1983 : exportations (1,002 ; 1,003), exportations de biens (0,999), importations (total,
  1,001 ; 1,000), provisions d'assurance (0,999 ; 0,994), impôts courants (1,004 ; 1,002).
- Textes : rien à raccorder pour le niveau ; si la base nouvelle n'a pas révisé l'opération, le
  raccord est l'identité (révision de type « bruit », ONU § 4.6). Pour les impôts et transferts des
  administrations, c'est cohérent avec la note de l'INS (« quasi maintien des nomenclatures »).

**B. Niveau révisé, flux de signe constant** (rapport ≠ 1 l'année définitive).

- 2015 / 1997 : consommation finale (1,035), FBCF (1,121), valeur ajoutée brute (1,065), production
  (1,018), rémunération des salariés (1,045), salaires bruts (1,022), cotisations sociales (0,989),
  cotisations des employeurs (1,171), prestations en espèces (0,987), intérêts (0,967), exportations
  (1,016) et de services (1,087), importations (1,017) et de biens (1,019), revenus distribués
  (1,014), primes d'assurance-dommages (0,981), autres transferts courants (0,979), coopération
  internationale (0,914), production de SIFIM (0,752), loyers (1,489), actions (1,824).
- 1997 / 1983 : consommation finale (1,116 ; 1,115), FBCF (1,059 ; 1,066), valeur ajoutée (1,026 ;
  1,027), rémunération des salariés (1,020 ; 1,010), prestations en espèces (0,829 ; 0,834),
  importations de biens (0,946 ; 0,946) et de services (1,596 ; 1,593), production non marchande
  (1,706 ; 1,685), production de biens et services marchands (0,630 ; 0,630), autres transferts
  courants (1,312 ; 1,323), intérêts (1,067 ; 1,114), cotisations des employeurs (1,041 ; 0,942).
- Textes : le raccord par coefficient est la méthode courante pour ce cas (FMI § 25 ; INSEE p. 1),
  sous l'hypothèse forte d'une cause d'écart proportionnelle sur tout le passé (ONU § 2.17). Il est
  **déconseillé** quand l'écart vient d'un changement de frontière, de nomenclature ou de base
  d'enregistrement (FMI § 28 ; ONU § 2.24-2.30, § 1.27). Sont dans ce cas, d'après la note de l'INS
  ou la nature de l'opération :
  - FBCF (R&D et armements entrés dans la FBCF, sortis de la consommation des administrations) ;
  - production de SIFIM, production des services d'assurance, primes et indemnités (méthodes de
    calcul changées) ;
  - exportations et importations : en 2015, exportations de biens et importations de services
    identiques dans les deux bases (27 663,9 et 5 199,1 MD), exportations de services + 8,7 %,
    importations de biens + 1,9 %. L'INS décrit pour le travail à façon un enregistrement en net qui
    « diminue le total des exportations et des importations de biens industriels et augmente le flux
    des services échangés » (note du 15 août 2021, p. 3) : les chiffres de l'attendu ne montrent pas
    ce profil, et l'écart reste inexpliqué **[non établi]**. Dans la paire 1997 / 1983, importations
    totales inchangées (1,000), biens 0,946, services 1,59 : reclassement entre biens et services,
    contemporain du passage du SCN 1968 au SCN 1993, cause non établie ;
  - prestations en espèces, production marchande et non marchande, cotisations des employeurs dans la
    paire 1997 / 1983, passage du SCN 1968 au SCN 1993 ;
  - les opérations marquées « à examiner » dans `qa-nomenclatures.csv` (loyers, actions, crédits,
    impôts courants, production non marchande, etc.).
- Le cas des prestations sociales de l'INSEE (p. 10) montre qu'un raccord par les taux peut donner
  des niveaux sans réalité quand le niveau de l'année de raccord est fortement révisé ; l'INSEE y a
  substitué un raccord additif (écart de niveau constant).

**C. Soldes, séries de signe variable ou proches de zéro.**

- Capacité de financement (0,1 contre − 0,1 MD), solde des créances et dettes, soldes des
  opérations courantes et des échanges extérieurs, épargne brute (1,275), revenu disponible brut,
  solde des revenus primaires, revenu d'exploitation, variation de stocks (5,43), titres de créance
  (− 3,04), numéraire et dépôts (0,42), autres comptes (0,82), or et DTS, actifs non produits.
- Textes : un rapport n'a pas de sens pour une série qui change de signe ou s'approche de zéro. La
  pratique rétropole les composantes et déduit les soldes par les identités, puis cale (FMI § 30 ;
  INSEE p. 2-3 et 8 ; ONU § 2.40-2.52 ; Statistique Canada § 9). Les subventions de la paire 1997 /
  1983 (rapport − 1,000) ont un signe opposé dans l'attendu de la sonde (− 953,7 contre + 953,8 MD en
  2005) : à vérifier dans le registre ; ce n'est pas établi comme convention de l'INS.

### 6.4 Un banc d'essai existe : la rétropolation 2010-2014 de l'INS

Le classeur du 15 août 2021 donne en base 2015, pour 2010-2014, le PIB, la consommation finale, la
FBCF, les exportations et les importations. On peut y mesurer l'écart entre un raccord par
coefficient et la rétropolation publiée par l'INS **[calculé]** (base 1997 : `annexe-pib.md` § 2.2
pour le PIB, `qa-annees.csv` pour la consommation finale et la FBCF ; script
`…/scratchpad/test_coef.py`, non versionné) :

| Opération | Coefficient | Écart du raccord à l'INS, 2010 → 2014 |
|---|---|---|
| PIB | 2015 seul : 1,0604 | + 1,09 ; + 0,94 ; + 0,96 ; + 0,74 ; + 0,47 % |
| PIB | moyenne 2015-2017 : 1,0602 | + 1,08 ; + 0,93 ; + 0,94 ; + 0,72 ; + 0,45 % |
| Consommation finale | 2015 seul : 1,0352 | + 0,25 ; + 0,22 ; + 0,17 ; − 0,18 ; − 0,25 % |
| FBCF | 2015 seul : 1,1209 | + 1,14 ; + 0,92 ; + 0,62 ; + 0,11 ; + 0,22 % |
| FBCF | moyenne 2015-2017 : 1,1243 | + 1,45 ; + 1,22 ; + 0,92 ; + 0,41 ; + 0,52 % |

Lecture : la rétropolation de l'INS n'applique pas un coefficient constant. Pour le PIB et la FBCF,
l'écart à un raccord par coefficient atteint 1 à 1,5 % en niveau en 2010 et croît avec la distance à
2015 ; pour la consommation finale, il reste sous 0,25 % et change de signe. La moyenne 2015-2017
(qui inclut deux années non définitives de la base 1997) ne fait pas mieux que 2015 seul. Ce banc d'essai ne couvre que le PIB et ses emplois : pour les opérations de
répartition (D.1, D.5, D.61, D.62), il n'existe aucune rétropolation de l'INS contre laquelle
mesurer un raccord.

### 6.5 Attendus ou reconstruits ?

- Les reconstruits de la sonde viennent de sources administratives (budget, caisses) qui ne
  connaissent pas les bases de l'INS : pour une même année, la valeur reconstruite est la même dans
  les deux bases, pour les 110 couples (opération, année) communs à deux bases de `qa-annees.csv`
  (script `…/scratchpad/recons.py`, non versionné) **[calculé]**. Il n'y a pas de rupture de base à raccorder côté reconstruit, seulement les
  ruptures propres à chaque source (nomenclature budgétaire, périmètre des caisses), consignées par
  la règle 7 de `qa-iterations.md`.
- Seuls les attendus portent une base. Les textes normatifs (SCN § 18.11 ; DQAF 4.2.2 ; FMI 2017,
  chap. 5 § 31, qui note que des recalculs « non officiels » ajoutent de la confusion) s'adressent à
  l'institut producteur. Pour celui qui n'a pas accès aux sources détaillées, de la Fuente (2009, § 1)
  écrit : « From the perspective of independent researchers, such detailed reconstructions are
  generally out of the question and the only feasible strategy involves the use of simple splicing or
  linking techniques ». La Banque mondiale, utilisatrice elle aussi, ne raccorde pas les séries
  nominales (§ 3.8). Ce qui est réutilisable sans hypothèse est ce que l'INS a publié : le classeur
  2010-2014 (PIB et emplois) et, pour 1997-2004, la série 100 transmise aux Nations unies.

### 6.6 Rétropolation par secteur institutionnel : ce que dit la littérature

- Les textes rétropolent **série par série, au niveau le plus fin**, puis **rétablissent les
  égalités comptables** : ressources = emplois par opération, soldes par différence, valeur ajoutée
  des branches = valeur ajoutée des secteurs (INSEE fiche 17, p. 2 ; INSEE ACN 2012, diapo 14 et 15 :
  « comptes de biens et services, comptes de secteurs ou comptes financiers »).
- Le calage de l'INSEE est multiplicatif, année par année, dans un ordre fixé pour que toutes les
  égalités soient vérifiées à la fin ; une égalité calée n'est plus modifiée (fiche 17, p. 2-3).
- L'ONU (§ 2.43-2.52) laisse le choix de l'intégration : rééquilibrage complet ; maintien de
  l'intégration passée ; contrainte de préservation des taux des grands soldes ; points de référence
  intermittents ; rééquilibrage autour d'une mesure clé.
- Statistique Canada (2017) a dû redistribuer par secteur des opérations publiées tous secteurs
  confondus (intérêts), recréer des secteurs (ISBLSM, administrations autochtones) par sources
  nouvelles et par solde, et placer l'écart résiduel dans l'excédent d'exploitation des sociétés
  (§ 2, 5, 9).
- Le FMI (2017, chap. 5 § 30) : rétropoler les composantes et sommer donne un agrégat cohérent mais
  dont les taux changent ; « If there is a change in classifications, components that are not
  affected by the classification change should be preserved. »

---

## 7. Lacunes et recherches infructueuses

À verser selon `docs/backlog-routage.md` (aucun fichier du dépôt n'a été modifié par cette note).

1. **Méthode de la rétropolation 2010-2014 de l'INS** : non trouvée. Recherche du 29/11/2026 :
   grep de « méthodolog », « rétropol », « 2010-2014 », « rétrospecti », « séries longues » sur
   `CNAT_VolA_2015-2020.pdf`, `CNAT_VolB_2015-2020.pdf`, `2015-2020-base-2015.pdf`,
   `INS_2021-03_cnat_presentation_SCNT97.pdf` et la note du 15 août 2021 ; lecture de la section
   « Éléments de méthodologie » du volume A (p. 10-12), qui reprend le principe (« de nouvelles
   estimations sont publiées pour le passé ») sans décrire la rétropolation ; fiche
   `sources/ins-comptes-nationaux-publications.md` (le classeur est « la seule publication de l'INS
   qui donne la base 2015 pour 2010-2014 ») ; une recherche sur le web (sans résultat). La « note
   méthodologique plus complète » annoncée p. 3 de la note de 2021 est probablement ce volume A ; ce
   n'est pas établi. Reste à poser à l'INS (question pour le comptable national).
2. **CD de la base 1997 (comptes 1997-2007)** : absent de l'entrepôt (`annexe-pib.md`, § 1.3). Il
   donnerait la rétropolation de l'INS pour les comptes de secteurs, et non le seul PIB.
3. **UNdata, tableau 4.1, séries 30 et 100, 1997-2008** : les pages déposées le 6 octobre 2026
   (`data/raw/undata/sna_401_tunisie_AAAA.html`) s'arrêtent à 50 lignes ; pour les années à deux
   séries, elles ne vont pas au-delà du compte d'affectation des revenus primaires. D.5, D.61 et D.62
   en séries 30 et 100 sur 1997-2008, s'ils existent, sont sur les pages suivantes. Ils donneraient
   un recouvrement 1983 / 1997 de douze ans (1997-2008 ; la série 30 s'arrête en 2008 au tableau 4.1)
   pour les opérations de répartition, et la rétropolation
   1997-2004 de l'INS telle que transmise. Essai du 29/11/2026 : `data.un.org/Data.aspx?…&v=2` et le
   gestionnaire de téléchargement `Handlers/DownloadHandler.ashx` renvoient désormais l'application
   JavaScript « UN System Data Commons » ; non récupéré. Piste : API de la Division de statistique,
   archive du web des pages 2 et suivantes.
4. **Ecart de 1 000,0 MD sur les impôts courants 2017** entre la base 1997 provisoire (7 650,1) et la
   base 2015 (8 650,1) : coquille possible de l'édition 2013-2017, non établie. À poser à l'INS
   (question pour le comptable national).
5. **Attendu base 1983, année 2008** : rapports aberrants (valeur ajoutée 0,179) ; relire le fascicule
   2004-2008 et le registre de la sonde.
6. **OCDE et Eurostat, *Guidelines on Revisions Policy and Analysis* (2008)** : cité de seconde main
   (SCN 2008, § 18.13). Adresses essayées le 29/11/2026 : `https://www.oecd.org/sdd/40316510.pdf`
   (page HTML), `https://web.archive.org/web/2015id_/http://www.oecd.org/std/40316510.pdf` (page
   HTML). Non récupéré.
7. **Manuel de rétropolation d'Eurostat pour la NACE** : cité de seconde main (ONU 2018, § 2.24) ;
   la page `ec.europa.eu/eurostat/web/nace/backcasting` le mentionne, sans lien direct trouvé.
8. **Version définitive du *Handbook on Backcasting* de l'ONU** : non cherchée ; seul le projet de
   2018 est lu.
9. **Algérie (ONS), Égypte (CAPMAS)** : une recherche sur le web (Algérie), aucune (Égypte). Non
   cherché à fond.
10. **HCP Maroc, méthode de la rétropolation 1980-2012 de la base 2007** : non décrite dans la note
    lue ; la publication complète des comptes en base 2007 n'a pas été cherchée.
11. **ECOTRIM, XLPBM, JDemetra+** : versions et licences non vérifiées.

Aucune fiche `docs/recherches.yml` n'est proposée : ces recherches portent sur des publications
statistiques, non sur des textes du *Journal officiel*.

---

## 8. À verser au catalogue de `tunisia-data`

Tous les fichiers sont sous `~/projets/tunisia-data/data/raw/`, collectés le 29 novembre 2026. Le
catalogue n'a pas été modifié (branche d'une autre session).

| Fichier | URL d'origine | SHA-256 |
|---|---|---|
| `onu-backcasting/M12_8iiib_Backcasting.pdf` | https://unstats.un.org/unsd/nationalaccount/aeg/2018/M12_8iiib_Backcasting.pdf | 1662faa8bb6f4334aae9e2080d2bc88d83dc2feb6bb05c841541549b43b266e4 |
| `fmi-manuel-cnt/QNAManual2017.pdf` | https://unstats.un.org/unsd/nationalaccount/docs/QNAManual2017.pdf | 1d55e79fe52c2c2843cc381bc24693b4552bed322c38bb3676cd8cfc367a2f14 |
| `fmi-manuel-cnt/qna2001_ch6.pdf` | https://web.archive.org/web/2020id_/https://www.imf.org/external/pubs/ft/qna/2000/Textbook/ch6.pdf | 003b0923fee36528a9892d9fbef459b7e6f9eae7d3062e51acd8b349658cd0be |
| `fmi-normes/imf_dqaf_national_accounts_2012.pdf` | https://dsbb.imf.org/content/pdfs/dqrs_nag.pdf | fd9fb66b39707a1efd694a73bd05aa2d67990e95ff19d51775b01280944ca386 |
| `eurostat-normes/KS-06-18-355-EN.pdf` | https://unstats.un.org/unsd/nationalaccount/docs/KS-06-18-355-EN.pdf | 6a17932ddf5f12fca9803b643806fe2958209a472339e6a9417ea2e43a30350d |
| `insee-retropolation/fichemethodo17_B2020_retropolation.pdf` | https://insee.fr/fr/metadonnees/source/fichier/fichemethodo17_B2020_retropolation.pdf | a747efaa1cccc14c43530aff2f60a1cce62c0df37ea04e77e0ef90526f884f09 |
| `insee-retropolation/acn14-session1-5-diaporama.pdf` | https://insee.fr/fr/statistiques/fichier/2506363/acn14-session1-5-diaporama.pdf | 5f8a64eeb68416cc93a65b648d01e9ea65b690c1638bdf0289df584ce2b585ea |
| `insee-retropolation/lettre27.pdf` | https://insee.fr/fr/statistiques/fichier/2117592/lettre27.pdf | 2421561dab8ae0df8b897e61a724276c38e61a844926c2d0909e42919fc5cd07 |
| `banque-mondiale-methodes/wb_datahelpdesk_680284_why_countries_revise_wayback2025.html` | https://web.archive.org/web/2025id_/https://datahelpdesk.worldbank.org/knowledgebase/articles/680284-why-do-countries-revise-their-national-accounts | 2df6cf03900e0e3b7a8a090bc395ce465502d224293acb55de5034fa470b3f6e |
| `statcan-methodes/statcan_13-605-x_2017001_14839-eng_wayback20181105.htm` | https://web.archive.org/web/20181105230224id_/https://www150.statcan.gc.ca/n1/pub/13-605-x/2017001/article/14839-eng.htm | 3a9155039d6454cd35381171abee88d3f1fc0d551841305cfe15c90c8d3593f5 |
| `litterature-retropolation/delafuente_2009_sepg_D200908_mixed_splicing.pdf` | https://www.sepg.pap.hacienda.gob.es/sitios/sepg/es-ES/Presupuestos/DocumentacionEstadisticas/Documentacion/Documents/DOCUMENTOS%20DE%20TRABAJO/D200908.pdf | 45a50ffebba793a0a32a86e4fb597e2051f1ebc3bb1ae0eeb4f3a0b40cb6759d |
| `hcp-maroc/hcp_attachment_2233734.docx` | https://www.hcp.ma/attachment/2233734 | 91403c438c45cc5661b29c345c6ab1d5adcc019284aa7106049772b4b9749f6e |
| `hcp-maroc/hcp_attachment_2305587.docx` | https://www.hcp.ma/attachment/2305587 | cad6007af018beeb9b77e8df4735a405b902be3689b8a823d827cf1addccea00 |
| `ansd-senegal/ansd_comptes_nationaux_retropoles_1999-2013_base2014.pdf` | https://www.vie-publique.sn/docs/ad72a882-92f6-433f-a354-a509acaefc5b/comptes-nationaux-retropoles-senegal-1999-2013-base-2014-scn-2008-ansd.pdf | 24c82862eea938fecf219c01b01ca509c060778c99384bf7249965fafaf1a393 |

À ajouter au playbook `sources/chercher-des-donnees-tunisie.md` (techniques) : le site du FMI
(`imf.org/external/pubs/ft/qna/…`) et celui de Statistique Canada refusent les robots — passer par la
copie de la Division de statistique de l'ONU ou par l'archive du web (`id_`) ; le Data Help Desk de la
Banque mondiale a un certificat invalide — archive du web ; UNdata (`data.un.org/Data.aspx`) sert
désormais une application JavaScript au lieu des tableaux HTML (constat du 29/11/2026).

---

## 9. Conclusion : ce qui existe déjà et peut se reprendre tel quel

- **Les données de l'INS déjà rétropolées par lui** : la base 2015 pour 2010-2014 (PIB et emplois,
  classeur du 15 août 2021, dans l'entrepôt) ; la base 1997 pour 1997-2004 (série 100 des Nations
  unies, PIB dans l'entrepôt ; opérations de répartition à récupérer, § 7.3). Ce sont les seules
  séries longues « attendues » qui ne demandent aucune hypothèse de notre part.
- **La doctrine et deux mises en œuvre décrites pas à pas** : FMI 2017, chap. 5 § 20-35 ; ONU 2018,
  chap. 1-4 ; INSEE fiche 17 ; ANSD 2020 (Sénégal) ; Statistique Canada 2017 ; SCN 2008,
  § 18.8-18.17 ; DQAF 2012, élément 4.2.2. Ils donnent, dans cet ordre de préférence : le recalcul par
  l'institut ; à défaut, le raccord des taux de l'ancienne base sur une année de recouvrement
  définitive, au niveau le plus fin, avec rééquilibrage des identités ; la mise en garde contre le
  coefficient quand l'écart vient d'un changement de concept, de frontière ou de nomenclature
  (« with caution », « may lead to incorrect results ») ; la
  déduction des soldes plutôt que leur raccord ; la documentation de chaque rupture.
- **La méthode de contrôle** : comparer anciennes et nouvelles séries, classer les écarts selon la
  taxonomie de l'ONU (§ 3.4-3.10 ; « bruit » ou « nouvelle », § 4.5-4.8), vérifier les identités
  (§ 4.18-4.20). La sonde fait déjà la première étape ; la taxonomie de l'ONU et la grille de
  statistiques de révisions (§ 4.11-4.16, tableau 4.1) se reprennent telles quelles.
- **Les outils**, si une rétropolation par indicateur devenait nécessaire : `tempdisagg` ou
  `rjd3bench` (R), `tsdisagg` ou `statsmodels` (Python, Denton). Le raccord de bases par les taux,
  lui, ne demande aucun outil.
- **Le banc d'essai** du § 6.4 (rétropolation 2010-2014 de l'INS contre raccord par coefficient)
  mesure l'erreur d'un raccord pour le PIB et ses emplois ; pour les opérations de répartition, rien
  de comparable n'existe tant que les tableaux 4.x des Nations unies et le CD de la base 1997 n'ont
  pas été récupérés.

---

## 10. Pistes : CD de la base 1997 et UNdata (passe du 29 novembre 2026, après-midi)

Ajout demandé après la décision de l'auteur (QC6, réponse c) : chercher les deux pistes du § 7
avant d'interroger le comptable national. Les sections 1 à 9 ne sont pas modifiées. Les
recoupements faits ici corrigent le § 7.3 et le § 9 (« la série 100 transmise aux Nations unies,
PIB dans l'entrepôt ; opérations de répartition à récupérer »).

### 10.1 Le CD de la base 1997 : introuvable avec les recherches faites

- **Ce que l'on sait** **[lu]** : édition 2005-2009 (volume n° 15, déc. 2010), p. 3 : « le CD
  accompagnant ce volume contient la série des comptes 1997-2007 élaborées selon le nouveau
  système SCNT97 inspiré du SCN93 des Nations Unies, avec le même format du présent volume ». Le
  « format du présent volume » est donné par sa table des matières (p. 4-6) : chapitre I, ressources
  et emplois de biens et services aux prix courants et de l'année précédente, PIB par l'approche des
  revenus, agrégats et ratios, « opérations agrégées », production, valeur ajoutée et FBCF par
  secteur d'activité et par secteur institutionnel, consommation des ménages, importations,
  exportations ; chapitre II, « Les opérations de répartition » : comptes des sociétés non
  financières, des sociétés financières, des administrations publiques, des ménages, des opérations
  avec l'extérieur, rémunération des salariés par secteur d'activité, impôts nets de subventions,
  revenus de la propriété, « cotisations et prestations sociales et transferts sociaux en nature ».
  Que le CD porte exactement ces tableaux pour 1997-2007 est une **déduction** de la phrase de
  l'INS, non vérifiée : le CD n'a pas été vu.
- **Recherches faites** (29/11/2026) : entrepôt `tunisia-data` (grep « CD », « 1997-2007 » dans
  `sources/` et `docs/` ; texte des éditions 2005-2009, 2006-2010, 2007-2011 : seule l'édition
  2005-2009 mentionne le CD) ; liste des fichiers archivés par l'archive du web sous
  `ins.tn/sites/default/files-ftp3/files/publication/pdf/`, `ins.nat.tn/sites/default/files/` et
  `www.ins.nat.tn/` (4 791 adresses) : éditions `cnat_2001_2005.pdf` à `CNAT 2013-2017.pdf`,
  rapports de la base 2015, aucun fichier `.zip`, `.xls` ou `.mdb` des comptes 1997-2007, aucun nom
  évoquant une série rétrospective (`cnat.pdf`, seul nom générique, est une note trimestrielle de
  2019) ; deux recherches sur le web. Non cherché : catalogues de bibliothèques (BnF, WorldCat,
  bibliothèque de la Banque mondiale ou du FMI), demande à l'INS.
- **Ce qui le remplace en partie** : les tableaux 4.x des Nations unies en série 100 (§ 10.2), qui
  sont la réponse de l'INS au questionnaire des Nations unies et commencent en 1999 dans les
  annuaires lus.

### 10.2 UNdata : les annuaires « Main Aggregates and Detailed Tables » donnent les tableaux 4.x

- **Voies d'accès essayées** :
  - API SDMX des Nations unies (`https://data.un.org/ws/rest/…`, redirigée vers
    `data.un.org/legacy/ws/rest/…`) : quinze flux ; le flux `ESTAT,NASEC_IDCNFSA_A,1.9` (comptes
    non financiers annuels) contient 130 séries tunisiennes, secteurs S.1, S.11, S.12, S.13, opérations
    B.1g à B.9, D.1, D.2, D.21, D.29, D.3, D.4, D.5, D.61, D.62, D.7, D.9, P.1 à P.7 ; **base 2015
    seulement** (PIB 89 802,2 ; 95 286,9 ; 102 011,5… : 2015-2023, neuf valeurs) ; le champ
    `TIME_PERIOD` est vide dans les réponses CSV et XML (défaut du service, constaté le 29/11/2026),
    l'année se déduit de l'ordre et des valeurs. Fichier
    `data/raw/dbnomics-undata/undata_sdmx_NASEC_IDCNFSA_A_TN_2026-11-29.csv`.
  - DBnomics, fournisseur `UNDATA` : mêmes flux (`NASEC_IDCNFSA_A`, 139 séries tunisiennes ;
    `NA_MAIN`, agrégats seulement, sans opération de répartition) ; l'API renvoie une erreur 500 dès
    qu'on demande les observations de `NASEC_IDCNFSA_A`. Fichier
    `data/raw/dbnomics-undata/dbnomics_undata_NA_MAIN_TN_2026-11-29.json`.
  - Base « Analysis of Main Aggregates » (AMA) : estimations de l'ONU, sans séries par base ni
    opérations de répartition ; non retenue.
  - **Annuaires *National Accounts Statistics: Main Aggregates and Detailed Tables*** (MADT), archives
    zip sur `unstats.un.org/unsd/nationalaccount/sdpubs/` (repérées par l'archive du web, servies en
    direct) : **c'est la voie qui marche.** Éditions 2009 à 2012 déposées sous
    `data/raw/undata-madt/` ; chapitre « Tunisia » de la partie V.
- **Contenu** **[lu]** (chapitre Tunisia, tableaux 4.1 « Total Economy (S.1) » à 4.6 « Households
  (S.14) », plus 4.7 à 4.9 dans l'édition 2009) :

  | Édition | Série | Système | Années des tableaux 4.x | Unité |
  |---|---|---|---|---|
  | MADT 2009 | 30 | « 1968 SNA, Tunisian dinar » | 1998-2008 (2009 en « … ») | millions de dinars |
  | MADT 2010 | 100 | « 1993 SNA, Tunisian Dinar » | 1999-2009 | millions de dinars |
  | MADT 2011 | 100 (tableaux 4.x) ; 30 (deux tableaux du chap. 2) | id. | non relevé en détail | id. |
  | MADT 2012 | 100 | « 1993 SNA » | 2001-2011 | millions de dinars |

  Les tableaux 4.x suivent le questionnaire des Nations unies, présenté dans les codes du SCN 1993
  même pour la série 30 (« 1968 SNA ») : opérations D.1, D.2 (D.21, D.29), D.3 (D.31, D.39), D.4
  (**total des revenus de la propriété, sans D.41**), D.5, D.61, D.62, D.7, B.5, B.6, B.8, et, au
  tableau 4.5 (S.13), les mêmes lignes pour les administrations. **Ni D.41 (intérêts) ni D.211 (TVA)
  n'y figurent** ; D.21 (impôts sur les produits) oui.
- **Recoupement avec la sonde** **[calculé]** : D.5 de S.1 en 2005 = 2 947,3 (série 30) et 2 960,7
  (série 100), D.61 = 2 908,4 et 2 939,0, identiques aux attendus base 1983 et base 1997 de
  `qa-annees.csv`. Les tableaux des Nations unies reprennent donc les chiffres des éditions de l'INS.
- **Correction à porter dans l'entrepôt** : `tunisia-data/docs/cnat-approche-revenus.md` (l. 50)
  écrit « l'ONU ne ventile pas par secteur » ; les annuaires MADT donnent les tableaux 4.3 à 4.6 par
  secteur (S.11, S.12, S.13, S.14) en séries 30 et 100. Non corrigé ici (autre dépôt, autre
  session) : à verser au backlog de `tunisia-data`.

### 10.3 Recouvrement base 1983 / base 1997 : huit années, 1999-2006

- Années communes aux tableaux 4.x des séries 30 (MADT 2009) et 100 (MADT 2010) : 1999-2008. Années
  définitives dans les deux bases, d'après les statuts de l'INS : **1999-2006** (base 1983 : 2007
  semi-définitive, 2008 provisoire ; base 1997 : 1999-2004 rétropolées par l'INS, 2005-2006
  définitives). Huit années, contre deux dans la sonde.
- Rapport série 100 / série 30, S.1 (ressources ; D.1 côté emplois du compte d'exploitation)
  **[calculé]**, script `…/scratchpad/ratio.py`, non versionné :

  | Opération | 1999 | 2000 | 2001 | 2002 | 2003 | 2004 | 2005 | 2006 |
  |---|---|---|---|---|---|---|---|---|
  | D.1 rémunération des salariés | 1,093 | 1,084 | 1,090 | 1,096 | 1,105 | 1,099 | 1,020 | 1,010 |
  | D.21 impôts sur les produits | 0,986 | 1,003 | 0,998 | 1,000 | 0,999 | 0,999 | 1,032 | 1,006 |
  | D.4 revenus de la propriété | 1,101 | 1,054 | 1,083 | 1,064 | 1,065 | 1,045 | 1,071 | 1,040 |
  | D.5 impôts courants | 0,963 | 1,000 | 0,973 | 0,987 | 1,005 | 1,005 | 1,005 | 1,002 |
  | D.61 cotisations sociales | 1,013 | 1,009 | 1,009 | 1,008 | 1,010 | 1,006 | 1,011 | 1,014 |
  | D.62 prestations sociales autres que transferts en nature | 0,877 | 0,880 | 0,866 | 0,862 | 0,835 | 0,828 | 0,829 | 0,834 |
  | D.7 autres transferts courants | 1,016 | 0,976 | 1,180 | 1,230 | 1,215 | 1,237 | 1,212 | 1,214 |

  Même calcul pour S.13 (tableau 4.5) : D.1 0,995 à 1,000 ; D.5 0,963 à 1,005 ; D.61 1,000 à 1,013 ;
  D.62 0,802 à 0,857.
- Lecture, sans conclusion de méthode : D.61 garde un rapport à 1 % près sur huit ans ; D.5 et D.21
  sont à 1 près à partir de 2002-2003 ; D.62 dérive (0,88 → 0,83) ; D.1 change de niveau entre 2004
  et 2005 (1,10 → 1,02), c'est-à-dire à la jonction entre les années rétropolées de la base 1997
  et ses années compilées. Les deux années de recouvrement de la sonde (2005-2006) n'auraient pas
  montré cette rupture. En 2008, plusieurs rapports sautent (D.61 1,19 ; D.62 1,08 ; S.13 D.7 1,88) :
  années non définitives, et changement de contenu possible de la série 100 à partir de 2008, non
  établi.
- Réserves : la série 30 est en SCN 1968 recodée par le questionnaire des Nations unies (le contenu de
  D.62 ou de D.7 n'est pas forcément celui du SCN 1993) ; les annuaires sont des relais des chiffres
  de l'INS, de la famille « rapport extérieur », à rapprocher des éditions de l'INS quand elles
  existent (2001-2008 pour la base 1983, 2005 et après pour la base 1997) ; les millésimes diffèrent
  d'une édition à l'autre pour les années récentes (D.1 2008 en série 100 : 19 574,8 dans MADT 2010,
  19 974,8 dans MADT 2012).

### 10.4 Ce que cela permet (question 3 de la consigne)

| Paire de bases | Années définitives communes | Opérations testables | Source |
|---|---|---|---|
| 1983 / 1997 | **1999-2006 (8 ans)** | D.1, D.21, D.4 (total), D.5, D.61, D.62, D.7, B.5, B.6, B.8, pour S.1 et par secteur (S.11, S.12, S.13, S.14, S.2) | MADT 2009 (série 30) et 2010 (série 100) |
| 1983 / 1997 | 2005-2006 (2 ans) | en plus D.41 (intérêts) et D.211 (TVA), absents des tableaux 4.x | éditions de l'INS (sonde) |
| 1997 / 2015 | **2015 seulement** pour les opérations de répartition | aucun test de stabilité possible pour D.1, D.41, D.5, D.61, D.62, D.211 | éditions de l'INS ; le flux SDMX ne couvre que la base 2015 |
| 1997 / 2015 | 2010-2014 (5 ans, base 2015 rétropolée par l'INS) | PIB, consommation finale, FBCF, exportations, importations | classeur du 15 août 2021 (§ 6.4) |

Le test « au moins trois années définitives communes » est donc possible pour le passage de la base
1983 à la base 1997, sur les opérations de répartition des tableaux 4.x, sauf D.41 et D.211. Il ne
l'est pour aucune opération de répartition entre la base 1997 et la base 2015 avec les sources
réunies. Reste à poser à l'INS : le CD 1997-2007 ; une éventuelle rétropolation de la base 2015 au-delà
du PIB ; le statut des années 2016-2017 de la base 1997 (jamais rendues définitives).

### 10.5 À verser (complément du § 8)

Collectés le 29 novembre 2026, sous `~/projets/tunisia-data/data/raw/`.

| Fichier | URL d'origine | SHA-256 |
|---|---|---|
| `undata-madt/madt-2009.zip` | https://unstats.un.org/unsd/nationalaccount/sdpubs/madt-2009.zip | 1a0b532e5a139342459d6096d24d6b6476f2e93a7578c004957c635e8fefc077 |
| `undata-madt/madt-2010.zip` | https://unstats.un.org/unsd/nationalaccount/sdpubs/madt-2010.zip | f324366cba8a4f83573492dd39d81b6817715aa133a905b1535b126f475b9346 |
| `undata-madt/madt-2011.zip` | https://unstats.un.org/unsd/nationalaccount/sdPubs/MADT-2011.zip | 8badbf7065d9a3921f1aab388baabe2768842e2079f4c823b314f0120e78c35a |
| `undata-madt/madt-2012.zip` | https://unstats.un.org/unsd/nationalaccount/sdPubs/MADT-2012.zip | 00ccbf806fadd75255bfa8245b25c82354f5ac68da8f190adb69641d0ff88c05 |
| `dbnomics-undata/undata_sdmx_NASEC_IDCNFSA_A_TN_2026-11-29.csv` | https://data.un.org/legacy/ws/rest/data/ESTAT,NASEC_IDCNFSA_A,1.9/A..TN............... (en-tête `Accept: application/vnd.sdmx.data+csv;version=1.0.0`) | f5368dbbb15dd6021b41d2d5cbe1298dbce038eda09f2e233b576638654553a6 |
| `dbnomics-undata/dbnomics_undata_NA_MAIN_TN_2026-11-29.json` | https://api.db.nomics.world/v22/series/UNDATA/NA_MAIN?dimensions={"REF_AREA":["TN"]}&limit=1000&observations=1 | 0b9b007b16f9b53f65b4ef7076c368a37bd8bce7d54e0b50719c84914bab54ab |

Au playbook `sources/chercher-des-donnees-tunisie.md` : les tableaux 4.x de l'ONU par secteur et
par série se lisent dans les annuaires MADT (zip de cinq PDF par édition, chapitre « Tunisia » de la
partie V), éditions 2004 à 2018 sous `unstats.un.org/unsd/nationalaccount/sdpubs/madt-AAAA.zip`
(liste dans l'archive du web), 2019 et après en PDF unique ; l'API SDMX de `data.un.org` ne sert que
la base 2015 et laisse `TIME_PERIOD` vide. Index à créer dans `bct-archives.md` ou une fiche voisine :
« MADT AAAA, partie V, Tunisia, tableaux 4.1 à 4.6 ».
