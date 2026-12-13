---
nav_exclude: true
search_exclude: true
---

# Charte numérique Kovenwald

## Typographie

Cormorant Garamond (titres H1–H3, 600) ; Source Sans 3 (texte 18 px / 1,65, H4 20 px, navigation et tableaux 16 px, légendes 14 px). H1 40 px, H2 32 px, H3 24 px sur ordinateur ; titres adaptés sur mobile. Les tailles sont exprimées en rem dans le CSS. Alignement à gauche, lignes de prose limitées à environ 72ch (unité approximative).

Polices variables WOFF2, sous-ensemble latin (français compris), hébergées localement. Source : https://github.com/fontsource/font-files/tree/main/fonts/variable ; licences OFL dans assets/fonts. Polices système de secours.

## Palette

Logo fourni par l’auteur : `assets/images/kovenwald-logo.svg` (549 × 128, sans ombre portée), noir, carmin #CB324F, ocre #CB8B32 et argent #D1D1D6. La version sans ombre portée fournie par l’auteur est conservée ; l’emblème circulaire isolé sert de favicon et de marque de navigation.

Palette d’interface proposée à partir du logo : fond #E6DFE0 ; papier #FAF7F4 ; surface #F0E9E7 ; anthracite #211B22 ; sommaire #33242E ; bandeaux #442231 → #74243A ; carmin fonctionnel #92233D ; ocre foncé #69420F ; accent métallique #A06A26 ; texte #29232A ; titres #70213A ; bordures #96838B. Les couleurs sémantiques de réussite, échec et conditions sont conservées.

Contrastes calculés (WCAG 2.2, couleurs opaques) : texte/papier 14,38:1 ; lien/papier 7,78:1 ; lien/surface 6,92:1 ; glossaire/papier 8,24:1 ; texte clair/anthracite 15,43:1 ; argent/sommaire 9,63:1 ; texte clair/bandeau bordeaux 9,34:1 ; accent clair/bandeau 6,29:1 ; bordure/papier 3,33:1. Ces mesures ne valent pas audit de conformité. L’en-tête associe anthracite et marque claire, la navigation latérale est sur papier chaud ; aucun sélecteur de mode sombre global n’est ajouté.

Sources techniques : [Just the Docs — personnalisation](https://just-the-docs.com/docs/customization/), [Jekyll — filtres Liquid](https://jekyllrb.com/docs/liquid/filters/), [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/), [MDN img](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/img), [MDN rel](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel). Versions du dépôt : Jekyll 4.4.1 et Just the Docs 0.12.0 (gem conservée, thème désactivé).

## Mise en page

Direction validée : inspiration documentaire de Cairn 2e, sans reproduire son identité graphique. En-tête anthracite, emblème local et nom KOVENWALD espacé ; SVG complet sans ombre sur l’accueil. Sidebar hiérarchisée en Encyclopédie et Carnet de campagne, fiches dépliables, recherche globale des rubriques et fiches publiées, répertoires compacts et liens associés. Mobile : bouton Menu, contenu disponible sans JavaScript. Aucune nouvelle bibliothèque client. Les tableaux de suivi restent des tableaux.

Sources : https://cairnrpg.com/second-edition/ ; https://jekyllrb.com/docs/collections/ ; https://jekyllrb.com/docs/permalinks/ ; https://jekyllrb.com/docs/liquid/filters/ ; https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages ; https://playwright.dev/python/docs/ci ; https://playwright.dev/python/docs/navigations ; https://github.com/nagoshiashumari/Rpg-Awesome .

## Répertoires et contrôle de publication

Résumé visible, description complète dépliable via HTML details/summary natif et lien vers la fiche individuelle. Pas de duplication des sources. Pour le diagnostic de l’ancien accueil, liens Accueil et Monde temporairement versionnés (?v=3), URLs canoniques inchangées ; le cache est une hypothèse, non une cause établie. Vérifier les URLs publiques normales, explicites et versionnées après publication. Runner Ubuntu 24.04 pour Playwright 1.60.0 (le journal CI établit l’incompatibilité avec 26.04).

Références : https://developer.mozilla.org/fr/docs/Web/HTML/Reference/Elements/details ; https://jekyllrb.com/docs/liquid/filters/ ; https://developer.mozilla.org/fr/docs/Web/HTTP/Guides/Caching ; https://docs.github.com/en/actions/how-tos/write-workflows/choose-where-workflows-run/choose-the-runner-for-a-job ; https://playwright.dev/python/docs/release-notes .
