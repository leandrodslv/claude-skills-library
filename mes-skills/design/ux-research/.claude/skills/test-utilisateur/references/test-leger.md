# Mode « test léger » — petit budget, rythme régulier

> Approche inspirée de Steve Krug : *Je ne veux pas chercher !* (2e éd., trad. fr.,
> CampusPress, 2005) et *Rocket Surgery Made Easy* (2010). Synthèse et reformulation,
> aucun passage reproduit. Les points « mobile » en fin de fichier relèvent des
> pratiques courantes du métier : l'édition 2005 ne traite pas du mobile.

Ce mode s'adresse aux équipes sans spécialiste, sans laboratoire ni budget, qui
veulent quand même voir de vrais gens utiliser leur produit. Il privilégie la
**fréquence** sur l'exhaustivité : un petit test chaque mois vaut mieux qu'une
grosse étude par an qui arrive trop tard.

---

## 1. Quand choisir ce mode (et quand l'éviter)

| Choisir le test léger si… | Préférer le format complet (SKILL.md) si… |
|---|---|
| Objectif : trouver et corriger les plus gros obstacles | Objectif : mesurer, comparer, prouver (sommatif, benchmark) |
| Équipe produit/dev qui doit voir les problèmes de ses yeux | Décision engageante qui exige des chiffres défendables |
| Produit en cours de conception ou en amélioration continue | Population très spécifique (experts métier, santé, accessibilité) |
| Peu de temps, peu d'argent | Exigences réglementaires ou contractuelles sur le protocole |

Principe directeur : tester **tôt** (une maquette papier ou un concurrent suffit),
tester **souvent**, et tester **peu de personnes à chaque fois**.

---

## 2. Le format type

- **Une matinée par mois**, date fixée à l'avance pour toute l'année : le test
  devient un rituel et non un projet à justifier à chaque fois.
- **3 participants** par matinée (4 au maximum). Les premiers participants font
  remonter l'essentiel des gros problèmes ; au-delà, on revoit surtout les mêmes.
  Mieux vaut trois tours de 3 personnes, avec corrections entre chaque tour, qu'un
  seul tour de 9.
- **Séances d'environ 45 min à 1 h**, une personne à la fois, avec un facilitateur.
- **Observateurs en direct** dans une autre pièce (partage d'écran + son). Inviter
  largement : développeurs, designers, chef de produit, direction. Voir quelqu'un
  peiner convainc davantage qu'un rapport.
- **Débrief au déjeuner** le jour même, avec les observateurs.
- **Pas de rapport formel** : une courte liste de problèmes retenus par e-mail ou
  dans Notion suffit (voir § 6).

Le facilitateur n'a pas besoin d'être expert : il faut surtout de la patience, de
l'empathie, de la neutralité et la capacité à se taire.

---

## 3. Recruter « vaguement représentatif »

- Chercher des personnes qui ressemblent **à peu près** au public visé, sans
  s'épuiser à trouver le profil parfait. L'utilisateur type n'existe pas, et la
  plupart des obstacles gênent tout le monde, débutants comme habitués.
- **Recruter large, puis pondérer** : si un problème n'apparaît que parce que le
  participant ne connaît pas le domaine, on le relativise dans l'analyse.
- Si le produit vise des publics nettement distincts (ex. particuliers et
  professionnels), voir chaque groupe **au moins une fois** dès le premier tour.
- Une connaissance métier pointue n'est requise que si le produit l'exige
  réellement (logiciel comptable, outil médical…).
- Éviter : collègues du projet, proches de l'équipe, personnes déjà testées le
  mois précédent.
- Contrepartie modeste mais réelle (bon d'achat, carte cadeau), annoncée d'emblée.
- Sources rapides : liste d'utilisateurs, réseaux sociaux, annonces locales,
  bouche-à-oreille. Prévoir **un remplaçant** joignable le jour J.

---

## 4. Choisir quoi tester

- **Ce qui compte le plus maintenant** : la page d'accueil, le parcours principal,
  la fonctionnalité qui sera livrée bientôt, ou celle qui fait débat dans l'équipe.
- **Quand l'équipe se dispute** sur un choix de conception, ne pas trancher par
  l'argumentation : tester. La question n'est presque jamais « les gens aiment-ils
  les menus déroulants ? » mais « *ce* menu, dans *ce* contexte, fonctionne-t-il ? ».
- **Avant de concevoir** : tester un ou deux sites concurrents. On apprend
  gratuitement ce qui marche et ce qui coince dans le domaine.
- **Deux types d'observation** :
  - *Compréhension* : le participant regarde la page et explique ce que c'est,
    à qui ça s'adresse, ce qu'il peut y faire (« est-ce qu'il a compris ? »).
  - *Tâches clés* : il essaie d'accomplir quelque chose d'important.
- Rédiger 3 à 5 tâches courtes, réalistes, formulées comme un **but**, en laissant
  au participant **une part de choix** (ex. « trouvez un livre que vous auriez
  envie d'offrir » plutôt que « trouvez tel titre ») : il s'implique davantage.

---

## 5. Checklists

### Environ 3 semaines avant
- [ ] Décider ce qu'on teste et rédiger un premier jet des tâches
- [ ] Définir les profils (vaguement représentatifs) et la contrepartie
- [ ] Lancer l'annonce de recrutement
- [ ] Réserver trois espaces : salle de test, salle d'observation, lieu du déjeuner
- [ ] Envoyer aux observateurs une invitation « réservez la date »

### Environ 2 semaines avant
- [ ] Faire relire les tâches par l'équipe
- [ ] Sélectionner les participants, fixer les créneaux, prévoir un remplaçant

### Environ 1 semaine avant
- [ ] Envoyer aux participants : lieu ou lien, accès, contact pour le jour J,
      éventuel accord de confidentialité
- [ ] Installer et essayer le partage d'écran et l'enregistrement

### La veille ou l'avant-veille
- [ ] Reconfirmer chaque participant ; rappeler la date aux observateurs
- [ ] **Faire un essai à blanc** complet des tâches (un collègue suffit)
- [ ] Préparer les comptes et données de test (identifiants, panier, etc.)
- [ ] Imprimer : tâches pour le participant (une par feuille), script pour le
      facilitateur, consignes et feuille de notes pour les observateurs
- [ ] Désigner une personne responsable de la salle d'observation
- [ ] Préparer contreparties, collations, matériel ; vérifier les réservations
- [ ] Prévoir quelqu'un pour accueillir les participants

### Le jour J, avant la première séance
- [ ] Commander le déjeuner ; déposer les documents dans la salle d'observation
- [ ] Vérifier que le prototype / site fonctionne
- [ ] Tester enregistrement et partage d'écran **de bout en bout**
- [ ] Couper notifications, messageries, alertes ; préparer les favoris utiles
- [ ] Avoir sous la main les numéros des participants et du support technique

### Avant chaque séance
- [ ] Relancer le partage d'écran ; réinitialiser les données de test
- [ ] Effacer l'historique et les champs pré-remplis du navigateur
- [ ] Ouvrir une page neutre (pas la page testée)
- [ ] Lancer l'enregistrement dès l'accord signé ou recueilli

### Après chaque séance
- [ ] Arrêter et sauvegarder l'enregistrement
- [ ] Noter à chaud les 3 problèmes les plus marquants
- [ ] Remettre la contrepartie ; remercier

---

## 6. Le débrief du déjeuner

But : repartir avec **une courte liste de corrections** décidées ensemble.

1. **Tour de table** : chaque observateur cite les **trois** problèmes les plus
   graves qu'il a vus (pas plus — cela force à hiérarchiser).
2. **Fusionner** les listes, puis **choisir les 10 plus importants** environ.
3. **Trier par gravité** et, pour chacun, décider : on corrige d'ici le prochain
   test, on approfondit, ou on laisse.
4. Ne parler de solutions qu'**après** avoir trié les problèmes.

Règles d'arbitrage :
- **Corriger d'abord les problèmes les plus graves**, puis les gains rapides
  (gros effet, petit effort). Les problèmes graves sont souvent évidents :
  on n'a pas besoin de statistiques pour voir trois personnes buter au même endroit.
- **Ajuster plutôt que refondre** : la plus petite modification qui lève
  l'obstacle (un libellé, un emplacement, une hiérarchie visuelle) est souvent la
  meilleure. Une refonte totale réintroduit de nouveaux problèmes.
- **Retirer plutôt qu'ajouter** : le réflexe d'ajouter une explication, une
  bulle d'aide ou un bandeau aggrave souvent le bruit. Se demander d'abord ce
  qu'on peut supprimer ou simplifier.
- **Ignorer les fausses pistes rattrapées** : si quelqu'un part dans la mauvaise
  direction puis se corrige seul et vite, ce n'est généralement pas prioritaire.
- **Se méfier des demandes de nouvelles fonctions** formulées pendant le test :
  les noter, mais ne pas les traiter comme des problèmes observés.
- **Ne pas casser ce qui marche** : vérifier que la correction ne dégrade pas un
  parcours qui fonctionnait.
- Retester au tour suivant ce qu'on a corrigé.

---

## 7. Problèmes typiques à guetter

### Page d'accueil — « est-ce qu'il a compris ? »
- Le participant ne sait pas dire **ce qu'est le site**, à qui il s'adresse,
  ni ce qu'on peut y faire après quelques secondes.
- Slogan ou accroche vague, interchangeable avec un concurrent.
- Pas de point de départ évident (recherche, rubriques, contenus phares).
- Trop de blocs promotionnels qui se disputent l'attention.

### Navigation — « où suis-je ? »
Faire le **test du coffre de voiture** : sur une page interne prise au hasard,
le participant (ou l'observateur) doit pouvoir dire vite : de quel site il
s'agit, quelle est cette page, quelles sont les grandes rubriques, quelles
options s'offrent à ce niveau, où il se trouve dans l'ensemble, et comment
lancer une recherche. Chaque réponse hésitante est un problème.
- Indicateur « vous êtes ici » absent ou trop discret.
- Rubriques profondes moins soignées que le haut de l'arborescence.

### Noms de liens et libellés
- Le participant ne trouve pas **les mots qu'il s'attendait à voir**
  (jargon interne, noms de marque, termes « créatifs »).
- Le **titre de la page d'arrivée ne correspond pas** au lien cliqué.
- Les boutons ne disent pas ce qu'ils font.

### Survol de la page
- Le participant lit en diagonale et **rate l'élément important** : hiérarchie
  visuelle faible, éléments cliquables peu évidents, zones mal délimitées.
- Page trop chargée : texte d'introduction inutile, instructions que personne ne lit.
- Conventions non respectées (logo, panier, recherche à un endroit inattendu).

### Recherche et formulaires
- Champ de recherche peu visible ou sans bouton clair.
- Formats de saisie imposés sans raison, informations demandées inutilement.
- Messages d'erreur qui n'aident pas à corriger.

### Mobile (pratiques courantes, hors édition Krug citée)
- Zones tactiles trop petites ou trop proches.
- Menu masqué que le participant ne découvre pas.
- Contenu clé repoussé loin sous la ligne de flottaison.
- Champs de formulaire pénibles à remplir (clavier inadapté, pas d'auto-remplissage).
- Tester sur l'appareil du participant quand c'est possible, sinon filmer l'écran
  et les mains.

### Accessibilité (repérage rapide)
- Corriger d'abord ce qui gêne tout le monde : c'est aussi ce qui gêne le plus
  les personnes en situation de handicap.
- Vérifier : textes alternatifs, libellés de champs, navigation au clavier,
  lien d'évitement, taille de texte ajustable. Pour un audit complet, renvoyer
  vers un skill d'accessibilité dédié (RGAA).

---

## 8. Pour faire adhérer l'équipe

- Inviter la direction à **une** séance en direct : c'est souvent le déclic.
- Garder le rythme : même date chaque mois, même format, même lieu.
- Partager après chaque matinée la liste courte des décisions et, le mois suivant,
  ce qui a été corrigé.
