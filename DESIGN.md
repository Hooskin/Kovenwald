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

Contrastes calculés (WCAG 2.2, couleurs opaques) : texte/papier 14,38:1 ; lien/papier 7,78:1 ; lien/surface 6,92:1 ; glossaire/papier 8,24:1 ; texte clair/anthracite 15,43:1 ; argent/sommaire 9,63:1 ; texte clair/bandeau bordeaux 9,34:1 ; accent clair/bandeau 6,29:1 ; bordure/papier 3,33:1. Ces mesures ne valent pas audit de conformité. Le thème existant associe navigation sombre et lecture claire ; aucun sélecteur de mode sombre global n’est ajouté.

Sources techniques : [Just the Docs — personnalisation](https://just-the-docs.com/docs/customization/), [Jekyll — filtres Liquid](https://jekyllrb.com/docs/liquid/filters/), [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/), [MDN img](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/img), [MDN rel](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel). Versions du dépôt : Jekyll 4.4.1 et Just the Docs 0.12.0, inchangées.

## Mise en page

Espacements 4, 8, 12, 16, 24, 32, 48, 64 px ; rayons discrets ; liens identifiables ; focus visible ; filets, emblèmes et ornements astraux discrets. Objectif WCAG 2.2 AA, à vérifier par tests réels (zoom, clavier, lecteur d'écran, contrastes et reflow).

La charte concerne le site de règles, pas l'interface Foundry VTT.

## Mode lecture

Le livre de règles est assemblé sur une seule page depuis les fragments Markdown dans `_includes/chapters/`. Un sommaire permanent apparaît sur ordinateur ; le tiroir de recherche et navigation s'ouvre toujours par une languette latérale et se superpose au texte, sans modifier la largeur ni la position de lecture. Les ancres sont stables, le chapitre actif suit le défilement, et une recherche locale indexe les sections du livre. Le volet est accessible au clavier (Échap, gestion du focus et préférence de réduction des animations) ; sans JavaScript, le sommaire reste visible en haut de page. La préface est une page distincte. Les anciennes URLs de chapitres redirigent vers les ancres principales. La validation visuelle et les tests d'accessibilité sur navigateur restent nécessaires.

## Iconographie partagée avec Foundry VTT

RPG Awesome repris du dépôt evensong-vtt ; glyphes identiques à `scripts/hud-data.mjs` et `scripts/condition-library.mjs`. Losanges libres, garantis, réussis, échoués et bloqués, avec la palette claire de `styles/theme.css`, marques de réussite/échec et libellés accessibles. Les icônes décoratives sont masquées aux lecteurs d’écran ; les libellés textuels restent présents. Les includes `rule-icon.html` et `rule-slot.html` permettent de réutiliser les composants dans les chapitres. Les valeurs et effets des règles ne sont pas modifiés.
