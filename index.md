---
layout: codex
title: Accueil
section: accueil
---
<section class="hero" aria-labelledby="welcome">
  <img src="{{ '/assets/images/kovenwald-logo.svg' | relative_url }}?v=2" width="549" height="128" alt="Kovenwald">
  <p class="eyebrow">Bible du monde · Carnet de campagne</p>
  <h1 id="welcome">Bienvenue à Kovenwald</h1>
  <p>Ce site est la mémoire de vos voyages. Retrouvez les figures rencontrées, les lieux explorés, les factions et les objets découverts ; suivez également vos relations, vos projets et le butin du groupe au fil de la campagne.</p>
</section>
<section class="pitch">
  <h2>Un monde façonné par les sorcières</h2>
  <p>Kovenwald est un monde façonné par les sorcières. Chacune a créé un royaume marqué par ses désirs, ses peurs et ses obsessions, laissant son histoire inscrite jusque dans les paysages. Aujourd’hui, ces terres continuent d’évoluer sous le poids de leurs héritages. Dans une campagne de Kovenwald, vous incarnerez des voyageurs venus d’horizons différents, chacun poursuivant un objectif personnel tandis que vous traverserez d’étranges royaumes et découvrirez les histoires, les conflits et les secrets laissés par leurs créatrices.</p>
  <p><a href="{{ '/monde/' | relative_url }}">Découvrir le monde</a></p>
</section>
<h2>Explorer le carnet</h2>
<div class="cards">
{% for item in site.data.codex_nav %}{% unless item.id == 'accueil' %}
  <article class="entry-card shortcut"><i class="ra ra-{{ item.icon }}" aria-hidden="true"></i><h3><a href="{{ item.url | relative_url }}">{{ item.title | escape }}</a></h3></article>
{% endunless %}{% endfor %}
</div>
