### Attaques et défenses {#attaques-et-defenses}

#### {% include rule-icon.html glyph="sword" %} Porter une attaque {#porter-une-attaque}

Chaque attaque possède un attribut associé, un nombre de slots et une valeur de dégâts maximums.

Contrairement aux épreuves ordinaires, le nombre de slots d'une attaque est généralement déterminé par l'arme ou l'aptitude utilisée.

Un personnage peut naturellement disposer de plusieurs manières d'utiliser une même arme.

#### Calculer les dégâts {#degats}

Les dégâts d'une attaque sont répartis proportionnellement entre ses slots, puis arrondis à l'entier le plus proche.

<div class="ev-editorial-formula">Dégâts bruts = Dégâts maximums × Slots remplis ÷ Nombre de slots</div>

Une attaque infligeant un maximum de dix dégâts et comportant trois slots :

<div class="ev-combat-damage-list">
  <div class="ev-combat-damage-row">{% include slot-sequence.html states="failed,failed,failed" label="Aucun slot rempli" %}<strong>0 dégâts</strong></div>
  <div class="ev-combat-damage-row">{% include slot-sequence.html states="passed,failed,failed" label="Un slot rempli" %}<strong>3 dégâts</strong></div>
  <div class="ev-combat-damage-row">{% include slot-sequence.html states="passed,passed,failed" label="Deux slots remplis" %}<strong>7 dégâts</strong></div>
  <div class="ev-combat-damage-row">{% include slot-sequence.html states="passed,passed,passed" label="Tous les slots remplis" %}<strong>10 dégâts</strong></div>
</div>

Chaque niveau acquis par votre personnage augmente d'un point les dégâts maximums de ses attaques physiques comme magiques, avant leur répartition entre les slots.

{% include combat-calculator.html %}

#### {% include rule-icon.html glyph="hand" %} Les attaques à mains nues {#mains-nues}

Être désarmé ne signifie pas être incapable de se battre.

Une attaque à mains nues sollicite votre Force et comporte deux slots. Ses dégâts maximums sont égaux à votre niveau.

<figure class="ev-slot-figure">
  {% include slot-sequence.html states="idle,idle" label="Deux slots de Force" %}
</figure>

### Se défendre {#se-defendre}

Votre personnage dispose de trois caractéristiques défensives.

<div class="ev-editorial-grid ev-editorial-grid-three">
<div class="ev-editorial-card"><div class="ev-editorial-card-title">{% include rule-icon.html glyph="shield" %}<strong>Armure (PA)</strong></div><p>Réduit les dégâts physiques.</p></div>
<div class="ev-editorial-card"><div class="ev-editorial-card-title">{% include rule-icon.html glyph="fire-shield" %}<strong>Résistance (PR)</strong></div><p>Réduit les dégâts magiques.</p></div>
<div class="ev-editorial-card"><div class="ev-editorial-card-title">{% include rule-icon.html glyph="feather-wing" %}<strong>Esquive</strong></div><p>Permet d’éviter entièrement une attaque.</p></div>
</div>

Contrairement à l'Esquive, vos Points d'Armure et de Résistance naturels sont nuls. Il vous faudra compter sur votre équipement, vos aptitudes et les différents effets dont vous pourrez bénéficier pour les augmenter.

#### {% include rule-icon.html glyph="feather-wing" %} L'esquive {#esquive}

Votre chance naturelle d'esquiver une attaque dépend de votre Vitesse.

<div class="ev-editorial-formula">Esquive naturelle = (Vitesse² − 1 000) ÷ 300</div>

Le résultat est arrondi à l'entier le plus proche, pour un minimum de 0 %.

Votre chance effective d'esquive ne peut cependant pas dépasser 95 %.

Lorsqu'une attaque vous est portée, un D100 détermine si vous parvenez à l'esquiver. Si le résultat est inférieur ou égal à votre chance d'esquive, vous évitez l'attaque. Dans le cas contraire, vos protections s'appliquent aux dégâts reçus.

#### Les attaques parfaites {#attaques-parfaites}

<figure class="ev-slot-figure">
  {% include slot-sequence.html states="passed,passed,passed" label="Tous les slots remplis" %}
</figure>

Remplir l'intégralité des slots d'une attaque monocible permet d'ignorer les Points d'Armure ou de Résistance de votre cible.

Les personnages joueurs conservent toutefois la possibilité d'esquiver une attaque parfaite, contrairement à leurs adversaires.

### {% include rule-icon.html glyph="on-target" %} Les coups critiques {#coups-critiques}

Lorsqu'une attaque est parfaite, elle peut également devenir critique.

Votre chance de critique est naturellement de 5 %. Chaque Point de Concentration dépensé lors de cette attaque augmente cette chance de cinq points de pourcentage, jusqu'à un maximum de 100 %.

<div class="ev-editorial-grid ev-editorial-grid-three">
<div class="ev-editorial-card"><div class="ev-editorial-card-title">{% include rule-icon.html glyph="on-target" %}<strong>5 %</strong></div><p>Chance de critique de base.</p></div>
<div class="ev-editorial-card"><div class="ev-editorial-card-title">{% include rule-icon.html glyph="diamonds" %}<strong>+5 points</strong></div><p>Par PC dépensé sur l’attaque.</p></div>
<div class="ev-editorial-card"><div class="ev-editorial-card-title">{% include rule-icon.html glyph="sword" %}<strong>×1,25</strong></div><p>Multiplicateur des dégâts bruts.</p></div>
</div>

<div class="ev-editorial-example"><span class="ev-editorial-kicker">Exemple · Attaque parfaite</span><div class="ev-mechanical-row"><strong>15 % de chances de critique avec deux PC dépensés.</strong>{% include slot-sequence.html states="guaranteed,guaranteed,passed" label="Deux slots garantis et un slot réussi" %}</div></div>

Un seul D100 détermine si l'attaque parfaite devient critique. Un coup critique augmente les dégâts bruts de votre attaque de 25 %, arrondis à l'entier le plus proche.

Les adversaires bénéficient également de cette mécanique.

### Les attaques multicibles {#attaques-multicibles}

Certaines attaques permettent d'atteindre plusieurs cibles simultanément.

Un seul jet offensif est effectué pour l'ensemble des cibles. Chacune dispose ensuite de ses propres chances d'esquive et applique ses propres protections.

Contrairement aux attaques monocibles, une attaque multicible parfaite n'ignore pas les Points d'Armure et de Résistance. Seuls les personnages joueurs peuvent l'esquiver.

Prenez également garde à vos compagnons. À moins que votre aptitude ne précise le contraire, une attaque de zone affecte aussi bien vos alliés que vos adversaires.

### La portée des attaques {#portee-attaques}

Les attaques de mêlée nécessitent que votre cible se trouve sur un hexagone adjacent, sauf propriété particulière.

Les attaques à distance ne possèdent pas de portée maximale prédéfinie. Il appartient au MJ de déterminer si une cible peut raisonnablement être atteinte, compte tenu des circonstances et de l'environnement.

Vous pouvez également utiliser une arme à distance contre un adversaire adjacent sans subir de pénalité particulière.

Certaines propriétés d'armes pourront toutefois modifier ces règles.

#### Le tir rectiligne {#tir-rectiligne}

Les armes à feu et les arbalètes possèdent la particularité de tirer en ligne droite.

Le projectile rencontre les combattants situés sur sa trajectoire, qu'il s'agisse d'alliés ou d'adversaires.

Lorsqu'un combattant esquive le projectile, celui-ci poursuit sa course jusqu'au prochain combattant situé sur sa trajectoire.

Le projectile s'arrête dès qu'il touche un combattant, même si les dégâts sont intégralement absorbés par ses protections. Les adversaires ne peuvent pas esquiver un tir parfait.

{% include combat-shot.html %}

Il serait donc probablement judicieux de prévenir votre compagnon avant de lui tirer dans le dos.

#### Le rechargement {#rechargement}

Certaines armes nécessitent d'être rechargées après leur utilisation.

Recharger une arme consomme votre action, mais ne nécessite aucune épreuve.

Ces armes disposent généralement d'attaques plus simples à réaliser et de dégâts importants, en contrepartie de leur cadence de tir et de leurs contraintes d'utilisation.

#### Changer d'arme {#changer-arme}

Vous pouvez changer gratuitement d'arme équipée une fois par tour.
