## Les principes d'Evensong {#principes-du-jeu}

### L'imagination avant la mécanique

Evensong est un jeu de rôle conçu autour d'une idée relativement simple : vous permettre de jouer le personnage que vous désirez, tout en restant fidèle à l'univers dans lequel il évolue.

L'improvisation occupe une place importante, aussi bien du côté des joueurs que du côté du maître du jeu (MJ). Une même situation peut être abordée de nombreuses façons et, à l'instar de certains jeux issus de l'OSR, l'approche que vous choisissez constitue probablement la mécanique la plus importante du jeu.

Votre ingéniosité n'est pas seulement encouragée, elle est invitée à s'exprimer.

Bien qu'Evensong ait été conçu avec un univers médiéval-fantastique relativement classique en tête, rien ne vous empêche de l'adapter à d'autres horizons.

### Un système de réussite par slots {#resoudre-une-action}

Evensong est un système au D100 dans lequel les actions sont résolues en remplissant des slots. Chaque épreuve possède un nombre de slots, compris entre un et six.

<figure class="ev-slot-figure">
  {% include slot-sequence.html states="idle,idle,idle,idle" label="Quatre slots libres de Perception" glyph="eyeball" %}
  <figcaption>Une épreuve de Perception.</figcaption>
</figure>

Pour chaque slot libre, lancez un D100 indépendant. Si le résultat est inférieur ou égal au pourcentage de l'attribut sollicité, le slot est rempli. Un échec n'interrompt pas les autres jets.

<figure class="ev-slot-figure">
  {% include slot-sequence.html states="passed,failed,passed,passed" label="Trois slots réussis et un échoué" glyph="eyeball" %}
  <figcaption>Après le lancer des dés.</figcaption>
</figure>

Vous comprendrez probablement mieux pourquoi je recommande un petit coup de pouce de l'automatisation.

Pourquoi avoir choisi ce système ? Par pur caprice, à vrai dire. J'ai toujours apprécié les systèmes à réussites multiples, qui permettent de nuancer le résultat d'une action plutôt que de le limiter à un simple « j'ai réussi » ou « j'ai échoué ».


### Quand lancer les dés ? {#quand-lancer-des}

Une épreuve intervient lorsqu'une action possède une issue incertaine et que son échec entraîne de véritables conséquences.

Si rien ne s'oppose à la réussite d'une action, pourquoi lancer les dés ?

Lorsqu'un personnage entreprend une action nécessitant un lancer de dés, il s'expose à un risque. L'échec fait partie de cette décision et doit avoir des conséquences.

Autrement, il n'y avait probablement pas besoin de lancer les dés.

### L'importance de l'approche {#importance-approche}

Une situation ne possède pas nécessairement une seule solution, ni même un attribut qui lui est exclusivement associé.

Imaginez que vous souhaitiez pénétrer dans une forteresse. Vous pourriez escalader ses murailles, crocheter une porte ou encore tenter de vous faire passer pour un garde.

C'est votre approche qui déterminera l'attribut sollicité et la complexité de l'épreuve.

Une idée ingénieuse peut considérablement réduire le nombre de slots nécessaires à sa réalisation, voire vous dispenser entièrement de lancer les dés.

Avant de vous engager dans une épreuve, le MJ vous communiquera l'attribut sollicité ainsi que le nombre de slots qui lui est associé. Il ne vous dévoilera cependant pas les conséquences potentielles de votre échec.

À vous de décider si le jeu en vaut la chandelle.

### Complexité d'une épreuve {#complexite-epreuve}

Le nombre de slots représente la complexité de l'action entreprise. Plus une action est complexe, plus il devient difficile de l'accomplir parfaitement, même si les chances de remplir au moins un slot augmentent.

<ul class="ev-complexity-illustration" aria-label="Échelle de complexité">
  <li class="ev-complexity-step">
    <span class="ev-complexity-label">Élémentaire</span>
    {% include slot-sequence.html states="idle" glyph="eyeball" label="1 slot libre" %}
  </li>
  <li class="ev-complexity-step">
    <span class="ev-complexity-label">Simple</span>
    {% include slot-sequence.html states="idle,idle" glyph="eyeball" label="2 slots libres" %}
  </li>
  <li class="ev-complexity-step">
    <span class="ev-complexity-label">Standard</span>
    {% include slot-sequence.html states="idle,idle,idle" glyph="eyeball" label="3 slots libres" %}
  </li>
  <li class="ev-complexity-step">
    <span class="ev-complexity-label">Complexe</span>
    {% include slot-sequence.html states="idle,idle,idle,idle" glyph="eyeball" label="4 slots libres" %}
  </li>
  <li class="ev-complexity-step">
    <span class="ev-complexity-label">Très complexe</span>
    {% include slot-sequence.html states="idle,idle,idle,idle,idle" glyph="eyeball" label="5 slots libres" %}
  </li>
  <li class="ev-complexity-step">
    <span class="ev-complexity-label">Exceptionnelle</span>
    {% include slot-sequence.html states="idle,idle,idle,idle,idle,idle" glyph="eyeball" label="6 slots libres" %}
  </li>
</ul>

Trois slots constituent la référence provisoire d'une épreuve ordinaire.

### Interpréter le résultat {#interpreter-resultat}

Chaque slot rempli contribue à la résolution de votre action, mais ne constitue pas nécessairement une réussite en soi.

Le MJ interprète le résultat en fonction de l'action entreprise et des circonstances qui l'entourent.

<div class="ev-result-illustrations">
  <figure class="ev-result-figure">
    <figcaption><strong>La réussite parfaite</strong></figcaption>
    {% include slot-sequence.html states="passed,passed,passed,passed" label="Tous les slots sont remplis" glyph="eyeball" %}
    <p>Tous les slots sont remplis. Votre personnage accomplit l'action désirée sans encombre.</p>
  </figure>
  <figure class="ev-result-figure">
    <figcaption><strong>Le résultat intermédiaire</strong></figcaption>
    {% include slot-sequence.html states="passed,passed,failed,failed" label="Des slots réussis et des slots échoués" glyph="eyeball" %}
    <p>Une partie des slots est remplie. Vous pourriez réussir au prix d'une complication, obtenir un résultat incomplet ou simplement atténuer les conséquences d'un échec. Parfois, il s'agira du fameux « Oui, mais… ». D'autres fois, cela signifiera simplement que les choses auraient pu bien plus mal tourner.</p>
  </figure>
  <figure class="ev-result-figure">
    <figcaption><strong>L'échec parfait</strong></figcaption>
    {% include slot-sequence.html states="failed,failed,failed,failed" label="Tous les slots sont échoués" glyph="eyeball" %}
    <p>Aucun slot n'est rempli. Votre action échoue et les conséquences peuvent se révéler particulièrement sévères.</p>
  </figure>
</div>

Les règles particulières du combat conservent leurs propres conditions.

#### Exemple {#exemple}

Avec un attribut de 75 %, quatre slots indépendants et aucun PC dépensé, la probabilité de remplir tous les slots est de 31,64 %.

### Prendre des risques {#prendre-risques}

Vos personnages ne sont pas infaillibles. Ils possèdent leurs propres forces et leurs propres lacunes.

Les [Points de Concentration (PC)](#ressources-et-repos) vous permettent toutefois de garantir certains slots, indépendamment de vos chances habituelles de réussite. Chaque PC dépensé garantit un slot, sans lancer le D100 correspondant ni modifier la probabilité des autres slots. La Concentration n'est toutefois pas utilisable lors des épreuves de Chance, des jets d'initiative ni des jets de déplacement en combat.

<figure class="ev-slot-figure">
  {% include slot-sequence.html states="guaranteed,idle,idle,idle" label="Un slot garanti par un PC et trois slots libres" glyph="eyeball" %}
  <figcaption>Un PC dépensé avant le jet.</figcaption>
</figure>

Que vous souhaitiez vous assurer d'obtenir au moins un slot rempli ou mobiliser vos ressources pour atteindre la perfection, cette décision vous appartient.

La Concentration est là pour vous inviter à prendre des risques, y compris lorsque les probabilités ne jouent pas en votre faveur.

Après tout, il y a quelque chose d'amusant dans l'idée de tout risquer pour le gros lot.

### L'entraide

Vous n'êtes pas obligés de faire face seuls à chaque obstacle.

Lorsque plusieurs personnages collaborent à la réalisation d'une même action, leur contribution peut en réduire la complexité et, par conséquent, le nombre de slots de l'épreuve.

Encore faut-il que leur participation soit pertinente. Être quatre à regarder quelqu'un crocheter une serrure ne devrait probablement pas l'aider à l'ouvrir.

### Retenter sa chance

Échouer à une épreuve ne signifie pas nécessairement que vous ne pourrez plus entreprendre cette action.

Cependant, votre échec aura eu des conséquences.

Si vous brisez votre crochet en essayant d'ouvrir une serrure, rien ne vous empêche d'en utiliser un autre, à condition d'en posséder un, d'avoir suffisamment de temps et que la situation vous le permette.

Les circonstances peuvent avoir changé entre vos deux tentatives. Le monde ne s'arrête pas de tourner pendant que vous lancez vos dés.

### Être plutôt qu'appartenir

Contrairement à la plupart des jeux de rôle auxquels j'ai eu l'occasion de jouer en tant que MJ, Evensong ne possède pas de système de classes ou de races prédéfinies.

Il repose plutôt sur un système d'étiquettes que vous attribuez à votre personnage en fonction de son concept.

Ces étiquettes représentent ce qui fait de votre personnage celui qu'il est. Son origine, sa profession, son éducation ou même un événement suffisamment marquant de sa vie peuvent constituer une étiquette.

Elles sont librement imaginées avec l'aide du MJ, sans barème d'équilibrage strict.

Une étiquette représente avant tout un aspect positif de votre personnage. Elle n'a pas vocation à répertorier ses défauts, mais à mettre en valeur ce qui fait sa singularité.

Leurs avantages ne sont d'ailleurs pas nécessairement numériques. Connaître quelqu'un dans une ville, savoir s'orienter dans une forêt ou posséder des connaissances particulières constituent déjà des avantages.

Certains équipements et certaines bénédictions pourront également vous conférer de nouvelles étiquettes au cours de vos aventures.

Les étiquettes initiales ont vocation à rester, mais leur évolution peut être envisagée avec le MJ si la fiction le justifie.

### Le rôle du maître du jeu {#role-mj}

Le MJ porte plusieurs casquettes. Il est à la fois arbitre, adversaire et partenaire narratif.

Il donne vie au monde, interprète les conséquences des actions et accompagne les joueurs dans les situations qu'ils entreprennent d'explorer.

L'improvisation ne lui appartient cependant pas exclusivement. Les joueurs participent eux aussi à la construction de leur aventure, par leurs décisions, leurs idées et les approches qu'ils choisissent d'adopter.
