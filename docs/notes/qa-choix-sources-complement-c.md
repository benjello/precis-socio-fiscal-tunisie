# Compléments de sources : C4, C11, C18, C21, C22

Statut : 29 novembre 2026. Complète `docs/notes/qa-choix-sources.md` pour les choix C4 (dernière édition publiée pour
chaque année), C11 (lignes non résolues exclues, non devinées), C18 (verdict sur les années définitives, politique
de révision), C21 (raccord entre bases : seules les années définitives communes) et C22 (absence de raccord possible
entre 1997 et 2015). Rattache aussi la décision QC4, qui reprend C18.

## Conventions

- Chaque citation a été recopiée du texte extrait (`pdftotext`) du document nommé ; la mention « relu » signifie que
  le passage a été lu dans ce texte au cours de cette passe. Les citations en anglais sont laissées en anglais.
- Pagination : page imprimée quand elle a pu être rapprochée du texte ; sinon numéro de section ou de paragraphe. Aucun
  numéro n'est donné de mémoire.
- Fichiers dans `~/projets/tunisia-data/data/raw/` : `normes/` (SCN 2008 en français, `SNA2008FR.pdf`),
  `fmi-normes/` (DQAF 2012), `fmi-manuel-cnt/` (manuel des comptes trimestriels, 2017), `onu-backcasting/`
  (ONU 2018, projet), `insee-retropolation/`, `ins-publications/comptes-de-la-nation/`. Documents nouveaux de cette
  passe : voir la dernière section.
- Une pratique « établie » est dite contredire un choix du projet seulement quand un texte lu dit le contraire.

## 1. Ce que disent les normes et les pratiques sur le statut des années

Trois niveaux de statut existent dans les textes lus.

- **INS Tunisie** : trois versions par année, calendrier fixe (provisoire à 6 mois, semi-définitif à 18 mois,
  définitif à 30 mois). Détail au tableau, lignes C18-1 à C18-4.
- **Eurostat (2019)** : « preliminary » et « provisional » désignent des versions révisables ; le statut « final »
  est rattaché au calendrier de l'institut (exemple de l'Istat : estimation définitive de l'année N-3).
- **ONU (AEG 2019)** : une « benchmark estimate » est la dernière version d'une donnée, « generally do not get
  revised ».

Aucun texte lu ne fixe un seuil chiffré de stabilité au-delà duquel une année est dite définitive.

## 2. Tableau

| N° | Source | Citation recopiée | Ce que cela justifie ou contredit |
|---|---|---|---|
| C4-1 | SCN 2008 (français), chap. 18, § 18.12, p. 410 (relu) | « il est essentiel de développer des séries chronologiques cohérentes dans la durée et de présenter des explications afin que les analystes puissent mieux définir les compromis réalisés par l'institut. » | Justifie qu'une année soit lue dans la version la plus récente et que l'écart entre éditions soit expliqué. Le texte ne dit pas « prendre la dernière édition » : c'est une inférence du projet. |
| C4-2 | SCN 2008, § 18.11, p. 410 (relu) | « il ne suffit pas de remplacer simplement les données pour la période la plus récente (ou même en remontant à la date de la nouvelle enquête); en effet, il faut ajuster l'intégralité de la série chronologique » | Justifie qu'une édition récente remplace les valeurs de toute la fenêtre qu'elle couvre. Corollaire pour le projet : une année absente de la dernière édition garde sa dernière version publiée, laquelle n'a pas été ajustée en même temps que les autres. À signaler dans les notes d'année. |
| C4-3 | FMI, DQAF 2012, éléments 3.5.1 et 4.3.1 (relu) | 3.5.1 : « Studies assess the initial estimates against revised or final estimates over a given period of time ». 4.3.1 : « Adequate documentation of revisions is included in the publication of the statistical series and in the database accessible to users. » | Justifie la mesure des révisions entre éditions (`qa-collecte-editions-anterieures-2026-11-29.md` § 5) et la conservation des éditions. Ne dit pas quelle version retenir. |
| C4-4 | Eurostat, *Practical guidelines for revising ESA 2010 data*, édition 2019 (KS-GQ-18-012-EN-N), chap. 9, § 9.3 (relu) | « Routine revisions should result in stable depth of backward revisions for each published edition of annual and quarterly national accounts. » ; « users should not have any problem understanding that data labelled either ‘preliminary’ or ‘provisional’ are subject to revision, as long as the data compiler clearly highlights this in the release. » | Justifie que le statut imprimé dans chaque édition suive la profondeur de révision de cette édition ; la colonne `statut_annee_INS` reprend ce marquage. |
| C4-5 | ONU, AEG, 13e réunion (1-3 octobre 2019), SNA/M1.19/4.2, section de définitions, p. 5 (relu) | « A revision is defined as the numerical difference between two vintages of the same data point. » | Donne la définition de « révision » entre deux éditions que `qa-collecte-editions-anterieures` applique implicitement. Document de travail (« paper »), non adopté comme norme. |
| C18-1 | INS, *Les comptes de la nation, base 1983*, vol. 14, 2004-2008, présentation (p. 3 du fichier) et section « Différentes versions et campagne de comptes » (p. 10) (relu) | « définitifs pour la période 2004 à 2006 / semi-définitifs pour l'année 2007 / provisoires pour l'année 2008 » ; « un compte provisoire six mois après la fin de l'année étudiée. - un compte semi - définitif 18 mois après la fin de l'année étudiée. - un compte définitif 30 mois après la fin de l'année en question. » | Source primaire du calendrier de révision de l'INS. Justifie que `statut_annee_INS` soit une propriété de l'édition et de l'année (le même exercice passe de provisoire à semi-définitif puis définitif). |
| C18-2 | Même volume, p. 10 (relu) | « Une campagne de comptes, qui se déroule du mois d'octobre d'une année donnée (n-1) jusqu'au mois de juin de l'année suivante (n), comporte l'élaboration des comptes relatifs à trois années successives (le compte définitif de l'année n-3, le compte semi-définitif de l'année n-2 et le compte provisoire de l'année n-1). » | Justifie la règle « trois derniers exercices = statuts décroissants » appliquée par le projet. |
| C18-3 | INS, *Les comptes de la nation 2015-2020* (base 2015), présentation, p. 3 imprimée (relu) | « les comptes de la série proposée ici sont définitifs pour la période 2015 à 2018, semi-définitifs pour l'année 2019 et provisoires pour l'année 2020, ceci pour signaler que ceux des exercices 2019 et de 2020 feraient l'objet de probables révisions lors de la prochaine édition. » | Pratique de l'INS en base 2015 : le texte dit lui-même que les années non définitives seront probablement révisées. Justifie d'exclure du verdict les années semi-définitives et provisoires. La première édition de la base compte quatre années définitives, non trois : écart au schéma n-3 de la base 1983, sans explication dans le texte. |
| C18-4 | Mêmes éditions 2001-2005 à 2013-2017 (relu : en-têtes) | Formule répétée : « définitifs pour la période [a à b] / semi-définitifs pour l'année [b+1] / provisoires pour l'année [b+2] » (par exemple 2013-2017 : définitifs 2013 à 2015, semi-définitifs 2016, provisoires 2017) | Justifie le peuplement de `statut_annee_INS` par édition. Le marquage « * semi-définitif, ** provisoire » figure dans les en-têtes de colonnes des tableaux (édition 2021-2025 : « 2024* », « 2025** », notes « *Compte semi-définitif », « **Compte provisoire »). |
| C18-5 | Frigui (INS), « Le Système de Comptabilité Nationale Tunisien », 16e colloque de l'ACN, 7-9 juin 2017, diapositive 4 (relu) | « Pour chaque compagne d'une année n : L'élaboration de trois versions de comptes, à savoir – le compte provisoire (n-1), – le compte semi-définitif (n-2) – le compte définitif (n-3). » | Confirmation indépendante, par un responsable de l'INS, du calendrier de C18-2. |
| C18-6 | FMI, DQAF 2012, éléments 4.3.1 et 4.3.2 (relu) | 4.3.1 : « The revision cycle is predetermined and reasonably stable from year to year. » ; « The revision cycle is made known to the public. » 4.3.2 : « At the time of data dissemination, users are informed whenever data are preliminary. » | Le calendrier de l'INS (C18-1, C18-2) et le marquage des colonnes correspondent à ces attentes. Justifie de traiter le statut imprimé comme l'information officielle de l'institut. |
| C18-7 | FMI, *Quarterly National Accounts Manual*, mise à jour du chap. 12 « Revisions », p. 16 (relu) | « The “final” annual estimates may be revised later as needed, if new data become available or improved methods are developed. » | Nuance : « définitif » n'est pas un engagement de non-révision. Le statut définitif de l'INS est une étiquette de calendrier. Pas de contradiction avec C18, qui se limite à lire les années définitives ; le choix ne les déclare pas immuables. |
| C18-8 | ONU, AEG 2019, SNA/M1.19/4.2, p. 5 (relu) | « Benchmark estimate - A benchmark estimate is defined as the final vintage of a data point. […] Benchmark estimates generally do not get revised and therefore are often also referred to as the “final” estimate. » | Définition de la version finale, fondée sur les sources (recensement, comptes publics audités) et non sur un délai. Le « définitif » de l'INS, fondé sur un délai de 30 mois (C18-1), n'est pas démontré équivalent. Aucune contradiction explicite, mais aucune source ne garantit l'équivalence. |
| C18-9 | Eurostat 2019, chap. 9, § 9.3, exemple de l'Istat (relu) | « For annual accounts, if no significant adjustment to the year N-4 is deemed necessary, Istat publishes a definitive estimate for year N-3 in the release of February of year N. » | Pratique comparable à celle de l'INS (définitif à N-3). Le statut dépend d'une condition (absence d'ajustement significatif de N-4). |
| C18-10 | Carson, Khawaja et Morrison (FMI), *Revisions Policy for Official Statistics: A Matter of Governance*, 54e session de l'ISI, Berlin, 13-20 août 2003, § 22 et § 29, p. 9 et 11 du fichier (relu) | § 22 : « Less frequent revisions, often four or more years apart, may be called “comprehensive,” “major,” “historical,” or “benchmark” revisions. Typically they are occasions for major changes in statistical methods and changes in concepts, definitions, and classifications. Often these revisions are carried back, or backcast, for a number of years. » | Distingue la révision courante (provisoire vers définitif) de la révision de référence. Justifie de séparer, dans la sonde, l'écart dû au statut de l'année de l'écart dû au changement de base (déjà posé dans `qa-retropolation-methodes` § 6.2). |
| C18-11 | Mesure du projet : `qa-collecte-editions-anterieures-2026-11-29.md` § 5.1, tableau des transitions (relu pour les lignes affichées) | Transitions « déf. > déf. » : 14 couples sur 14 inchangés pour chaque opération en base 1997, 10 sur 10 en base 2015 ; transitions « prov. > semi-déf. » : écart maximal 12,92 % (prestations en espèces, base 2015) | Justifie le verdict sur les seules années définitives par la mesure : sur les opérations affichées du compte des APU, une année définitive n'a pas changé d'une édition à l'autre à base égale, alors que provisoire et semi-définitif changent. Preuve du projet, pas d'une norme. Les lignes de S1 (§ 5.2) et la fin de la table 2015 n'ont pas été relues. |
| C11-1 | ONU, *Handbook on Backcasting*, projet de 2018, § 1.28 (relu) | « ratios should only be used when no other corroborating data is available and that the assumptions underlying the ratio methodology are reasonable » | Va dans le sens de ne pas combler une ligne sans donnée par un rapport supposé ; la norme admet toutefois le rapport en dernier recours. |
| C11-2 | FMI, DQAF 2012, élément 3.1.1, point vi (relu) | « Data from administrative records are adequate, and their gaps in terms of detail and coverage are known and accounted for. » | Justifie de recenser les lignes non résolues (`qa-couverture-lignes.csv`) et de dire la couverture au lieu de la masquer. |
| C11-3 | SCN 2008 (français), § 18.15-18.16, p. 410 (relu) | § 18.16 : « La première consiste à reconnaître le problème et à publier des écarts statistiques. […] Le but est de signaler aux utilisateurs le niveau de fiabilité des données publiées. » | Justifie de laisser l'écart visible. Le § 18.17 décrit l'autre voie (« supprimer les écarts […] à prendre les meilleures décisions possibles lorsque des erreurs semblent s'être produites ») ; elle suppose les contraintes d'équilibrage de l'institut, que le projet n'a pas. |
| C11-4 | FMI, DQAF 2012, élément 3.3.1, point ii (relu) | « Sound estimation techniques are employed to adjust data for missing observations in statistical collections. » | Pratique distincte du choix du projet : pour les enquêtes, le cadre demande d'ajuster les données manquantes par des techniques fondées. Le projet exclut au lieu d'imputer. Il ne contredit pas le texte, qui vise les compilateurs d'enquêtes et non l'agrégation de séries publiées, mais il n'applique pas cette pratique. |
| C21-1 | INSEE, fiche méthodologique n° 17, « Rétropolation de la base 2020 », juillet 2024, p. 1 (relu) | « Pour entamer le processus de rétropolation, il est nécessaire d'avoir une année dans la nouvelle base et dans l'ancienne. C'est l'année dite de “raccrochage” : pour la base 2020, cette année est 2019. En base 2014, le compte définitif 2019 a été diffusé en mai 2023 ; pour la base 2020, le compte définitif 2019 a été publié en mai 2024 » | Pratique établie qui concorde avec C21 : l'année de raccord est une année définitive dans les deux bases. L'INSEE en retient une seule ; le projet retient toutes les années définitives communes. |
| C21-2 | FMI, QNA Manual 2017, chap. 5, § 25, p. 81-82 (relu) | « Splicing (or linking) is the simplest and most common backcasting method. […] The only requirement is to have an overlap between the old and new series for at least a period. » | Une année de recouvrement suffit pour raccorder ; le texte n'exige aucun statut. Restreindre aux années définitives est donc plus strict que la norme. Non contredit. |
| C21-3 | ONU 2018, § 2.28 (relu) | « This method assumes that the ratios and splits estimated are stable over the period to which the factors are applied. It is a strong assumption and maybe only usable for a short time span » ; § 2.29 : « If the overlap of double coding shows a trend in changing weights within or among classes, then it is known that the use of one set of factors for the whole back period is not reasonable. » | Justifie de garder plusieurs années communes pour observer un rapport et non une seule : la comparaison sur plusieurs années définitives sert à voir si le rapport varie. Le texte ne fixe aucun seuil de variation. |
| C21-4 | ONU 2018, § 2.15-2.17 (relu) | § 2.17 : « This is a strong assumption. It should be used with caution. » ; § 2.16 : la rétropolation par rapport « raises or lowers the level of the historical series in constant proportion over time » | Pratique établie qui déconseille d'appliquer un rapport constant sans précaution. Le projet ne raccorde pas par coefficient ; sur ce point son choix n'est pas contredit, il est plus prudent que le FMI 2017 § 25. Si un raccord par coefficient était appliqué, il serait conforme au FMI § 25 et sous réserve du § 2.17 de l'ONU. |
| C21-5 | INS, note « Les Comptes Nationaux changent de base », 15 août 2021, p. 1 (relu) | « Lorsque Statistiques Tunisie procède à un changement d'année de base, de nouvelles estimations sont publiées pour le passé. » | Pratique annoncée par l'INS elle-même : c'est à l'institut de publier les estimations passées dans la nouvelle base. Appuie le choix de comparer des valeurs publiées par l'INS plutôt que de les raccorder soi-même. |
| C21-6 | Mesure du projet : `qa-raccord-bases.csv`, colonne `statut_commun` ; INS 2021-2025, p. 35 (non relus ici) | | Non vérifié par cette passe. |
| C22-1 | SCN 2008 (français), § 18.11, p. 410 (relu) | « il faut ajuster l'intégralité de la série chronologique afin de représenter au mieux l'évolution de la série en question sur une période aussi étendue que possible. Dans le cas contraire, des discontinuités inappropriées seraient introduites dans les séries » | **Écart avec la norme.** Le SCN demande à l'institut d'ajuster toute la série. Ne pas raccorder entre 1997 et 2015 laisse la discontinuité, que le texte déconseille. La norme s'adresse au compilateur ; le projet utilise des séries publiées et ne dispose pas des sources. |
| C22-2 | FMI, DQAF 2012, élément 4.2.2 (relu) | « When changes in source data, methodology, and statistical techniques are introduced, historical series are reconstructed as far back as reasonably possible. » ; « Detailed methodological notes identify and explain the main breaks and discontinuities in time series, their causes, as well as adjustments made to maintain consistency over time. » | Première phrase : même écart que C22-1. Seconde phrase : justifie que le projet documente la rupture au lieu de l'effacer. |
| C22-3 | Eurostat 2019, chap. 5, § 5.1, et « Length of time series », p. 22 (relu) | § 5.1 : « Both major ad-hoc and major regular revisions should generate ‘entire time series’ (or as far back as possible). » ; « When Member States carry out large revisions, they go back many years to avoid breaks in time series » | Même écart que C22-1 : la pratique européenne rétropole en entier. Le cadre est celui des États membres de l'UE (ESA 2010), non applicable tel quel à la Tunisie. |
| C22-4 | ONU, AEG 2019, SNA/M1.19/4.2, définition « Comprehensive revisions » p. 7 (relu) | « These types of revisions often result in a break in the time series and a need for the national accounts program to backcast these changes through time. » | Même écart ; confirme que la rétropolation incombe au programme de comptabilité nationale. |
| C22-5 | INS, note du 15 août 2021, p. 1 et classeur du 15 août 2021 (le classeur est décrit dans `qa-retropolation-methodes` § 4, non relu ici) ; Frigui 2017, diapositive 17 (relu) | Frigui, « Le calendrier du changement de base » : « Fin 2019 : une nouvelle génération des comptes nationaux Tunisiens avec des série rétropolées » | Fait : l'INS avait annoncé en 2017 des séries rétropolées ; la rétropolation publiée en 2021 couvre 2010-2014 (d'après `qa-retropolation-methodes` § 4, point 3). Aucun texte lu ne publie de raccord 1997-2010 en base 2015 : l'absence de raccord du projet reproduit l'absence de série INS. |
| C22-6 | ONU 2018, § 4.5-4.8 et § 1.2 (relu) | § 1.2 : « there is little guidance on the time series aspects of the database to be produced » (le SCN) | Justifie que le projet ne trouve pas dans le SCN de méthode de raccord à appliquer ; la méthode vient du manuel de l'ONU (projet) et du FMI 2017. |
| C22-7 | INS 2021-2025, p. 8-9 du fichier, « Que signifie un changement d'année de base » (relu) | « Tous ces éléments sont ensuite tenus pour fixes jusqu'à la base suivante. Mais l'évolution dans le temps des données tenues pour fixes conduit à des comptes de moins en moins précis car de moins en moins spontanément cohérents. » ; « le précédent changement de base a donné lieu déjà à des révisions importantes des concepts utilisés » | Justifie, par l'INS, que les deux bases ne mesurent pas les mêmes concepts en 2015 : un raccord mécanique ne les rendrait pas comparables. Cohérent avec l'ONU 2018 § 3.4-3.10 (taxonomie des problèmes de cohérence, lue dans `qa-retropolation-methodes` § 3.5). |

## 3. Lecture d'ensemble

1. **C4, C18** : le calendrier de l'INS (C18-1 à C18-5) est une source primaire et indépendante. Les normes
   internationales lues demandent un calendrier annoncé et un marquage du statut (DQAF 4.3). Aucune ne dit quelle
   version retenir ni à quelle condition une année est définitive. Le seuil « définitif » est celui de l'INS ; sa
   stabilité est établie par la mesure du projet (C18-11), non par une norme.
2. **C11** : pas de norme sur l'exclusion de lignes non résolues. Les textes lus vont dans le sens de ne pas deviner
   (ONU § 1.28 ; SCN § 18.16) et de dire les lacunes (DQAF 3.1.1 vi), avec une pratique inverse pour les enquêtes
   (DQAF 3.3.1 ii) signalée en C11-4.
3. **C21** : pratique de l'INSEE concordante (année de raccrochage définitive) ; restriction aux années définitives
   plus stricte que le FMI.
4. **C22** : écart reconnu avec le SCN § 18.11, le DQAF 4.2.2, Eurostat (chap. 5) et l'ONU (AEG 2019) : tous
   attendent de l'institut compilateur une rétropolation de toute la série. Ni la pratique de l'INS ni la
   documentation retrouvée ne fournissent de série raccordée entre 1997 et 2015 avant 2010. Le DQAF demande par
   ailleurs de documenter les ruptures, ce que le projet fait.
5. **Raccord par coefficient** : non appliqué. La pratique établie le décrit comme la méthode la plus simple
   (FMI 2017 § 25) et la met en garde (ONU 2018 § 2.17, § 1.27-1.28). Pas de contradiction avec le choix du projet.

## 4. Reste sans source

- *Guidelines on Revisions Policy and Analysis* (OCDE et Eurostat, 2008), cité au SCN § 18.13 : document non
  récupéré (la recherche web renvoie à un lien OCDE périmé, 404) ; l'édition 2019 d'Eurostat (stockée) en reprend
  les principes pour l'Union européenne. Les *ESS guidelines on revision policy for PEEIs* (cités par Eurostat 2019,
  § 6.2) et le document CMFB de juillet 2012 sur la politique de révision (lien trouvé, non téléchargé) n'ont pas été
  lus.
- OCDE, COM/SDD/DAF(2019)11 : l'adresse a renvoyé une page HTML et non le document ; non lu.
- Tout seuil chiffré de stabilité qui ferait d'une année un « définitif » ou d'un rapport un rapport « stable » :
  aucun texte lu n'en donne.
- Tout texte disant d'exclure plutôt que d'imputer une ligne non résolue (C11) : aucun trouvé.
- Tout texte disant de prendre la dernière édition publiée (C4) : aucun trouvé ; C4 repose sur une inférence du SCN
  § 18.11-18.12 et sur la pratique de l'INS (chaque édition remplace les valeurs de sa fenêtre).
- Note méthodologique de l'INS sur le changement de base 2015 plus complète que celle du 15 août 2021 (annoncée p. 3,
  note 1) : non trouvée ; méthode de la rétropolation 2010-2014 non décrite.
- Calendrier public de révision de l'INS pour la période récente (au-delà de ce que disent les éditions des comptes
  de la nation) : non cherché sur le site de l'INS au-delà d'une recherche web sans résultat précis.
- Volume A de l'édition 2015-2020 et publications de 2022 à 2025 : pas de passage sur le statut des années retrouvé
  par recherche de « définitif » ; édition 2021-2025 relue pour les notes de colonnes seulement.
- Pour C21 : `qa-raccord-bases.csv` et les chiffres 7 650,1 / 8 650,1 de INS 2021-2025 p. 35 non relus.

## 5. Documents stockés par cette passe (sous `~/projets/tunisia-data/data/raw/`, catalogue non modifié)

- `eurostat-normes/KS-GQ-18-012-EN-N_practical_guidelines_revising_ESA2010_2019.pdf`
- `fmi-normes/carson_khawaja_morrison_2003_revisions_policy_for_official_statistics.pdf`
- `fmi-manuel-cnt/qna_update_chapter12_revisions.pdf` (mise à jour du chap. 12, texte récupéré sur le site du FMI)
- `normes/AEG13_4.2_2019_framework_recording_communicating_revisions.pdf`
- `ins-publications/comptes-de-la-nation/Frigui_2017_ACN16_SCNT.pdf`
