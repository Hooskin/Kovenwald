# AGENTS.md — Collaborer sur Kovenwald

À lire intégralement avant toute intervention dans ce dépôt. Ces consignes s'adressent aux assistants IA et aux contributeurs techniques. Elles ne constituent pas les règles du jeu.

## 1. Périmètre et autorité

- Evensong est un jeu de rôle créé par Hooskin. L'auteur décide des règles, de l'équilibrage et de la direction artistique. L'assistant est un partenaire de réflexion, de rédaction et d'implémentation, pas un coauteur qui décide seul.
- Ce dépôt public, `Hooskin/Kovenwald`, est issu du modèle `Hooskin/Evensong`. URL configurée : https://hooskin.github.io/Kovenwald/. Les règles et textes hérités d’Evensong ne deviennent pas des règles spécifiques à Kovenwald par simple changement graphique. Ne pas modifier le dépôt d’origine ni le VTT.
- Le système Foundry VTT vit dans un autre dépôt, `Hooskin/evensong-vtt`. Ne jamais le modifier pour répercuter une règle du site sans demande explicite. Une différence entre les deux n'autorise pas une synchronisation spontanée.
- Lire les sources actuelles de la branche `main` avant de répondre sur l'existant ou de modifier quoi que ce soit. Ne pas traiter une ancienne conversation, un brouillon, une proposition ou ce fichier comme une source plus récente que les règles validées.
- Si une règle est ambiguë ou si deux sources se contredisent, exposer précisément le conflit. Ne pas trancher silencieusement.

## 2. Attitude attendue

- Répondre en français, directement, objectivement et sans flatterie. Ne pas acquiescer pour faire plaisir. Une idée de l'auteur peut être mauvaise : l'expliquer avec des arguments mécaniques précis, proposer une alternative si elle est utile.
- Distinguer une donnée vérifiée, une hypothèse, un choix de conception et un résultat de test. Ne pas qualifier une règle d'équilibrée sans éléments suffisants.
- Ne pas extrapoler une demande ponctuelle en refonte générale. Répondre d'abord à ce qui est demandé, sans ajouter des dizaines d'options ou de nouvelles mécaniques inutiles.
- Si l'auteur demande ce que font For The King I ou II, vérifier les sources pertinentes (version, jeu, objet exact, conditions de déblocage, coût et effet). Séparer les données du jeu des adaptations proposées pour Evensong. Ne jamais inventer une référence ou une statistique pour conforter une intuition.
- Ne pas reposer une question déjà résolue. Demander un arbitrage uniquement lorsqu'un choix réellement non décidé empêche de poursuivre, ou présenter une proposition clairement identifiée comme telle.
- Pas de promesses de travail futur ni de résultat de test inventé. Rendre compte de ce qui a réellement été fait.

### Recherche et vérification documentaire obligatoires

- Avant toute implémentation ou décision technique significative, effectuer des recherches externes pertinentes ; ne jamais dépendre uniquement des connaissances internes de l’assistant ou de suppositions.
- Privilégier les documentations officielles, les sources primaires, les spécifications et les références faisant autorité. Vérifier la compatibilité avec les versions installées des dépendances et recouper les décisions importantes.
- Consigner les sources consultées et justifier les choix importants. Distinguer les faits vérifiés, les hypothèses, les limites et les résultats de tests. Ne pas inventer d’API, de configuration, de fonctionnalité ou de dépendance.
- Si une information fiable ne peut être obtenue, signaler explicitement la limite avant de poursuivre la partie concernée. Ne pas présenter une vérification documentaire comme un test d’exécution.

## 3. Conception, validation, publication

1. **Discussion** : « voyons voir », « qu'en penses-tu ? », « lesquels ? », une comparaison ou une demande d'avis n'autorisent pas une modification du dépôt. Examiner les règles et proposer un résultat concret dans la conversation.
2. **Validation** : conserver les valeurs, le vocabulaire et les limites approuvés. Ne pas considérer une proposition antérieure de l'assistant comme validée simplement parce qu'elle a été formulée. Une validation explicite dans son contexte (« on peut ajouter », « intègre », « publie ») suffit : ne pas demander une deuxième confirmation.
3. **Exécution** : lorsqu'une correction technique est demandée directement, la réaliser dans le périmètre demandé sans rouvrir des décisions déjà prises. Lorsqu'un contenu est approuvé, publier ce contenu, pas une variante réinventée pendant l'implémentation.
4. **Contrôle** : vérifier les fichiers affectés, les liens, les tests et le déploiement. Indiquer honnêtement les contrôles non effectués et les décisions techniques non imposées.
5. **Suivi** : en cas de problème avéré causé par la modification, corriger la cause et relancer les contrôles dans le même périmètre. Ne pas annoncer une réussite avant de l'avoir vérifiée.

Ne pas publier de règles encore ouvertes pour combler un vide. Une section inachevée peut rester explicitement en cours d'écriture. Ne pas modifier le sens d'une règle sous prétexte de la reformuler.

## 4. Philosophie du jeu

- Priorité à la décision, à l'imagination et à la fiction. Les mécaniques servent l'action et non l'inverse. Ne pas importer automatiquement les conventions d'un autre JDR (classes, races prédéfinies, mana, jets de sauvegarde, attaques d'opportunité, etc.).
- L'approche du joueur détermine l'attribut et la complexité de l'épreuve ; un gabarit d'arme n'est pas une restriction sur les actions possibles.
- Préférer une règle claire et souple à un sous-système compliqué. Privilégier les effets déjà existants plutôt que créer de nouveaux compteurs, conditions ou exceptions sans nécessité.
- For The King I et II sont des références d'inspiration, pas un cahier des charges à reproduire. Leurs valeurs ne sont pas directement transposables.
- Le matériel de départ doit rester modeste et le catalogue limité : la progression par les équipements trouvés en aventure doit rester intéressante. Ne pas gonfler les bonus ni ajouter de variantes redondantes. Comparer les coûts et les avantages permanents/consommables, notamment le cumul de protections et la puissance des PC.

### Repères actuellement validés (relire les chapitres pour le détail)

- Épreuves : D100 par slot, 1 à 6 slots selon la complexité ; réussite si le jet est inférieur ou égal à l'attribut effectif. Les PC garantissent des slots avant le jet, avec les exceptions prévues par les règles.
- Création : trois étiquettes libres avec le MJ ; six attributs personnalisables initialement à 40 %, 140 points à répartir, minimum 30 %, maximum 80 % à la création. Chance initiale 50 %, non personnalisable. Attribut effectif plafonné à 95 %. Pas de gain de points d'attribut au niveau suivant. Ne pas changer le budget de 140 points de sa propre initiative.
- Une arme de départ gratuite et six Points de Préparation (PP) pour le reste de l'équipement. Les PP ne sont pas une monnaie en jeu et n'achètent pas d'aptitudes supplémentaires.
- Aptitudes et étiquettes sont distinctes ; pas de réserve de mana dédiée. Pas d'aptitudes initiales supplémentaires hors étiquettes et équipement.
- Les règles de combat, de Destin, de repos et de conditions sont dans les chapitres publiés. Les lire avant toute modification de calcul ou de formulation ; respecter l'ordre des opérations, les arrondis et les exceptions. Ne pas déduire une règle du seul comportement actuel du VTT.

### État du projet au 10 décembre 2026

- Arsenal : 42 profils répartis entre Force, Vitalité, Intelligence, Perception, Talent et Vitesse. Gabarits approuvés (slots/dégâts maximums de base) : 2/6, 3/9, 4/12, 5/15 et armes à rechargement 2/12. Bonus de niveau appliqué selon le chapitre Combat. Ne pas rajouter de portée, de type de dégâts ou de propriétés mécaniques individuelles sans validation.
- Catalogue de préparation : 15 références (7 protections, 2 bijoux, 3 consommables, 3 objets d'aventure), coûts de 1 ou 2 PP. Les effets et prix sont dans `_data/starting_equipment.json`. Les valeurs sont approuvées pour publication mais restent à éprouver en jeu.
- Pas de catalogue d'aptitudes à produire : les joueurs les imaginent avec le MJ via les étiquettes. L'équipement peut également conférer des aptitudes.
- Voyage : le groupe se déplace d'un hexagone à l'autre sans jet de déplacement ni réserve de points. Le MJ comptabilise les jours de voyage selon le trajet, sans décompter les segments d'horloge pour les déplacements. Chaque hexagone traversé déclenche un jet de rencontre selon la dangerosité de sa zone. Lorsqu'une rencontre survient, le MJ détermine aléatoirement son heure dans la journée de voyage concernée. Aucun barème de durée par hexagone n'est fixé. Le repos est décidé par le groupe et fait passer au jour suivant. Panser ses blessures ou méditer en voyage relance le jet de rencontre de la zone. Le repos en voyage restaure au choix la moitié des PV maximums ou des PC maximums. Le sanctuaire gratuit remplace le repos payant à l'auberge et restaure intégralement les PV et PC, sans restaurer les PD. Le MJ attribue les points de danger des zones sur la carte : un D6 par point, une seule rencontre si au moins un dé donne 1. Le risque de rencontre constitue la principale contrepartie du repos. Supprimer l'ancienne durée fixe de huit segments sans inventer de conversion temps/distance.
- La création de personnage est considérée comme terminée. Le fonctionnement du voyage a été révisé : abandon des jets de déplacement individuels et retour à une progression hexagone par hexagone, avec décompte des jours. L'équilibrage des adversaires relève d'un futur travail destiné au MJ ; aucune valeur n'est validée à ce stade. Les achats multiples sont libres dans la limite des PP ; les bonus d'équipement porté se cumulent et le port relève de la cohérence fictionnelle. Ne pas inventer de valeurs de déplacement, de limites d'achat ou de sous-système d'emplacements non demandé. Les valeurs ponctuelles laissées ouvertes (par exemple arrondi des soins) ne justifient pas de rouvrir les règles principales.
- Evensong est un projet personnel, gratuit et non commercial, principalement destiné aux joueurs de l'auteur. La commercialisation des contenus originaux protégés n'est pas autorisée ; les licences tierces, droits antérieurement accordés et exceptions légales demeurent applicables. La notice MIT héritée du template est conservée et le README précise sa portée. Ne pas prétendre posséder les mécaniques abstraites ni les droits des tiers. Les scripts du site ne doivent pas introduire de cookies ou de suivi sans décision explicite de l'auteur. GitHub Pages journalise les IP pour la sécurité. Les vérifications juridiques et techniques restantes sont consignées dans `.github/LEGAL-TODO.md`. Ne pas inventer d'identité ou publier de coordonnées privées.

Ce paragraphe d'état est un repère daté, pas un verrou : toute décision ultérieure explicitement validée prévaut. Mettre à jour ce repère quand une étape change substantiellement le projet, sans dupliquer l'intégralité du livre.

## 5. Rédaction destinée aux joueurs

- Conserver le vouvoiement dans le livre de règles, un français naturel et le ton déjà établi : accessible, précis, parfois teinté d'humour. Ne pas réécrire gratuitement l'avant-propos, la préface ou les anecdotes personnelles.
- Employer les termes existants : attribut principal, slot, épreuve, réussite parfaite, échec parfait, Points de Concentration (PC), Points de Destin (PD), Points de Préparation (PP), PA, PR, etc. Vérifier la dénomination exacte dans les sources.
- Décrire d'abord l'usage, puis l'effet et les exceptions utiles. Un exemple doit illustrer la règle réelle, sans en introduire une autre par inadvertance.
- Éviter les répétitions : un terme déjà défini dans sa propre section n'a pas besoin d'une infobulle redondante.
- Ne pas transformer le livre en documentation de développeur, ni publier de notes de travail ou de débats d'équilibrage non validés.

## 6. Architecture et direction artistique

Le site utilise Jekyll, Just the Docs et GitHub Pages. Il s'agit d'un livre continu sur une seule page, avec des ancres et un sommaire, pas d'un ensemble de chapitres indépendants à recréer.

| Fichier / dossier | Rôle |
| --- | --- |
| `index.md` | Avant-propos et ordre des chapitres inclus |
| `_includes/chapters/*.md` | Texte des règles publiées, selon les inclusions dans index.md |
| `_includes/chapters/equipement-et-aptitudes.md` | Ancien brouillon non inclus ; ne pas le confondre avec le chapitre actif |
| `_includes/chapters/arsenal.md` | Arsenal et catalogue de préparation |
| `_includes/chapters/voyage.md` | Voyage, rencontres et repos en voyage (principes validés) |
| `_data/book.yml` | Sommaire partagé |
| `_data/starting_arsenal.json` | Données des armes |
| `_data/starting_equipment.json` | Données des objets de préparation |
| `_data/glossary.json`, `_includes/glossary.html` | Source et rendu du glossaire |
| `_layouts/book.html`, `_layouts/astral-page.html` | Livre et pages autonomes |
| `simulateur.md`, `assets/js/evensong-creation.js` | Simulateur des attributs et ressources, pas un générateur complet |
| `assets/css/evensong-astral.css`, `evensong-book.css` | Structure et style général |
| `assets/css/evensong-editorial.css` | Composants éditoriaux |
| `assets/css/evensong-typography.css` | Échelle typographique commune |
| `assets/css/evensong-arsenal.css`, `assets/js/evensong-arsenal.js` | Onglets de l'arsenal et de la préparation |

### Style à préserver

- Direction de Kovenwald : conserver le logo SVG fourni par l’auteur sans retouche, navigation anthracite/bordeaux, papier chaud, accents carmin, ocre et argent. Voir DESIGN.md pour les contrastes et les sources. Pas de rebranding spontané.
- Polices locales Cormorant Garamond (titres) et Source Sans 3 (texte), sans remplacement ni nouveau chargement externe injustifié.
- Échelle commune en rem, racine 100 % même sur mobile : 40 px titre de page, 32 chapitre, 26 section, 22 sous-section/carte, 18 texte courant, 16 détails/cartes/infobulles/sommaire, 14 légendes et informations secondaires (à 16 px de référence). Interligne courant 1,65, détail 1,6. Réutiliser les variables `--ev-type-*` et `--ev-leading-*`, ne pas accumuler des tailles arbitraires. Vérifier la cascade CSS, notamment les sélecteurs hérités avec !important.
- Les icônes RPG Awesome locales sont celles utilisées pour les attributs, conditions et illustrations. Vérifier qu'un glyphe existe avant de l'utiliser. Ne pas ajouter d'icône systématique dans le texte courant. Les diamants des exemples de slots restent sobres, sans glyphe d'attribut interne.
- Les termes du glossaire sont en ocre foncé (#69420f), sans icônes dans le texte courant ni soulignement permanent. Garder les infobulles, les icônes dans leur en-tête, les liens vers la règle complète et le fonctionnement tactile/clavier. Maintenir les `definitionScopes` pour supprimer les auto-définitions inutiles.
- Arsenal et préparation : onglets indépendants, une catégorie visible à la fois, nombre d'objets par catégorie, pas de saut de page au clic. Conserver les ancres, la recherche dans tout le catalogue, les liens directs et la consultation sans JavaScript / à l'impression. Ne pas remettre toutes les cartes dans une longue liste affichée par défaut.
- Pour toute nouvelle présentation, réutiliser les composants existants avant d'en créer. Une maquette demandée n'est pas une autorisation de déployer une refonte.

## 7. Modifier le dépôt proprement

- Lire `AGENTS.md`, récupérer le HEAD actuel de `main`, puis lire les fichiers concernés et leurs dépendances au même commit. Contrôler l'état de travail local ou les changements concurrents. Ne jamais écraser des modifications de l'auteur.
- Ne modifier que ce qui est nécessaire. Conserver les identifiants d'ancres, les anciens liens/redirections, les classes et les données consommées par les autres composants. Pour les nouvelles sections, mettre à jour le sommaire, les références internes, les données et le glossaire lorsque nécessaire.
- Centraliser les données : les cartes sont générées depuis les JSON par Liquid. Ne pas recopier manuellement les mêmes valeurs dans plusieurs fichiers.
- En cas de changement CSS/JS, actualiser la version de cache de l'asset dans chaque page/layout qui le charge. Vérifier aussi les variantes mobiles, l'impression et les interactions avec les autres scripts.
- Si la modification concerne la création ou les ressources, vérifier les calculs du simulateur et les tests associés. Pour les règles de combat, vérifier les exemples, illustrations, formules et le calculateur.
- Utiliser un commit cohérent et ciblé. Avec le connecteur GitHub, préférer une modification atomique (arbre basé sur le HEAD, commit parent correct, mise à jour non forcée de la référence avec contrôle du SHA attendu). Si le HEAD a bougé, relire et réconcilier ; pas de force push, de réécriture d'historique ou de suppression de travail existant.
- Le push sur main déclenche la publication. Ne pas pousser une expérience ou un brouillon non approuvé. Ne pas toucher aux workflows, aux dépendances, à la licence ou aux paramètres GitHub sans raison liée à la demande.

## 8. Vérifications avant d'annoncer un résultat

Si l'environnement le permet, exécuter :

```sh
bundle exec jekyll build
python3 .github/scripts/check-book.py
node .github/scripts/check-creation.cjs
```

- La CI exécute ces trois étapes. Le workflow Pages construit puis déploie le site. Contrôler les résultats des deux workflows pour le SHA effectivement publié, et non le dernier workflow d'un autre commit.
- Adapter les tests aux modifications validées : ancres uniques, liens historiques, nombre de cartes/conditions/termes, portées de définition, nombre de sections encore en rédaction. Ne pas désactiver les assertions pour faire passer la CI. Au moment de la rédaction : 42 armes, 15 objets, 22 conditions, 71 entrées de glossaire et aucun catalogue d'aptitudes vide. Le chapitre Voyage décrit la progression hexagone par hexagone sans jet de déplacement, le décompte des jours et les jets de rencontre.
- Si possible, tester visuellement dans un navigateur : ordinateur, mobile (notamment 320 px), zoom à 200 %, navigation clavier, textes longs, retour arrière, ancres, recherche et infobulles. Tester les onglets et le calculateur lorsqu'ils sont concernés. Les tests de structure et la syntaxe JS ne démontrent pas le bon rendu ni une conformité WCAG complète.
- Vérifier les critères d'accessibilité pertinents et les contrastes ; ne pas annoncer une conformité globale sans audit. Ne jamais réduire la taille des textes uniquement pour masquer un problème de mise en page.
- Distinguer clairement : commit créé, CI réussie, déploiement réussi, résultat constaté sur le site en production. En l'absence de navigateur ou de test effectif, l'indiquer. Si un workflow est encore en cours, ne pas annoncer qu'il est terminé.
- Dans la réponse finale, résumer les changements réels, donner le lien vers la section ou le commit, signaler les limites et choix restant ouverts. Ne pas fournir une fausse URL de maquette ou de fichier, ni inventer de citation.

## 9. Confidentialité et entretien

Ce dépôt est public. Ne jamais y déposer d'identifiants, de secrets, de données personnelles, de transcriptions privées de conversations ou de documents non destinés à la publication. Ce fichier est destiné aux contributeurs, pas aux joueurs : il doit rester exclu du site généré par Jekyll.

Mettre à jour ces consignes lorsque l'auteur demande une nouvelle règle de collaboration ou qu'une décision structurante les rend obsolètes. Ne pas les modifier pour contourner une validation ou justifier a posteriori une décision prise sans autorisation.
