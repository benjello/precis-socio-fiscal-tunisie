# Plan : l'accueil en langage courant, structure par les comptes conservée

Statut : **exécuté le 29/11/2026** (option b ; VI = « L'investissement et les entreprises publiques », option a de l'auteur), branche `accueil/langage-courant`, empilée sur `qa/reconstruction-comptes`.
Il porte sur la page d'accueil de la branche d'intégration (#851, « ne pas fusionner sans accord »), donc dans
une PR à part, empilée sur elle, et non dans la PR #921.

## Décision et principe

- La **structure** reste la séquence des comptes nationaux : neuf parties, mêmes volumes, même ordre, mêmes
  numéros. Rien ne se déplace sur le disque.
- Les **intitulés** que lit le visiteur passent en langage courant. Le terme des comptes nationaux reste
  visible en sous-titre, pour l'économiste et le comptable.
- Le plan par les comptes (page `plan-comptes`) et le sommaire par les comptes (`vue-comptes`) gardent leurs
  noms et restent liés depuis l'accueil : c'est l'entrée de l'auteur et du comptable.

## Les neuf intitulés (version du 29/11/2026, après les réponses de l'auteur)

Décisions de l'auteur : **aucun numéro** (ni « 0 », ni chiffres romains : ils n'ont pas de sens pour le visiteur, mieux vaut ne
rien mettre) ; **un sous-titre** pour II et III, qui nomme ce que l'intitulé court omet ; **VI à reprendre** (« Investir, et le
capital public » ne convient pas). L'ordre de la page porte la séquence ; la phrase d'introduction dit « dans l'ordre ».

| Intitulé actuel | Intitulé proposé | Sous-titre (terme des comptes et contenu) | Volumes |
|---|---|---|---|
| 0. Le cadre | **Le cadre** | La population, les comptes de la nation, les finances publiques | cadre |
| I. La production | **Les activités productives** | Le compte de production : la valeur ajoutée des branches | agriculture, transport, environnement, industrie, energie, logement |
| II. La formation des revenus | **Les revenus du travail et de l'activité** | La formation des revenus : salaires et rémunérations publiques, revenu des entreprises individuelles et de l'informel, subventions sur les produits (la compensation) | marche_travail, remunerations_publiques, informel, compensation |
| III. La distribution secondaire du revenu | **Impôts, cotisations et prestations** | La distribution secondaire du revenu : impôts d'État et impôts locaux, cotisations et caisses de sécurité sociale, retraites et prestations en espèces | fiscalite, finances_locales, cotisations_sociales, caisses, retraites, prestations_sociales |
| IV. La redistribution en nature | **Santé et éducation** | La redistribution du revenu en nature : soins et enseignement fournis ou remboursés par l'État | sante, education |
| V. L'utilisation du revenu | **Consommer et épargner** | L'utilisation du revenu | consommation |
| VI. L'accumulation | **L'investissement et les entreprises publiques** (option a, choisie) | L'accumulation : compte de capital et compte financier | entreprises_publiques, investissement |
| VII. Le reste du monde | **Les échanges avec l'étranger** | Le reste du monde | echanges |
| VIII. La synthèse | **La vue d'ensemble** | La synthèse : redistribution d'ensemble, soldes, dette, recoupements | synthese |

**VI : trois options** (les volumes sont les entreprises publiques et l'investissement) :
- **a)** « L'investissement et les entreprises publiques » : dit exactement les deux volumes (recommandé) ;
- **b)** « Épargne, investissement et entreprises publiques » : plus complet, plus long ;
- **c)** « Investissement et patrimoine public » : plus général, mais « le patrimoine public » est un volume à venir.

## Ce qui change, fichier par fichier

| Fichier | Modification | Risque |
|---|---|---|
| `precis/fr/index.qmd` | neuf titres `###` **sans numéro** et la première ligne de chaque chapô (sous-titre en italique) ; la phrase d'introduction de « Les parties » (« dans l'ordre ») | aucun lien externe ne vise ces titres (vérifié : seules `comment-lire` et `principes-structure` les citent en toutes lettres) |
| `precis/fr/parties.yml` | `titre` et `chapo` des neuf parties du plan A | la page `plan-comptes.qmd` est engendrée : à régénérer |
| `precis/fr/principes-structure.qmd` | première colonne du tableau « La structure : neuf parties » (sans numéro) | table à relire avec le texte autour |
| `precis/fr/comment-lire.qmd` | la phrase « neuf parties, qui suivent la séquence des comptes nationaux : le cadre ; la production… » | texte à réécrire avec les nouveaux noms |
| `precis/ar/index.qmd` et pages arabes | **non touchés à la main** : la chaîne de traduction les régénère après fusion du français | consomme le quota de traduction, qui a un plafond mensuel : à grouper avec d'autres changements du français |

Ne change pas : les noms de volumes, les URL, les ancres des chapitres, `vue-comptes`, les sondes QA, le registre.

## Étapes

1. Choisir l'intitulé de VI (option a, b ou c) ; le reste est tranché.
2. Branche `accueil/langage-courant` depuis `integration/option-d`, commits séparés : `parties.yml` et régénération de
   `plan-comptes` (`scripts/engendrer_plans.py`) ; `index.qmd` ; `principes-structure.qmd` et `comment-lire.qmd`.
3. Contrôles : `scripts/verifier.sh --sans-reseau` (liens entre volumes, numérotation, vocabulaire des comptes en
   avertissement), rendu de l'accueil et des trois pages, vérification des 2 013 liens, relecture à l'écran.
4. PR vers `integration/option-d`, sans fusion ; arabe laissé à la chaîne de traduction.

## Réversibilité

Aucun fichier engendré à la main, aucun déplacement : l'ancienne version se retrouve par `git revert` d'un seul
commit par fichier. Les intitulés d'origine restent dans le sous-titre, donc rien n'est perdu pour qui cherche
« distribution secondaire ».
