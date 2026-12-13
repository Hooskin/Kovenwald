---
nav_exclude: true
search_exclude: true
---

# Charte numérique Evensong

## Typographie

Cormorant Garamond (titres H1–H3, 600) ; Source Sans 3 (texte 18 px / 1,65, H4 20 px, navigation et tableaux 16 px, légendes 14 px). H1 40 px, H2 32 px, H3 24 px sur ordinateur ; titres adaptés sur mobile. Les tailles sont exprimées en rem dans le CSS. Alignement à gauche, lignes de prose limitées à environ 72ch (unité approximative).

Polices variables WOFF2, sous-ensemble latin (français compris), hébergées localement. Source : https://github.com/fontsource/font-files/tree/main/fonts/variable ; licences OFL dans assets/fonts. Polices système de secours.

## Palette

Direction validée : **Les Archives astrales**, maquette HTML 01, inspirée du Lodestone. Fond #DCE4E9 ; papier #F8F9F6 ; surface #EAF1F2 ; bleu nuit #172B3B ; sommaire #223A4C ; bandeaux #20394C → #315B72 ; métal #A78C57 ; texte #293D4B ; titres #203E56 ; lien #245B79 ; bordures #A8B8C2. Ornements astraux et contrastes renforcés.

## Mise en page

Espacements 4, 8, 12, 16, 24, 32, 48, 64 px ; rayons discrets ; liens identifiables ; focus visible ; filets, emblèmes et ornements astraux discrets. Objectif WCAG 2.2 AA, à vérifier par tests réels (zoom, clavier, lecteur d'écran, contrastes et reflow).

La charte concerne le site de règles, pas l'interface Foundry VTT.

## Mode lecture

Le livre de règles est assemblé sur une seule page depuis les fragments Markdown dans `_includes/chapters/`. Un sommaire permanent apparaît sur ordinateur ; le tiroir de recherche et navigation s'ouvre toujours par une languette latérale et se superpose au texte, sans modifier la largeur ni la position de lecture. Les ancres sont stables, le chapitre actif suit le défilement, et une recherche locale indexe les sections du livre. Le volet est accessible au clavier (Échap, gestion du focus et préférence de réduction des animations) ; sans JavaScript, le sommaire reste visible en haut de page. La préface est une page distincte. Les anciennes URLs de chapitres redirigent vers les ancres principales. La validation visuelle et les tests d'accessibilité sur navigateur restent nécessaires.

## Iconographie partagée avec Foundry VTT

RPG Awesome repris du dépôt evensong-vtt ; glyphes identiques à `scripts/hud-data.mjs` et `scripts/condition-library.mjs`. Losanges libres, garantis, réussis, échoués et bloqués, avec la palette claire de `styles/theme.css`, marques de réussite/échec et libellés accessibles. Les icônes décoratives sont masquées aux lecteurs d’écran ; les libellés textuels restent présents. Les includes `rule-icon.html` et `rule-slot.html` permettent de réutiliser les composants dans les chapitres. Les valeurs et effets des règles ne sont pas modifiés.
