---
layout: null
title: Simulateur de création
nav_exclude: true
search_exclude: true
permalink: /simulateur/
---
<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  {% seo %}
  <link rel="stylesheet" href="{{ '/assets/css/just-the-docs-default.css' | relative_url }}?v=kovenwald-1">
  <link rel="stylesheet" href="{{ '/assets/rpg-awesome/css/rpg-awesome.min.css' | relative_url }}">
  <link rel="stylesheet" href="{{ '/assets/css/evensong-book.css' | relative_url }}?v=kovenwald-1">
  <link rel="stylesheet" href="{{ '/assets/css/evensong-creation.css' | relative_url }}">
  <link rel="stylesheet" href="{{ '/assets/css/evensong-astral.css' | relative_url }}?v=kovenwald-1">
  <link rel="stylesheet" href="{{ '/assets/css/evensong-glossary.css' | relative_url }}?v=kovenwald-1">
  <script defer src="{{ '/assets/js/evensong-creation.js' | relative_url }}"></script>
  <script defer src="{{ '/assets/js/evensong-glossary.js' | relative_url }}?v=3"></script>
  <link rel="stylesheet" href="{{ '/assets/css/evensong-typography.css' | relative_url }}?v=voyage-1">
  {% include head_custom.html %}
</head>
<body class="ev-book ev-astral ev-astral-standalone ev-creation">
  {% include astral-topbar.html %}
  <main class="main-content ev-book-content ev-creation-main" id="main-content">
    <a class="ev-creation-back" href="{{ '/' | relative_url }}#repartition-des-attributs">← Retour aux règles de création</a>
    <h1>Répartir ses attributs</h1>
    <p class="ev-creation-warning"><strong>Les attributs ne montent pas avec les niveaux. Ces choix sont définitifs.</strong></p>
    <p>Les équipements, étiquettes et autres effets peuvent toutefois modifier vos attributs effectifs.</p>
    <p>Un petit coup de pouce pour compter vos points. Commencez à 40 % et répartissez vos 140 points. Vous pouvez descendre jusqu'à 30 % pour récupérer des points, ou monter jusqu'à 80 %.</p>
    <noscript><p>Le calculateur interactif nécessite JavaScript. Le total à atteindre est de 380 points sur les six attributs personnalisables ; la Chance reste à 50 %.</p></noscript>
    <section id="creation-calculator" hidden aria-label="Calculateur des attributs">
      <div class="ev-creation-budget">
        <div><span class="ev-creation-caption">Points disponibles</span><strong id="creation-remaining">140</strong></div>
        <div class="ev-creation-budget-right"><span class="ev-creation-caption">Total des attributs</span><strong id="creation-total">240 / 380</strong></div>
        <div class="ev-creation-meter" aria-hidden="true"><div id="creation-meter-fill"></div></div>
        <p id="creation-status" role="status" aria-live="polite">140 points à répartir.</p>
      </div>
      <div class="ev-creation-attributes">
        <div class="ev-creation-attr" data-attribute="strength">
          <label for="strength-range">{% include rule-icon.html glyph="muscle-up" %} Force</label>
          <div class="ev-creation-controls">
            <button type="button" data-step="-1" aria-label="Diminuer Force">−</button>
            <input id="strength-range" type="range" min="30" max="80" step="1" value="40">
            <button type="button" data-step="1" aria-label="Augmenter Force">+</button>
            <input type="number" min="30" max="80" step="1" value="40" aria-label="Force en pourcentage"><span aria-hidden="true">%</span>
          </div>
          <small class="ev-creation-refund"></small>
        </div>
        <div class="ev-creation-attr" data-attribute="vitality">
          <label for="vitality-range">{% include rule-icon.html glyph="hearts" %} Vitalité</label>
          <div class="ev-creation-controls">
            <button type="button" data-step="-1" aria-label="Diminuer Vitalité">−</button>
            <input id="vitality-range" type="range" min="30" max="80" step="1" value="40">
            <button type="button" data-step="1" aria-label="Augmenter Vitalité">+</button>
            <input type="number" min="30" max="80" step="1" value="40" aria-label="Vitalité en pourcentage"><span aria-hidden="true">%</span>
          </div>
          <small class="ev-creation-refund"></small>
        </div>
        <div class="ev-creation-attr" data-attribute="intelligence">
          <label for="intelligence-range">{% include rule-icon.html glyph="book" %} Intelligence</label>
          <div class="ev-creation-controls">
            <button type="button" data-step="-1" aria-label="Diminuer Intelligence">−</button>
            <input id="intelligence-range" type="range" min="30" max="80" step="1" value="40">
            <button type="button" data-step="1" aria-label="Augmenter Intelligence">+</button>
            <input type="number" min="30" max="80" step="1" value="40" aria-label="Intelligence en pourcentage"><span aria-hidden="true">%</span>
          </div>
          <small class="ev-creation-refund"></small>
        </div>
        <div class="ev-creation-attr" data-attribute="awareness">
          <label for="awareness-range">{% include rule-icon.html glyph="eyeball" %} Perception</label>
          <div class="ev-creation-controls">
            <button type="button" data-step="-1" aria-label="Diminuer Perception">−</button>
            <input id="awareness-range" type="range" min="30" max="80" step="1" value="40">
            <button type="button" data-step="1" aria-label="Augmenter Perception">+</button>
            <input type="number" min="30" max="80" step="1" value="40" aria-label="Perception en pourcentage"><span aria-hidden="true">%</span>
          </div>
          <small class="ev-creation-refund"></small>
        </div>
        <div class="ev-creation-attr" data-attribute="talent">
          <label for="talent-range">{% include rule-icon.html glyph="hand" %} Talent</label>
          <div class="ev-creation-controls">
            <button type="button" data-step="-1" aria-label="Diminuer Talent">−</button>
            <input id="talent-range" type="range" min="30" max="80" step="1" value="40">
            <button type="button" data-step="1" aria-label="Augmenter Talent">+</button>
            <input type="number" min="30" max="80" step="1" value="40" aria-label="Talent en pourcentage"><span aria-hidden="true">%</span>
          </div>
          <small class="ev-creation-refund"></small>
        </div>
        <div class="ev-creation-attr" data-attribute="speed">
          <label for="speed-range">{% include rule-icon.html glyph="boot-stomp" %} Vitesse</label>
          <div class="ev-creation-controls">
            <button type="button" data-step="-1" aria-label="Diminuer Vitesse">−</button>
            <input id="speed-range" type="range" min="30" max="80" step="1" value="40">
            <button type="button" data-step="1" aria-label="Augmenter Vitesse">+</button>
            <input type="number" min="30" max="80" step="1" value="40" aria-label="Vitesse en pourcentage"><span aria-hidden="true">%</span>
          </div>
          <small class="ev-creation-refund"></small>
        </div>
        <div class="ev-creation-fixed"><span>{% include rule-icon.html glyph="clover" %} <strong>Chance</strong></span><strong>50 %</strong></div>
      </div>
      <div class="ev-creation-resources" aria-label="Ressources initiales">
        <div><i class="ra ra-hearts" aria-hidden="true"></i><strong id="creation-hp">29</strong><span>PV</span></div>
        <div><i class="ra ra-diamonds" aria-hidden="true"></i><strong>4</strong><span>PC</span></div>
        <div><i class="ra ra-crystals" aria-hidden="true"></i><strong>3</strong><span>PD</span></div>
      </div>
      <p class="ev-creation-caption">Ressources au niveau 1, hors bonus d'équipement et d'étiquettes.</p>
      <button id="creation-reset" class="ev-creation-reset" type="button">Réinitialiser la répartition</button>
    </section>
    <p class="ev-creation-note">Les trois étiquettes et l'équipement de départ seront intégrés au simulateur complet lorsque le catalogue aura été défini.</p>
    <footer class="ev-book-footer"><a href="{{ '/' | relative_url }}#repartition-des-attributs">Retour au livre de règles</a> · <a href="{{ '/mentions-legales/' | relative_url }}">Mentions légales</a></footer>
  </main>
  {% include glossary.html hidden=true %}
</body>
</html>
