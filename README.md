# Kovenwald

Bible du monde et carnet de campagne de Kovenwald, destiné aux joueurs. Les pages sont alimentées uniquement par les informations communicables validées ; le vault du MJ reste privé. Le modèle technique est issu d’Evensong, dont les anciennes pages ne sont plus publiées.

- [Bible du monde](https://hooskin.github.io/Kovenwald/)
- [Mentions légales, conditions d’utilisation et confidentialité](https://hooskin.github.io/Kovenwald/mentions-legales/)

## Droits et licences

La consultation et l'utilisation des contenus pour des parties privées et non commerciales sont autorisées sous réserve des droits de tiers. Aucune nouvelle autorisation de commercialiser les contenus originaux protégés de Kovenwald n'est accordée. Les droits et licences des tiers, les autorisations déjà accordées et les exceptions légales restent applicables.

Le fichier [LICENSE](LICENSE) conserve la notice MIT du modèle Just the Docs d'origine (copyright 2022 just-the-docs). Cette notice s'applique aux éléments couverts par cette licence ; elle ne constitue pas une nouvelle licence générale des créations originales de Kovenwald. Les conditions propres à chaque composant tiers restent applicables. Le caractère public du dépôt n'écarte pas les droits de consultation et de fork accordés par les conditions de GitHub.

## Site

Le site utilise Jekyll, le thème [Just the Docs](https://just-the-docs.github.io/just-the-docs/) et GitHub Pages. Les notices de licence des dépendances sont conservées dans le dépôt.

```sh
bundle install
bundle exec jekyll serve
```

Le site généré se trouve dans `_site`. La CI vérifie le build, les fiches, les liens locaux et la syntaxe du filtre.

## Crédits techniques

Le modèle de site provient de [just-the-docs-template](https://github.com/just-the-docs/just-the-docs-template), sous licence MIT. Le workflow de déploiement s'inspire des [starter workflows de GitHub](https://github.com/actions/starter-workflows), dont les [conditions MIT](https://github.com/actions/starter-workflows/blob/main/LICENSE) restent applicables aux éléments concernés.
