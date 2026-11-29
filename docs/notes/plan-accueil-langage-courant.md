# Plan : l'accueil en langage courant, structure par les comptes conservée

Statut : plan, **non exécuté** (décision de l'auteur du 29/11/2026 : option b). À valider avant toute modification.
Il porte sur la page d'accueil de la branche d'intégration (#851, « ne pas fusionner sans accord »), donc dans
une PR à part, empilée sur elle, et non dans la PR #921.

## Décision et principe

- La **structure** reste la séquence des comptes nationaux : neuf parties, mêmes volumes, même ordre, mêmes
  numéros. Rien ne se déplace sur le disque.
- Les **intitulés** que lit le visiteur passent en langage courant. Le terme des comptes nationaux reste
  visible en sous-titre, pour l'économiste et le comptable.
- Le plan par les comptes (page `plan-comptes`) et le sommaire par les comptes (`vue-comptes`) gardent leurs
  noms et restent liés depuis l'accueil : c'est l'entrée de l'auteur et du comptable.

## Les neuf intitulés (proposition, à amender)

| N° | Intitulé actuel | Intitulé proposé | Sous-titre (terme des comptes) | Volumes |
|---|---|---|---|---|
| 0 | Le cadre | **Le cadre** (inchangé) | La population, les comptes de la nation, les finances publiques | cadre |
| I | La production | **Les activités productives** | Le compte de production | agriculture, transport, environnement, industrie, energie, logement |
| II | La formation des revenus | **Les revenus du travail et de l'activité** | La formation des revenus : salaires, revenu des entreprises individuelles, subventions sur les produits | marche_travail, remunerations_publiques, informel, compensation |
| III | La distribution secondaire du revenu | **Impôts, cotisations et prestations** | La distribution secondaire du revenu : ce qui est prélevé sur les revenus et servi aux ménages en espèces | fiscalite, finances_locales, cotisations_sociales, caisses, retraites, prestations_sociales |
| IV | La redistribution en nature | **Santé et éducation** | La redistribution du revenu en nature : soins et enseignement fournis ou remboursés par l'État | sante, education |
| V | L'utilisation du revenu | **Consommer et épargner** | L'utilisation du revenu | consommation |
| VI | L'accumulation | **Investir, et le capital public** | L'accumulation : compte de capital et compte financier | entreprises_publiques, investissement |
| VII | Le reste du monde | **Les échanges avec l'étranger** | Le reste du monde | echanges |
| VIII | La synthèse | **La vue d'ensemble** | La synthèse : redistribution d'ensemble, soldes, dette, recoupements | synthese |

Points de rédaction à trancher (une phrase chacun) :
1. **II** : « Les revenus du travail et de l'activité » couvre bien la compensation (subvention sur les produits) ? Sinon : un sous-titre qui la nomme.
2. **III** : l'intitulé court (« Impôts, cotisations et prestations ») omet les finances locales et les caisses ; faut-il les nommer dans le sous-titre ?
3. **VI** : « Investir, et le capital public » est-il clair pour les entreprises publiques ?
4. Garder les chiffres romains et le « 0. Le cadre » (oui, pour ne pas changer les références croisées).

## Ce qui change, fichier par fichier

| Fichier | Modification | Risque |
|---|---|---|
| `precis/fr/index.qmd` | neuf titres `###` et la première ligne de chaque chapô (sous-titre en italique) ; la phrase d'introduction de « Les parties » | aucun lien externe ne vise ces titres (vérifié : seules `comment-lire` et `principes-structure` les citent en toutes lettres) |
| `precis/fr/parties.yml` | `titre` et `chapo` des neuf parties du plan A | la page `plan-comptes.qmd` est engendrée : à régénérer |
| `precis/fr/principes-structure.qmd` | première colonne du tableau « La structure : neuf parties » | table à relire avec le texte autour |
| `precis/fr/comment-lire.qmd` | la phrase « neuf parties, qui suivent la séquence des comptes nationaux : le cadre ; la production… » | texte à réécrire avec les nouveaux noms |
| `precis/ar/index.qmd` et pages arabes | **non touchés à la main** : la chaîne de traduction les régénère après fusion du français | consomme le quota de traduction, qui a un plafond mensuel : à grouper avec d'autres changements du français |

Ne change pas : les noms de volumes, les URL, les ancres des chapitres, `vue-comptes`, les sondes QA, le registre.

## Étapes

1. Valider les neuf intitulés et les quatre points ci-dessus (auteur).
2. Branche `accueil/langage-courant` depuis `integration/option-d`, commits séparés : `parties.yml` et régénération de
   `plan-comptes` (`scripts/engendrer_plans.py`) ; `index.qmd` ; `principes-structure.qmd` et `comment-lire.qmd`.
3. Contrôles : `scripts/verifier.sh --sans-reseau` (liens entre volumes, numérotation, vocabulaire des comptes en
   avertissement), rendu de l'accueil et des trois pages, vérification des 2 013 liens, relecture à l'écran.
4. PR vers `integration/option-d`, sans fusion ; arabe laissé à la chaîne de traduction.

## Réversibilité

Aucun fichier engendré à la main, aucun déplacement : l'ancienne version se retrouve par `git revert` d'un seul
commit par fichier. Les intitulés d'origine restent dans le sous-titre, donc rien n'est perdu pour qui cherche
« distribution secondaire ».
