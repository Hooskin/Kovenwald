# Notes de mise à jour — Evensong

## Refonte one-page — 2026-12-09

### Livre numérique en une seule page

- Transformer la consultation des règles en une page unique (one-page), avec lecture continue au défilement, comme un livre ou un PDF.
- Conserver le sommaire latéral dépliable et permettre l'accès direct aux chapitres par ancres.
- Conserver la palette et les polices validées, ainsi que l'objectif d'accessibilité et de lisibilité.
- Proposition technique à valider ultérieurement : conserver les sources Markdown séparées et les assembler lors de la génération du site pour simplifier la maintenance.

Statut : implémenté à la demande du concepteur. Les fragments restent séparés et la préface indépendante. À vérifier : compilation, ancres, recherche et affichage réel.

### Sommaire sous forme de tiroir

- Remplacer l'impression de bouton isolé par un véritable volet latéral, avec une poignée ou languette discrète et facilement accessible au bord gauche.
- Prévoir une ouverture et une fermeture fluides, sans perturber la position de lecture ; accès rapide aux chapitres et repérage de la section active.
- Préserver l'accès clavier, un état ouvert/fermé explicite, une cible tactile confortable et la préférence de réduction des animations. Le comportement précis sur mobile et le choix entre superposition et déplacement du contenu seront à valider.

Statut : implémenté. Le tiroir se superpose au livre et conserve la largeur du texte. Vérification navigateur et tests clavier/tactiles à réaliser.

## À venir — simulateur de création de personnage

Statut : calculateur des attributs et des ressources initiales implémenté sur /simulateur/, lié depuis le chapitre de création. Le parcours complet (identité, étiquettes, équipement et récapitulatif) reste à réaliser après définition du catalogue.

- Proposer un parcours interactif sur le site : identité et concept, trois étiquettes libres définies avec le MJ, répartition des attributs, ressources calculées, puis équipement initial.
- Attributs personnalisables : base 40 %, minimum 30 %, maximum 80 % à la création ; capital de 140 points à répartir, avec récupération des points retirés sous 40 % (total 380). Chance initiale 50 %, hors répartition ; plafond effectif en jeu 95 %. Capital validé pour la première version des règles.
- Ressources initiales : 4 PC, 3 PD, PV selon la formule de Vitalité du VTT au niveau 1 (25 + partie entière(Vitalité / 10)).
- Équipement : une arme initiale à choisir dans un catalogue, puis six points de préparation. Pas d'aptitude supplémentaire achetable avec ces points. Catalogue et coûts détaillés des objets à définir ; ne pas inventer de valeurs définitives.
- Afficher les points restants, contrôler les limites et signaler les répartitions incomplètes ; reprendre les glyphes RPG Awesome, les losanges et la charte du site.
- Prévoir un récapitulatif lisible du personnage. Export, sauvegarde locale ou intégration Foundry VTT : options à discuter, non validées.

### Retouche graphique ultérieure

- Revoir la présentation des tableaux et illustrations de règles : le concepteur n'apprécie pas leur rendu actuel. Privilégier une présentation de livre de jeu de rôle ; ne pas modifier la mise en page avant validation.

## Synchronisation ultérieure du VTT avec le livre de règles

Le chapitre de création est validé pour publication. Prévoir une mise à jour distincte du système Foundry : répartition 140 points, plancher 30 %, plafond de création 80 %, plafond effectif 95 %, trois étiquettes, interdiction de PC pour la Chance, progression collective par étapes marquantes, +1 dégât par niveau acquis, repos de huit barres sur quatorze, soins de groupe de 50 % des PV maximums une fois par jour et par personnage. L'ordre de calcul des dégâts, l'arrondi des soins, le catalogue de départ et les prix restent à définir. Aucun changement du VTT effectué dans cette mise à jour éditoriale.

## Refonte Archives astrales — direction validée

Maquette 01 choisie : bandeau bleu nuit, couverture avec logo et motifs astraux, accès rapides, sommaire permanent sur ordinateur et tiroir existant, page nacrée et bandeaux de chapitres. Adaptation au livre complet, au simulateur, à la préface et aux mentions légales. Conservation des polices locales, des glyphes, des ancres et des règles. Vérification du rendu réel et de l'accessibilité à poursuivre.

## Première version à partager aux joueurs

Les principes sont illustrés avec les losanges du VTT : séquences intégrées au texte, complexité en liste verticale, libellés et losanges alignés à gauche, sans tableau, trois natures de résultat sans fractions ni légendes redondantes. Les chapitres Combat (y compris attaques, Destin et conditions) et Équipement restent dans leurs fragments sources, retirés de la page publique et remplacés chacun par « En cours d'écriture... ». Les anciennes ancres de combat mènent au chapitre en cours d'écriture. Les règles de création, le simulateur et les ressources restent publiés sans changement de valeurs.

## Combat — chapitre validé pour publication

Publication des fragments Combat, Attaques et défenses, Conditions et éléments, Destin et fin de destinée. Un déplacement fractionnable et une action narrative par tour ; complexité selon l'intention ; hexagones, terrains difficiles à coût double ; pas d'attaques d'opportunité universelles. Déplacement : deux points garantis + trois slots de Vitesse, bonus d'un point à 50 %. Dégâts maximums proportionnels, arrondi au plus proche ; bonus de niveau avant répartition, mains nues Force deux slots et maximum égal au niveau. Esquive effective plafonnée à 95 %. Tir rectiligne des arbalètes et armes à feu, alliés inclus, projectile poursuivi si esquivé ; rechargement automatique consommant une action ; changement d'arme gratuit une fois par tour ; mêlée adjacente. Conditions sur perfection non esquivée, même si protections absorbent les dégâts ; réapplication réinitialisant la durée. Affinités avant PA/PR, arrondi au plus proche, Gel après protections. Réanimation coûte un PD du héros relevé, même après combat. Iconographie VTT et losanges sans glyphes. Équipement reste en cours d'écriture. Intensités et durées chiffrées des conditions non fixées. Synchronisation du VTT à réaliser séparément : aucun changement au dépôt VTT.
