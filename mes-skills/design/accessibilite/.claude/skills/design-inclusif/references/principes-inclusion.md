# Principes d'inclusion — fiche de référence

Synthèse reformulée à partir des trois livres cités dans `SKILL.md`. Sert de grille de lecture
pour toutes les revues.

---

## 1. Le décalage (mismatch) comme unité d'analyse

- Un **décalage** apparaît quand un produit ne correspond pas au corps, à l'esprit, à la langue,
  à la situation ou à l'état émotionnel de la personne qui l'utilise.
- Face à un décalage, les gens s'adaptent : ils contournent, demandent de l'aide, bricolent,
  renoncent. **Chaque contournement observé est un indice de conception à corriger**, pas une
  preuve que « ça marche quand même ».
- Le handicap se lit comme le résultat d'une **interaction** entre une personne et son
  environnement. Conséquence pour le designer : chaque choix (taille de cible, durée d'un
  délai, formulation, couleur porteuse de sens) augmente ou réduit des décalages.
- Être rejeté par un objet ou un système se vit comme un rejet social, parfois plus amer encore
  qu'avec un humain, car on attend d'une machine qu'elle soit neutre.

### Accessibilité, conception universelle, conception inclusive

| Notion | Nature | Force | Limite |
|---|---|---|---|
| Accessibilité | Une **qualité** du résultat, souvent cadrée par des normes | Socle vérifiable, obligation légale | Peut être atteinte sans beauté, sans dignité, sans participation des personnes |
| Conception universelle | Décrit les **qualités finales** d'un objet utilisable par le plus grand nombre sans adaptation | Très efficace pour l'espace physique | « Une taille pour tous » : ignore parfois les besoins individuels |
| Conception inclusive | Une **méthode** : apprendre des personnes exclues et multiplier les manières de participer | « Une taille pour chacun », puis extension au plus grand nombre | Demande du temps, des relations, de l'humilité |

L'accessibilité reste le **socle** : une démarche inclusive sans bases d'accessibilité n'est pas
crédible. Pour ce socle, renvoyer aux skills RGAA.

### Solution intégrée plutôt que rajoutée

- Une rampe greffée à l'arrière d'un bâtiment donne un accès ; un accès qui combine marches et
  pente au même endroit inclut. Même logique à l'écran : un texte lisible par défaut vaut mieux
  qu'un bouton « agrandir » caché dans un menu.
- À budget serré, choisir l'option la **moins chère qui sert le plus de monde** (supprimer un
  carrousel plutôt que le rendre accessible au clavier à grands frais).

---

## 2. Le spectre permanent / temporaire / situationnel

Pour chaque limitation, chercher trois personnes :

| Capacité | Permanent | Temporaire | Situationnel |
|---|---|---|---|
| Voir | Personne aveugle ou malvoyante | Dilatation après un examen, lunettes cassées | Plein soleil, écran fissuré, conduite |
| Entendre | Personne sourde ou malentendante | Otite, bouchons après un concert | Open space, bar bruyant, bébé qui dort |
| Utiliser ses mains | Bras absent, tremblements, paralysie | Poignet plâtré, tendinite | Enfant dans les bras, sacs de courses, gants |
| Parler | Personne muette, bégaiement | Extinction de voix | Lieu silencieux, langue étrangère |
| Se concentrer, mémoriser | Trouble cognitif, lésion cérébrale, dyslexie | Médicament, fatigue extrême, choc émotionnel | Interruptions, notification, enfant qui pleure |
| Comprendre la langue | Langue maternelle différente, faible littératie | Expatriation récente | Jargon d'un domaine inconnu |

**Méthode du spectre de personas** :

1. Partir de la personne qui vit le **décalage le plus fort** (permanent).
2. Comprendre **pourquoi** elle veut utiliser le produit : le besoin humain partagé (autonomie,
   lien, sécurité, plaisir), pas seulement la fonction.
3. Concevoir une solution qui marche pour elle.
4. Étendre : qui d'autre vit ce décalage de façon temporaire ou situationnelle ? Le besoin
   partagé sert de fil conducteur.

Exemples d'extension : les sous-titres pensés pour les personnes sourdes servent dans le métro et
pour apprendre une langue ; le contraste élevé pensé pour la basse vision sert en plein soleil ;
la commande vocale pensée pour les personnes qui ne peuvent pas utiliser de clavier sert en
cuisine ou au volant.

Attention : les personnes ne veulent pas forcément qu'on « répare » leur différence. Avant de
proposer une fonction compensatoire, vérifier avec elles ce qu'elles attendent vraiment
(souvent : plus d'information et de contrôle, pas une interprétation à leur place).

---

## 3. Les familles de besoins traduites en décisions

### Voir (vision)

Couvre cécité, basse vision, perte du champ central ou périphérique, taches dans le champ
visuel, daltonisme, sensibilité à la lumière, presbytie.

| Décision de design | Décision de contenu |
|---|---|
| Texte de base généreux (environ 16 px ou plus selon la police), graisse pas trop fine | Ne jamais porter une information **par la couleur seule** : ajouter un mot, une icône, un motif |
| Zoom et agrandissement non bloqués ; mise en page qui tient à 200 % | Alternatives textuelles qui disent **l'information**, pas la description exhaustive |
| Contraste suffisant, y compris sur photo ou dégradé (→ `color-contrast-checker`) | Pas de texte dans les images, hors logo |
| Tester en niveaux de gris : ce qui disparaît porte trop de sens par la couleur | Graphiques accompagnés d'un résumé : tendance, points hauts et bas, conclusion |
| Ordre de lecture logique sans la mise en forme | Noms de couleurs explicites dans un sélecteur de produit, pas seulement des pastilles |

### Entendre (audition)

Couvre surdité de naissance ou acquise, perte qui affaiblit ou qui déforme la parole,
acouphènes. Les langues des signes diffèrent d'un pays à l'autre et ne sont pas un calque de la
langue parlée.

| Décision de design | Décision de contenu |
|---|---|
| Aucune alerte uniquement sonore : doubler par un signal visuel ou vibratoire | Sous-titres pour toute vidéo parlée ; sous-titres enrichis (bruits utiles) si le son porte du sens |
| Proposer un canal écrit partout où il y a un canal téléphonique | Transcription structurée (intertitres, liens) pour les contenus audio |
| Lecture automatique avec son désactivée par défaut | Sous-titres courts, synchronisés, lisibles sur petit écran |

### Agir et manipuler (motricité)

Couvre paralysies, tremblements, douleurs articulaires, force ou endurance réduites, membre
absent, troubles musculo-squelettiques. Les personnes utilisent clavier seul, contacteurs,
suivi oculaire, commande vocale, pavé tactile, souris adaptée.

| Décision de design | Décision de contenu |
|---|---|
| Cibles larges, espacées ; zone cliquable incluant le libellé | Libellés d'action explicites (utiles aussi à la commande vocale) |
| Tout faisable au clavier, focus visible, pas de piège | Éviter les raccourcis à combinaisons complexes ; préférer des touches simples et documentées |
| Pas de geste unique imposé (glisser, pincer, double tap) : toujours une alternative | Instructions qui ne supposent pas un mode d'interaction (« sélectionner » plutôt que « cliquer ») |
| Délais réglables ou supprimés, avertissement avant expiration | |
| Pas d'interaction réservée au survol | |

### Comprendre, se souvenir, se concentrer (cognition)

Couvre mémoire, attention, résolution de problèmes, traitement du texte, des nombres et des
symboles, dyslexie, troubles d'apprentissage, faible littératie, fatigue, stress.

| Décision de design | Décision de contenu |
|---|---|
| Structure stable d'une page à l'autre ; repères de position (titre de page, fil d'Ariane, état actif) | Langage simple : phrases courtes, mots courants, sigles développés à la première occurrence |
| Peu d'options à la fois ; information distillée progressivement | Titres et intertitres qui permettent de reprendre la lecture là où on s'était arrêté |
| Pas de défilement automatique ; contrôle sur les animations | Messages d'erreur qui disent quoi faire, sans reprocher |
| Possibilité de revenir en arrière et de relire ce qu'on a saisi | Choix proposés plutôt que texte libre quand l'écriture est un obstacle |
| Navigation conventionnelle : si elle a besoin d'un mode d'emploi, la revoir | Images et schémas qui aident à comprendre, pas décoratifs |

### Mouvement et lumière (troubles vestibulaires, épilepsie photosensible)

- Animations, parallaxe et défilements inhabituels peuvent provoquer vertiges et nausées :
  proposer de réduire le mouvement **avant** qu'il ne commence, respecter le réglage système.
- Rien ne doit clignoter plus de trois fois par seconde ; se méfier des motifs rayés ou à fort
  contraste animés.

### Contextes et environnements

Navigateur ancien, appareil partagé, connexion lente ou coûteuse, batterie faible, langue ou
culture non familière, sens de lecture de droite à gauche, lumière forte, bruit, silence
imposé, besoin de discrétion. **Ne rien déduire de l'appareil** : un mobile n'implique pas une
personne pressée dans la rue, un ordinateur n'implique pas une bonne connexion.

Pour les appareils partagés ou surveillés : confidentialité par défaut, pas de traces visibles
de recherches sensibles (publicités, historique, notifications), sortie rapide si le sujet
expose à un danger.

---

## 4. Le cycle de l'exclusion

L'exclusion n'est pas un cercle figé entre « dedans » et « dehors » : c'est un **cycle**
entretenu par nos choix, renouvelé à chaque décision. Cinq leviers, tous liés :

| Levier | Question à poser | Habitude d'exclusion typique |
|---|---|---|
| Pourquoi on conçoit | Quelles motivations et récompenses guident l'équipe ? | L'inclusion vue comme une taxe ou une bonne action, jamais comme un objectif mesuré |
| Qui conçoit | Qui a voix au chapitre, qui en est empêché ? | Équipe homogène qui se prend pour référence |
| Comment on conçoit | Méthodes, outils, canaux de retour | Décider pour les personnes, recueillir des retours uniquement dans un format |
| Pour qui on pense concevoir | Quelles hypothèses sur les gens ? | Persona moyenne, règle des 80/20 appliquée aux humains |
| Ce qu'on produit | Quelle fixité, quelle émotion ? | Une seule manière de participer, objet fonctionnel mais stigmatisant |

Agir sur un seul levier ne suffit pas : recruter des profils divers sans changer les méthodes ou
les outils reporte la charge sur ces personnes.

### Trois principes d'action

1. **Reconnaître l'exclusion** : elle naît quand on résout un problème avec ses propres biais,
   notamment le **biais de capacité** (concevoir ce que soi-même on voit, entend, manipule et
   comprend sans effort).
2. **Apprendre de la diversité humaine** : les personnes qui contournent le plus sont les
   meilleures expertes ; chercher les « experts de l'exclusion » du produit.
3. **Résoudre pour une personne, étendre à beaucoup** : la contrainte forte d'un cas précis
   produit des solutions qui servent largement.

### Compétences d'un designer inclusif

- Repérer ses biais de capacité et les décalages qu'ils produisent.
- Créer **plusieurs manières de participer** à une même expérience (pour une activité donnée,
  combien de façons humaines de la pratiquer ?).
- Penser **interdépendance** : les gens s'appuient sur des proches, des aidants, des outils ;
  concevoir pour la coopération (partage d'accès, délégation, aide à distance) plutôt que pour
  un individu isolé.
- Avoir une culture de base en accessibilité et savoir quand appeler un expert.

### Le mythe de la moyenne

Concevoir pour la mesure moyenne aboutit à un produit qui ne va parfaitement à personne. Les
réglages individuels (adapter, personnaliser, choisir) élargissent le public. Les données
massives montrent **où** regarder ; l'observation qualitative auprès de peu de personnes
explique **pourquoi**. Les deux sont nécessaires.

### Changements et sentiment d'appartenance

- Chaque refonte oblige les gens à réapprendre. Les personnes qui apprennent par guidage
  (plutôt qu'en tâtonnant) et celles qui dépendent d'une technologie d'assistance sont les plus
  touchées. Prévoir des repères, une aide contextuelle, une période de transition, et vérifier la
  compatibilité avec les aides techniques avant de livrer.
- Regarder **qui donne son avis** : un canal de retour unique (en ligne, en une langue) ne fait
  entendre que les personnes qui lui ressemblent. Chercher les voix absentes.

---

## 5. Vocabulaire et posture

- L'inclusion n'est ni « gentille » ni « parfaite » ni « terminée » : elle bouscule, elle reste
  imparfaite, elle demande un entretien continu, comme une hygiène.
- Mieux vaut un mot maladroit suivi d'une écoute qu'un silence par peur de mal dire.
- Les personnes ne sont pas des catégories uniques (genre **ou** handicap **ou** âge) : elles
  cumulent. Éviter les segments monolithiques.
- Éviter le « design colonial » : ajouter pour les lecteurs d'écran des consignes que personne
  n'a demandées, deviner à la place des gens ce qui est bon pour eux.
