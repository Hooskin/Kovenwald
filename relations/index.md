---
layout: codex
title: "Relations"
section: relations
permalink: /relations/
---

Les relations sont individuelles. Les niveaux indiquent la profondeur du lien, et non l’attitude actuelle du personnage. Les scores exacts et les confidences restent réservés au MJ.

<div class="table-wrap" role="region" aria-label="Relations entre voyageurs et PNJ" tabindex="0"><table><thead><tr><th scope="col">Personnage</th>{% for player in site.data.relations.players %}<th scope="col">{{ player | escape }}</th>{% endfor %}</tr></thead><tbody>{% for entry in site.data.relations.entries %}<tr><th scope="row"><a href="{{ entry.url | relative_url }}">{{ entry.name | escape }}</a></th>{% for level in entry.levels %}<td><span class="relation">{{ level | escape }}</span></td>{% endfor %}</tr>{% endfor %}</tbody></table></div>

Les personnages sans suivi validé ne reçoivent pas de niveau par défaut.
