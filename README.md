# Kovenwald

Bible du monde et carnet de campagne de Kovenwald, destiné aux joueurs. Les pages sont alimentées uniquement par les informations communicables validées ; le vault du MJ reste privé. Le modèle technique est issu d’Evensong, dont les anciennes sources ont été retirées de la branche active.

- [Bible du monde](https://hooskin.github.io/Kovenwald/)
- [Mentions légales, conditions d’utilisation et confidentialité](https://hooskin.github.io/Kovenwald/mentions-legales/)

## Droits et licences

La consultation et l'utilisation des contenus pour des parties privées et non commerciales sont autorisées sous réserve des droits de tiers. Aucune nouvelle autorisation de commercialiser les contenus originaux protégés de Kovenwald n'est accordée. Les droits et licences des tiers, les autorisations déjà accordées et les exceptions légales restent applicables.

Le fichier [LICENSE](LICENSE) conserve la notice MIT du modèle Just the Docs d'origine (copyright 2022 just-the-docs). Cette notice s'applique aux éléments couverts par cette licence ; elle ne constitue pas une nouvelle licence générale des créations originales de Kovenwald. Les conditions propres à chaque composant tiers restent applicables. Le caractère public du dépôt n'écarte pas les droits de consultation et de fork accordés par les conditions de GitHub.

## Site

Le site utilise Jekyll, un layout documentaire autonome et GitHub Pages. Les notices de licence des dépendances sont conservées dans le dépôt.

```sh
bundle install
bundle exec jekyll serve
```

Le site généré se trouve dans `_site`. La CI vérifie le build, les fiches, les liens locaux et la syntaxe du filtre.

## Modifier les relations

Dans `_data/relations.json`, chaque PNJ est identifié par son URL et ses niveaux de relation sont associés aux noms des PJ. Exemple :

```json
{
  "name": "Luminelle",
  "url": "/personnages/luminelle/",
  "levels": {
    "Edith": "Familiarité",
    "Grey": "Connaissance",
    "Horace": "Connaissance",
    "Kernos": "Connaissance",
    "Tifa": "Connaissance",
    "Voll": "Connaissance"
  }
}
```

La liste `players` fixe seulement l’ordre d’affichage. Niveaux autorisés : Inconnu, Connaissance, Familiarité, Confiance, Confidence, Attachement, Lien profond. Ne jamais publier les scores numériques privés. Une clé absente n’est pas un niveau Inconnu.

## Apparitions et trivia

Dans le front matter YAML de chaque fichier `_personnages/*.md`, `sessions` et `trivia` sont des listes de textes. Exemple :

```yaml
sessions:
  - "Session I — La Troupe"
  - "Session II — Préparation"
trivia: []
```

Une liste `trivia` vide affiche « Pas de trivia... ». Les entrées renseignées s’affichent à la fois dans la fiche et dans le répertoire déplié. Les relations restent dans `_data/relations.json`.

## Crédits techniques

Le modèle de site provient de [just-the-docs-template](https://github.com/just-the-docs/just-the-docs-template), sous licence MIT. Le workflow de déploiement s'inspire des [starter workflows de GitHub](https://github.com/actions/starter-workflows), dont les [conditions MIT](https://github.com/actions/starter-workflows/blob/main/LICENSE) restent applicables aux éléments concernés.
