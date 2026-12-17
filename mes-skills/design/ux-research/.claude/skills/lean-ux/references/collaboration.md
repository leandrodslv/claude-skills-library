# Collaboration, rituels agiles et recherche continue

Synthèse reformulée à partir de *Lean UX* (Jeff Gothelf, Josh Seiden). Le designer y garde la
responsabilité de la qualité du design, mais ajoute un rôle de facilitateur : c'est l'équipe qui
possède la solution.

---

## 1. Design studio

Atelier de conception à plusieurs disciplines, hérité de la charrette d'architecture. Il fait
émerger beaucoup de pistes puis force l'équipe à converger.

**Cadre** : 5 à 8 personnes par groupe (au-delà, plusieurs groupes en parallèle qui comparent à la
fin) ; prévoir environ 3 heures ; des murs pour afficher.
**Matériel** : feutres, crayons, surligneurs, feuilles A3 pliées en 6 cases (« six-up »), grandes
feuilles autocollantes, gommettes de vote. À distance : un tableau blanc partagé et des photos des
croquis.

| Temps | Étape | Consigne |
|---|---|---|
| 15-45 min | Problème et contraintes | Rappeler problem statement, proto-personas, hypothèses, contraintes |
| 5 min (option) | Amorce | Écrire en tête de chaque case un couple « persona + difficulté » |
| 5-10 min | Divergence individuelle | 6 croquis rapides, en dessins (écrans, flux, schémas), pas en phrases |
| 3 min / pers. | Présentation et critique | Dire pour qui et pour quelle difficulté, puis questions de clarification |
| 10 min | Binômes | Fusionner le meilleur, **trancher et préciser** (pas de compromis flou), une seule feuille |
| — | Deuxième critique | Même règle |
| ~45 min | Convergence en équipe | Un parcours commun sur grande feuille ; « parking » pour les bonnes idées écartées |
| fin | Suite | Décider qui fait quoi (MVP, expérience, story), photographier et archiver, une personne responsable des archives |

**Règles de critique** : poser des questions plutôt que donner des avis (« comment cette idée
aide-t-elle ce persona ? », « je ne comprends pas cette partie, tu peux détailler ? ») ; chacun
présente et reçoit des retours ; rappeler que savoir dessiner un rond, un carré et un triangle
suffit pour esquisser n'importe quelle interface.

Variantes : séance informelle à deux au tableau blanc (designer + développeur, on se passe le
feutre) ; design sprint de quelques jours pour un sujet neuf et large, à garder petit (une dizaine
de personnes) et dont le vrai livrable est un **backlog d'hypothèses**, pas seulement un
prototype. Pour construire le board FigJam : skill `atelier-ideation-figma` (familles Sketching :
6-to-1, Crazy 8, Storyboard).

**Après coup** : garder des moments de réflexion individuelle pour les designers. Une équipe qui
critique tout en permanence finit par produire du design par comité : alterner croquis partagés
et temps seul, puis revenir vite devant l'équipe.

---

## 2. Petit style guide ou design system

Intérêt : la structure se règle au tableau, pendant que la couleur, la typo, l'espacement et les
composants vivent dans un référentiel. L'équipe prototype plus vite, le produit reste cohérent.

**Contenu minimal**
- Éléments d'interaction (champs, boutons, listes, menus, messages) avec pour chacun : **à quoi il
  ressemble** (tailles, états), **où il se place** habituellement, **quand l'utiliser** plutôt
  qu'un autre.
- Éléments visuels : palette (valeurs, couleurs par état), typographie, grille, logo, en-têtes,
  pieds de page.
- Règles de rédaction : ton, mots à employer ou à éviter, libellés de boutons, navigation
  (précédent/suivant, plus/moins).

**Pour qu'il serve vraiment**
- Conçu avec ses utilisateurs (designers, développeurs, QA).
- Un responsable désigné (rôle tournant tous les trimestres si c'est lourd).
- Actionnable : composants téléchargeables en code et en fichier de design, pas un musée.
- Facile à trouver, à chercher, à utiliser ; mis à jour en continu.
- Faute de moyens : un wiki avec historique et commentaires fait déjà l'affaire.

Pour la construction dans Figma : skills `figma:figma-generate-library` ou `design:design-system`
s'ils sont disponibles.

---

## 3. Intégrer Lean UX au sprint

**Accord de travail d'équipe** (à revoir à chaque rétrospective) : méthode et durée des
itérations, rituels et horaires, outils, heures de présence et fuseaux, quand une story est prête
pour le design et quand un design est prêt pour les stories, pratiques de dev, limites de travail
en cours, rythme de mise en production.

**Rituels**
- **Thème** : une hypothèse risquée sert de fil conducteur à plusieurs sprints.
- **Ouverture du thème** : design studio ou design sprint, de l'après-midi à la semaine selon la
  taille.
- **Planification d'itération** juste après : on écrit les user stories ensemble à partir des
  croquis et post-it de l'atelier.
- **Experiment stories** dans le même backlog que les user stories (gabarit dans `templates.md`
  § 7) : la discovery devient visible et doit être priorisée contre la livraison. Résultats
  restitués à l'équipe dès la fin ; changer de cap en cours de sprint si nécessaire.
- **Rendez-vous utilisateurs chaque semaine** : l'équipe n'est jamais à plus de quelques jours
  d'un retour terrain. Idées brutes : on teste la valeur ; ensuite, avec plus de fidélité,
  l'utilisabilité.
- **Tout le monde participe** (stand-up, planification, rétro, ateliers), designers compris :
  sinon une story très « design » arrive en tête du sprint sans que personne ait prévu le temps de
  la concevoir.
- **Rétrospective** : l'outil le plus efficace pour améliorer la collaboration.

**Modèles et pièges**
- *Sprints décalés* (design un sprint en avance) : acceptable en transition ou quand on ne peut pas
  livrer souvent, mais risque de mini-cascade avec passations et documentation.
- *Double piste* (backlog de discovery + backlog de delivery) : cible souhaitable, à condition de
  ne pas réserver la discovery au designer et au PM ; faire remonter les données des
  fonctionnalités livrées vers la discovery ; demander l'aide d'un chercheur pour choisir les
  méthodes.
- *Agile-fall* : une phase de conception complète puis découpage en stories ; c'est l'ancien « tout
  concevoir d'abord » sous un autre nom. Remède : parler résultats plutôt que périmètre figé.
- **Dette UX** : une catégorie de stories dans le backlog, traitée comme la dette technique. Pour
  un parcours qui traverse plusieurs équipes : carte du parcours actuel et carte du parcours
  idéal côte à côte au mur, puis stories de dette UX réparties entre les équipes concernées.

**Communiquer vers l'extérieur**
- Une **feuille de route par problèmes** plutôt que par fonctionnalités.
- Informer de façon proactive : où en est-on, ce qu'on a essayé et appris, ce qu'on essaie
  ensuite, les risques vus ; parler de tendance vers le résultat, pas de liste de fonctions.
- Prévenir tôt les équipes touchées (support, marketing, ventes, opérations), leur laisser le temps
  d'adapter leurs scripts ; prévenir les clients des changements importants.
- Plusieurs équipes sur un même sujet : un résultat commun, des indicateurs avancés répartis entre
  équipes, un espace partagé pour les apprentissages.
- Environnement réglementé : inclure risque et conformité dès le début ; commencer par la
  conversation et finir par la documentation obligatoire.
- Prestataires ou agences : préférer des contrats en régie ou orientés résultats à des contrats au
  livrable ; un accord de travail commun entre toutes les parties.

---

## 4. Recherche continue et légère

**Recherche collaborative en binômes mixtes** (sur le terrain ou à distance)
1. Ensemble : revoir questions, hypothèses et MVP ; décider quoi apprendre et qui rencontrer.
2. Un guide d'entretien court tenant sur une fiche, en entonnoir : vérifier que la personne fait
   partie de la cible → confirmer le problème → montrer le prototype **en dernier**.
3. Binômes de disciplines différentes ; l'un mène, l'autre note, on inverse pour les relances.
4. Demander en fin d'entretien d'autres personnes à rencontrer.
5. Un chercheur dans l'équipe guide et forme, il ne fait pas tout seul.

**Rythme hebdomadaire « trois personnes avant midi, une fois par semaine »**

| Jour | Activité |
|---|---|
| Lundi | Choisir ce qu'on teste, lancer le recrutement (à confier si possible) |
| Mardi | Préparer l'artefact jusqu'à pouvoir raconter au moins une histoire complète |
| Mercredi | Finaliser, écrire le script, confirmer les rendez-vous |
| Jeudi | Tester le matin (une heure maximum par personne), toute l'équipe observe à distance, débrief immédiat |
| Vendredi | Décider : hypothèses validées ou non, prochaines étapes |

Pas besoin de laboratoire : un endroit calme, un ordinateur, une webcam et un outil de visio pour
les observateurs.

**Synthèse en équipe, le jour même** : chacun lit ses notes, on les transcrit en post-it, on
regroupe par thèmes, on décide. Face aux contradictions : chercher les motifs, garer les cas
isolés, recouper avec d'autres sources. Poser à chaque séance quelques **questions fixes** (les
« signes vitaux » du domaine) pour voir les tendances émerger sur des mois.

**Signaux qui arrivent déjà dans l'organisation**
- **Support client** : demander ce qu'ils entendent, un point mensuel sur les 10 plaintes
  principales (et vérifier qu'elles reculent après une amélioration), les inviter aux ateliers.
- **Formulaires de retour, forums, communautés** : compter les messages par zone du produit,
  recruter des profils rares.
- **Recherche interne au site** : ce que les gens cherchent et ne trouvent pas.
- **Analytics et entonnoirs** : où les gens abandonnent ; intégrer la mesure dès le premier jour.
- **A/B tests** : petit changement, population suffisante ; le groupe qui n'a pas adhéré est un
  bon vivier d'entretiens.

Skills liés : `uxr-preparation` ou `ux-research` (guide d'entretien), `uxr-synthese` (synthèse),
`uxr-recherche-secondaire` (recherche documentaire avant le terrain).
