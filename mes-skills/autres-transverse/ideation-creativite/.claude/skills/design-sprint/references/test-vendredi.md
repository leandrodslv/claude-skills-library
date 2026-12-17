# Le test du vendredi

Recruter 5 testeurs, mener 5 entretiens individuels en 5 actes, observer en équipe, trier les patterns et décider. Pour un guide d'entretien exploratoire plus complet, voir `uxr-preparation` ; pour une synthèse approfondie, `uxr-synthese` ; pour un protocole d'utilisabilité hors sprint, `test-utilisateur`.

## Pourquoi cinq personnes

Sur une même cible bien définie, la grande majorité des problèmes apparaissent dès les cinq premiers entretiens ; au-delà, on retrouve surtout les mêmes. Cinq entretiens d'une heure tiennent aussi dans une seule journée, ce qui permet à toute l'équipe d'observer et de conclure le soir même. Règles qui en découlent :
- prévoir 5 personnes (si une ne vient pas, 4 peuvent suffire, mais ne jamais en planifier moins de 5) ;
- les faire passer le même jour, avec le même script ;
- une réaction forte partagée par 2 ou 3 personnes sur 5 compte déjà.

Le test du vendredi n'est pas un groupe de discussion : les entretiens sont individuels, on observe des comportements, on n'agrège pas des opinions.

---

## 1. Recrutement (lundi à jeudi)

### Qui
- Des personnes qui correspondent exactement à la cible entourée lundi. Ni amis, ni famille, ni collègues : ils en savent trop et veulent faire plaisir.
- Les passants recrutés au hasard ne conviennent que si la cible est vraiment « tout le monde », et il faut quand même les filtrer.

### Deux canaux
1. **Grand public** : une annonce volontairement vague (sans dire ce qu'on teste ni qui on cherche) sur un site de petites annonces, un réseau social ou un panel, qui renvoie vers un questionnaire de sélection (screener). Une compensation attire des candidats (bon d'achat ou équivalent, montant adapté au temps demandé et au profil).
2. **Profils rares ou clients existants** : réseau de l'entreprise, équipes commerciales et support, listes clients, associations professionnelles, communautés, écoles. Les profils dits introuvables le sont rarement pour une entreprise de ce secteur.

### Calendrier du responsable du recrutement
| Jour | Tâche |
|---|---|
| Lundi ou mardi | Critères, annonce, screener en ligne, diffusion |
| Mardi et mercredi | Tri des réponses, présélection de 7 ou 8 candidats |
| Mercredi après-midi | Appels, attribution des 5 créneaux, 1 ou 2 remplaçants |
| Jeudi | Rappel par téléphone ou message, envoi de l'adresse ou du lien, préparation des compensations et formulaires |

### Gabarit d'annonce (à adapter)
> **Participez à un entretien de 60 minutes, [ville ou en ligne], le [date]**
> Nous menons une étude sur des services du quotidien. Les personnes retenues recevront [compensation]. Pour vous porter candidat, répondez à ce court questionnaire : [lien].

### Construire le screener
1. Lister les critères à inclure et à exclure (par exemple exclure les personnes qui travaillent dans le secteur ou en études de marché).
2. Traduire chaque critère en question **dont la bonne réponse ne se devine pas** : questions de fréquence, listes à cocher qui mêlent le sujet à d'autres thèmes, choix d'intervalles.
3. Terminer par la disponibilité aux créneaux, et le consentement à être filmé.
4. Outil : n'importe quel formulaire qui exporte vers un tableur pour trier.

### Exemple de screener (cible fictive : personnes qui cuisinent souvent et achètent des produits en ligne)
1. Au cours d'une semaine habituelle, combien de repas préparez-vous vous-même ? (0 · 1 à 3 · 4 à 7 · plus de 7) → garder 4 et plus.
2. Parmi ces achats, lesquels avez-vous faits en ligne au cours des 3 derniers mois ? (vêtements · livres · produits alimentaires · électroménager · billets de transport · aucun) → garder « produits alimentaires ».
3. Quels sujets suivez-vous régulièrement dans des médias, blogs ou comptes ? (sport · cuisine · actualité · jardinage · voyages · automobile · enfants) → bonus « cuisine », sans éliminer.
4. Dans quel secteur travaillez-vous ? (liste) → exclure distribution alimentaire, études de marché, conception de produits numériques.
5. Quel âge avez-vous ? (intervalles) → équilibrer.
6. Lesquels de ces créneaux le [date] vous conviennent ? (9 h · 10 h 30 · 12 h 30 · 14 h · 15 h 30)
7. Acceptez-vous que l'entretien soit filmé pour l'équipe projet, sans diffusion extérieure ? (oui · non) → exclure non.

---

## 2. Installation (vendredi 8 h 30)

- **Deux pièces** : une petite salle d'entretien propre et confortable ; la salle du sprint pour l'observation.
- **Matériel** : ordinateur avec webcam (et caméra document pour un mobile ou un objet), micro, logiciel de visio en **sens unique** (l'équipe voit et entend, le testeur n'entend pas l'équipe). Tester son et image avant 9 h.
- **Documents** : formulaire d'une page (consentement à l'enregistrement, confidentialité), compensations, script imprimé, de l'eau.
- **Au tableau de la salle du sprint** : la grille d'observation (section 4).
- **Entretiens à distance** : possibles mais plus exigeants ; envoyer au testeur un mode d'emploi de connexion, prévoir 10 minutes de marge technique, s'entraîner la veille.

---

## 3. Script d'entretien en 5 actes (environ 60 minutes)

L'intervieweur est assis à côté du testeur, sans l'envahir. Il ne prend pas de notes (l'équipe s'en charge) et reste neutre : des « mmm », des hochements de tête, jamais de félicitations ni de déception. Le prototype à lui seul occupe environ 15 minutes.

### Acte 1 : accueil (5 min)
Objectif : mettre à l'aise et poser le contrat de franchise.
> « Bonjour, merci d'être venu. On travaille sur un projet et votre regard nous aide beaucoup. Ce n'est pas un examen : c'est nous qui testons nos idées, pas vous. Si quelque chose vous semble confus, c'est une information précieuse pour nous, pas une erreur de votre part. Je vais d'abord vous poser quelques questions sur vous, puis je vous montrerai ce sur quoi on travaille. Avant de commencer, avez-vous des questions ? »

Faire signer le formulaire et confirmer l'accord pour filmer.

### Acte 2 : questions de contexte (10 min)
Objectif : créer le lien et comprendre la place du sujet dans la vie de la personne. Commencer large, resserrer progressivement.
- « Parlez-moi de votre activité au quotidien. »
- « Que faites-vous quand vous avez du temps libre ? »
- « Comment vous y prenez-vous aujourd'hui pour [tâche liée au sprint] ? »
- « Quand l'avez-vous fait la dernière fois ? Racontez-moi. »
- « Qu'avez-vous déjà utilisé pour ça ? Qu'est-ce qui vous a plu ou agacé ? Avez-vous payé ? Pourquoi ? »

### Acte 3 : présentation du prototype (2 min)
Objectif : demander la permission, prévenir des imperfections, lancer la pensée à voix haute.
> « Je vous propose de découvrir notre maquette, d'accord ? C'est une version de travail : quelques boutons mènent nulle part, je vous préviendrai le cas échéant. Ce n'est pas mon travail que vous allez voir, alors soyez aussi franc que possible, les critiques nous servent plus que les compliments. Pendant que vous l'utilisez, pensez à voix haute : dites ce que vous cherchez, ce que vous comprenez, ce qui vous surprend, ce qui vous plaît. »

(Se présenter comme extérieur à la conception libère la parole ; on le dit même si l'intervieweur a mis la main au prototype.)

### Acte 4 : tâches et relances (25 à 30 min)
Objectif : observer la personne se débrouiller seule, comme dans la vraie vie.
- Donner des tâches ouvertes, comme des indices de chasse au trésor, ancrées dans la scène d'ouverture :
  > « Imaginez que vous tombez sur ce service en cherchant [besoin]. Comment décideriez-vous s'il vous intéresse ? »
- Pas d'instructions pas à pas (« cliquez ici, remplissez votre nom ») : elles ne révèlent rien.
- Relances pendant la tâche :
  - « Qu'est-ce que vous regardez en ce moment ? »
  - « Comment comprenez-vous cet élément ? »
  - « Qu'est-ce que vous vous attendez à trouver derrière ? »
  - « Quelle serait votre prochaine action, et pour quelle raison ? »
  - « Comment réagissez-vous à ce que vous voyez là ? »
- Techniques :
  - **Questions ouvertes** (qui, quoi, où, quand, comment, pourquoi) ; jamais de questions à choix multiples ni de questions fermées, qui orientent la réponse.
  - **Questions laissées en suspens** : commencer « Et là, qu'est-ce qui… » et laisser la voix s'éteindre ; la personne complète avec ce qui la préoccupe vraiment.
  - **Silence** : ne pas combler les blancs, attendre.
  - **Curiosité** : s'intéresser sincèrement aux détails surprenants, demander « pourquoi » sans conclure trop vite, posture ouverte (sourire, buste penché, bras décroisés).
  - Si le testeur bloque sur une impasse du prototype : « Cette partie n'est pas encore prête, que vous attendiez-vous à trouver ? »

### Acte 5 : débriefing (5 à 8 min)
Objectif : laisser la personne résumer ses impressions.
- « Si vous deviez le comparer à votre façon de faire actuelle, que diriez-vous ? »
- « Quel moment vous a convaincu, et lequel vous a refroidi ? »
- « En une phrase, comment l'expliqueriez-vous à quelqu'un de votre entourage ? »
- « Si vous pouviez changer trois choses sans aucune contrainte, lesquelles ? » (aide la personne à formuler ses réactions ; l'interprétation reste à l'équipe)
- En rumble (plusieurs prototypes) : revenir sur chacun (« vous vous souvenez de [nom 1] et de [nom 2] ? »), puis « lequel fonctionnait le mieux pour vous et pourquoi ? », « garderiez-vous des éléments de l'un et de l'autre ? ».

Remercier, remettre la compensation, raccompagner.

### Aide-mémoire de l'intervieweur (à imprimer)
- [ ] Au moins cinq questions en qui, quoi, où, quand, comment, pourquoi préparées.
- [ ] Tâches formulées en situation, sans vocabulaire de l'interface.
- [ ] Ordre des prototypes alterné d'un testeur à l'autre en cas de rumble.
- [ ] Pas de « vous aimez ? », pas de « plutôt A ou B ? ».
- [ ] Neutralité : ni bravo ni soupir.

---

## 4. Grille d'observation (salle du sprint)

### Mise en place
- Un grand tableau quadrillé : **5 colonnes** (une par testeur) et **une ligne par question du sprint, par prototype ou par section du prototype** (suivre le storyboard).
- Chaque observateur a des post-it et trois marqueurs : **vert** = positif, **rouge** = négatif, **noir** = neutre. À défaut, un « + » ou un « − » entouré en haut à gauche, rien pour neutre.
- Que noter : citations exactes entre guillemets, actions observées, hésitations, interprétations (préfixées « je pense que »). Une observation par post-it.
- Silence et respect : pas de commentaires à voix haute, pas de solution à chaud. Si un testeur peine, c'est le prototype qui est en cause.

### Gabarit
| | Testeur 1 | Testeur 2 | Testeur 3 | Testeur 4 | Testeur 5 |
|---|---|---|---|---|---|
| Scène d'ouverture / première impression | | | | | |
| Question du sprint 1 : [ … ] | | | | | |
| Question du sprint 2 : [ … ] | | | | | |
| Section [ … ] du prototype | | | | | |
| Prototype B (si rumble) | | | | | |
| Divers | | | | | |

Après chaque entretien : coller les post-it dans la bonne case, sans affiner, deux minutes d'échange sans conclure, puis pause.

---

## 5. Tri des patterns (vers 16 h 30)

1. **Lecture silencieuse (5 min)** : chacun lit toute la grille et note sur une feuille les patterns qu'il voit : une réaction partagée par au moins 3 testeurs, ou par 2 testeurs avec une intensité forte.
2. **Mise en commun** : chacun lit ses patterns à voix haute ; le facilitateur les liste sur un autre tableau, chacun marqué positif, négatif ou neutre, avec le compte (« 4/5 »).
3. **Retour aux questions du sprint** : pour chaque question, réponse argumentée par les patterns : oui, non, partiellement, ou « on ne sait pas encore ».
4. **Retour à l'objectif à long terme** : sommes-nous plus près ou plus loin ?
5. **Décision** : courte discussion, puis le Décideur tranche et on l'écrit.

### Gabarit de synthèse
```
SPRINT : [défi]           DATE : [ ]          DÉCIDEUR : [rôle]
Objectif à long terme : [ ]

PATTERNS
+ [pattern positif] (x/5)
- [pattern négatif] (x/5)
= [pattern neutre ou surprise] (x/5)

QUESTIONS DU SPRINT
Q1 [ ] -> [oui / non / partiel / inconnu], parce que [patterns]
Q2 [ ] -> [ ]

VERDICT PAR PROTOTYPE
[nom] : succès net / succès partiel / échec instructif

DÉCISION
Prochaine étape : [ ]   Responsable : [ ]   Échéance : [ ]
Idées du parking à reprendre : [ ]
```

### Lire les résultats
- **Succès net** : construire, en corrigeant les irritants relevés.
- **Succès partiel** : le cas le plus fréquent ; garder ce qui marche et organiser un sprint de suivi, plus court, sur les points faibles.
- **Échec instructif** : une bonne nouvelle déguisée ; on vient d'économiser des mois sur une mauvaise piste.
- **Rumble** : combiner les meilleurs éléments des prototypes concurrents.
- Après un succès sur 5 personnes, on peut confirmer à plus grande échelle (version pilote auprès d'un échantillon d'utilisateurs, mesure quantitative) : petit échantillon d'abord pour comprendre le pourquoi, grand échantillon ensuite pour mesurer.
