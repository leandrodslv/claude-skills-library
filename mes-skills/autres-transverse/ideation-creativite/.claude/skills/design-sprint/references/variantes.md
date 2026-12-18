# Variantes du sprint

Le format de référence reste le sprint de 5 jours consécutifs, en présentiel, avec une équipe de 7 personnes au plus. Pour un premier sprint, recommande toujours ce format. Les variantes ci-dessous sont des **adaptations** : le livre source en évoque le principe (sprint de 4 jours pour une équipe rodée, sprint de suivi plus court, cours étalés, participation à distance limitée) mais les plannings détaillés sont les nôtres.

Ce qui ne se négocie dans aucune variante :
- un Décideur qui tranche ;
- un travail individuel avant la mise en commun ;
- un prototype réaliste ;
- un test avec 5 personnes de la cible, regroupé sur une journée ou une demi-journée ;
- une journée entière (ou équivalent) pour le prototype et une pour le test : ce sont les deux étapes qui ne se compressent pas.

Ce qu'on déconseille : les sprints de 1 à 3 jours. Soit on saute le prototype ou le test, soit les journées deviennent épuisantes.

---

## 1. Sprint de 4 jours (équipe qui a déjà fait un sprint)

Principe : on compresse lundi, mardi et mercredi en deux jours ; jeudi et vendredi restent intacts. Les experts sont interrogés avant le sprint, et le storyboard est préparé en partie par le facilitateur et le Décideur.

| Jour | Matin (10 h à 13 h) | Après-midi (14 h à 17 h) |
|---|---|---|
| **Avant** (semaine précédente) | Interviews d'experts enregistrées ou résumées ; quelques démos éclair collectées par chacun | Recrutement des testeurs lancé |
| **Jour 1** | Objectif, questions du sprint, carte (60 min), restitution des experts avec notes CPN, tri et vote, choix de la cible | Démos éclair courtes (2 min), croquis en 4 étapes |
| **Jour 2** | Musée, carte thermique, critique rapide, vote d'opinion, super-vote, rumble ou tout-en-un | Storyboard (8 à 12 cases, 2 h maximum) |
| **Jour 3** | Prototype | Prototype, test à blanc vers 15 h |
| **Jour 4** | 5 entretiens (9 h à 16 h 30) | Tri des patterns, décision |

Points de vigilance : le jour 1 est très dense, le facilitateur doit couper vite ; prévoir une soirée de digestion entre croquis et décision ; storyboard plus court, donc prototype plus ciblé.

### Sprint de suivi (après un premier sprint sur le même sujet)
On repart de la carte, de l'objectif et des résultats du vendredi précédent. Le lundi se réduit à une mise à jour d'une heure ; le reste peut tenir en 3 ou 4 jours. Inchangés : un prototype réaliste et 5 testeurs.

---

## 2. Sprint à distance

Le livre reconnaît que les activités sur papier et tableau blanc passent mal à distance. Un tableau blanc numérique partagé (FigJam, Miro…) et quelques règles compensent en bonne partie.

### Adaptations
- **Horaires** : journées plus courtes en visio, par exemple 4 h 30 à 5 h effectives réparties en blocs de 60 à 75 minutes, pauses de 10 minutes caméras coupées. Si besoin, étaler sur 5 jours plus courts plutôt que 4 longs.
- **Règle des écrans** : la visio et le tableau seulement ; notifications coupées ; caméra allumée pendant les exercices collectifs.
- **Fuseaux** : choisir une plage commune ; les experts peuvent intervenir en visio sans difficulté.
- **Travail individuel** : chacun produit dans sa zone nominative du tableau ou sur papier, puis dépose une photo. Pour les croquis, le papier reste souvent plus rapide ; demander une photo nette prise à la verticale.
- **Anonymat** : le facilitateur collecte les photos des croquis par message privé et les place lui-même dans le musée, sans nom.
- **Votes** : gommettes à glisser (une couleur par personne pour le vote d'opinion, une couleur réservée au Décideur pour le super-vote), ou fonction de vote native de l'outil. Carte thermique avec gommettes illimitées.
- **Minuteur** : celui de l'outil, visible par tous.
- **Mode présentateur** : le facilitateur emmène tout le monde au bon endroit du tableau à chaque exercice.
- **Prototype** : rien ne change ; partager un lien de prototype cliquable.
- **Vendredi** : entretiens en visio ; envoyer la veille au testeur un mode d'emploi de connexion, prévoir 10 minutes de marge, demander le partage d'écran. L'équipe observe dans un second appel ou via une diffusion en sens unique, et prend ses notes directement dans la grille du tableau (stickies verts, rouges, gris).
- **Énergie** : un petit rituel d'ouverture de 5 minutes chaque matin, et un récapitulatif visuel de la veille en haut du tableau.

### Tableau FigJam du sprint

À construire avec le script `buildWorkshop(SPEC)` de l'Annexe B du skill `atelier-ideation-figma`, en suivant ses étapes 2 à 4 (préparation du fichier et de la session, construction, vérification par capture). Une ligne de sections par jour ; les consignes sont du texte, pas des stickies ; une couleur de section différente par ligne.

| Ligne | Sections (de gauche à droite) | Paramètres utiles |
|---|---|---|
| 0. Mode d'emploi | Défi et Décideur (`lead` = le défi) · Règles du sprint · Planning de la semaine | `body` avec horaires, règle des écrans, rôles |
| 1. Lundi | Objectif à long terme (`lead`) · Questions du sprint · Carte (zone large) · Notes CPN par personne · Tri des CPN · Vote CPN · Cible | `reserve` pour la carte et le tri ; `dots` : 2 par personne, 4 pour le Décideur |
| 2. Mardi | Démos éclair · Une section par participant avec 4 zones : notes, idées, Crazy 8s, croquis de solution | `slots` : 8 cadres en 4×2 pour le Crazy 8s, 3 cadres pour le croquis de solution |
| 3. Mercredi | Musée (le facilitateur y place les croquis anonymes) · Carte thermique · Vote d'opinion · Super-vote · Gagnants / plus tard peut-être · Storyboard | `dots` : 1 grande gommette par personne, 3 pour chaque Décideur ; `slots` : 15 cadres en 5×3 pour le storyboard |
| 4. Jeudi | Rôles et découpage du storyboard · Liens du prototype · Liste de corrections du test à blanc | `table` : scène, responsable, état |
| 5. Vendredi | Grille d'observation · Patterns · Réponses aux questions · Décision | `table` : 5 colonnes testeurs × lignes questions ou sections ; `reserve` pour les patterns |

Exemple de sections pour la ligne du mercredi (à intégrer dans le SPEC) :
```js
[
  { color: 'blue', heading: 'Musée', subheading: '10 min', body: 'Le facilitateur colle ici les croquis anonymes, dans l\'ordre de l\'histoire.', reserve: { cols: 8, rows: 2 } },
  { color: 'yellow', heading: 'Carte thermique', subheading: '15 min, en silence', body: 'Glisse autant de petites gommettes que tu veux sur les idées qui te plaisent.\nUne question ? Un sticky gris sous le croquis.' },
  { color: 'teal', heading: 'Vote d\'opinion', subheading: '10 min + 1 min par personne', body: 'Une grande gommette sur le croquis ou l\'idée que tu veux tester. Ce vote conseille le Décideur.', dots: [ /* une entrée par participant, count: 1 */ ] },
  { color: 'red', heading: 'Super-vote', subheading: 'Décideur', body: 'Trois gommettes. Ce qui est choisi ici sera prototypé.', dots: [{ count: 3, color: 'red', size: 64, label: 'Décideur' }] },
  { color: 'gray', heading: 'Storyboard', subheading: 'Après-midi', slots: { count: 15, cols: 5, label: 'Case' } },
]
```

Si le MCP Figma n'est pas disponible, livre ce tableau sous forme de liste pour qu'il soit monté à la main.

---

## 3. Sprint en classe

Contrainte principale : on dispose rarement de 5 jours consécutifs avec un même groupe.

### Option A : semaine bloquée (idéale)
Une semaine banalisée dans le calendrier, éventuellement en fin de période. Le déroulé standard s'applique ; prévoir une salle où l'on peut afficher aux murs (une salle en travaux ou une salle de projet vaut mieux qu'un amphithéâtre).

### Option B : sprint étalé sur des séances
Chaque séance couvre une journée de sprint, en 3 h à 6 h selon le créneau. La continuité se perd entre les séances : il faut la reconstruire.

| Séance | Contenu | Travail entre deux séances |
|---|---|---|
| 1 | Lundi : objectif, questions, carte ; « experts » = enseignant, intervenant extérieur, ou résumé de recherche fourni ; CPN, vote, cible | Chaque groupe photographie ses tableaux ; chacun prépare 1 démo éclair |
| 2 | Mardi : démos, croquis en 4 étapes | Recrutement de 5 testeurs hors de la classe, avec un mini-screener |
| 3 | Mercredi : décision et storyboard | Répartition des rôles de prototypage |
| 4 | Jeudi : prototype et test à blanc | Confirmation des testeurs |
| 5 | Vendredi : tests et synthèse (testeurs à des créneaux de 30 à 40 min si la séance est courte) | Rendu : synthèse et décision argumentée |

Conseils : photographier tous les tableaux à la fin de chaque séance ; conserver les supports physiques (paperboards, tableaux à roulettes) ou un tableau numérique par groupe ; commencer chaque séance par 10 minutes de récapitulatif ; l'enseignant ou un étudiant tient le rôle de Décideur ; en sciences, en langues ou en mathématiques, le « prototype » peut être un jeu, un objet ou une affiche testé par d'autres groupes.

---

## 4. Atelier étudiant (projet court ou hackathon)

Pour des groupes de 4 à 6 étudiants sur un projet de design, d'école d'ingénieurs ou de commerce.

### Format 2 jours + 1 jour de test (adaptation)
| Bloc | Contenu |
|---|---|
| Jour 1 matin | Objectif, questions, carte, interviews flash de 2 ou 3 « experts » (10 min chacun : enseignant, usager, professionnel) |
| Jour 1 après-midi | CPN, vote, cible, démos éclair (2 min), croquis en 4 étapes |
| Jour 2 matin | Décision complète (musée à super-vote), storyboard de 6 à 10 cases |
| Jour 2 après-midi | Prototype (outil simple imposé : Figma, logiciel de présentation, maquette physique) |
| Jour 3 (ou demi-journée) | 5 tests par groupe, grille d'observation, synthèse, pitch des résultats |

Rôles : un Décideur par groupe (tournant si plusieurs sprints dans l'année), un facilitateur par groupe ou un facilitateur pour toute la classe avec minuteur projeté.

Évaluation suggérée : qualité des questions du sprint, clarté de la carte, réalisme du prototype, rigueur du test (bons profils, questions ouvertes), honnêteté de la synthèse (un échec instructif bien analysé vaut un succès).

Pièges propres aux étudiants : tester sur ses camarades de promo, transformer le vendredi en présentation du projet au lieu d'un test, décider « à la majorité » faute de Décideur assumé.

---

## 5. Utiliser des briques du sprint sans faire un sprint

Pour un problème important, rien ne remplace le sprint complet. Mais certaines briques servent au quotidien :
- **Note-et-vote** pour une petite décision en réunion ;
- **Notes CPN** pour reformuler un problème qui bloque ;
- **Croquis en 4 étapes** pour rendre concrète une discussion abstraite ;
- **Minuteur visible et facilitateur qui note au tableau** pour toute réunion ;
- **Entretiens individuels** avec 5 clients, sur un prototype, un produit existant ou un concurrent, à tout moment.

Pour un atelier d'idéation court en FigJam (brainstorming, brainwriting, Crazy 8, 6-to-1), utilise plutôt `atelier-ideation-figma` ; pour une simple génération d'idées, `brainstorming`.
