---
layout: codex
title: "Butin"
section: butin
permalink: /butin/
---

Retrouvez ici le butin du groupe et les objets encore à répartir.

{% if site.data.butin.size > 0 %}<div class="table-wrap" role="region" aria-label="Registre du butin" tabindex="0"><table><thead><tr><th>Objet</th><th>Quantité</th><th>Acquisition</th><th>Porteur</th><th>État</th></tr></thead><tbody>{% for item in site.data.butin %}<tr><td>{{ item.name | escape }}</td><td>{{ item.quantity | escape }}</td><td>{{ item.session | escape }}</td><td>{{ item.owner | escape }}</td><td>{{ item.status | escape }}</td></tr>{% endfor %}</tbody></table></div>{% else %}<p class="notice">Aucun butin renseigné pour le moment.</p>{% endif %}
