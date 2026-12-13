# AGENTS.md — Collaborer sur Kovenwald

## Périmètre et autorité

- Kovenwald est l'univers et la campagne de Hooskin. L'auteur valide le lore, les règles et la direction artistique. Le site public est une bible du monde et un carnet de campagne pour les joueurs, pas le manuel d'Evensong.
- Lire la branche main et les notes actuelles du vault privé avant d'intervenir ; le Campaign Frame est une source du prémisse, pas une source fiable des mécaniques actuelles. Ne pas modifier le vault ou Evensong sans demande explicite.
- Distinguer les faits joués, les rumeurs, les propositions, les informations inconnues et les secrets. Ne pas inventer d'événement, de personnage, d'objet, de relation ou d'effet.

## Recherche et vérification documentaire obligatoires

- Avant toute implémentation ou décision technique significative, effectuer des recherches externes pertinentes ; ne jamais dépendre uniquement des connaissances internes de l’assistant ou de suppositions.
- Privilégier les documentations officielles, les sources primaires, les spécifications et les références faisant autorité. Vérifier la compatibilité avec les versions installées des dépendances et recouper les décisions importantes.
- Consigner les sources consultées et justifier les choix importants. Distinguer les faits vérifiés, les hypothèses, les limites et les résultats de tests. Ne pas inventer d’API, de configuration, de fonctionnalité ou de dépendance.
- Si une information fiable ne peut être obtenue, signaler explicitement la limite avant de poursuivre la partie concernée. Ne pas présenter une vérification documentaire comme un test d’exécution.

## Publication et confidentialité

- Ce dépôt est public, y compris les branches et les fichiers exclus du build. Ne jamais copier automatiquement le vault, les notes MJ, les confidences, les scores numériques secrets de relations, les intrigues futures, les propriétés non identifiées, les données personnelles ou les identifiants.
- Ne publier que les informations communicables et validées ; en cas de doute rester vague ou omettre l'information. Les niveaux de relation publiés ne sont pas les scores secrets ; ne pas inventer de niveau pour un PNJ sans suivi. Les projets incertains restent à confirmer, et le butin préparé n'est pas le butin acquis.
- Répondre en français, objectivement, sans flatterie. Une demande de réflexion n'autorise pas une modification ; après validation, implémenter sans redemander les mêmes informations. Ne pas extrapoler.

- Si l’auteur crée un fichier Markdown de suivi des mises à jour du site dans le vault, le consulter comme source de demandes et de données communicables, vérifier les notes canoniques en cas de contradiction et ne jamais synchroniser automatiquement le vault ni publier son contenu brut. Ne pas supposer que ce fichier existe avant de l’avoir trouvé.

## Architecture et graphisme

- Jekyll 4.4.1, layout documentaire autonome (gem Just the Docs conservée mais thème désactivé). Layout codex, collections personnages/lieux/factions/objets, données JSON pour navigation, relations, projets et butin. Chaque fiche possède un identifiant stable, un résumé court pour le répertoire, une description en prose de conte fantastique validée par l’auteur, des étiquettes et un glyphe RPG Awesome local vérifié. Dans les répertoires, afficher le résumé et les étiquettes avec un volet HTML details/summary fermé par défaut ; le texte complet se déplie sur place, sans JavaScript. Préserver les permaliens individuels. Adapter la longueur aux connaissances des joueurs : identité, rôle, apparence, tempérament, particularité mémorable ; ne pas étoffer artificiellement les personnages mystérieux.
- Conserver l’en-tête anthracite avec l’emblème et le mot KOVENWALD validés par l’auteur, le SVG complet sans ombre uniquement sur l’accueil, les couleurs anthracite/carmin/ocre/argent, les polices locales et les états de focus visibles. Navigation documentaire façon Cairn 2e, arborescence latérale, recherche globale, répertoires compacts et liens entre fiches. Voir DESIGN.md. Ne pas ajouter de suivi publicitaire, de stockage persistant ni de dépendance externe sans autorisation.
- Les sources du manuel Evensong ont été retirées de la branche active ; elles restent récupérables dans l’historique Git. Ne pas les réintroduire dans la navigation ou la publication. La rubrique Règles reste en attente de contenu validé.

## Modifications et vérifications

- Le récapitulatif et les éventuelles validations de périmètre se font dans la conversation avec l’auteur, pas dans GitHub. Une fois la demande courante ou la roadmap validée, l’assistant prend en charge les commits, les pull requests, les vérifications, la fusion et le déclenchement du déploiement sans exiger une nouvelle validation manuelle sur GitHub.
- Pour une refonte importante, présenter la roadmap avant toute modification et attendre sa validation. Pour une modification courante explicitement demandée, intervenir directement dans le périmètre demandé.
- Lire les fichiers concernés au même HEAD ; travailler sur une branche dédiée pour une refonte et ouvrir une PR. Utiliser un commit atomique, vérifier le SHA attendu, ne jamais forcer ni écraser les modifications concurrentes.
- Fusionner uniquement si les vérifications pertinentes et la CI du dernier commit réussissent et si aucun conflit ni décision non résolue ne subsiste. En cas d’échec, corriger dans le périmètre validé ou signaler le blocage ; ne pas contourner les protections. Les décisions ambiguës sur le lore ou la divulgation d’informations restent soumises à l’auteur.
- Conserver les liens stables, adapter les tests au périmètre validé, actualiser les versions de cache des assets. Ne pas changer les dépendances, licences ou paramètres GitHub sans raison.
- Exécuter si possible `bundle exec jekyll build`, `python3 .github/scripts/check-codex.py` et `node --check assets/js/kovenwald-codex.js`. Vérifier CI, liens, responsive (320 px), zoom, clavier, filtres, lecture sans JS et impression. Distinguer commit, CI, déploiement et contrôle visuel réel. Vérifier également les pages publiques Accueil et Monde après publication ; un artefact correct ne garantit pas la fraîcheur de la réponse HTTP.
- Rendre compte des tests non effectués, des limites, des choix non imposés et des incohérences sans inventer de résultat.

- Le contenu destiné aux joueurs ne doit pas contenir de commentaires éditoriaux, de références aux fichiers de préparation ni d'explications sur les anciennes mécaniques ; réserver ces précisions à la documentation du dépôt. Les relations sont intégrées aux fiches des PNJ, sous forme de paliers qualitatifs (jamais de scores exacts), y compris dans les descriptions dépliées. Ne pas réintroduire de rubrique générale Relations. Le catalogue s'intitule Objets.

- Dans `_data/relations.json`, `levels` est un objet indexé par nom de PJ, jamais un tableau positionnel. `players` détermine uniquement l’ordre d’affichage. Une relation absente n’est pas assimilée à un niveau « Inconnu ». Sources : https://jekyllrb.com/docs/datafiles/ et https://shopify.github.io/liquid/basics/types/ .

- Chaque fiche PNJ comporte `sessions` (liste des sessions effectivement jouées, distinguer les mentions et conversations entendues des rencontres) et `trivia` (liste de faits communicables). Les relations et Trivia sont des volets natifs fermés par défaut ; Trivia vide affiche « Pas de trivia... ». Ne jamais inventer d’apparition ni de trivia. Sources techniques : https://developer.mozilla.org/fr/docs/Web/HTML/Reference/Elements/details et https://jekyllrb.com/docs/front-matter/ .

- Les tests de CI doivent lire les données éditoriales actuelles (front matter YAML, données JSON) et vérifier leur rendu, jamais figer le nombre de fiches, les étiquettes, les descriptions, les relations, les sessions ou les anecdotes. Tester aussi bien les listes vides que renseignées. Les modifications ordinaires du contenu dans VS Code ne doivent pas nécessiter de modifier les tests. Références : https://playwright.dev/python/docs/api/class-locatorassertions et https://jekyllrb.com/docs/front-matter/ .

- La palette du site est nocturne, sans modification des SVG fournis. Le champ booléen `construction` dans `_data/codex_nav.json` remplace temporairement le contenu de la rubrique et de ses fiches par « En construction » et retire ces fiches des résultats de recherche et de la navigation détaillée. Retirer le champ ou le passer à `false` pour rouvrir la rubrique. Les sources restent dans le dépôt public : ce mécanisme n’est pas une protection de confidentialité.
