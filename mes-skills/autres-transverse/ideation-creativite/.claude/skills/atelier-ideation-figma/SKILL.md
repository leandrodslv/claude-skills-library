---
name: "atelier-ideation-figma"
description: "Prépare et construit dans FigJam un atelier d'idéation prêt à animer (Brainstorming, Brainwriting avec un tableau par feuille, Storyboard, Crazy 8, 6-to-1, ateliers d'alignement design/dev), en synchrone ou asynchrone, avec le kit d'animation (minutage, message de lancement, relance). Nécessite le MCP Figma."
---

# Atelier d'idéation dans FigJam

Ce skill transforme une problématique en un board FigJam d'atelier, prêt à être partagé à l'équipe, plus le kit d'animation qui va avec (minutage en synchrone, message de lancement et deadlines en asynchrone). La méthode vient d'un cours de techniques d'idéation : elle est résumée dans l'**Annexe A** plus bas, à relire pour l'atelier choisi avant de construire quoi que ce soit, parce que la structure de chaque board en découle.

## Étape 1 : poser les questions (toujours, avant de construire)

Le choix de l'atelier et du mode change toute la structure du board, donc on ne devine pas. Utilise AskUserQuestion (sinon pose les questions en texte).

**Premier appel, deux questions :**
1. *Quel type d'atelier ?* Options : « Génération d'idées (Brainstorming, Brainwriting) », « Sketching (Storyboard, Crazy 8, 6-to-1) », « Alignement design/dev (Challenge la feature, Tech Checkpoint, Critique technique, Questionnaire co-construit) », « Je ne sais pas, aide-moi à choisir ».
2. *Quel mode ?* Options : « Synchrone (tout le monde en même temps, en visio ou en salle) », « Asynchrone (chacun contribue à son rythme sur plusieurs jours) ».

Si l'utilisateur a déjà nommé l'atelier ou le mode dans sa demande, ne repose pas la question correspondante.

**Deuxième appel : l'atelier précis**, parmi ceux de la famille choisie. Si l'utilisateur ne sait pas, applique la règle du cours : question ouverte → génération d'idées ; parcours → Storyboard ou Crazy 8 ; un écran → 6-to-1 ; aligner les métiers → un atelier d'alignement. Propose ta recommandation en première option.

Si l'utilisateur choisit **Crazy 8 en asynchrone**, dis-lui en une phrase que le cours le déconseille (c'est la contrainte de 8 minutes qui fait l'exercice) et propose Storyboard ou 6-to-1. S'il maintient, construis-le avec la consigne « chronométrez-vous 8 min ».

**Troisième appel (ou en texte si c'est plus naturel) : le contexte.**
- La problématique ou la question, idéalement en « Comment pourrions-nous… ? ». Pour le sketching : le parcours ou l'écran visé. Si l'utilisateur n'en a pas, propose le sujet fictif du cours : « Comment pourrions-nous faciliter l'organisation de sorties dans un groupe d'amis où personne ne se décide ? » (Hugo, 22 ans, dont les plans de soirée meurent dans la conversation de groupe).
- Le nombre de participants (4 par défaut, plus 1 facilitateur), et leurs prénoms s'il les a.
- En asynchrone : la date de lancement et la date de fin (sinon propose un planning sur 5 jours ouvrés à partir du prochain lundi).
- La destination : un nouveau fichier FigJam, ou un lien `figma.com/board/...` existant.

## Étape 2 : préparer Figma

1. Charge en un seul appel ToolSearch les outils Figma : `select:mcp__Figma__use_figma,mcp__Figma__get_figjam,mcp__Figma__get_screenshot,mcp__Figma__create_new_file,mcp__Figma__whoami,mcp__Figma__create_session`.
2. Charge les skills Figma exigés par le connecteur avant tout `use_figma` : `figma:figma-use` et `figma:figma-use-figjam` (et `figma:figma-create-new-file` si tu crées un fichier). Mets `figma-use,figma-use-figjam` dans `skillNames` à chaque appel `use_figma`.
3. Nouveau fichier : `whoami` pour le `planKey` (s'il y a plusieurs équipes, demande laquelle), puis `create_new_file` avec `editorType: "figjam"` et un nom du type « Atelier Brainwriting · Sorties entre amis ». Fichier existant : récupère le `fileKey` dans l'URL et lance `get_figjam` pour voir ce qui s'y trouve déjà (le script place le nouveau board à droite du contenu existant, sans rien écraser). Dans les deux cas, appelle ensuite `create_session` avec le `fileKey` et passe le `sessionId` à chaque appel.

FigJam plutôt qu'un fichier Design : stickies, sections, tableaux, minuteur et vote natifs sont faits pour ça. Si l'utilisateur tient à un fichier Design, adapte (pas de stickies ni de tableaux, des rectangles + textes).

## Étape 3 : construire le board

Le script de l'**Annexe B** expose `buildWorkshop(SPEC)` : tu décris le board en JSON (lignes de sections, titres, consignes, stickies d'exemple, zones réservées aux participants, tableaux, cadres de sketch, gommettes) et il gère mise en page, couleurs de la palette FigJam, polices, tailles et hauteurs égales par ligne. Envoie dans `use_figma` le script complet de l'Annexe B, recopié tel quel, suivi de :

```js
const SPEC = { /* ton board */ };
const r = await buildWorkshop(SPEC);
return { boardId: r.boardId, sections: r.sections, createdCount: r.createdCount };
```

Composition du SPEC (la structure de chaque atelier est détaillée dans l'Annexe A, ligne « Board ») :
- **Ligne 1 : le mode d'emploi.** Une section Cadrage (problématique dans `lead` pour qu'elle se lise en vue d'ensemble, puis objectif et livrable attendu dans `body`) et une section Règles (règles participant + règles facilitateur). En asynchrone, ajoute une section Planning avec une date limite par étape. En synchrone, mets la durée de chaque étape en `subheading` et ajoute un icebreaker si l'atelier dure plus de 30 min.
- **Ligne 2 : les zones de production.** **Brainwriting : un tableau FigJam par feuille (`table` reçoit la liste des feuilles, posées côte à côte). Dans chaque tableau, une ligne = une personne qui vient compléter la feuille** : le propriétaire en ligne 1, puis les autres dans l'ordre de passage (rotation circulaire calculée comme dans l'exemple), avec son prénom, son tour et son échéance dans la 1re colonne colorée à sa couleur. Les colonnes suivantes sont les cases d'idées : **5 par défaut** (« Idée 1 » à « Idée 5 »), sauf si l'utilisateur demande un autre nombre. Le but du brainwriting est de compléter les feuilles des autres : ce format le rend visible. Autres ateliers : une section par participant, nommée avec son prénom (ou « Participant 1… »). Dimensionne-les pour l'activité attendue avec `reserve` (génération d'idées : 3×3 stickies) ou `slots` (Crazy 8 : 8 cadres en 4×2 ; 6-to-1 : 6 cadres en 3×2 ; Storyboard : 6 à 8 cadres). Mets 1 ou 2 stickies d'exemple pour montrer le geste attendu, jamais plus : la zone est à eux.
- **Ligne 3 : la convergence.** Regroupement par thèmes (grande zone `reserve`), Vote (une ligne de gommettes par participant via `dots`, une couleur par personne ; pour le sketching, 3 petites + 1 grosse), puis Décision / prochaines étapes, ou le livrable propre à l'atelier (one-up, storyboard commun, carte de feature versionnée…).

Règles de contenu : consignes et questions en **texte**, jamais en stickies (les stickies représentent les idées des participants). Phrases courtes à l'impératif, en français, sans tirets cadratins. Alterne les couleurs de sections pour que chaque ligne se lise d'un coup d'œil.

Exemple condensé (Brainwriting asynchrone, 3 participants), testé et validé :

```js
const NAMES = ['Léa', 'Malik', 'Sam'];
const COLORS = ['lightOrange', 'lightGreen', 'lightPink'];
const TOURS = ['Tour 1 · lun. 18h', 'Tour 2 · mar. 18h', 'Tour 3 · mer. 18h']; // en synchrone : 'Tour 1 · 5 min'
const IDEAS = ['Idée 1', 'Idée 2', 'Idée 3', 'Idée 4', 'Idée 5'];
// Une feuille (un tableau) par personne. Une ligne = une personne qui complète la feuille.
// Rotation circulaire : au tour k, la feuille de la personne i est complétée par la personne i+k.
const sheets = NAMES.map((owner, i) => {
  const order = TOURS.map((_, k) => (i + k) % NAMES.length);
  return {
    name: `Feuille de ${owner}`,
    header: [`Feuille de ${owner}`, ...IDEAS],
    rows: order.map((p, k) => [`${NAMES[p]}\n${TOURS[k]}`, ...IDEAS.map(() => '')]),
    rowColors: order.map((p) => COLORS[p]),
    firstColWidth: 260, colWidth: 300, rowHeight: 260,
  };
});
const SPEC = {
  title: 'Brainwriting · Sorties entre amis',
  subtitle: 'Asynchrone · 3 participants · du lun. 30 nov. au ven. 4 déc.',
  rows: [
    [
      { color: 'violet', heading: 'La question', lead: 'Comment pourrions-nous faciliter l\'organisation de sorties dans un groupe d\'amis où personne ne se décide ?', body: 'Livrable : 3 pistes priorisées.' },
      { color: 'yellow', heading: 'Règles', body: 'Une idée par case\nAucun jugement\nLa quantité avant la qualité\nSur la feuille des autres, rebondis sur ce qui est déjà écrit\nÉcris avant de lire les autres feuilles' },
      { color: 'blue', heading: 'Planning', body: 'Lun. 18h : tour 1, ta propre feuille\nMar. 18h : tour 2, la feuille où ton prénom est en ligne 2\nMer. 18h : tour 3, la feuille où ton prénom est en ligne 3\nJeu. : regroupement par le facilitateur\nVen. 12h : vote, 3 gommettes chacun' },
    ],
    [
      { color: 'gray', heading: 'Les feuilles', subheading: 'Une feuille par personne. Une ligne = une personne qui la complète.', body: 'Tour 1 : remplis ta propre feuille. Aux tours suivants, trouve la feuille où ton prénom apparaît pour ce tour et complète ta ligne en rebondissant sur les idées des lignes du dessus.', bodyWidth: 900,
        table: sheets, tableGap: 160 },
    ],
    [
      { color: 'gray', heading: 'Regroupement par thèmes', subheading: 'Facilitateur, jeudi', reserve: { cols: 6, rows: 3 } },
      { color: 'teal', heading: 'Vote', body: 'Glisse tes 3 gommettes sur les idées ou les groupes qui répondent le mieux à la question.', dots: [{ count: 3, color: 'orange', label: 'Léa' }, { count: 3, color: 'green', label: 'Malik' }, { count: 3, color: 'pink', label: 'Sam' }] },
      { color: 'green', heading: 'Décision', body: 'Les 3 pistes retenues\nProchaine étape et responsable', reserve: { cols: 3, rows: 1 } },
    ],
  ],
};
```

Si l'appel échoue, lis l'erreur : quand `safeToRetryWithoutCanvasRead` vaut true, corrige le SPEC et relance ; sinon lance `get_figjam` pour voir ce qui a été créé, supprime le board partiel (son `boardId`) et recommence.

## Étape 4 : vérifier

Prends une capture du board (`get_screenshot` avec le `boardId` retourné). Vérifie : rien ne déborde d'une section, aucun texte ne se chevauche, chaque participant a sa zone ou sa ligne, la problématique est lisible en vue d'ensemble. Corrige si besoin (un `use_figma` ciblé sur les IDs concernés, ou suppression du board et reconstruction avec un SPEC corrigé), puis une seule capture de contrôle.

## Étape 5 : livrer le kit d'animation

Dans ta réponse, donne :
- le lien vers le board FigJam (`https://www.figma.com/board/<fileKey>`) ;
- **en synchrone** : le déroulé minuté pour le facilitateur (étape, durée, ce qu'il dit, outil FigJam à lancer : minuteur, vote, suivre le présentateur), avec la durée totale ;
- **en asynchrone** : le message de lancement prêt à coller dans Teams ou Slack (lien, question, ce qu'on attend de chacun, deadlines), et une relance courte pour la mi-parcours ;
- un rappel en une ligne sur l'étape de convergence, qui est celle qui saute le plus souvent.

Pas besoin de redécrire le board : l'utilisateur l'a sous les yeux.

---

## Annexe A : catalogue des ateliers d'idéation

Source : un cours de techniques d'idéation en école de design, reformulé.
Les variantes **asynchrones** ne viennent pas du cours (sauf l'avertissement sur le Crazy 8) : ce sont des adaptations pour un board FigJam rempli à distance, à des moments différents. Les durées synchrones sont celles du cours, pour un groupe d'environ 4 personnes.

### Sommaire
1. Règles communes (participants, facilitateur, icebreaker, vote)
2. Choisir le bon atelier
3. Génération d'idées : Brainstorming, Brainwriting
4. Sketching : Storyboard, Crazy 8, 6-to-1
5. Alignement d'équipe : Challenge la feature, Tech Checkpoint, Design Critique Technique, Questionnaire co-construit
6. Principes d'adaptation en asynchrone

---

### 1. Règles communes

**Qui participe :** toute l'équipe projet, animée par un·e facilitateur·rice.

**Règles côté participant·e** (à afficher sur chaque board) :
- une idée par post-it (ou par case dans un tableau)
- aucun jugement
- la quantité avant la qualité
- on réfléchit d'abord en silence

**Règles côté facilitateur·rice :**
- garder le temps
- rester neutre
- rappeler le cadre
- protéger la parole de chacun

**Icebreaker** (recommandé en synchrone, optionnel en asynchrone) : réveille le groupe et installe un climat positif (meilleure communication, moins de conflits, moins de temps perdu). Format libre. Trame type : « Je m'appelle…, je suis à [structure] depuis…, ce que j'aime le plus / le moins faire dans ma spécialité…, mon état d'esprit pour cet atelier…, un fun fact sur moi… ».

**Astuce du cours :** préparer les sections du board à l'avance fait gagner du temps. C'est exactement ce que fait ce skill.

**Vote sur des sketchs** (enchaîner dans cet ordre pour passer d'un mur de dessins à une décision) :
1. *Zen voting* (2 min) : 3 petites gommettes chacun, posées en silence sur ce qui plaît.
2. *Speed critique* (10 min) : on échange sur ce qu'on aime et ce qu'on n'aime pas.
3. *Straw poll* (2 min) : une seule grosse gommette chacun, sur son idée favorite.

**Vote sur des idées** (brainstorming, brainwriting) : nombre de gommettes défini à l'avance (3 par personne par défaut), sur les idées ou les groupes d'idées qui répondent le mieux à la question.

---

### 2. Choisir le bon atelier

| Atelier | Ce qu'on obtient | Entrée |
|---|---|---|
| Brainstorming | Beaucoup d'idées sur une question | Question ouverte |
| Brainwriting | Des idées enrichies par rebond | Question ouverte |
| Storyboard | Un parcours complet | Parcours |
| Crazy 8 | Un parcours de 8 écrans max | Parcours |
| 6-to-1 | Un écran convergé | Écran |

Règle : **question ouverte → génération d'idées ; parcours ou écran → sketching.**
Crazy 8 déconseillé en asynchrone : c'est la contrainte de temps qui fait l'exercice. Si l'utilisateur le demande quand même en async, le prévenir et proposer un Storyboard ou un 6-to-1 à la place ; s'il maintient, garder la règle des 8 min chronométrées par chacun de son côté.

Pour aligner une équipe pluridisciplinaire (UX/PO, webdesign, dev), prendre un atelier de la partie 5.

---

### 3. Génération d'idées

#### Brainstorming
**Principe :** générer le plus d'idées possible en réponse à une question. Exemples : « Comment intégrer le covoiturage à l'application SNCF Connect ? », « Quel pourrait être le nom de notre app ? ».

**Synchrone (≈ 40-55 min)**
1. Cadrer (5 min) : sujet, objectif, règles.
2. Générer (10-15 min) : chacun pose un maximum de post-its, en silence.
3. Partager et regrouper (10 min) : chacun présente ses idées, on regroupe par thèmes.
4. Voter et prioriser (5-10 min) : gommettes sur les idées ou groupes d'idées.

**Asynchrone (3 à 5 jours ouvrés)**
1. J0 : le facilitateur publie le board et le message de lancement.
2. J0→J2 : chacun poste ses idées dans **sa** colonne (pas de lecture des autres avant d'avoir posté, pour garder l'effet « en silence »).
3. J2→J3 : chacun lit toutes les colonnes et commente ou ajoute des idées dans une zone « Rebonds ».
4. J3 : le facilitateur regroupe par thèmes (seul, ou en 15 min de visio).
5. J3→J4 : vote, 3 gommettes par personne, glissées sur les groupes.
6. J5 : le facilitateur publie la synthèse.

**Board :** Cadrage (question + règles) · une colonne par participant (zone réservée ~ 3×3 stickies) · Regroupement par thèmes (zone large vide) · Vote (gommettes par personne) · Décision / prochaines étapes. En async, ajouter une section Planning (dates par étape) et une zone Rebonds.

#### Brainwriting
**Principe :** générer un maximum d'idées en rebondissant sur celles de ses voisins. Le but est de compléter les feuilles des autres. Objectif : créer une émulation collective. Exemple : « C'est quoi une bonne landing page ? ».

**Synchrone (≈ 35-45 min)**
1. Cadrer (5 min) : sujet, principe du brainwriting, règles (pas de jugement, silence, rebond).
2. Écrire (5 min × nombre de participants) : chacun remplit sa feuille 5 min, puis les feuilles tournent et on enrichit celle qu'on reçoit, jusqu'à récupérer la sienne.
3. Partager et regrouper (10 min) : chacun lit la feuille qu'il a en main, clarifie, on regroupe par thèmes.
4. Voter et prioriser (5-10 min).

**Asynchrone (1 tour par jour)**
- Chaque feuille est un tableau à son nom. Tour 1 : chacun remplit sa propre feuille (ligne 1). Aux tours suivants, la feuille passe à la personne suivante (rotation circulaire), qui complète sa ligne en rebondissant sur les lignes du dessus. Chaque ligne affiche le prénom, le tour et l'échéance, donc chacun sait quelle feuille compléter et quand.
- Deadline par tour (ex. tour 1 lundi 18h, tour 2 mardi 18h…).
- Puis regroupement par le facilitateur et vote async comme pour le brainstorming.

**Nombre d'idées par ligne :** 5 cases par défaut. Le cours ne fixe pas de nombre (« un maximum d'idées »). Le format classique 6-3-5 en met 3 ; 5 laisse plus de place au rebond. Au-delà, le regroupement devient lourd pour le facilitateur (une feuille finit avec cases × participants idées).

**Board :** Cadrage · Règles · Planning (async) ou minutage (sync) · **un tableau FigJam par feuille (« Feuille de Léa », « Feuille de Malik »…) posés côte à côte : une ligne = une personne qui complète la feuille (propriétaire d'abord, puis ordre de passage), 1re colonne colorée avec prénom + tour + échéance, puis 5 colonnes « Idée 1 » à « Idée 5 » vides** · Regroupement · Vote · Décision. Valable en synchrone comme en asynchrone : en synchrone, la 1re colonne porte « Tour 1 · 5 min » au lieu d'une date.

---

### 4. Sketching

#### Storyboard classique
**Principe :** concevoir un parcours utilisateur dans un temps donné, sans limite d'écrans.

**Synchrone**
1. Générer : storyboard individuel (20 min) ou par groupe (45 min). Pas de maximum d'écrans.
2. Présenter : 5 min par participant ou par groupe, en mettant en avant les réponses aux problèmes utilisateurs.
3. Voter et affiner (15 min) : dot voting sur les parcours ou écrans, puis storyboard commun.

**Asynchrone :** chacun dessine dans sa section avant une deadline (dessin papier photographié et déposé, ou formes FigJam). La présentation devient une courte note sous le storyboard (ou une vidéo Loom de 2 min). Vote async en 3 temps (zen voting, commentaires de critique, straw poll), puis le facilitateur ou un binôme produit le storyboard commun.

**Board :** Cadrage (problème, persona, point de départ et d'arrivée du parcours) · une section storyboard par participant (cadres « Étape 1…8 », la personne en ajoute si besoin) · Vote (petites + grosses gommettes) · Storyboard commun.

#### Crazy 8
**Principe :** 8 phases en 8 minutes pour concevoir un parcours de 8 écrans maximum.

**Synchrone uniquement (recommandé)**
1. Générer (8 min) : storyboard individuel, 8 écrans max.
2. Présenter : 5 min par participant.
3. Voter et affiner (15 min) : dot voting sur les parcours, écrans, fonctionnalités.
4. Version finale (45 min, par groupe) : repartir des éléments les plus votés, toujours 8 écrans max.

**Board :** Cadrage · une grille de 8 cadres par participant (4×2) · Vote · Version finale (8 cadres). Prévoir le minuteur FigJam.

#### 6-to-1
**Principe :** concevoir 6 versions d'une même interface (un même écran), puis converger vers une seule.

**Synchrone (≈ 45 min)**
1. Générer (15 min) : 6 propositions d'interface.
2. Présenter : 3 min par participant, choix justifiés par les problèmes utilisateurs.
3. Affiner (20 min) : combiner les meilleures solutions et converger vers une version unique, le « one-up ».
Le vote en 3 temps (zen voting, speed critique, straw poll) s'insère entre 2 et 3.

**Asynchrone :** 6 propositions par personne avant deadline, annotations à la place de la présentation, vote async en 3 temps, convergence par le facilitateur + 1 designer ou en 20 min de visio.

**Board :** Cadrage (l'écran visé, son objectif, ses contraintes) · 6 cadres par participant (3×2) · Vote · One-up (1 grand cadre). Le cours privilégie le dessin physique : rappeler qu'on peut dessiner sur papier et déposer une photo.

---

### 5. Alignement d'équipe (« Focus Digital Builders »)

Rappel du cours : les développeurs ne sont pas là pour « implémenter » les idées, ils sont là pour co-construire la meilleure solution.

#### Challenge la feature
**Objectif :** sur une fonctionnalité clé, trouver la version la plus simple, faisable et utile.
**Déroulé :** choisir la feature → chacun donne son point de vue (UX/PO : besoin utilisateur et priorités ; webdesign : expérience visuelle et interface ; dev : faisabilité et contraintes) → imaginer ensemble une version lean (MVP de la feature).
**Livrable :** carte de la feature versionnée (MVP, intermédiaire, idéale).
**Board :** Feature choisie · 3 colonnes de points de vue (UX/PO, Webdesign, Dev) · Versions (MVP / Intermédiaire / Idéale).
**Async :** chacun remplit sa colonne de rôle avant deadline ; versionnage en visio courte ou par le PO puis validation en commentaires.

#### Tech Checkpoint
**Objectif :** petit rituel de validation technique à chaque étape du projet.
**Déroulé :** le design présente son avancement → les devs classent leurs retours en « OK », « Risqué ou flou », « À repenser ».
**Livrable :** liste de prochaines actions claires.
**Board :** Avancement design (captures) · 3 colonnes OK (vert) / Risqué ou flou (jaune) / À repenser (rouge) · Prochaines actions.
**Async :** très adapté. Les designers déposent les captures, les devs postent leurs stickies avant deadline.

#### Design Critique Technique
**Objectif :** confronter les maquettes aux enjeux techniques avec les développeurs.
**Déroulé :** les webdesigners présentent une maquette → les UX/PO vérifient l'adéquation aux besoins utilisateurs → les devs posent des questions et signalent les frictions → on décide quoi simplifier, adapter ou conserver.
**Livrable :** liste d'ajustements ou d'arbitrages validés par les devs et les UX/PO.
**Board :** Maquette présentée · Besoins utilisateurs (UX/PO) · Frictions techniques (Dev) · Arbitrages : Simplifier / Adapter / Conserver.
**Async :** commentaires FigJam ancrés sur la maquette, puis arbitrage en visio courte.

#### Questionnaire co-construit
**Objectif :** co-construire le questionnaire qui permettra de contacter la cible.
**Déroulé :** chacun rédige ses questions → mise en commun → vote sur les plus pertinentes → l'équipe définit l'ordre → les UX font une repasse pour des questions claires et non orientées.
**Livrable :** questionnaire clair qui couvre les besoins d'info de toute l'équipe.
**Board :** Objectif et cible · une colonne de questions par participant · Vote · Ordre final (liste numérotée) · Repasse UX (checklist : claire, non orientée, une seule idée par question).
**Async :** très adapté, une étape par jour.

---

### 6. Principes d'adaptation en asynchrone

Ce qui fait marcher l'atelier en synchrone (le timing, le silence, le rebond en direct) doit être remplacé par autre chose :
- **Deadlines par étape** à la place du minutage, affichées dans une section Planning en haut du board.
- **Une zone ou une ligne nominative par participant**, pour que chacun sache où écrire et que le facilitateur voie qui n'a pas encore contribué.
- **Une couleur par participant** quand il y a du rebond (couleur de sticky pour les rebonds, couleur de la personne dans les feuilles du brainwriting).
- **Production avant lecture** : demander de poster ses idées avant de lire celles des autres, pour garder l'effet « réflexion en silence ».
- **Gommettes à glisser** (cercles de couleur, une couleur par personne) à la place des gommettes physiques ou du vote FigJam en direct.
- **Une étape de synthèse portée par le facilitateur**, et éventuellement un point visio de 15-20 min pour converger. Sans convergence, un atelier async finit en mur d'idées.
- **Un message de lancement** et une relance à mi-parcours (le skill les rédige).

En synchrone, à l'inverse, ajouter sur le board le minutage de chaque étape, et rappeler au facilitateur les outils natifs FigJam : minuteur, vote, musique, mode « suivre le présentateur ».

---

## Annexe B : script `buildWorkshop`

À recopier en entier au début du code envoyé à `use_figma` (top-level `await` et `return`, sans IIFE ni `figma.closePlugin`).

```js
// SPEC = {
//   title: 'Brainwriting · Sorties entre amis',
//   subtitle: 'Mode asynchrone · 4 participants · du 24 au 28 nov.',
//   rows: [                       // chaque ligne = sections posées de gauche à droite, hauteurs égalisées
//     [ sectionSpec, sectionSpec ],
//     [ sectionSpec ]
//   ]
// }
//
// sectionSpec = {
//   name: 'Cadrage',              // nom court de navigation (effacé si heading présent)
//   color: 'violet',              // white|gray|green|teal|blue|violet|pink|red|orange|yellow
//   heading: '1. Cadrer',         // titre visible (48px bold)
//   subheading: '5 min',          // sous-titre (26px)
//   lead: 'Comment pourrions-nous… ?', // phrase mise en avant (36px semi bold), pour la problématique
//   body: 'ligne 1\nligne 2',     // texte d'instructions multi-lignes (22px, 560px de large)
//   bodyWidth: 560,
//   stickies: [{ text, color }],  // stickies d'exemple (grille)
//   stickyCols: 3,
//   reserve: { cols: 3, rows: 3 },// zone vide pour les stickies des participants (taille en stickies)
//   slots: { count: 8, w: 320, h: 420, cols: 4, label: 'Écran' }, // cadres de sketch
//   dots: [{ count: 3, color: 'blue', size: 48, label: 'Prénom' }], // gommettes (black|green|teal|blue|violet|pink|red|orange|yellow)
//   table: {                      // tableau FigJam natif, ou une LISTE de tableaux posés côte à côte
//     name: 'Feuille de Léa',
//     header: ['Feuille de Léa', 'Idée 1', 'Idée 2', 'Idée 3', 'Idée 4', 'Idée 5'],
//     rows: [['Léa\nTour 1 · lun. 18h', '', '', '', '', ''], ...],   // 1 ligne = 1 personne
//     rowColors: ['lightOrange', 'lightGreen'],   // fond de la 1re colonne : lightOrange|lightGreen|lightPink|lightBlue|lightViolet|lightTeal|lightYellow|lightRed|lightGray
//     firstColWidth: 260, colWidth: 300, rowHeight: 260, headerColor: 'black', fontSize: 20
//   },
//   tableGap: 120,                // espace entre tableaux d'une même section
//   minWidth: 0, minHeight: 0
// }

const h = (r, g, b) => ({ r: r / 255, g: g / 255, b: b / 255 });
const SECTION_COLORS = {
  white: h(0xff, 0xff, 0xff), gray: h(0xf9, 0xf9, 0xf9), green: h(0xeb, 0xff, 0xee),
  teal: h(0xf1, 0xfe, 0xfd), blue: h(0xf5, 0xfb, 0xff), violet: h(0xf8, 0xf5, 0xff),
  pink: h(0xff, 0xf0, 0xfa), red: h(0xff, 0xf5, 0xf5), orange: h(0xff, 0xf7, 0xf0),
  yellow: h(0xff, 0xfb, 0xf0),
};
const STICKY_COLORS = {
  white: h(0xff, 0xff, 0xff), gray: h(0xe6, 0xe6, 0xe6), green: h(0xb3, 0xef, 0xbd),
  teal: h(0xb3, 0xf4, 0xef), blue: h(0xa8, 0xda, 0xff), violet: h(0xd3, 0xbd, 0xff),
  pink: h(0xff, 0xa8, 0xdb), red: h(0xff, 0xb8, 0xa8), orange: h(0xff, 0xd3, 0xa8),
  yellow: h(0xff, 0xe2, 0x99),
};
const DOT_COLORS = {
  black: h(0x1e, 0x1e, 0x1e), green: h(0x66, 0xd5, 0x75), teal: h(0x5a, 0xd8, 0xcc),
  blue: h(0x3d, 0xad, 0xff), violet: h(0x87, 0x4f, 0xff), pink: h(0xf8, 0x49, 0xc1),
  red: h(0xff, 0x75, 0x56), orange: h(0xff, 0x9e, 0x42), yellow: h(0xff, 0xc9, 0x43),
};
const TABLE_COLORS = {
  black: h(0x1e, 0x1e, 0x1e), darkGray: h(0x75, 0x75, 0x75), violet: h(0x87, 0x4f, 0xff), blue: h(0x3d, 0xad, 0xff),
  lightGray: h(0xd9, 0xd9, 0xd9), lightGreen: h(0xcd, 0xf4, 0xd3), lightTeal: h(0xc6, 0xfa, 0xf6),
  lightBlue: h(0xc2, 0xe5, 0xff), lightViolet: h(0xdc, 0xcc, 0xff), lightPink: h(0xff, 0xc2, 0xec),
  lightRed: h(0xff, 0xc7, 0xc2), lightOrange: h(0xff, 0xe0, 0xc2), lightYellow: h(0xff, 0xec, 0xbd),
  white: h(0xff, 0xff, 0xff),
};
const CHARCOAL = h(0x1e, 0x1e, 0x1e);
const SLOT_STROKE = h(0xb3, 0xb3, 0xb3);
const PAD = { top: 68, right: 60, bottom: 100, left: 80 };
const GAP = 64;
const STICKY = 240;

const created = [];

function txt(parent, chars, { size = 22, style = 'Regular', width = null } = {}) {
  const t = figma.createText();
  t.fontName = { family: 'Inter', style };
  t.fontSize = size;
  t.fills = [{ type: 'SOLID', color: CHARCOAL }];
  t.characters = chars;
  parent.appendChild(t);
  if (width) { t.resize(width, 10); t.textAutoResize = 'HEIGHT'; }
  else { t.textAutoResize = 'WIDTH_AND_HEIGHT'; }
  created.push(t.id);
  return t;
}

// Tableau FigJam : en-tête foncé, 1re colonne colorée par ligne, texte 20px
async function buildTable(parent, T) {
  const nR = T.rows.length + 1, nC = T.header.length;
  const tb = figma.createTable(nR, nC);
  parent.appendChild(tb);
  for (let r = 0; r < nR; r++) for (let c = 0; c < nC; c++) await figma.loadFontAsync(tb.cellAt(r, c).text.fontName);
  const WHITE = h(0xff, 0xff, 0xff);
  const fs = T.fontSize || 20;
  for (let c = 0; c < nC; c++) {
    const cell = tb.cellAt(0, c);
    cell.fills = [{ type: 'SOLID', color: TABLE_COLORS[T.headerColor || 'black'] }];
    cell.text.fills = [{ type: 'SOLID', color: WHITE }];
    cell.text.characters = T.header[c] || '';
    cell.text.fontName = { family: 'Inter', style: 'Bold' };
    cell.text.fontSize = c === 0 ? fs + 4 : fs;
  }
  for (let r = 1; r < nR; r++) {
    for (let c = 0; c < nC; c++) {
      const cell = tb.cellAt(r, c);
      cell.text.fills = [{ type: 'SOLID', color: CHARCOAL }];
      cell.text.characters = T.rows[r - 1][c] || '';
      cell.text.fontSize = fs;
      if (c === 0) { cell.text.fontName = { family: 'Inter', style: 'Bold' }; cell.text.fontSize = fs + 4; }
    }
    const rc = T.rowColors && T.rowColors[r - 1];
    if (rc) tb.cellAt(r, 0).fills = [{ type: 'SOLID', color: TABLE_COLORS[rc] || WHITE }];
  }
  tb.resizeColumn(0, T.firstColWidth || 240);
  for (let c = 1; c < nC; c++) tb.resizeColumn(c, T.colWidth || 400);
  for (let r = 1; r < nR; r++) tb.resizeRow(r, T.rowHeight || 320);
  if (T.name) tb.name = T.name;
  created.push(tb.id);
  return tb;
}

async function buildSection(board, spec) {
  const s = figma.createSection();
  board.appendChild(s);
  s.name = spec.heading ? '' : (spec.name || '');
  s.fills = [{ type: 'SOLID', color: SECTION_COLORS[spec.color] || SECTION_COLORS.gray }];
  s.resize(400, 300);
  created.push(s.id);

  let y = PAD.top;
  let right = PAD.left;
  const place = (n, gapAfter) => { n.x = PAD.left; n.y = y; y += n.height + gapAfter; right = Math.max(right, n.x + n.width); };

  if (spec.heading) place(txt(s, spec.heading, { size: 48, style: 'Bold' }), spec.subheading ? 12 : 32);
  if (spec.subheading) place(txt(s, spec.subheading, { size: 26, style: 'Medium' }), 32);
  if (spec.lead) place(txt(s, spec.lead, { size: 36, style: 'Semi Bold', width: spec.leadWidth || 720 }), 40);
  if (spec.body) place(txt(s, spec.body, { size: 22, width: spec.bodyWidth || 560 }), 48);

  // Tableaux natifs FigJam : `table` peut être un tableau seul ou une liste de tableaux posés côte à côte
  if (spec.table) {
    const tables = Array.isArray(spec.table) ? spec.table : [spec.table];
    let tx = PAD.left, maxH = 0;
    for (const T of tables) {
      const tb = await buildTable(s, T);
      tb.x = tx; tb.y = y;
      tx += tb.width + (spec.tableGap || 120);
      maxH = Math.max(maxH, tb.height);
      right = Math.max(right, tb.x + tb.width);
    }
    y += maxH + GAP;
  }

  // Stickies d'exemple (2 passes : création puis positionnement)
  if (spec.stickies && spec.stickies.length) {
    const cols = spec.stickyCols || 3;
    const list = [];
    for (const it of spec.stickies) {
      const st = figma.createSticky();
      s.appendChild(st);
      await figma.loadFontAsync(st.text.fontName);
      st.text.characters = it.text;
      st.fills = [{ type: 'SOLID', color: STICKY_COLORS[it.color] || STICKY_COLORS.yellow }];
      if (it.wide) st.isWideWidth = true;
      list.push(st); created.push(st.id);
    }
    for (let r = 0; r * cols < list.length; r++) {
      const row = list.slice(r * cols, r * cols + cols);
      let x = PAD.left;
      for (const st of row) { st.x = x; st.y = y; x += st.width + GAP; right = Math.max(right, st.x + st.width); }
      y += Math.max(...row.map((st) => st.height)) + GAP;
    }
  }

  // Cadres de sketch (Crazy 8, 6-to-1, storyboard)
  if (spec.slots && spec.slots.count) {
    const { count, w = 320, h: sh = 420, cols = 4, label = 'Écran' } = spec.slots;
    for (let i = 0; i < count; i++) {
      const c = i % cols, r = Math.floor(i / cols);
      const x = PAD.left + c * (w + 40);
      const top = y + r * (sh + 80);
      const lab = txt(s, `${label} ${i + 1}`, { size: 18, style: 'Medium' });
      lab.x = x; lab.y = top;
      const rect = figma.createRectangle();
      s.appendChild(rect);
      rect.resize(w, sh);
      rect.cornerRadius = 8;
      rect.fills = [{ type: 'SOLID', color: h(0xff, 0xff, 0xff) }];
      rect.strokes = [{ type: 'SOLID', color: SLOT_STROKE }];
      rect.strokeWeight = 2;
      rect.x = x; rect.y = top + 32;
      created.push(rect.id);
      right = Math.max(right, x + w);
    }
    const rows = Math.ceil(count / cols);
    y += rows * (sh + 80) + 16;
  }

  // Gommettes de vote à faire glisser
  if (spec.dots && spec.dots.length) {
    for (const d of spec.dots) {
      const size = d.size || 48;
      if (d.label) { const l = txt(s, d.label, { size: 18, style: 'Medium' }); l.x = PAD.left; l.y = y; y += l.height + 12; }
      for (let i = 0; i < d.count; i++) {
        const e = figma.createEllipse();
        s.appendChild(e);
        e.resize(size, size);
        e.fills = [{ type: 'SOLID', color: DOT_COLORS[d.color] || DOT_COLORS.blue }];
        e.x = PAD.left + i * (size + 16); e.y = y;
        created.push(e.id);
        right = Math.max(right, e.x + size);
      }
      y += size + 32;
    }
  }

  // Zone réservée aux participants : on agrandit la section, on n'y met rien
  let reserveW = 0;
  if (spec.reserve) {
    const { cols = 3, rows = 3 } = spec.reserve;
    reserveW = PAD.left + cols * STICKY + (cols - 1) * GAP;
    y += rows * STICKY + (rows - 1) * GAP + GAP;
  }

  const width = Math.max(right, reserveW) + PAD.right;
  const height = y + PAD.bottom - GAP / 2;
  s.resize(Math.max(width, spec.minWidth || 0), Math.max(height, spec.minHeight || 0));
  return s;
}

async function buildWorkshop(SPEC) {
  for (const style of ['Bold', 'Regular', 'Semi Bold', 'Medium']) {
    await figma.loadFontAsync({ family: 'Inter', style });
  }

  // Placer le board à droite du contenu existant (jamais par-dessus)
  let startX = 0;
  for (const n of figma.currentPage.children) startX = Math.max(startX, n.x + n.width + 400);

  const board = figma.createSection();
  board.name = '';
  board.fills = [{ type: 'SOLID', color: SECTION_COLORS.white }];
  board.resize(1000, 1000);
  board.x = startX; board.y = 0;
  created.push(board.id);

  const BPAD = 120;
  const title = txt(board, SPEC.title, { size: 80, style: 'Bold' });
  title.x = BPAD; title.y = BPAD;
  let y = title.y + title.height + 16;
  let right = title.x + title.width;
  if (SPEC.subtitle) {
    const sub = txt(board, SPEC.subtitle, { size: 36 });
    sub.x = BPAD; sub.y = y; y += sub.height; right = Math.max(right, sub.x + sub.width);
  }
  y += 120;

  const sectionIds = [];
  for (const row of SPEC.rows) {
    let x = BPAD, rowH = 0;
    const built = [];
    for (const spec of row) {
      const s = await buildSection(board, spec);
      s.x = x; s.y = y;
      x += s.width + 92;
      rowH = Math.max(rowH, s.height);
      right = Math.max(right, s.x + s.width);
      built.push(s);
      sectionIds.push({ id: s.id, name: spec.name || spec.heading });
    }
    // Hauteurs égales dans une ligne : le board se lit comme une grille propre
    for (const s of built) s.resize(s.width, rowH);
    y += rowH + 120;
  }

  board.resize(right + BPAD, y - 120 + BPAD);
  return { boardId: board.id, sections: sectionIds, createdCount: created.length, createdNodeIds: created };
}
```