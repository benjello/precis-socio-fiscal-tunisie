# Aperçu du site par demande de fusion (PR)

Chaque PR reçoit une **URL d'aperçu** stable qui sert *sa* version du site : on peut ainsi
regarder côte à côte plusieurs variantes (par exemple le plan A, le plan B et la voie mixte de la
réorganisation) et les montrer aux relecteurs sans fusionner. L'aperçu se déploie à chaque rendu et
se retire tout seul à la fermeture de la PR.

## Pourquoi un dépôt d'aperçus séparé

La prod (`https://<proprietaire>.github.io/precis-socio-fiscal-tunisie/`) est déployée par
`deploy.yml` via la source **« GitHub Actions »** des Pages. Un site Pages n'a **qu'une seule
source** : on ne peut pas, dans le même dépôt, servir en plus une branche `gh-pages` d'aperçus sans
débrancher la prod. Les aperçus vivent donc dans un **dépôt distinct**, avec sa propre Pages. Le site
assemblé n'a aucun chemin absolu (tout est relatif) : il est relogeable tel quel sous un sous-dossier
`pr-<n>/`, sans réécriture.

## Mise en place (une fois)

1. **Créer un dépôt d'aperçus** public, par exemple `precis-apercus`.
2. Lui donner une branche `gh-pages` **non vide** :
   ```bash
   git clone https://github.com/<proprietaire>/precis-apercus.git
   cd precis-apercus
   git checkout --orphan gh-pages
   git rm -rf . 2>/dev/null || true
   printf '# Aperçus des PR du précis\n' > index.md
   git add index.md && git commit -m "branche gh-pages"
   git push -u origin gh-pages
   ```
3. Dans ses **Settings → Pages**, servir depuis la branche `gh-pages`, dossier `/ (root)`.
4. Fabriquer un **jeton à portée fine** (Settings du compte → Developer settings → Fine-grained
   tokens) limité au seul dépôt `precis-apercus`, permission **Contents : Read and write**.
5. Dans le dépôt **du précis**, Settings → Secrets and variables → Actions :
   - **Variable** `APERCU_REPO` = `<proprietaire>/precis-apercus` ;
   - **Secret** `APERCU_TOKEN` = le jeton ci-dessus.

Tant que `APERCU_REPO` n'est pas défini, les jobs d'aperçu ne tournent pas : le rendu de contrôle
des PR continue seul, à l'identique.

## Ce qui tourne, et où

- `.github/workflows/rendre.yml` — input `apercu` : dépose le site assemblé en artefact simple
  `apercu-site` (fichiers bruts).
- `.github/workflows/rendre-les-livres.yml` — sur chaque PR : rend les livres (contrôle) **et**, si
  `APERCU_REPO` est défini, dépose le site sous `pr-<n>/` dans le dépôt d'aperçus, puis commente
  l'URL `https://<proprietaire>.github.io/precis-apercus/pr-<n>/`. Un seul build sert les deux.
- `.github/workflows/apercu-menage.yml` — à la fermeture de la PR : retire `pr-<n>/` du dépôt
  d'aperçus et met à jour le commentaire.

## Limites

- **Un build par PR**, mis en cache par livre (`rendre.yml`) : un livre inchangé n'est pas re-rendu.
- Le dépôt d'aperçus grossit avec les PR ouvertes ; le ménage à la fermeture le borne. GitHub Pages
  recommande un site < 1 Go.
- L'aperçu n'inclut **pas les PDF** (comme le rendu de contrôle) : HTML seulement.
- Pour montrer trois variantes en parallèle, ouvrir **trois PR** (une par branche de plan).
