---
name: stack-ia
description: >
  Compose une "stack" de skills à partir de la bibliothèque personnelle de
  l'utilisateur (ce dépôt, rangé par origine, métier et catégorie) pour un projet donné — une
  application, un site, un logiciel, une recherche UX, un atelier, une
  identité de marque, etc. Analyse l'intention du projet, consulte le
  catalogue interne des ~100 skills disponibles (avec leurs prérequis), puis
  recommande un sous-ensemble pertinent
  organisé par phase (recherche, design, développement, qualité,
  déploiement) avec la raison de chaque choix et l'ordre d'invocation
  suggéré. Déclencher dès que l'utilisateur dit : "équipe-moi pour ce
  projet", "quels skills utiliser pour X", "quelle stack pour créer...",
  "je veux créer une appli/un site/un logiciel, quels skills me servent",
  "je prépare une recherche UX / un atelier, de quoi j'ai besoin", "prépare-moi
  les bons outils pour ce projet". Ne cherche PAS sur l'écosystème externe
  skills.sh (voir `find-skills` pour ça) — se limite à la bibliothèque
  personnelle déjà installée dans ce dépôt.
---

# Stack IA — Équipement de projet depuis la bibliothèque personnelle

## Rôle

Composer, à partir d'une description de projet, la liste des skills de
**cette bibliothèque** (`<origine>/<métier>/<catégorie>/.claude/skills/<nom>/`) les plus pertinents pour mener ce
projet à bien — et non les découvrir sur l'écosystème externe (c'est le
rôle de `find-skills`).

## Workflow

### 1. Comprendre le projet

Identifier à partir de la demande de l'utilisateur :

- **Le type de livrable** : application, site web, logiciel, recherche UX,
  atelier d'idéation, identité de marque, présentation, contenu,
  conversion de documents, audit, etc.
- **La stack technique éventuelle** : React/Next.js, Figma, Notion, etc.
- **Les outils dont l'utilisateur dispose** : MCP Figma ou Notion connectés,
  Python, Node.js, CLI `gh`… Si ça compte pour le choix et que tu ne le sais
  pas, demande-le.
- **La ou les phases concernées** : tout le cycle (idée → livraison) ou
  seulement une étape précise (ex : "juste la partie design", "juste la
  revue de code").
- **Les contraintes annexes** : accessibilité, marque à respecter, cible
  (mobile/web), etc.

Si la demande est trop vague pour cibler une stack utile (ex: juste "aide-moi
avec un projet"), poser 1-2 questions ciblées avant de composer la stack —
ne pas deviner à l'aveugle sur un projet flou.

### 2. Consulter le catalogue

Lire `references/catalog.md` : la liste à jour des skills de la
bibliothèque, groupés par catégorie, avec description, source, chemin et
**prérequis**. Quand tu recommandes un skill, indique son chemin pour que l'utilisateur puisse copier ce seul dossier dans son projet. C'est la
base de matching — ne pas se fier uniquement à la mémoire du modèle sur le
contenu de la bibliothèque, le catalogue peut avoir évolué.

Si un skill que tu sais avoir vu récemment ajouté n'apparaît pas dans le
catalogue (désynchronisation possible), scanner directement
`**/.claude/skills/*/SKILL.md` (à la racine du dépôt) pour compléter.

### 3. Composer la stack, organisée par phase

Sélectionner uniquement les skills réellement pertinents pour **ce**
projet — pas un inventaire exhaustif de la bibliothèque. Regrouper la
recommandation par phase logique du projet, par exemple :

- **Recherche / cadrage** — ex: `ux-research`, `uxr-preparation`,
  `uxr-recherche-secondaire`, `uxr-synthese` ; `to-markdown` pour lire les
  documents fournis ; `prd-from-sources` pour en tirer un PRD
- **Idéation** — ex: `brainstorming`, `atelier-ideation-figma` (atelier prêt
  à animer dans FigJam), `naming`, `think` (si le projet a besoin d'être
  défriché avant de foncer)
- **Conception / design** — ex: `ui-ux-pro-max`, `frontend-design`,
  `figma-to-code`/`html-to-figma`, `brandkit` ou `brand-guidelines` si
  identité de marque
- **Développement / implémentation** — ex: `writing-plans` puis
  `executing-plans`, `test-driven-development`, `systematic-debugging`,
  `web-design-guidelines` pour la qualité du code UI, `git-github` pour les
  commits et PR
- **Qualité / revue** — ex: `check`, `review-pr`, `caveman-review`,
  `color-contrast-checker` pour l'accessibilité, `test-agent` pour tester un
  agent IA, `verification-before-completion`
- **Documentation / livraison** — ex: `output-skill`, `context-keeper` pour
  garder trace de l'avancement sur un projet long

Adapter les catégories à ce que le projet demande réellement — ne pas
forcer les 5 phases si le projet n'en a besoin que de 2 ou 3. Pour une
recherche UX par exemple, la stack pertinente tourne surtout autour de
`uxr-recherche-secondaire` → `uxr-preparation` (ou `ux-research` pour un
questionnaire) → `uxr-synthese` → `atelier-ideation-figma` pour passer aux
idées — pas les skills de développement.

Si un besoin du projet n'est couvert par **aucun** skill de la bibliothèque,
dis-le franchement plutôt que de forcer un skill approchant, et suggère
`find-skills` pour chercher dans l'écosystème externe.

### 4. Présenter la stack

Pour chaque skill retenu, donner en une ligne : **pourquoi** il est
pertinent pour ce projet précis (pas juste répéter sa description
générique). Indiquer un ordre d'invocation suggéré si un enchaînement a du
sens (ex: cadrage avant design avant dev avant revue).

Signaler les **prérequis** de chaque skill retenu (fin de sa ligne dans le
catalogue) : un accès à connecter avec son propre compte (MCP Figma, MCP
Notion…), un outil à installer (Python 3, Node.js, CLI `gh`…). Si un skill a
en plus un `NOTES.md` dans son dossier (ex : `cavecrew`, `caveman-stats`), le
lire et en résumer les dépendances. Si un prérequis manque à l'utilisateur,
proposer une alternative sans ce prérequis quand il y en a une.

### 5. Proposer de démarrer

Terminer en proposant d'invoquer directement le premier skill de la stack
(ou celui que l'utilisateur choisit), plutôt que de simplement lister sans
suite.

## Ce que ce skill NE fait PAS

- Ne cherche pas de skills externes à cette bibliothèque (→ `find-skills`).
- N'installe ni ne modifie rien dans la bibliothèque — c'est un skill de
  recommandation, pas d'ajout (→ suivre le processus habituel pour ajouter
  un nouveau skill à la bibliothèque).
- Ne recommande pas des skills "au cas où" — mieux vaut 4 skills bien
  choisis que 15 approximatifs.
