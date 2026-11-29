# Sources complémentaires par les publications (C7, C8, C13, C17, C20, QC27)

Statut : 29 novembre 2026. Complément de `docs/notes/qa-choix-sources.md`. Les documents ont été relus dans
l'entrepôt `~/projets/tunisia-data/data/raw/` (extraction `pdftotext`, rendu en image pour la page 44 du rapport sur
les entreprises publiques). Aucun document nouveau n'a été stocké. Pagination : numéro imprimé sur la page ; quand la
page n'en porte pas, « fichier p. n » désigne le rang de la page dans le fichier. Les citations arabes sont recopiées
après normalisation Unicode.

## C7. Les recettes techniques des caisses sont-elles comparables aux cotisations du SCN ?

| N° | Source | Citation recopiée | Ce que cela justifie ou contredit |
|---|---|---|---|
| C7-1 | CNSS, notes aux états financiers 2020 (`caisses/cnss/2020/02_Note_explicative_des_Etats_financiers.pdf`), note 5 | « Les produits techniques regroupent principalement le montant « net constaté » des cotisations en principal sans T.O et le montant « net recouvré » des cotisations en taxation d'office et en pénalités au titre des quatre trimestres civils. » | Les produits techniques de la CNSS sont des cotisations, en droits constatés pour le principal. Le mot « principalement » et la présence des pénalités laissent un résidu hors D.61 non chiffré par la source. |
| C7-2 | CNSS, « La CNSS en chiffres », planche « Évolution des cotisations CNSS (ensemble des régimes) », millésime 2020 (`2020/11_Evolution_des_recettes.pdf`) | Série 2000-2020, dernière valeur « 3 430 » (2020), précédente « 3 445 » | 3 430 est la valeur de la colonne `CNSS_rt` 2020 de `qa-d61.csv` : pour 2020 la série des recettes techniques de la CNSS est la série de ses cotisations, tous régimes. |
| C7-3 | CNAM, bilan 2020-2021 (`caisses/cnam/BILAN_2020-2021.pdf`), « Etat du Résultat », fichier p. 3 | « PRODUITS TECHNIQUES 3,525,176 3,838,252 » (milliers de dinars, 2020 et 2021) | Valeurs égales à `CNAM_rt` 2020 (3 525,2) et 2021 (3 838,3). Le document ne définit pas le contenu des produits techniques (non vérifié : pas de note explicative dans les quatre pages). Même état : « Provisions/ Comptes des Cotisants -165,442 -165,299 », déduction placée après la marge technique. |
| C7-4 | CNAM, même bilan, « Etat des Flux de Trésorerie » | « Encaissements des cotisations 2,275,193 2,044,656 » (2020, 2021) | Les cotisations encaissées sont inférieures aux produits techniques de 1 250 et 1 794 millions de dinars : les produits techniques sont en droits constatés, pas en encaissements. Cohérent avec C6 (droits constatés). Les années comparées dans le tableau des flux portent un en-tête « 2020 2015 2021 » : colonnes à relire avant tout usage. |
| C7-5 | CNRPS, *Rapport annuel d'activité 2020* (`caisses/cnrps/ra_2020.pdf`), p. 25 | « بلغ حجم العائدات المتأتية من المساهمات بعنوان مختلف األنظمة االجتماعية 5518,756 م.د سنة 2020 » | La caisse appelle « contributions » (المساهمات) le total 5 518,756, égal à `CNRPS_rt` 2020 (5 518,8). Il ne s'agit donc pas de transferts de l'État : c'est la rubrique de cotisations de la caisse, péréquation comprise (voir C8). |
| C7-6 | CNRPS, rapport 2020, p. 23 | « عائدات األنظمة االجتماعية تمثل الجانب األكبر من العائدات الجملية للصندوق بنسبة 99,4% » (total des recettes 5 553,394) | Les recettes autres que celles des régimes sociaux pèsent 0,6 % du total de la caisse. |
| C7-7 | CNRPS, rapport 2020, p. 24, tableau des recettes et coûts globaux | Lignes « مساهمة ميزانية الدولة لفائدة الصندوق » (– en 2019 et 2020) et « المساهمة التضامنية االجتماعية » (460 en 2020, 450 en 2019, 200 en 2018) | La contribution de solidarité et l'apport de l'État sont des lignes distinctes, placées en dessous du résultat net ; elles ne sont pas dans le total de 5 518,756. |
| C7-8 | Ministère des Finances, rapport sur les entreprises publiques, LF 2025 (`caisses/minfin/rapport_ep_LF2025.pdf`), tableau des caisses, p. 44 (page lue en image, tableau pivoté) | Lignes « إيرادات فنية » et « منح الاستغلال * » ; note « تتضمن منح االستغالل المساهمة التضامنية االجتماعية » ; CNRPS 2021 : 5807,8 | Dans ce tableau, les subventions d'exploitation (qui contiennent la contribution de solidarité) forment une ligne séparée des recettes techniques. Les recettes techniques du ministère ne contiennent donc pas la contribution de solidarité, ce qui va dans le sens d'une comparabilité avec D.61. |
| C7-9 | Même rapport, p. 43 | Valeurs 4168,7 (2022) et 4556,9 (2023) | Valeurs de `CNSS_rt` 2022 et 2023 retrouvées dans la page ; l'attribution de la colonne à la CNSS n'a pas été relue dans l'en-tête du tableau (non vérifié). |

Lecture. Pour chacune des trois caisses, le total retenu comme « recettes techniques » est, selon la caisse, une
rubrique de cotisations (CNSS, notes aux états financiers ; CNRPS, rapport 2020) ou un « produit technique » dont la
composition n'est pas décrite (CNAM). Aucune de ces sources ne compare ce total à D.61 du SCN. Les écarts possibles
sont : pénalités (CNSS), péréquation des pensions (CNRPS), cotisations d'autres natures dans les produits de la CNAM
(non vérifié).

## C8. CNRPS : cotisations seules et péréquation en 2021-2023

| N° | Source | Citation recopiée | Ce que cela justifie ou contredit |
|---|---|---|---|
| C8-1 | CNRPS, rapport 2020, p. 25-26 | « املساهمات املحمولة على األجراء واملشغل سجلت زيادة قدرها 689 م.د بنسبة 19% حيث ارتفعت مساهمات األجراء بـ314 م.د أي بنسبة 23% ومساهمات املشغل بـ375 م.د أي بنسبة 16,5% » ; p. 26 : « ارتفاع املساهمات بعنوان التعديل اآللي للجرايات حيث سجلت زيادة بما قيمتها 123 م.د وبنسبة 17% » | La caisse distingue trois flux de « contributions » : salariés, employeur, péréquation (التعديل الآلي). Seules les variations 2019-2020 sont données (pas les niveaux dans ces phrases). Les niveaux déduits des variations (salariés + employeur 2020 environ 4 315 ; péréquation environ 847) donnent une part de l'ordre de 78 % du total 5 518,8, voisine de la part de 78,5 % de `qa-d61.csv`. Calcul fait ici sur les pourcentages imprimés, sans tableau de niveaux : indicatif. |
| C8-2 | CNRPS, rapport 2020, p. 25 | « ارتفاع العائدات املتأتية من النظام العام للتقاعد التي بلغت 5245,455 م.د مقابل 4473,369 م.د » | Le régime général de retraite fait 5 245,455 sur 5 518,756 (95 %) ; le reste est le capital-décès (197,175) et les autres régimes (p. 26, tableau par régime). |
| C8-3 | Fichiers `caisses/cnrps/rapport_ada_2019.pdf` à `rapport_ada_2025.pdf` | Titre de l'édition 2025, relu par l'agent de collecte : « تقرير نشاط الصندوق ... في مجال تكريس الحق في النفاذ إلى المعلومة لسنة 2025 » (relu ici : couche texte de 2021 et 2022 illisible ; 2025 : titre arabe lisible, pages de comptes absentes) | Ces fichiers sont les rapports d'accès à l'information (loi organique 2016-22), pas les rapports d'activité financiers. Ils ne contiennent pas de comptes. Ils ne répondent pas à la question de C8. |
| C8-4 | Entrepôt : `caisses/cnrps/ra_2014.pdf` à `ra_2020.pdf`, `bilan2015.pdf` à `bilan2019.pdf` ; `manifeste.csv` | Aucun `ra_2021`, `ra_2022`, `ra_2023`, `bilan2020` à `bilan2023` | Les rapports d'activité 2021-2023 ne sont pas dans l'entrepôt. |
| C8-5 | Recherche web du 29/11/2026 (une requête en arabe) ; `qa-collecte-caisses-2026-11-29.md` § S1 (Wayback CDX, site en direct, huit essais) | La requête ne renvoie aucun document de la caisse | Les rapports 2021-2023 ne sont pas trouvés en ligne ; cela ne prouve pas leur inexistence (la note de collecte le dit déjà). |
| C8-6 | Ministère des Finances, rapport EP LF 2024, p. 69, d'après `qa-collecte-caisses-2026-11-29.md` § S1 (non relu ici) | « بعنوان التعديل الآلي للجرايات وخاصة المحمولة على كاهل املؤسسات املشغلة » | Motif qualitatif de hausse des recettes en 2022 ; aucun montant. Ne remplace pas l'hypothèse de part constante. Non vérifié. |

Lecture. La source primaire de la ventilation (rapport d'activité de la caisse) existe pour 2020 et sépare cotisations
et péréquation en variations ; pour 2021-2023 elle n'est pas disponible. L'hypothèse de part constante reste sans
source de niveau.

## C13. Les trois bases de l'INS : années couvertes par chaque édition

Dossier `ins-publications/comptes-de-la-nation/`. Pages de titre ou préface relues.

| N° | Source | Citation recopiée | Ce que cela justifie ou contredit |
|---|---|---|---|
| C13-1 | INS, *Les comptes de la nation*, « Agrégats et tableaux d'ensemble 2001-2005 », volume n° 11 (`2001-2005.pdf`), page de titre et préface | « Les Comptes de la Nation Base 1983 » ; « Ce volume couvre la période 2001-2005. » | Base 1983 : début de la couverture retenue, 2001. |
| C13-2 | Idem, 2002-2006 (vol. 12), 2003-2007 (vol. 13), 2004-2008 (vol. 14) | « Base 1983 » sur chaque page de titre ; « Ce volume couvre la période 2004-2008. » | Base 1983 : dernière édition 2004-2008, d'où la fenêtre 2001-2008. Les volumes antérieurs à 2001-2005 ne sont pas dans le dossier. |
| C13-3 | Idem, 2005-2009 (n° 15, décembre 2010), page de titre ; préface | « NOUVEAU SYSTEME DE COMPTABILITE NATIONALE TUNISIEN ... Base 1997 » ; « le CD accompagnant ce volume contient la série des comptes 1997-2007 élaborées selon le nouveau système SCNT97 » | Base 1997 : première édition imprimée 2005-2009. Une série 1997-2007 existe sur CD, absente de l'entrepôt : les années 1997-2004 en base 1997 existent donc hors du dossier. |
| C13-4 | Idem, 2012-2016 (« Edition 2018 ») et 2013-2017 (« Edition 2019 »), page de titre | « Base 1997 » ; « Ce volume couvre la période 2013-2017. » | Base 1997 : dernière édition 2013-2017, d'où la fenêtre 2005-2017. |
| C13-5 | Idem, 2015-2020, volume A (« Edition 2022 »), préface | « Un nouveau Système des Comptes Nationaux tunisien (SCNT base 2015) a ainsi pris le relais sur celui de la précédente génération des comptes en base 1997. » | Base 2015 : première publication en 2022 (2015-2020). |
| C13-6 | Idem, 2021-2025 (« Edition 2026 »), page de titre ; p. 9 | « Base 2015 » ; « Depuis son instauration dans les années quatre-vingt avec la première base 1983, le Système de Comptabilité Nationale Tunisien (SCNT) aura connu deux changements de base : 1997 et ... » (phrase interrompue en fin de ligne, suite non recopiée) | Base 2015 : couverture jusqu'à 2025 (2024 semi-définitif, 2025 provisoire, p. 94). Trois générations : 1983, 1997, 2015. |
| C13-7 | INS, note « Les Comptes Nationaux changent de base » (`INS_2021-08-15_note_changement_de_base_2015.pdf`), p. 1 | « l'élaboration de la troisième génération des comptes nationaux tunisiens, succédant à celles de 1983 et de 1997 » | Confirme les trois bases par l'INS. |

Lecture. Les années du projet (2015 : 2015-2025 ; 1997 : 2005-2017 ; 1983 : 2001-2008) sont celles des éditions
du dossier. Elles ne sont pas les années couvertes par chaque base : la base 1997 a une série 1997-2007 sur CD
(C13-3), et le dossier ne contient pas d'édition antérieure à 2001-2005 en base 1983. Les chiffres de couverture
(TVA 99 %, etc.) ne sont pas relus ici.

## C17. Écart de 10,5 MD entre la somme des dix régimes de la CNSS et le total de la planche

| N° | Source | Citation recopiée | Ce que cela justifie ou contredit |
|---|---|---|---|
| C17-1 | `tunisia-data/data/processed/caisses/cnss_pensions_par_regime.csv`, année 2020 (recalcul) | Dix régimes : 3340,044 + 178,272 + 27,618 + 277,048 + 131,556 + 28,109 + 3,512 + 0,568 + 9,800 + 27,480 | Somme = 4 024,007. Les quatre natures de pension (retraite, invalidité, survie conjoints, orphelins) donnent 4 024,028. |
| C17-2 | CNSS, « Les pensions (Année 2020) » (`caisses/cnss/2020/15_Les_pensions.pdf`) | « Régime des Salariés Non Agricoles : 3340,044 MD » ... « Faibles revenus : 27,480 MD » ; « Retraite : 3260,535 MD » ... « Survie Orphelins : 96,852 MD » | Les deux répartitions de la planche, par régime et par nature, s'accordent à 0,02 près sur 4 024,0. |
| C17-3 | CNSS, « Évolution des dépenses de prestations servies » (`2020/12_Évolution_des_dépenses_des_régimes_de_sécurité_s.pdf`), couche texte | Valeurs imprimées « 4 013,6 » (2020), « 3 635,6 » (2019), « 3 226,4 » (2018), « 2 916,6 » (2017), « 2 631,5 » (2016) ; total « 4184,0 » (2020) ; légende « Pensions » | Le total de pensions de la planche des dépenses est 4 013,6 ; l'attribution de chaque valeur à la légende « Pensions » repose sur la lecture à l'image de l'agent de collecte (non relue ici). |
| C17-4 | Recalcul à partir de C17-1 | Régimes « travailleurs de chantiers (convention) » 9,800 et « artistes, créateurs et intellectuels » 0,568 | 4 024,007 − 9,800 − 0,568 = 4 013,639, soit 4 013,6 à la précision imprimée. Même relation en 2019 : somme des dix régimes 3 645,856, moins chantiers 9,667 et artistes 0,603 = 3 635,586, soit 3 635,6 (planche). **L'écart de 10,4 MD en 2020 et de 10,3 MD en 2019 est égal, à l'arrondi près, à la somme des deux plus petits régimes.** |
| C17-5 | Contre-épreuve sur 2016 et 2017 (même fichier) | Somme des dix régimes 2016 : 2 631,485 ; 2017 : 2 916,585 | Ces sommes égalent les valeurs de la planche (2 631,5 et 2 916,6) sans retrait. La relation de C17-4 ne vaut donc pas pour 2016-2017 : la coïncidence de 2019-2020 n'est pas une règle établie. |

Lecture. Le calcul explique numériquement l'écart (10,4 MD, non 10,5 : l'écart de 10,5 vient de l'arrondi 4 024,1 −
4 013,6 de la note) par l'absence de deux régimes dans la valeur « pensions » de la planche des dépenses en 2019 et
2020, mais pas en 2016-2017. Aucun texte de la CNSS ne le dit (non vérifié par un texte). Les états financiers 2020
(`01_Etats_Financiers.pdf`, `03_Budget.pdf`) n'ont pas de couche texte exploitable pour les pensions. Conséquence
pour C17 : si les deux régimes sont hors du total de la planche des dépenses mais présents dans la planche des
pensions, « tous les régimes sont dans les totaux » reste vrai pour la planche des pensions (4 024,0) et vrai à 10 MD
près pour la planche des dépenses.

## C20. Lecture par secteur et par côté (emplois, ressources)

| N° | Source | Citation recopiée | Ce que cela justifie ou contredit |
|---|---|---|---|
| C20-1 | INS, présentation du SCNT 97 (`INS_2021-03_cnat_presentation_SCNT97.pdf`, extrait d'un volume 2008-2012), p. 8, § 5.2 | « Son architecture est telle qu'elle permet de mettre face à face les receveurs et les verseurs pour chaque opération. Ainsi le TCEI est construit, opération par opération, soit ligne par ligne, en ayant à gauche les secteurs institutionnels pour lesquels cette opération constitue un emploi, et, à droite, les secteurs institutionnels pour lesquels la même opération constitue une ressource. » | Règle de lecture de l'INS (base 1997) : une opération est un emploi pour le secteur qui la verse et une ressource pour celui qui la reçoit. Justifie le choix de comparer au même secteur et du même côté (C20). La source est celle de la base 1997, pas celle de 2015. |
| C20-2 | INS 2021-2025 (édition 2026), p. 94, tableau « Compte des administrations publiques (APU) » | Colonne « EMPLOIS » : « Intérêts 5 919,9 » ; « Prestations sociales en espece 13 691,3 » (2023) ; colonne « RESSOURCES » (p. 95) : « Intérêts 353,2 » | L'intérêt versé par les APU figure en emplois (5 919,9), l'intérêt reçu en ressources (353,2) : lecture conforme à C20-1 sur les comptes de secteur. |
| C20-3 | INS 2021-2025, introduction, p. 15 | « les APU sont décomposés en trois sous-secteurs institutionnels ... L'Administration Centrale comprend l'État ... et les établissements publics non administratifs (EPNA) à compétence nationale, en particulier les hôpitaux publics ; les Administrations Locales ... et les Organismes de Sécurité Sociale » | Définition des sous-secteurs. Les sous-secteurs sont aussi la base de la comparaison par secteur. À noter : la phrase place les EPNA, non les établissements publics administratifs, dans l'administration centrale (voir QC27). |
| C20-4 | INS 2021-2025, p. 19 | « Afin de mieux guider les utilisateurs dans la lecture de certains tableaux de ce document, nous fournissons dans les deux pages suivantes deux tables explicatives. » | Les deux tables portent sur les nomenclatures d'activités (NAT vers SCNT), pas sur la lecture des emplois et ressources. |

Lecture. La note méthodologique de l'édition 2026 ne contient pas d'indication de lecture des emplois et des
ressources par secteur (recherche des termes « emplois » et « ressources » dans les 24 premières pages : seuls les
tableaux de ressources-emplois de biens et services et le tableau des équilibres sont cités). La règle figure dans la
présentation du SCNT 97 (C20-1). Les couvertures de `qa-secteurs.csv` ne sont pas relues ici.

## QC27. Rubriques du titre II du budget dans la FBCF de l'administration centrale

| N° | Source | Citation recopiée | Ce que cela justifie ou contredit |
|---|---|---|---|
| QC27-1 | INS 2021-2025, p. 69, « FBCF par secteur institutionnel » | « ADMINISTRATIONS CENTRALE 4 620,1 4 162,2 4 899,2 5 715,2 5 132,5 » (2021 à 2025) ; « COLLECTIVITES LOCALES 425,7 ... 436,0 » ; « ORGANISMES DES SECURITE SOCIALE 6,8 ... 10,8 » | Valeurs attendues de la FBCF de l'administration centrale (4 899,2 en 2023). Aucune ventilation par rubrique budgétaire. |
| QC27-2 | INS 2021-2025, p. 72, « FBCF des administrations publiques par domaine » | « EQUIPEMENTS COLLECTIFS DES ADMINISTRATIONS PUBLIQUES 3 913,3 3 604,8 3 703,1 » ; « Services administratifs divers 2 453,8 ... 2 348,4 » ; « TOTAL GENERAL 5 052,6 4 653,3 5 346,0 » | Ventilation par domaine d'activité, pas par rubrique du titre II. Ne permet pas de relier « investissements directs », « financement public » et « emprunts extérieurs » à la FBCF. |
| QC27-3 | INS 2021-2025, introduction, p. 15 | « Les sources statistiques mobilisées s'articulent sur des données budgétaires : les recettes et les dépenses détaillées de l'Etat et des collectivités locales et les états financiers des caisses de sécurité sociales. » | L'INS dit s'appuyer sur les dépenses détaillées de l'État. Il ne dit pas quelles rubriques deviennent de la FBCF. |
| QC27-4 | INS 2021-2025, introduction, p. 14-15, « Les comptes des APU » | Voir C20-3 | La mention, attribuée à l'INS dans `qa-collecte-sources-diverses-2026-11-29.md` § 3.3, selon laquelle la FBCF de l'administration centrale inclurait les établissements publics administratifs financés par le « financement public » **n'a pas été retrouvée** dans les pages relues (la note INS parle des EPNA à compétence nationale). Non vérifié. |
| QC27-5 | Ministère des Finances, DGRE, « Résultats provisoires de l'exécution du budget de l'État à fin 2019 » (`minfinances/execution_budget_fin2019.pdf`), annexe « Définitions », fichier p. 19 | « Le Budget d'Equipement de l'Etat (Titre II) y compris les paiements directs sur tirages extérieurs (n'ayant pas transité par le CCT) au titre des projets de l'Etat ainsi que les prêts extérieurs rétrocédés aux entreprises publiques. » | Le titre II contient des prêts rétrocédés aux entreprises publiques : ce ne sont pas des dépenses de FBCF de l'État. |
| QC27-6 | Même document, fichier p. 20 | « Les Dépenses d'équipement ... comprennent : - Les investissements directs de l'Etat, - Les transferts et les prêts accordés aux entreprises publiques et les dépenses des Fonds du Trésor. - Les prêts et avances du trésor » | Les « dépenses d'équipement » de la présentation analytique mêlent investissement, transferts, prêts et dépenses des fonds du Trésor. Explique que l'équipement budgétaire dépasse la FBCF. |
| QC27-7 | Même document, fichier p. 21, tableau de correspondance entre classification budgétaire et présentation statistique | « Dépenses Titre II : Section 3 : Dépenses de développement ; Partie 6 : Investissements directs ; Partie 7 : Financement public ; Partie 8 : dépenses imprévues ; Partie 9 : dépenses sur ressources extérieures affectées » ; en regard : « Dépenses en capital : les dépenses de capital du Ministère de la défense sont classées en dépenses courantes « biens et services » » | Seule règle de passage entre titre II et dépenses en capital publiée par le ministère : les dépenses de capital de la défense sont reclassées en dépenses courantes dans cette présentation. L'INS, lui, capitalise les systèmes d'armement dans la FBCF en base 2015 (introduction, section « Élargissement de la notion de FBCF » : « Le SCN 2008 recommande de comptabiliser en FBCF les achats de systèmes d'armement » ; page non relevée, passage non relu en entier). |
| QC27-8 | Ministère des Finances, résultats provisoires de l'exécution à fin décembre 2023 (`minfinances/resultats_provisoires_execution_budget_fin_decembre_2023.pdf`), fichier p. 24 | « dans la nouvelle LOBE il n'y pas de distinction entre le titre 1 et le titre 2 ... (suppression des titres 1 et 2) ... (suppression de la partie 09) » | À partir de la nouvelle loi organique du budget, les titres I et II et la partie 9 disparaissent : la série des rubriques du titre II s'arrête à la date d'application (non précisée dans le passage relu). |
| QC27-9 | FMI, *Fiscal Transparency Evaluation*, Country Report n° 16/339, novembre 2016, p. 47 | « Despite a structure based on the distinctions between Recurrent (Title I: "Management Expenditures") and Investment (Title II: "Development Expenditures" excluding principal repayments on the debt) ... the investment effort is divided fragmented. It is distributed between: (i) direct investment; (ii) public financing (capital appropriations provided to the EPNAs and public corporations); and (iii) development expenditures funded by external resources » | Le financement public est une dotation en capital aux EPNA et aux entreprises publiques : ce sont des transferts en capital pour l'État (D.9), et la FBCF a lieu chez le bénéficiaire. Ceci va contre l'inclusion du financement public dans la FBCF de l'État ; l'effet sur la FBCF des EPNA classés en administration centrale est à voir à part. |
| QC27-10 | FMI, même rapport, p. 29, § 27-28 | « The economic classification system used for the budget does not conform to international standards » ; p. 33 : « The reconciliation takes the form of a transition table between the budget classification system and the statistical presentation. » | Pas de table de passage budget vers comptes nationaux dans le rapport ; une table budget vers statistiques de finances publiques existe dans le bulletin mensuel (voir QC27-7). |
| QC27-11 | FMI, Article IV 2021, Country Report n° 21/44 (`entreprises-publiques/fmi_2021_cr2144_article_iv.pdf`), tableau 4, p. 32 | Lignes « Capital expenditure » (5 945 ; 6 140 ; 6 830 ; ...) et « Net lending » | Pas de ventilation du titre II (une seule ligne). Annexe « Statistical Issues » : « Tunisia produces annual and quarterly central government data applying the Government Finance Statistics Manual 1986 (GFSM1986) » ; le même rapport décrit la comptabilité nationale selon « SNA 1993 ». Ne contribue pas à la correspondance titre II vers FBCF. |
| QC27-12 | Série du titre II, `qa-collecte-sources-diverses-2026-11-29.md` § 3.3, d'après `minfinances/repartition_depenses_LF2026.xls` (non rouvert ici) | « 2.2 Financement Public » 2 387,4 (2020) à 3 110,55 (2023) | Le financement public est du même ordre de grandeur que l'écart entre les investissements directs et la FBCF de l'administration centrale ; c'est la raison de l'ambiguïté. Non vérifié ici. |

Lecture. Aucune des publications relues ne donne la correspondance entre les rubriques du titre II et la FBCF de
l'administration centrale de l'INS. Elles donnent : les rubriques (QC27-7), le contenu du titre II (QC27-5, 27-6), le
fait que le financement public est une dotation en capital à des entités tierces (QC27-9), la valeur de la FBCF par
sous-secteur (QC27-1) et par domaine (QC27-2).

## Reste sans source

- C7 : la composition exacte des produits techniques de la CNAM ; la part des pénalités dans ceux de la CNSS ; la
  comparaison explicite des recettes techniques avec D.61 (aucune publication de caisse ou du ministère ne la fait).
  L'attribution des colonnes du tableau p. 43-44 du rapport EP LF 2025 aux caisses n'a pas été relue pour la CNSS.
- C8 : les niveaux de cotisations et de péréquation de la CNRPS en 2021-2023 ; les rapports d'activité 2021-2023
  (absents de l'entrepôt, non trouvés par une requête web) ; les niveaux 2020 par flux (seules les variations sont
  imprimées dans les pages relues).
- C13 : les années 1997-2004 de la base 1997 (CD joint à l'édition 2005-2009, non stocké) ; les éditions de la base
  1983 avant 2001-2005 ; les couvertures chiffrées.
- C17 : l'explication de l'écart par une source de la CNSS (le rapprochement avec les régimes chantiers et artistes
  est un calcul, valable en 2019-2020 et non en 2016-2017).
- C20 : aucune règle de lecture dans la note méthodologique de l'édition 2026 ; la règle de l'INS se trouve dans la
  présentation du SCNT 97 (base 1997).
- QC27 : la correspondance entre rubriques du titre II et FBCF de l'administration centrale ; l'inclusion des
  établissements publics administratifs au titre du financement public (mention non retrouvée) ; la date de
  suppression des titres I et II.
