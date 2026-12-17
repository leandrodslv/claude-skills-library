---
name: lean-ux
description: >
  Guide pas à pas un designer ou une équipe produit dans la démarche Lean UX : problem statement,
  hypothèses (résultats business, utilisateurs, résultats utilisateurs, fonctionnalités), matrice
  risque/valeur, proto-personas, fiche de cadrage d'une page, choix d'un MVP ou d'une expérience
  avec critères de succès, design studio, intégration au sprint et recherche continue. Produit en
  Markdown la fiche de cadrage, le backlog d'hypothèses priorisé et le plan d'expérience, et
  propose de les poser dans FigJam si le MCP Figma est connecté. Déclencheurs : Lean UX,
  hypothèses à tester, « on suppose que », MVP, expérimentation, proto-persona, problem statement,
  canvas, outcomes plutôt qu'outputs, discovery continue, « quoi tester en premier », ou
  transformer une demande de fonctionnalité en problème à résoudre, même sans le mot Lean UX.
---

# Lean UX : cadrer, formuler des hypothèses, expérimenter

Ce skill aide une équipe à traiter une idée de produit comme une hypothèse à vérifier plutôt que
comme une exigence à livrer. Il mène la conversation (une étape à la fois), rédige les livrables
en Markdown et les range dans un dossier de travail. Il ne fabrique pas de données : tout ce que
l'équipe ne sait pas encore devient une hypothèse, et chaque hypothèse reçoit un moyen de test.

Source d'inspiration : *Lean UX — Designing Great Products with Agile Teams*, Jeff Gothelf et Josh
Seiden (O'Reilly, 2e édition). Le contenu de ce skill est une synthèse reformulée, pas une
traduction : pour la méthode complète, lire le livre.

## Les idées qui guident tout le reste

- **Résultats plutôt que livrables.** On mesure le succès à un changement de comportement des
  utilisateurs (un *outcome*), pas au fait d'avoir livré un écran (un *output*). L'impact global
  (chiffre d'affaires, NPS) est trop éloigné pour piloter une équipe : on vise le niveau du
  comportement observable.
- **Tout est hypothèse tant que rien ne le prouve.** On écrit noir sur blanc ce que l'équipe croit,
  puis on cherche le moyen le moins coûteux de savoir si elle a raison.
- **Petits lots.** On ne conçoit que ce qui fait avancer l'apprentissage suivant ; un gros stock de
  maquettes non testées est un risque, pas un actif.
- **Compréhension partagée.** Les exercices se font à plusieurs disciplines ; moins on a besoin de
  documents de passation, plus l'équipe va vite.
- **Sortir du bureau.** La réponse à la plupart des débats internes est chez les utilisateurs.
  Mieux vaut fabriquer quelque chose de montrable que discuter une heure de plus.
- **Le droit à l'erreur.** La plupart des idées échouent au test, c'est le but du test.

## Étape 0 : situer la demande (toujours)

Pose ces questions en un seul appel AskUserQuestion (sinon en texte), en sautant celles dont la
réponse est déjà dans la demande :

1. *Où en êtes-vous ?* « Produit existant à améliorer », « Nouveau produit ou service »,
   « On a déjà des hypothèses, il faut choisir quoi tester », « On a un MVP à concevoir ».
2. *Qu'attendez-vous de cette séance ?* « Tout le cadrage de A à Z », « Seulement les hypothèses
   priorisées », « Seulement un plan d'expérience », « Préparer un atelier avec l'équipe ».
3. *Qui travaille avec vous ?* (rôles présents : design, produit, dev, data, support, métier).
   Si la personne est seule, le skill joue les autres points de vue, mais le signale : un cadrage
   fait seul reste à confronter à l'équipe.

Puis demande le matériau disponible : données d'usage, retours du support, études passées,
concurrence, tentatives antérieures. Fichiers non Markdown (PDF, Word) : propose le skill
`to-markdown` d'abord.

Selon la réponse 1 et 2, entre directement à l'étape concernée. Ne refais pas un cadrage complet
si l'équipe veut seulement un plan d'expérience : demande juste l'hypothèse et son résultat visé.

## Étape 1 : le problem statement

Objectif : passer d'une commande de fonctionnalités à un problème à résoudre. Gabarits dans
`references/templates.md` § 1.

- **Produit existant** : l'objectif initial du produit, l'endroit où il n'est plus atteint (avec
  le signal observé), et une demande d'amélioration formulée en « Comment pourrions-nous… » qui ne
  dicte pas la solution.
- **Nouveau produit** : l'état actuel du marché, la faille que les solutions existantes laissent,
  et la vision de ce qu'on veut apporter.

Contrôle à faire à voix haute : si l'énoncé contient une liste de fonctionnalités, une date de
livraison ou « parce que les concurrents l'ont », c'est une exigence déguisée. Reformule avec
l'utilisateur jusqu'à obtenir un problème, son impact et un critère de réussite observable.

## Étape 2 : déclarer les hypothèses

Quatre familles, toujours dans cet ordre (gabarits et questions dans `references/templates.md`
§ 2) :

1. **Résultats business** : quels comportements mesurables indiqueraient qu'on progresse ? Pour les
   trouver, découpe le grand objectif en signaux plus fins, ou parcours l'entonnoir acquisition,
   activation, rétention, recommandation, revenu.
2. **Utilisateurs** : pour qui pense-t-on résoudre le problème ? (proto-personas, étape 3).
3. **Résultats utilisateurs** : ce que la personne cherche à accomplir, ce qu'elle veut ressentir,
   et le but plus large que ça sert. Tous ne s'appliquent pas toujours.
4. **Fonctionnalités** : les changements de produit qui, pense-t-on, aideront ces personnes à
   atteindre ces résultats. Une idée qui ne sert aucun résultat utilisateur est écartée.

Mode atelier : chacun répond seul d'abord, puis tour de table, regroupement par thèmes ; un
désaccord fort est noté comme tel, pas tranché de force. Mode assisté : le skill propose 3 à 5
pistes par famille, marquées « à valider », et demande à l'utilisateur de garder, corriger ou
rayer.

## Étape 3 : les proto-personas

Des personas d'hypothèse, faits en une heure par l'équipe, à corriger dès le premier contact
terrain. Gabarit en quatre zones dans `references/templates.md` § 3.

- 2 à 4 proto-personas, différenciés par **besoins et rôles**, pas par l'âge ou la ville.
- Ne garder que les traits qui changent le comportement vis-à-vis du produit.
- Chaque proto-persona porte trois questions à vérifier sur le terrain : cette personne
  existe-t-elle (la trouve-t-on au recrutement) ? A-t-elle vraiment ces besoins et ces obstacles ?
  Accorderait-elle de la valeur à une nouvelle solution, face à ce qu'elle utilise déjà ?
- Statut obligatoire en tête : « Proto-persona, non validé, version n, date ». Ce sont des
  documents vivants : propose de les réviser après chaque série d'entretiens.

Personas issus de vraie recherche déjà disponibles : réutilise-les et demande s'ils sont encore
à jour. Pour une synthèse d'entretiens qui alimente les personas : skill `uxr-synthese`.

## Étape 4 : assembler et prioriser les hypothèses

1. **Tableau d'hypothèses** : une ligne = un résultat business + un persona + un résultat
   utilisateur + une fonctionnalité. Viser 7 à 10 lignes. Les trous sont instructifs : un résultat
   sans fonctionnalité, une fonctionnalité sans résultat. Comble-les ou écarte la ligne.
2. **Énoncé testable** pour chaque ligne (`references/templates.md` § 4) : « Nous croyons
   qu'atteindre [résultat business] passera par [persona] qui obtient [résultat utilisateur] grâce
   à [fonctionnalité]. Nous saurons que c'est vrai quand nous observerons [signal qualitatif et/ou
   quantitatif]. » **Une seule fonctionnalité par hypothèse**, sinon on ne sait plus ce qui a
   marché.
3. **Matrice risque × valeur** : axe 1, « à quel point serait-ce grave si on se trompait ? » (ou,
   à l'inverse, à quel point en est-on sûr) ; axe 2, la valeur attendue. Quadrant risqué et à forte
   valeur = on teste en premier. Sûr et à forte valeur = on peut construire en surveillant les
   métriques. Faible valeur = au frigo. Rien n'est jeté : ce qui n'est pas testé maintenant reste
   au backlog.
4. Livrable : `backlog-hypotheses.md` (tableau trié, avec pour chacune : risque, valeur,
   certitude, prochaine action).

Notation : le skill propose une note, l'équipe tranche. Si l'utilisateur n'a aucune donnée pour
juger le risque, c'est en soi un signal de risque élevé.

## Étape 5 : la fiche de cadrage sur une page

L'édition du livre utilisée ici ne contient pas le Lean UX Canvas (il est apparu dans une édition
ultérieure). Le skill propose à la place une **fiche de cadrage d'une page** qui rassemble les
éléments des étapes 1 à 4 : problème, résultats business, proto-personas, résultats utilisateurs,
idées de solution, hypothèse prioritaire, ce qu'il faut apprendre en premier, moyen le plus léger
de l'apprendre. Gabarit : `references/templates.md` § 5. Si l'utilisateur travaille déjà avec le
Lean UX Canvas officiel, suis ses cases et dis-le, sans reproduire le gabarit du livre.

## Étape 6 : choisir et concevoir le MVP ou l'expérience

Pour l'hypothèse en tête du backlog, deux questions, dans cet ordre :

1. Quelle est **la chose la plus importante à apprendre maintenant** (le plus gros risque) ? En
   général, c'est soit « est-ce que ça a de la valeur ? », soit « est-ce que la mise en œuvre
   marche ? ».
2. Quel est **le moins de travail possible** pour l'apprendre ? La réponse est le MVP.

Choisis le type dans `references/experiences-mvp.md` (catalogue, quand l'utiliser, pièges). Règle
de proportion : l'effort investi suit les preuves déjà accumulées. Peu de preuves, artefact léger
(entretien, croquis, page d'atterrissage) ; preuves solides, prototype codé ou A/B test.

Puis rédige le **plan d'expérience** (`references/templates.md` § 6) :
- hypothèse testée et ce qu'on veut apprendre ;
- type d'expérience, public, canal de recrutement ou de trafic, durée ;
- ce qu'on mesure : un comportement (clic, inscription, retour, paiement) en priorité sur une
  déclaration d'intention, plus un volet qualitatif pour comprendre le « pourquoi » ;
- **critères décidés avant de lancer** : seuil de succès, seuil d'échec, zone grise et ce qu'on
  fera dans chaque cas (continuer, ajuster, abandonner) ;
- instrumentation vérifiée avant lancement ; précautions éthiques (fausse porte annoncée
  honnêtement, retrait rapide, éventuel geste envers les personnes concernées).

Livrable : `plan-experience-<nom>.md`. Un plan sans seuil fixé à l'avance est refusé : demande le
chiffre ou la réaction attendue avant de continuer.

## Étape 7 : concevoir à plusieurs

Si la solution n'est pas encore dessinée, propose un **design studio** (déroulé, minutage et
règles de critique dans `references/collaboration.md` § 1). Pour construire le board d'atelier
dans FigJam (feuilles six-up, vote, convergence), passe au skill `atelier-ideation-figma` en lui
donnant le problem statement, les proto-personas et les hypothèses comme cadrage. Pour une
idéation sans atelier : skill `brainstorming`.

Côté finition visuelle, rappelle l'intérêt d'un **petit style guide ou design system** : il permet
de régler la structure au tableau et de laisser couleurs, typo et composants se dérouler en
parallèle (contenu minimal dans `references/collaboration.md` § 2).

## Étape 8 : brancher la démarche sur le sprint

Selon la méthode de l'équipe (`references/collaboration.md` § 3) :
- un **thème** par hypothèse risquée, ouvert par un design studio court ;
- des **experiment stories** dans le même backlog que les user stories (hypothèse, tactique
  d'apprentissage, qui, effort), priorisées contre le reste ;
- un rendez-vous utilisateurs chaque semaine, même petit ;
- un backlog de discovery et un backlog de delivery si l'équipe travaille en double piste, en
  évitant de couper l'équipe en deux clans ;
- une ligne « dette UX » dans le backlog et une feuille de route par problèmes plutôt que par
  fonctionnalités pour parler aux parties prenantes.

## Étape 9 : recherche continue et légère

Propose le rythme hebdomadaire (préparation lundi à mercredi, tests jeudi, décision vendredi),
la recherche en binômes mixtes, la synthèse en équipe le jour même, et les sources gratuites de
signal (support client, analytics, recherche interne au site, retours spontanés). Détails dans
`references/collaboration.md` § 4. Pour écrire le guide d'entretien : skills `ux-research` ou
`uxr-preparation` ; pour synthétiser les notes : `uxr-synthese`. Après chaque série de tests,
reviens à l'étape 4 : mets à jour statut et certitude de chaque hypothèse, et les proto-personas.

## Livrables et rangement

Crée un dossier `lean-ux-<projet>/` (ou utilise celui qu'indique l'utilisateur) avec, selon ce qui
a été fait :

| Fichier | Contenu |
|---|---|
| `fiche-cadrage.md` | Fiche d'une page (étape 5) |
| `problem-statement.md` | Énoncé + version rejetée et pourquoi, si utile |
| `proto-personas.md` | 2 à 4 fiches, avec statut et questions à vérifier |
| `backlog-hypotheses.md` | Tableau d'hypothèses, énoncés testables, matrice, ordre de test |
| `plan-experience-<nom>.md` | Un fichier par expérience |
| `journal-apprentissages.md` | Résultats, décisions, hypothèses mises à jour (après les tests) |

En fin de séance, résume en 5 lignes : l'hypothèse testée en premier et pourquoi, l'expérience
choisie, le critère de succès, ce qui reste à valider avec l'équipe, la prochaine action datée.

## Option FigJam (si le MCP Figma est connecté)

Après livraison des fichiers Markdown, **propose** (sans l'imposer) de poser le travail dans
FigJam : fiche de cadrage en sections, tableau d'hypothèses, matrice risque × valeur en quatre
quadrants avec une sticky par hypothèse, proto-personas en quatre zones, plan d'expérience.

Si l'utilisateur accepte :
1. Charge les outils avec ToolSearch (`select:mcp__Figma__use_figma,mcp__Figma__create_new_file,mcp__Figma__whoami,mcp__Figma__create_session,mcp__Figma__get_figjam,mcp__Figma__get_screenshot`).
2. Charge les skills exigés par le connecteur avant tout `use_figma` : `figma:figma-use` et
   `figma:figma-use-figjam` (plus `figma:figma-create-new-file` pour un nouveau fichier).
3. Nouveau fichier FigJam (`whoami` pour le plan, puis `create_new_file`) ou lien
   `figma.com/board/...` existant (`get_figjam` pour ne rien écraser), puis `create_session`.
4. Construis : une section par livrable, consignes en texte, contenus de l'équipe en stickies ; une
   couleur par famille d'hypothèse ; la matrice en 4 sections nommées. Vérifie avec
   `get_screenshot` et donne le lien.

MCP Figma absent : dis en une phrase que les fichiers Markdown se suffisent et peuvent être
collés dans n'importe quel tableau blanc. Pour un atelier complet animé dans FigJam, renvoie vers
`atelier-ideation-figma`.

## Règles

1. **Une étape à la fois.** Pose les questions de l'étape, produis le livrable, fais valider,
   passe à la suivante. Pas de cadrage complet déversé d'un bloc.
2. **Rien d'inventé présenté comme un fait.** Chiffres, segments, comportements non fournis par
   l'utilisateur sont marqués « hypothèse » ; un proto-persona n'est jamais présenté comme le
   résultat d'une étude.
3. **Pas de fonctionnalité sans résultat utilisateur ni résultat business.** Si l'utilisateur
   arrive avec une solution, remonte d'abord au problème qu'elle est censée résoudre.
4. **Une hypothèse, une fonctionnalité, un signal.** Une hypothèse à plusieurs fonctionnalités se
   découpe.
5. **Les critères de succès se fixent avant l'expérience**, jamais après avoir vu les chiffres.
6. **Le comportement prime sur l'opinion**, mais un chiffre sans le « pourquoi » qualitatif ne dit
   pas quoi changer : prévoir les deux.
7. **Le MVP le plus petit possible.** Si une expérience demande plus d'un sprint sans preuve
   préalable, propose une version plus légère.
8. **Honnêteté envers les utilisateurs** : pas de fausse porte qui collecte de l'argent ou des
   données sensibles sans le dire ; retrait dès que le seuil est atteint.
9. **Adapter les gabarits.** Ils sont des points de départ ; la formulation de l'équipe l'emporte.
10. **Français clair, sans jargon inutile.** Garder les termes consacrés (MVP, outcome, design
    studio) en les expliquant une fois.

## Limites

Lean UX convient mal là où on ne peut presque jamais mettre quelque chose devant des utilisateurs
réels (logiciel embarqué, mises en production rares) : dis-le et propose de concentrer les tests
sur des prototypes et des entretiens. En secteur réglementé, prévois d'inclure les fonctions
risque et conformité dès le cadrage, et de « commencer par la conversation, finir par la
documentation » exigée.

## Suites possibles

- Hypothèses validées, besoin d'un document d'exigences : `prd-from-sources` (en lui donnant le
  dossier `lean-ux-<projet>/` comme source ; les hypothèses non validées y restent des hypothèses).
- Préparer les entretiens de validation : `uxr-preparation` ou `ux-research`.
- Synthétiser les retours terrain : `uxr-synthese`.
- Animer le design studio dans FigJam : `atelier-ideation-figma`.
- Générer des idées de solution : `brainstorming`.
