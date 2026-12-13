---
layout: codex
title: "Projets"
section: projets
permalink: /projets/
---

<div class="cards">{% for project in site.data.projets %}<article class="entry-card"><i class="ra ra-hourglass" aria-hidden="true"></i><h2>{{ project.name | escape }}</h2><p class="tag">{{ project.status | escape }}</p><h3>{{ project.subject | escape }}</h3><p>{{ project.summary | escape }}</p></article>{% endfor %}</div>
