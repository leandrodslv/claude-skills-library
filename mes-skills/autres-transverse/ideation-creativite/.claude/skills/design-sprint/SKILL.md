---
name: design-sprint
description: "Prépare, anime et exploite un design sprint de 5 jours (méthode Google Ventures) ou une variante courte : sprint de 4 jours, à distance, en classe ou en atelier étudiant. Demande le contexte puis produit un kit d'animation en Markdown : choix du défi, équipe et rôles (Décideur, Facilitateur, experts), logistique et matériel, planning minuté jour par jour, consignes à lire, templates (objectif à long terme, questions du sprint, carte, notes « Comment pourrions-nous »), croquis en 4 étapes avec Crazy 8s, vote et super-vote, storyboard, prototype façade, screener de recrutement, script d'entretien du vendredi, grille d'observation et tri des patterns. Propose de monter le tableau du sprint dans FigJam si le MCP Figma est connecté. Déclencheurs : design sprint, sprint de 5 jours, sprint GV, méthode Google Ventures, livre Sprint, Crazy 8s, super-vote, prototyper et tester en une semaine, animer un sprint, préparer un sprint, sprint à distance."
---

# Design sprint : préparer, animer, exploiter

Ce skill accompagne un facilitateur du premier coup de fil au Décideur jusqu'à la décision du vendredi soir. Il produit un **kit d'animation** prêt à imprimer ou à coller dans un outil de notes, et, si l'équipe travaille à distance et que le MCP Figma est disponible, le **tableau FigJam** du sprint.

Source d'inspiration : *Sprint : résoudre les problèmes et trouver de nouvelles idées en cinq jours*, de Jake Knapp, John Zeratsky et Braden Kowitz (Google Ventures). La méthode est reformulée ici avec nos propres mots ; les variantes 4 jours, à distance et en classe sont des adaptations, signalées comme telles.

## Quand l'utiliser (et quand ne pas l'utiliser)

Un sprint vaut la semaine qu'il coûte quand au moins une de ces conditions est vraie :
- **l'enjeu est lourd** : la suite engage des mois de travail ou un budget important ;
- **le temps presse** : une échéance oblige à trouver une bonne piste vite ;
- **l'équipe est bloquée** : le projet ne démarre pas ou tourne en rond.

Ce n'est pas le bon outil pour une petite amélioration déjà décidée, pour un sujet sans Décideur identifiable, ou quand on cherche seulement à générer des idées en une heure. Dans ce dernier cas, renvoie vers les skills voisins (voir « Briques réutilisables »).

## Workflow

### Étape 1 : poser les questions (toujours, avant de produire)

Utilise AskUserQuestion si disponible, sinon pose les questions en texte, en deux salves au maximum. Ne repose pas une question dont la réponse figure déjà dans la demande.

**Salve 1, le cadre :**
1. *Format* : 5 jours en présentiel (recommandé pour un premier sprint), 4 jours, à distance, ou en classe / atelier étudiant étalé sur plusieurs séances.
2. *Ce dont tu as besoin* : tout le kit, seulement la préparation, un jour précis, seulement le test du vendredi, ou l'exploitation des résultats d'un sprint déjà mené.
3. *Tableau FigJam* : oui (si le MCP Figma est connecté), non, ou plus tard.

**Salve 2, le contexte :**
- Le défi en une ou deux phrases, et pourquoi maintenant.
- Le produit ou service concerné et sa « surface » : écran, document papier, espace physique, service rendu par des personnes, objet.
- Le Décideur : qui il est, s'il sera là toute la semaine ou seulement aux moments clés.
- L'équipe pressentie (rôles, pas besoin de noms), et les experts qu'on pourrait inviter le lundi.
- La cible client et ce qu'on sait déjà d'elle ; la facilité à recruter 5 personnes de ce profil.
- Les dates envisagées, le lieu ou l'outil de visio, les contraintes (jours fériés, salle partagée).

Si l'utilisateur ne sait pas répondre sur le défi, aide-le avec le test des trois conditions ci-dessus et la question : « si dans un an le projet a échoué, quelle en serait la cause la plus probable ? ».

### Étape 2 : vérifier le cadrage et signaler les risques

Avant de produire le kit, contrôle ces points et dis franchement ce qui coince :
- **Décideur absent ou opposé** : c'est le signal d'alerte numéro un. Propose qu'il délègue par écrit son pouvoir de décision à une personne présente, et qu'il vienne au minimum lundi après-midi (choix de la cible), mercredi matin (super-vote) et vendredi (observation).
- **Équipe de plus de 7 personnes** : propose de garder 7 sprinters au maximum et de convertir les autres en experts invités le lundi après-midi.
- **Facilitateur = Décideur** : déconseillé, le facilitateur doit rester neutre sur les choix.
- **Recrutement des testeurs non démarré lundi soir** : risque de vendredi vide ; désigne tout de suite un responsable.
- **Défi trop large** : rappelle qu'on teste une surface (ce que voit le client), pas tout le système, et que le lundi servira à resserrer.

### Étape 3 : produire le kit d'animation

Assemble le kit à partir des fichiers de référence. Lis uniquement ceux dont tu as besoin :

| Besoin | Fichier |
|---|---|
| Planning minuté, consignes à lire, checklists jour par jour, matériel | `references/deroule-jour-par-jour.md` |
| Fiche détaillée d'un exercice (but, durée, consignes, pièges) | `references/exercices.md` |
| Recrutement, screener, script d'entretien en 5 actes, grille d'observation, tri des patterns, décision | `references/test-vendredi.md` |
| Sprint 4 jours, à distance, en classe ou en atelier étudiant | `references/variantes.md` |

Structure du kit (en Markdown, titres de niveau 2 par partie) :
1. **Fiche de cadrage** : défi, pourquoi maintenant, Décideur, équipe et rôles, experts invités (créneaux de 15 à 30 min le lundi après-midi), cible pressentie.
2. **Logistique** : dates et horaires, salle(s) ou outils, liste de matériel chiffrée, message d'invitation à envoyer à l'équipe (bloquer la semaine, règle des écrans, horaires).
3. **Planning minuté** de chaque jour, avec pour chaque bloc : heure, durée, exercice, qui fait quoi, livrable visible au mur.
4. **Consignes à lire** à voix haute, une par exercice, en phrases courtes à l'impératif, écrites pour le contexte de l'utilisateur (pas de texte générique).
5. **Templates pré-remplis** avec le contexte : objectif à long terme, questions du sprint, ébauche de carte (acteurs à gauche, fin de l'histoire à droite), cadre du storyboard.
6. **Kit de test** : annonce de recrutement, screener, script d'entretien en 5 actes adapté au prototype, grille d'observation, gabarit de synthèse.
7. **Après le sprint** : gabarit de compte rendu et options de suite (voir « Exploiter les résultats »).

Adapte les exemples au contexte réel : les questions du sprint, les tâches du vendredi et le screener doivent parler du produit de l'utilisateur. Si une information manque, mets un repère `[à compléter : …]` plutôt que d'inventer.

### Étape 4 : proposer le tableau FigJam (format à distance ou équipe hybride)

Si l'utilisateur a dit oui et que le MCP Figma répond :
1. Charge les outils Figma avec ToolSearch (`select:mcp__Figma__use_figma,mcp__Figma__get_figjam,mcp__Figma__get_screenshot,mcp__Figma__create_new_file,mcp__Figma__whoami,mcp__Figma__create_session`) et les skills `figma:figma-use` et `figma:figma-use-figjam` avant tout `use_figma`.
2. **Réutilise le script `buildWorkshop(SPEC)` de l'Annexe B du skill `atelier-ideation-figma`** (fichier `../atelier-ideation-figma/SKILL.md`), recopié tel quel, plutôt que d'écrire un nouveau script. Suis aussi ses étapes de préparation (fichier, session) et de vérification (capture, corrections).
3. Compose le SPEC avec une ligne de sections par jour, décrite dans `references/variantes.md` (partie « Tableau FigJam du sprint »). Les consignes vont en texte, jamais en stickies ; une zone nominative par participant pour les croquis ; gommettes via `dots`.
4. Livre le lien du board et rappelle les outils natifs FigJam utiles : minuteur, vote, mode « suivre le présentateur ».

Si le MCP n'est pas connecté, livre le kit sans tableau et ajoute une description du board en liste (sections et contenu) pour le monter à la main dans FigJam, Miro ou un mur physique.

### Étape 5 : livrer

Réponds avec le kit complet (ou la partie demandée), le lien FigJam éventuel, et trois rappels en fin de message : le Décideur tranche, le recrutement des 5 testeurs démarre lundi, on ne s'arrête pas après le vote du mercredi.

## Le sprint en un coup d'œil

Journées de 10 h à 17 h (vendredi dès 9 h), déjeuner vers 13 h, pause toutes les 60 à 90 minutes. Pas d'ordinateur ni de téléphone dans la salle, sauf quand un exercice l'exige ; on sort pour répondre.

| Jour | Intention | Exercices | Ce qui doit être au mur le soir |
|---|---|---|---|
| **Préparation** | Réunir les conditions | Choix du défi, Décideur, équipe de 7 max, Facilitateur, experts, salle, matériel | Invitation envoyée, semaine bloquée |
| **Lundi** | Comprendre et choisir où frapper | Objectif à long terme, questions du sprint, carte, interviews d'experts avec notes « Comment pourrions-nous » (CPN), tri et vote des CPN, choix de la cible | Objectif, questions, carte annotée, cible entourée |
| **Mardi** | Produire des solutions, chacun seul | Démos éclair, répartition sur la carte, croquis en 4 étapes (notes, idées, Crazy 8s, croquis de solution) | Pile de croquis anonymes, recrutement lancé |
| **Mercredi** | Décider sans débat sans fin | Musée, carte thermique, critique rapide, vote d'opinion, super-vote, rumble ou tout-en-un, storyboard | Solutions gagnantes, storyboard de 5 à 15 cases |
| **Jeudi** | Fabriquer une façade crédible | Choix des outils, rôles (artisans, assembleur, rédacteur, chercheur d'éléments, intervieweur), test à blanc vers 15 h | Prototype complet, script d'entretien prêt |
| **Vendredi** | Apprendre auprès de vrais clients | 5 entretiens individuels en 5 actes, observation collective, tri des patterns, retour aux questions, décision | Grille remplie, liste de patterns, décision écrite |

Les durées détaillées et les consignes sont dans `references/deroule-jour-par-jour.md`.

## Rôles

- **Décideur** (un ou deux) : tranche à chaque moment clé (cible, super-vote, storyboard, suite à donner). Peut écouter l'équipe, mais ne délègue pas la décision au vote. Dispose de votes renforcés.
- **Facilitateur** : tient le temps, le processus et le tableau blanc (« tout noter au mur »), pose les questions naïves, protège l'énergie du groupe, renvoie les débats qui s'enlisent vers le Décideur. Neutre sur les solutions.
- **Sprinters** (7 personnes maximum, Décideur compris) : un mélange de personnes qui fabriquent le produit et d'experts métier. Profils utiles : finance, marketing, contact client, technique ou logistique, conception. Inviter une personne critique sur le projet est une bonne idée : elle repère des angles morts.
- **Experts invités** (lundi après-midi seulement) : 15 à 30 minutes chacun, 2 à 3 heures au total. Au moins un pour la stratégie, un pour la voix du client, un ou plusieurs pour le fonctionnement, un pour les tentatives passées.
- **Responsable du recrutement** : trouve et confirme les 5 testeurs, 1 à 2 heures par jour en parallèle. Idéalement pas le facilitateur.
- **Intervieweur** : mène les entretiens du vendredi ; de préférence il ne fabrique pas le prototype le jeudi pour rester neutre.

## Règles d'animation

1. **Demander la permission** au groupe d'animer fermement en début de semaine : tenir le temps et couper les digressions, pour que personne d'autre n'ait à le faire.
2. **Travailler seul, ensemble** : production individuelle et silencieuse, mise en commun ensuite. Pas de remue-méninges à voix haute.
3. **Concret plutôt qu'abstrait** : une idée n'existe que dessinée et rédigée. Le texte d'un croquis compte autant que les cases.
4. **Anonymat jusqu'à la critique** : mêmes feutres, même papier, pas de nom ; l'auteur parle en dernier.
5. **Le Décideur décide** : le vote éclaire, il ne tranche pas. Une décision prise « pour faire plaisir au groupe » est souvent défaite la semaine suivante.
6. **Économiser l'énergie de décision** : décisions difficiles au Décideur, petits détails reportés au lendemain, nouvelles idées notées dans un parking et pas intégrées après mardi.
7. **Une façade suffit** : on construit juste assez pour obtenir des réactions sincères, ni plus ni moins (qualité « juste ce qu'il faut »).
8. **Réactions plutôt qu'avis** : le vendredi, on observe ce que les gens font et disent spontanément, on ne leur demande pas de concevoir à notre place.
9. **Regarder ensemble** : toute l'équipe observe les entretiens et prend des notes, pour conclure le soir même.
10. **On ne s'arrête pas mercredi** : une idée séduisante sur le papier peut échouer face aux clients ; c'est le test qui fait la valeur du sprint.

## Exploiter les résultats

Le vendredi soir, reviens aux questions du sprint et classe chaque solution testée :
- **succès net** : passer à la construction, en corrigeant les irritants observés ;
- **succès partiel** : garder ce qui marche, enchaîner un sprint de suivi plus court sur ce qui coince ;
- **échec instructif** : abandonner cette piste, c'est une économie de plusieurs mois ; noter ce qu'on a appris sur les clients ;
- **rumble** : combiner les éléments gagnants de chaque prototype.

Le Décideur écrit la décision et la prochaine étape avec un responsable et une date. Pour une synthèse détaillée des notes, enchaîne avec `uxr-synthese`.

## Briques réutilisables (ne pas dupliquer)

- **`atelier-ideation-figma`** : construction d'un board FigJam (script `buildWorkshop`), Crazy 8 et storyboard en atelier court. Le design sprint réutilise son script et renvoie vers lui pour un atelier d'idéation isolé d'une ou deux heures.
- **`brainstorming`** : générer beaucoup d'idées vite (HMW, SCAMPER…) quand on n'a pas besoin d'un sprint complet.
- **`uxr-preparation`** : guide d'entretien semi-directif complet si le vendredi doit être doublé d'une recherche exploratoire, ou pour une recherche avant le sprint.
- **`ux-research`** : questionnaires et guides d'entretien en contexte entreprise.
- **`uxr-synthese`** : analyse approfondie des notes du vendredi et rédaction des insights.
- **`lean-ux`** : prolonger le sprint en cycle d'hypothèses et d'expériences continues.
- **`test-utilisateur`** : protocole de test d'utilisabilité plus complet, en dehors du format sprint.
- **`audit-ergonomique`** : passer le prototype au crible des critères ergonomiques avant ou après le vendredi.

## Pièges fréquents

- Démarrer sans Décideur, ou avec un Décideur qui découvre le sujet le mercredi.
- Laisser le lundi glisser vers les solutions : on reste sur le problème jusqu'au choix de la cible.
- Prendre la carte pour un schéma exhaustif : 5 à 15 étapes, des mots et des flèches.
- Faire présenter les croquis par leurs auteurs avant la critique : le talent oratoire biaise le jugement.
- Construire un prototype trop léché ou, à l'inverse, une maquette papier pour un produit numérique : les testeurs passent en mode conseil au lieu de réagir.
- Recruter des proches ou des collègues comme testeurs : ils en savent trop et sont bienveillants.
- Tester avec moins de 5 personnes, ou étaler les entretiens sur plusieurs jours.
- Conclure entretien par entretien au lieu d'attendre les patterns de fin de journée.
