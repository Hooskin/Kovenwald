## Équipement {#equipement-et-aptitudes}

### L'arsenal d'Evensong {#arsenal}

À la création de votre personnage, vous êtes invité à choisir une arme parmi celles présentées dans ce catalogue. Ce choix ne consomme aucun de vos six Points de Préparation.

Les armes sont regroupées selon leur **attribut principal**. Chacune dispose d'une frappe simple, définie par un attribut, un nombre de slots et une valeur de dégâts maximums.

Gardez toutefois à l'esprit que ces caractéristiques constituent un gabarit d'utilisation de votre arme. Selon l'action que vous entreprenez, le MJ pourra solliciter un autre attribut et adapter le nombre de slots nécessaires.

Ce n'est pas parce qu'une épée figure parmi les armes de Force que vous êtes condamné à frapper comme une brute.

Une même famille d'armes peut apparaître dans plusieurs catégories. Ces variantes possèdent chacune leur propre attribut principal.

Les dégâts indiqués correspondent aux dégâts maximums de base, avant le bonus de niveau décrit dans [le chapitre Combat](#degats). Les armes de départ pourront être remplacées au cours de vos aventures par des armes plus puissantes.

<nav class="ev-chapter-index ev-arsenal-tabs" id="ev-arsenal-tabs" aria-label="Catégories de l'arsenal">
{% for group in site.data.starting_arsenal %}
<a id="ev-arsenal-tab-{{ group.id }}" href="#armes-{{ group.id }}" data-arsenal-tab="{{ group.id }}">{% include rule-icon.html glyph=group.glyph %}<span>{{ group.name }}</span><small>{{ group.weapons.size }}</small></a>
{% endfor %}
</nav>

{% for group in site.data.starting_arsenal %}
<h4 id="armes-{{ group.id }}" data-arsenal-heading="{{ group.id }}">{% include rule-icon.html glyph=group.glyph %} Armes de {{ group.name }}</h4>
<div class="ev-weapon-grid" id="ev-arsenal-panel-{{ group.id }}" data-arsenal-panel="{{ group.id }}">
{% for weapon in group.weapons %}
{% include weapon-card.html weapon=weapon group=group %}
{% endfor %}
</div>
{% endfor %}

### Catalogue de préparation {#autres-equipements}

Après avoir choisi votre arme de départ, vous disposez de six Points de Préparation (PP) pour compléter votre équipement parmi les objets suivants.

Vous pouvez choisir plusieurs exemplaires d'un même objet, dans la limite de vos Points de Préparation. Les bonus des pièces d'équipement que vous portez se cumulent. Le port de ces pièces reste soumis à ce qui est cohérent avec votre personnage et son équipement.

<nav class="ev-chapter-index ev-arsenal-tabs ev-preparation-tabs" id="ev-preparation-tabs" aria-label="Catégories de préparation">
{% for group in site.data.starting_equipment %}
<a id="ev-preparation-tab-{{ group.id }}" href="#objets-{{ group.id }}" data-preparation-tab="{{ group.id }}">{% include rule-icon.html glyph=group.glyph %}<span>{{ group.name | escape }}</span><small>{{ group.items.size }}</small></a>
{% endfor %}
</nav>

{% for group in site.data.starting_equipment %}
<h4 id="objets-{{ group.id }}" data-preparation-heading="{{ group.id }}">{% include rule-icon.html glyph=group.glyph %} {{ group.name | escape }}</h4>
<div class="ev-weapon-grid ev-preparation-grid" id="ev-preparation-panel-{{ group.id }}" data-preparation-panel="{{ group.id }}">
{% for item in group.items %}
<article class="ev-preparation-card">
  <div class="ev-weapon-heading">{% include rule-icon.html glyph=item.glyph %}<strong>{{ item.name | escape }}</strong><span class="ev-preparation-cost">{{ item.cost }} PP</span></div>
  <p>{{ item.effect | escape }}.</p>
</article>
{% endfor %}
</div>
{% endfor %}
