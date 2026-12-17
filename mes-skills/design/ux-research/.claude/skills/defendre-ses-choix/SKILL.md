---
name: defendre-ses-choix
description: "Aide un designer UX/UI à faire adhérer un client ou des parties prenantes à ses choix de design. Prépare la présentation (chaque choix relié à un objectif, une donnée utilisateur ou un principe, restitution structurée, objections anticipées), aide à répondre aux retours (« je n'aime pas le bleu », « on peut agrandir le logo ? ») en trouvant le besoin derrière la demande, propose des options et dit quand céder ou tenir. Plutôt que d'argumenter seul, fait jouer le client : jeux de gamestorming pour aligner, prioriser et décider (ouvrir, explorer, clore). Documente les décisions (journal, compte rendu). Déclencheurs : présenter un design au client, défendre mes choix, justifier une maquette, retours client, objections, faire valider une maquette, atelier avec le client, aligner les parties prenantes, prioriser avec le client, gamestorming, journal de décisions."
---

# Défendre ses choix de design devant un client

Ce skill accompagne un designer UX/UI avant, pendant et après une présentation à un client ou à des parties prenantes. L'idée directrice : un choix se défend mieux quand le client a participé à le construire. On argumente quand il le faut, mais on cherche d'abord à **faire jouer** le client (co-construction, alignement, priorisation, décision) pour que la décision devienne la sienne autant que la tienne.

Source d'inspiration : *Gamestorming – Jouer pour innover*, de Dave Gray, Sunni Brown et James Macanufo (édition française). La structure ouvrir / explorer / clore et les principes de facilitation viennent du livre ; leur application à la relation client en design, les grilles de réponse aux objections et les templates sont des adaptations propres à ce skill. Les jeux sont décrits avec nos propres mots.

## Quand l'utiliser, et quand renvoyer ailleurs

Utilise ce skill quand l'utilisateur doit **convaincre, aligner ou faire décider** quelqu'un sur un design : revue de maquettes, présentation de direction artistique, comité de validation, retours écrits d'un client, désaccord entre parties prenantes, arbitrage de périmètre.

Renvoie vers un skill voisin si la demande porte surtout sur :
- générer des idées en équipe dans FigJam (brainstorming, brainwriting, Crazy 8, 6-to-1, storyboard, alignement design/dev) → `atelier-ideation-figma` ;
- une méthode d'idéation seule → `brainstorming` ;
- une semaine complète pour prototyper et tester → `design-sprint` ;
- prouver un choix par un test → `test-utilisateur` ; transformer un désaccord en hypothèse à vérifier → `lean-ux` ;
- synthétiser des entretiens pour nourrir l'argumentaire → `uxr-synthese`.

## Étape 1 : comprendre la situation (toujours)

Pose les questions avec AskUserQuestion si disponible, sinon en texte, en une ou deux salves. Ne repose pas une question dont la réponse est déjà dans la demande.

**Salve 1, le besoin :**
1. *Ce que tu prépares* : une présentation de design, une réponse à des retours reçus, un atelier avec le client, le compte rendu d'une réunion passée, ou tout le parcours.
2. *Le moment du projet* : cadrage, direction visuelle, maquettes basse fidélité, maquettes finales, recette.
3. *Le format* : présentiel, visio, retours écrits (mail, commentaires Figma), et le temps disponible.

**Salve 2, le contexte :**
- Le projet en deux phrases, l'objectif business et l'objectif utilisateur s'ils sont connus.
- Qui sera là : rôles, qui décide vraiment, qui influence, qui risque de bloquer (pas besoin de noms).
- Ce que tu sais des utilisateurs : recherche, tests, analytics, retours du support.
- Les choix que tu crains de devoir défendre, ou les retours déjà reçus, tels quels.
- L'historique : décisions déjà validées, tensions passées, contraintes (marque, technique, budget, délai, accessibilité).

S'il manque l'objectif du projet, dis-le franchement : sans objectif partagé, chaque discussion devient une affaire de goût. Propose alors de commencer par un jeu d'ouverture (voir Étape 4).

## Étape 2 : préparer la présentation

### 2.1 Cartographier l'audience

Avant de penser aux écrans, pense aux personnes.
- **Carte des parties prenantes** : place chaque rôle sur deux axes, pouvoir sur la décision et intérêt pour le projet. Fort pouvoir et fort intérêt : à impliquer dans les choix. Fort pouvoir et faible intérêt : à tenir satisfait, avec un message court. Faible pouvoir et fort intérêt : à consulter, ce sont souvent des alliés. Le reste : à informer.
- **Le pour et le contre du décideur** : mets-toi à sa place. Qu'est-ce qui ferait de sa journée une mauvaise journée ? De quoi a-t-il peur (budget, image de marque, sa hiérarchie, les ventes) ? Comment mesure-t-il sa réussite ? Les arguments qui portent sont ceux qui répondent à ces questions, pas ceux qui te plaisent.
- **Les 7 P de la réunion**, en check-list rapide : pourquoi on se réunit, ce qu'on veut avoir produit à la fin (une validation, une priorisation, une liste de retours triés), qui doit être là, le déroulé, les pièges (sujets à écarter, règles comme « pas de retours sur le contenu provisoire »), ce qu'il faut préparer, la logistique.

### 2.2 Ancrer chaque choix

Chaque choix visible doit pouvoir être rattaché à **au moins un ancrage** parmi trois :
1. **Un objectif** du projet (business ou utilisateur) validé en amont ;
2. **Une donnée utilisateur** : verbatim, observation de test, chiffre d'analytics, ticket support ;
3. **Un principe** reconnu : heuristique d'ergonomie, règle d'accessibilité (RGAA, WCAG), convention de la plateforme, charte de la marque, contrainte technique.

Produis le **tableau de justification** (modèle dans `references/templates.md`) : choix, ancrage, preuve, alternative écartée et pourquoi. Un choix sans ancrage est soit à documenter, soit à présenter comme une proposition ouverte. Ne le défends pas comme une évidence.

Ordre de force des ancrages face à un client : une donnée de ses propres utilisateurs pèse plus qu'un principe général, qui pèse plus qu'une préférence d'expert. Le goût personnel du designer n'est jamais un ancrage.

### 2.3 Structurer la restitution

Construis la présentation comme une **chaîne de questions** que l'audience se pose, dans l'ordre où elle se les pose :
1. **Le lien** : où en est-on, qu'a-t-on décidé ensemble la dernière fois, quel est l'objectif ? (rappeler l'objectif avant de montrer un écran)
2. **La focalisation** : qu'est-ce qui compte pour vous, qu'avons-nous appris des utilisateurs, quel parcours allons-nous regarder ?
3. **L'action** : qu'attend-on de vous aujourd'hui, sur quoi faut-il trancher ?

Règles de déroulé : montrer les écrans dans un parcours d'usage (un utilisateur, une tâche), pas en planche figée ; annoncer dès le début le type de retour attendu ; garder les alternatives écartées en annexe pour les sortir si la question vient. Trame complète dans `references/templates.md`.

### 2.4 Anticiper les objections

- **Pre-mortem en solo ou avec ton équipe** : « la réunion s'est mal passée, pourquoi ? ». Liste les causes, classe-les, prépare une réponse ou un jeu pour les trois premières.
- **Ethos, logos, pathos** : note de 1 à 10 ta crédibilité sur le sujet (qui parle, avec quelles preuves), la logique de l'argumentaire, et sa capacité à toucher (une histoire d'utilisateur, une citation, une vidéo de test). Renforce le point le plus faible.
- Pour chaque objection probable, prépare la question qui fait parler le besoin et deux options. Grilles toutes prêtes dans `references/objections-reponses.md`.

## Étape 3 : répondre aux retours

Quand un retour arrive (en réunion ou par écrit), applique cette séquence. Elle vaut pour « je n'aime pas le bleu » comme pour « on peut agrandir le logo ? ».

1. **Accueillir sans se défendre.** Remercie, note le retour mot pour mot. Ne réponds pas encore.
2. **Reformuler** pour vérifier : « si je comprends bien, ce qui vous gêne, c'est… ». Souvent le client corrige lui-même et précise.
3. **Chercher le besoin derrière la demande.** Une demande est une solution proposée par le client ; ton travail est de retrouver le problème. Questions utiles : « qu'est-ce que ça permettrait ? », « qu'est-ce qui vous fait dire ça ? », « pour qui est-ce important ? ». Deux ou trois « pourquoi » successifs suffisent, sans interrogatoire.
4. **Relier au cadre commun** : l'objectif, l'utilisateur cible, les décisions déjà prises ensemble.
5. **Proposer des options**, au moins deux, dont une qui répond au besoin autrement que la demande initiale. Indique pour chacune ce qu'elle coûte et ce qu'elle risque.
6. **Décider ou fixer comment on décidera** : tout de suite, après un test, ou par un jeu de priorisation. Puis consigner dans le journal de décisions.

### Céder, négocier ou tenir

| Situation | Attitude |
|---|---|
| Préférence esthétique sans impact mesurable, demandée par le décideur | **Céder**, proprement et sans rancune. Garde ton énergie pour ce qui compte. |
| Le retour révèle un vrai besoin que le design ne couvrait pas | **Céder sur le fond**, proposer ta propre réponse au besoin. |
| La demande dégrade l'usage mais le besoin est légitime | **Négocier** : une option qui sert le besoin sans le coût pour l'utilisateur. |
| Désaccord sur une hypothèse que personne ne peut prouver | **Tester** : test rapide, A/B, test de préférence. On remplace l'opinion par la donnée. |
| La demande casse l'accessibilité, une obligation légale, la sécurité ou un engagement pris avec les utilisateurs | **Tenir**, calmement, preuve à l'appui, et écrire le risque si le client maintient. |
| Le client maintient après avoir entendu le risque | Il décide, c'est son produit. **Consigne la décision et le risque signalé** dans le journal, puis exécute. |

Signes qu'il faut changer de méthode et faire jouer plutôt qu'argumenter : les mêmes objections reviennent, deux parties prenantes se contredisent, la discussion porte sur des goûts, personne n'ose trancher.

## Étape 4 : faire jouer le client

Un jeu crée un espace temporaire avec un but, des règles, des limites de temps et des artefacts visibles. Il permet au client de construire la décision au lieu de la subir. Tout jeu, et tout atelier, suit trois temps :

1. **Ouvrir** : faire émerger le plus d'idées, d'avis et d'informations possible. Pas de critique. Mot d'ordre : diverger.
2. **Explorer** : regarder, comparer, trier, tester des analogies, faire surgir ce qu'on n'attendait pas. Mot d'ordre : faire émerger.
3. **Clore** : choisir, prioriser, décider, répartir les actions. L'esprit critique revient. Mot d'ordre : converger.

### Principes de facilitation à appliquer

- **Séparer création et critique.** On ne juge pas une idée pendant qu'on la produit. Annonce le temps où l'on critiquera.
- **Fermer tout ce qu'on ouvre.** Un atelier qui ouvre sans conclure laisse le client frustré et sans décision. Même « on abandonne cette piste » est une clôture.
- **Allumer avec une bonne question** ou une phrase à compléter (« Pour nos clients, ce site doit avant tout… »). La formulation oriente tout le jeu.
- **Rendre les idées tangibles** : une idée par post-it ou par carte, affichée, déplaçable. On discute d'artefacts au mur, pas de personnes.
- **Un espace qui donne du sens** : grilles, axes, matrices, colonnes. La position d'un post-it porte une information.
- **Produire en silence, partager ensuite** : tout le monde contribue, pas seulement les plus à l'aise à l'oral ou les plus gradés.
- **Une monnaie limitée pour choisir** : gommettes, budget fictif. La rareté force les arbitrages.
- **Rester neutre** quand tu animes : tu facilites la décision, tu ne la prends pas. Si tu dois défendre ta proposition, fais-le avant ou après le jeu, pas pendant.
- **Adapter en cours de route** : si un jeu ne prend pas, passe à un autre. L'objectif compte, pas le jeu.

### Choisir le jeu

| Situation avec le client | Jeux conseillés (fiches dans `references/jeux-client.md`) |
|---|---|
| On ne parle pas du même problème | Dessiner le problème, Carte d'empathie |
| Les parties prenantes ne sont pas d'accord entre elles | Spectre des opinions, Consensus à cinq doigts |
| Lancement de projet, ambitions floues | En couverture !, Pre-mortem |
| Direction visuelle, débat de goûts | Mood board, Produit Pinocchio, Glossaire visuel |
| Le client veut tout mettre en avant | Fabrique de la boîte, Test des 100 euros |
| Insatisfaction diffuse sur un existant ou une maquette | Hors-bord, Plus/Delta |
| Trop de demandes, il faut arbitrer | Test des 100 euros, Matrice effort/impact |
| Fin d'atelier, passer à l'action | Qui/Quoi/Quand, Consensus à cinq doigts |

Les enchaînements types (atelier de lancement, atelier de direction visuelle, revue de maquettes participative, arbitrage du périmètre) sont détaillés à la fin de `references/jeux-client.md`.

Si l'utilisateur veut monter l'atelier dans FigJam et que le MCP Figma est connecté, propose de construire le board (zones Ouvrir / Explorer / Clore, stickies, gommettes) en t'appuyant sur le skill `atelier-ideation-figma` pour la partie technique.

## Étape 5 : documenter les décisions

Une décision non écrite sera rediscutée. Après chaque réunion ou atelier :
- **Journal de décisions** : une ligne par décision, avec la date, qui a décidé, les options envisagées, la raison, l'ancrage, le risque signalé si le client a choisi contre l'avis du designer, et ce qui pourrait faire revenir dessus.
- **Registre des retours** : chaque retour reçu, reformulé, avec le besoin identifié et son statut (intégré, adapté, refusé avec raison, à tester).
- **Compte rendu** envoyé dans les 24 heures : objectifs rappelés, décisions, retours traités, points ouverts, actions Qui/Quoi/Quand, prochaine échéance. Joindre les photos ou captures des artefacts produits en atelier.

Modèles dans `references/templates.md`. Le compte rendu se conclut par une phrase de validation tacite (« sans retour de votre part d'ici [date], nous considérons ces décisions comme validées »).

## Format de sortie

Selon le besoin exprimé, produis en Markdown un ou plusieurs de ces livrables :
- **Kit de présentation** : carte des parties prenantes, tableau de justification des choix, trame de restitution, fiche d'objections anticipées ;
- **Réponse à des retours** : pour chaque retour, reformulation, besoin probable, questions à poser, options, recommandation (céder, négocier, tester, tenir), et si besoin un brouillon de mail ;
- **Plan d'atelier** : objectif, participants, déroulé minuté Ouvrir / Explorer / Clore, consignes à lire, matériel, livrable attendu ;
- **Documentation** : journal de décisions, registre des retours, compte rendu.

Termine par deux ou trois prochaines étapes concrètes.

## Règles de conduite

- **Le client n'est pas un adversaire.** Le but n'est pas de gagner un débat mais d'obtenir le meilleur produit et une décision assumée par tous.
- **Parler des utilisateurs, pas de soi** : « les personnes testées ont… » plutôt que « je trouve que… ».
- **Ne jamais inventer de preuve.** Si aucune donnée n'existe, dis-le et propose de la produire (test, analytics, recherche).
- **Être honnête sur les choix faibles** : un choix sans ancrage se présente comme une hypothèse.
- **Signaler les risques par écrit**, sans dramatiser, surtout pour l'accessibilité et les obligations légales.
- **Écrire en français clair**, phrases courtes, ton professionnel et bienveillant.

## Références

| Besoin | Fichier |
|---|---|
| Fiches des 15 jeux (quand, durée, déroulé, piège) et enchaînements types | `references/jeux-client.md` |
| Retours clients fréquents : besoin caché, questions, options, céder ou tenir | `references/objections-reponses.md` |
| Trame de présentation, tableau de justification, journal de décisions, registre des retours, compte rendu, mail de suivi | `references/templates.md` |
