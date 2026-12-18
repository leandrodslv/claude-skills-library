# Catalogue des skills de la bibliothèque

Référence interne pour le skill `stack-ia`. Générée à partir du README
principal — une ligne par skill, groupée par origine (mes skills / skills
importés) puis par métier et catégorie. Chaque skill se trouve dans
`<chemin 📁>/.claude/skills/<nom>/`. Si un skill récemment ajouté n'apparaît
pas ici, se rabattre sur un scan direct de `**/.claude/skills/*/SKILL.md`.

Chaque ligne se termine par les **prérequis** du skill (colonne « Prérequis »
du README) : « Aucun » = il suffit de Claude Code ; sinon, un accès (MCP Figma,
MCP Notion, serveur MCP `code-review-graph`…) ou un outil (Python 3, Node.js,
CLI `gh`…) que l'utilisateur doit avoir de son côté.

**Total : 102 skills.**

## 🧑 Mes skills

### 🎨 Design — Accessibilité
- **`color-contrast-checker`** (📁 `mes-skills/design/accessibilite`) — Analyse le contraste de couleurs d'une image (maquette, capture d'écran) et produit un rapport d'accessibilité WCAG/RGAA. _(source : Original (skill personnel))_ · **prérequis : Aucun**
- **`design-inclusif`** (📁 `mes-skills/design/accessibilite`) — Design inclusif : revue « qui est exclu », atelier stress cases, formulaires et contenus sensibles, checklist par phase ; renvoie aux skills RGAA pour la conformité. _(source : Original (skill personnel))_ · **prérequis : Aucun**

### 🎨 Design — UX Research
- **`ux-research`** (📁 `mes-skills/design/ux-research`) — Génère des guides d'entretien utilisateur et questionnaires UX complets en français. _(source : Original (skill personnel))_ · **prérequis : Aucun**
- **`uxr-preparation`** (📁 `mes-skills/design/ux-research`) — Prépare des entretiens UXR semi-directifs de A à Z et écrit dans Notion. _(source : Original (skill personnel))_ · **prérequis : Accès Notion (MCP Notion)**
- **`uxr-synthese`** (📁 `mes-skills/design/ux-research`) — Analyse et synthétise des notes d'entretiens (Dit/Fait/Ressent/Besoin, affinity mapping, insights, persona). _(source : Original (skill personnel))_ · **prérequis : Accès Notion (MCP Notion)**
- **`uxr-recherche-secondaire`** (📁 `mes-skills/design/ux-research`) — Mène une recherche secondaire UX (desk research) rigoureuse, sources notées par fiabilité. _(source : Original (skill personnel))_ · **prérequis : Recherche web**
- **`test-utilisateur`** (📁 `mes-skills/design/ux-research`) — Prépare, anime et analyse des tests d'utilisabilité (tâches, script, grille, SUS, gravité, rapport), mode test léger. _(source : Original (skill personnel))_ · **prérequis : Accès Notion (MCP Notion) pour l'écriture dans Notion**
- **`audit-ergonomique`** (📁 `mes-skills/design/ux-research`) — Audit ergonomique / évaluation heuristique (Norman, Bastien & Scapin, Krug) avec rapport priorisé. _(source : Original (skill personnel))_ · **prérequis : Aucun**
- **`lean-ux`** (📁 `mes-skills/design/ux-research`) — Lean UX : problem statement, hypothèses priorisées, proto-personas, MVP et plan d'expérience. _(source : Original (skill personnel))_ · **prérequis : Aucun (MCP Figma optionnel)**
- **`defendre-ses-choix`** (📁 `mes-skills/design/ux-research`) — Présenter et défendre ses choix de design devant un client, traiter les objections, jeux de co-décision (Gamestorming), journal de décisions. _(source : Original (skill personnel))_ · **prérequis : Aucun**

### 🤝 Handoff Design↔Dev
- **`figma-to-code`** (📁 `mes-skills/handoff-design-dev`) — Convertit une maquette Figma en code HTML/CSS, React ou Vue pixel-perfect. _(source : Original (skill personnel))_ · **prérequis : Accès Figma (MCP Figma)**
- **`html-to-figma`** (📁 `mes-skills/handoff-design-dev`) — Convertit des fichiers HTML/CSS en maquette Figma pixel-perfect via le MCP Figma. _(source : Original (skill personnel))_ · **prérequis : Accès Figma (MCP Figma)**

### 💻 Dev — QA / Agents
- **`test-agent`** (📁 `mes-skills/dev/qa-agents`) — Framework de test pour agents IA avec génération automatique de scénarios, exécution sandboxée et rapport détaillé. _(source : Original (aucun dépôt public identifié))_ · **prérequis : Aucun**

### 💻 Dev — Spécifications produit
- **`prd-from-sources`** (📁 `mes-skills/dev/specifications-produit`) — Rédige un PRD au format BMAD à partir de documents sources convertis en Markdown (exigences citées, questions ouvertes, rien d'inventé) ; un vérificateur (`check_prd.py`) contrôle sources, orphelins et références. Suite de `to-markdown`. _(source : Original (skill personnel))_ · **prérequis : Python 3**

### 💻 Dev — Sécurité
- **`securite-applicative`** (📁 `mes-skills/dev/securite`) — Sécurité applicative pour non-experts : exigences, threat model, revue priorisée, checklist de mise en ligne, réponse à incident (défensif). _(source : Original (skill personnel))_ · **prérequis : Aucun**

### 🔁 Autres / Transverse
- **`git-github`** (📁 `mes-skills/autres-transverse/git-github-accessible-aux-non-devs`) — Automatisation Git & GitHub de bout en bout : commits conventionnels, push/pull, branches, PR, issues, Actions, Dependabot, releases. Pensé pour rendre Git accessible à qui ne le maîtrise pas (designers, PM...), pas seulement aux devs. _(source : Original (skill personnel))_ · **prérequis : git + CLI `gh` connecté à GitHub**
- **`context-keeper`** (📁 `mes-skills/autres-transverse/productivite-perso`) — Crée, met à jour et restaure un fichier de contexte maître capturant l'état de tous les projets en cours pour reprendre instantanément dans n'importe quelle conversation. _(source : Original (skill personnel))_ · **prérequis : Aucun**
- **`stack-ia`** (📁 `mes-skills/autres-transverse/productivite-perso`) — Compose une "stack" de skills à partir de cette bibliothèque pour un projet donné. _(source : Original (skill personnel))_ · **prérequis : Aucun**
- **`brainstorming`** (📁 `mes-skills/autres-transverse/ideation-creativite`) — Facilitation de sessions de brainstorming/idéation (HMW, SCAMPER, Crazy 8s, brainwriting...), sélection automatique de la méthode adaptée. _(source : Original (skill personnel))_ · **prérequis : Aucun**
- **`naming`** (📁 `mes-skills/autres-transverse/ideation-creativite`) — Naming créatif pour projets, artistes IA/musicaux, agents IA et workflows — shortlist commentée avec taglines. _(source : Original (skill personnel))_ · **prérequis : Aucun**
- **`atelier-ideation-figma`** (📁 `mes-skills/autres-transverse/ideation-creativite`) — Construit dans FigJam un atelier d'idéation prêt à animer (brainstorming, brainwriting, sketching, alignement design/dev), synchrone ou asynchrone, avec le kit d'animation. _(source : Original (skill personnel))_ · **prérequis : Accès Figma (MCP Figma)**
- **`design-sprint`** (📁 `mes-skills/autres-transverse/ideation-creativite`) — Design sprint de 5 jours ou variantes : kit d'animation minuté, exercices, test du vendredi, tableau FigJam. _(source : Original (skill personnel))_ · **prérequis : Aucun (MCP Figma optionnel)**
- **`estimation-forfait`** (📁 `mes-skills/autres-transverse/gestion-de-projet`) — Estimer, chiffrer et piloter un projet au forfait : fourchettes, devis avec hypothèses et exclusions, suivi, négociation. _(source : Original (skill personnel))_ · **prérequis : Aucun**
- **`to-markdown`** (📁 `mes-skills/autres-transverse/conversion-de-fichiers`) — Convertit n'importe quel fichier (Word, PowerPoint, Excel, OpenDocument, RTF, PDF texte/scanné avec OCR, SVG et diagrammes → Mermaid, HTML, EPUB, e-mails, notebooks, JSON/XML/YAML, images, archives, dossiers) en Markdown fiable pour l'IA : contrôle qualité automatique, moteurs externes optionnels testés avant usage, lecture visuelle guidée pour les scans et schémas, 100 % local. _(source : Original (skill personnel))_ · **prérequis : Python 3 (outils externes optionnels)**

## 🌐 Skills importés

### 🎨 Design — UI / Product Design
> ⚠️ `ui-ux-pro-max` est une base de connaissances générale ; `taste-skill`,
> `taste-skill-v1`, `gpt-tasteskill`, `soft-skill`, `minimalist-skill` et
> `brutalist-skill` sont 6 variantes du même bundle (Leonxlnx/taste-skill)
> pour des directions esthétiques différentes — choisir celle qui
> correspond au projet plutôt que tout installer.

- **`ui-ux-pro-max`** (📁 `importes/design/ui-product-design`) — Base de connaissances massive UI/UX (styles, palettes, typographies, règles UX...). _(source : [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill))_ · **prérequis : Python 3**
- **`ui-styling`** (📁 `importes/design/ui-product-design`) — Interfaces accessibles avec shadcn/ui et Tailwind. _(source : [mrgoonie/claudekit-skills](https://github.com/mrgoonie/claudekit-skills))_ · **prérequis : Python 3 (scripts)**
- **`ui`** (📁 `importes/design/ui-product-design`) — Création d'interfaces distinctives orientées direction artistique. _(source : [tw93/Waza](https://github.com/tw93/Waza))_ · **prérequis : Aucun**
- **`soft-skill`** (📁 `importes/design/ui-product-design`) — UI premium, épurée et haut de gamme. _(source : [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill))_ · **prérequis : Aucun**
- **`minimalist-skill`** (📁 `importes/design/ui-product-design`) — Design éditorial inspiré de Notion et Linear. _(source : [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill))_ · **prérequis : Aucun**
- **`brutalist-skill`** (📁 `importes/design/ui-product-design`) — Interfaces radicales à inspiration brutaliste. _(source : [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill))_ · **prérequis : Aucun**
- **`taste-skill`** (📁 `importes/design/ui-product-design`) — Anti-slop frontend pour IA. _(source : [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill))_ · **prérequis : Aucun (générateur d'images optionnel)**
- **`taste-skill-v1`** (📁 `importes/design/ui-product-design`) — Version 1 du skill anti-slop frontend. _(source : [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill))_ · **prérequis : Aucun**
- **`gpt-tasteskill`** (📁 `importes/design/ui-product-design`) — Variante optimisée pour GPT/Codex. _(source : [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill))_ · **prérequis : Aucun**
- **`redesign-skill`** (📁 `importes/design/ui-product-design`) — Audit et amélioration d'interfaces existantes. _(source : [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill))_ · **prérequis : Aucun**
- **`impeccable`** (📁 `importes/design/ui-product-design`) — Ensemble de commandes de critique, polish et amélioration frontend. _(source : [pbakaus/impeccable](https://github.com/pbakaus/impeccable))_ · **prérequis : Node.js**
- **`imagegen-frontend-web`** (📁 `importes/design/generation-visuelle`) — Génération de maquettes web de référence. _(source : [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill))_ · **prérequis : Aucun**
- **`imagegen-frontend-mobile`** (📁 `importes/design/generation-visuelle`) — Génération de références mobiles iOS/Android. _(source : [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill))_ · **prérequis : Aucun**
- **`image-to-code-skill`** (📁 `importes/design/generation-visuelle`) — Pipeline image → analyse → implémentation frontend. _(source : [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill))_ · **prérequis : Aucun**

### 🎨 Design — Branding & Identité
- **`brandkit`** (📁 `importes/design/branding-identite`) — Génération de kits de marque complets. _(source : [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill))_ · **prérequis : Aucun**
- **`canvas-design`** (📁 `importes/design/branding-identite`) — Production d'œuvres visuelles, affiches et posters. _(source : [anthropics/skills](https://github.com/anthropics/skills) (officiel Anthropic))_ · **prérequis : Aucun**
- **`brand-guidelines`** (📁 `importes/design/branding-identite`) — Application de la charte visuelle officielle Anthropic. _(source : [anthropics/skills](https://github.com/anthropics/skills) (officiel Anthropic))_ · **prérequis : Aucun**

### 🤝 Handoff Design↔Dev
- **`figma-design-to-code`** (📁 `importes/handoff-design-dev/design-code`) — Transformation rigoureuse de designs Figma en composants réels. _(source : [figma/mcp-server-guide](https://github.com/figma/mcp-server-guide) (officiel Figma))_ · **prérequis : Accès Figma (MCP Figma)**
- **`stitch-skill`** (📁 `importes/handoff-design-dev/design-code`) — Workflow compatible Google Stitch. _(source : [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill))_ · **prérequis : Google Stitch (pour utiliser le résultat)**
- **`web-design-guidelines`** (📁 `importes/handoff-design-dev/revue-direction-artistique-code`) — Revue de code UI selon les Web Interface Guidelines (accessibilité, performance, UX — 100+ règles). _(source : [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) (officiel Vercel Labs))_ · **prérequis : Accès web (récupère les règles en ligne)**
- **`frontend-design`** (📁 `importes/handoff-design-dev/revue-direction-artistique-code`) — Design frontend distinctif et haut de gamme (direction artistique, typographie, choix qui évitent l'esthétique générique IA). _(source : [anthropics/skills](https://github.com/anthropics/skills) (officiel Anthropic))_ · **prérequis : Aucun**

### 💻 Dev — Méthodologie & discipline dev (Superpowers)
> Skills [obra/superpowers-skills](https://github.com/obra/superpowers-skills), sous licence MIT — plus `karpathy-guidelines` (auteur distinct).
> ⚠️ `superpowers-brainstorming` est le skill `brainstorming` d'origine du dépôt, renommé pour éviter la collision avec le skill personnel `brainstorming`.

- **`using-skills`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — Point d'entrée du wiki de skills — workflows obligatoires, outil de recherche, déclencheurs de brainstorming. · **prérequis : Aucun**
- **`superpowers-brainstorming`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — Affinage interactif d'idées par méthode socratique, avant tout code ou plan d'implémentation. · **prérequis : Aucun**
- **`writing-plans`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — Rédige des plans d'implémentation détaillés, en tâches digestes. · **prérequis : Aucun**
- **`executing-plans`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — Exécute un plan détaillé par lots, avec points de contrôle de revue. · **prérequis : Aucun**
- **`subagent-driven-development`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — Exécute un plan en dispatchant un sous-agent frais par tâche, avec revue de code entre chaque tâche. · **prérequis : Aucun**
- **`dispatching-parallel-agents`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — Utilise plusieurs agents en parallèle pour investiguer/corriger des problèmes indépendants. · **prérequis : Aucun**
- **`requesting-code-review`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — Dispatch un sous-agent reviewer pour vérifier une implémentation avant de continuer. · **prérequis : Aucun**
- **`receiving-code-review`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — Traite les retours de revue avec rigueur technique, sans accord de façade. · **prérequis : Aucun**
- **`using-git-worktrees`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — Crée des worktrees git isolés avec sélection intelligente du répertoire et vérifications de sécurité. · **prérequis : Aucun**
- **`finishing-a-development-branch`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — Options structurées pour merge/PR/nettoyage une fois l'implémentation terminée et testée. · **prérequis : git + CLI `gh`**
- **`remembering-conversations`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — Recherche sémantique/texte dans l'historique des conversations Claude Code passées. · **prérequis : Node.js (indexation, voir `INDEXING.md`)**
- **`systematic-debugging`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — Framework de debug en 4 phases — jamais de correctif avant d'avoir investigué la cause racine. · **prérequis : Aucun**
- **`root-cause-tracing`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — Remonte systématiquement la pile d'appels pour trouver le déclencheur d'origine d'un bug. · **prérequis : Aucun**
- **`defense-in-depth`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — Valide à chaque couche que traversent les données pour rendre les bugs impossibles. · **prérequis : Aucun**
- **`verification-before-completion`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — Exécute les commandes de vérification et confirme le résultat avant d'annoncer un travail terminé. · **prérequis : Aucun**
- **`test-driven-development`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — Écrit le test d'abord, le regarde échouer, puis écrit le minimum de code pour le faire passer. · **prérequis : Aucun**
- **`testing-anti-patterns`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — Ne jamais tester le comportement d'un mock, ni ajouter des méthodes test-only au code de prod. · **prérequis : Aucun**
- **`condition-based-waiting`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — Remplace les timeouts arbitraires par du polling de condition pour des tests async fiables. · **prérequis : Aucun**
- **`when-stuck`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — Redirige vers la bonne technique de résolution de problème selon le type de blocage. · **prérequis : Aucun**
- **`collision-zone-thinking`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — Force le rapprochement de concepts sans rapport pour révéler des propriétés émergentes. · **prérequis : Aucun**
- **`inversion-exercise`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — Inverse les hypothèses de base pour révéler des contraintes cachées et d'autres approches. · **prérequis : Aucun**
- **`meta-pattern-recognition`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — Repère les motifs qui apparaissent dans 3+ domaines pour trouver des principes universels. · **prérequis : Aucun**
- **`scale-game`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — Teste aux extrêmes (1000x plus grand/petit) pour exposer des vérités fondamentales. · **prérequis : Aucun**
- **`simplification-cascades`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — Cherche l'insight unique qui élimine plusieurs composants d'un coup. · **prérequis : Aucun**
- **`preserving-productive-tensions`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — Reconnaît quand un désaccord révèle un contexte précieux, plutôt que de forcer une résolution prématurée. · **prérequis : Aucun**
- **`tracing-knowledge-lineages`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — Comprend comment une idée a évolué dans le temps pour éviter de répéter d'anciens échecs. · **prérequis : Aucun**
- **`writing-skills`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — TDD appliqué à la documentation de process. · **prérequis : Aucun**
- **`testing-skills-with-subagents`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — RED-GREEN-REFACTOR pour la documentation de process. · **prérequis : Aucun**
- **`gardening-skills-wiki`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — Maintient la santé du wiki de skills — liens, naming, références croisées, couverture. · **prérequis : Aucun**
- **`sharing-skills`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — Contribue un skill en amont via branche et PR vers le dépôt upstream. · **prérequis : git + CLI `gh`**
- **`pulling-updates-from-skills-repository`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — Synchronise la bibliothèque locale avec les changements upstream. · **prérequis : Aucun**
- **`karpathy-guidelines`** (📁 `importes/dev/methodologie-discipline-dev-superpowers`) — 4 principes comportementaux dérivés des observations d'Andrej Karpathy. _(source : [forrestchang/andrej-karpathy-skills](https://github.com/forrestchang/andrej-karpathy-skills))_ · **prérequis : Aucun**

### 💻 Dev — Graphe de code / Review
> ⚠️ Nécessitent l'installation préalable du moteur **code-review-graph** ([tirth8205/code-review-graph](https://github.com/tirth8205/code-review-graph)).

- **`build-graph`** (📁 `importes/dev/graphe-de-code-review`) — Construction du graphe de connaissance. · **prérequis : Serveur MCP `code-review-graph`**
- **`debug-issue`** (📁 `importes/dev/graphe-de-code-review`) — Débogage guidé par le graphe. · **prérequis : Serveur MCP `code-review-graph`**
- **`explore-codebase`** (📁 `importes/dev/graphe-de-code-review`) — Exploration structurelle du code. · **prérequis : Serveur MCP `code-review-graph`**
- **`refactor-safely`** (📁 `importes/dev/graphe-de-code-review`) — Refactoring piloté par les dépendances. · **prérequis : Serveur MCP `code-review-graph`**
- **`review-changes`** (📁 `importes/dev/graphe-de-code-review`) — Revue d'impact des modifications. · **prérequis : Serveur MCP `code-review-graph`**
- **`review-delta`** (📁 `importes/dev/graphe-de-code-review`) — Revue des changements depuis le dernier commit. · **prérequis : Serveur MCP `code-review-graph`**
- **`review-pr`** (📁 `importes/dev/graphe-de-code-review`) — Revue complète de Pull Request. · **prérequis : Serveur MCP `code-review-graph`**

### 💻 Dev — Discipline de livraison
- **`output-skill`** (📁 `importes/dev/discipline-de-livraison`) — Force des livrables complets sans placeholders. _(source : [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill))_ · **prérequis : Aucun**

### 🔁 Autres / Transverse
- **`caveman`** (📁 `importes/autres-transverse/productivite-tokens-caveman`) — Mode de communication ultra-compressé (-65% de tokens en sortie), plusieurs niveaux d'intensité. _(source : [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman))_ · **prérequis : Aucun**
- **`caveman-commit`** (📁 `importes/autres-transverse/productivite-tokens-caveman`) — Génère des messages de commit ultra-compressés au format Conventional Commits. _(source : [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman))_ · **prérequis : Aucun**
- **`caveman-review`** (📁 `importes/autres-transverse/productivite-tokens-caveman`) — Commentaires de revue de code ultra-compressés, un par ligne. _(source : [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman))_ · **prérequis : Aucun**
- **`caveman-compress`** (📁 `importes/autres-transverse/productivite-tokens-caveman`) — Compresse des fichiers mémoire (CLAUDE.md, todos, préférences) en format caveman. _(source : [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman))_ · **prérequis : Python 3**
- **`caveman-help`** (📁 `importes/autres-transverse/productivite-tokens-caveman`) — Carte de référence rapide de tous les modes/skills/commandes caveman. _(source : [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman))_ · **prérequis : Aucun**
- **`caveman-stats`** (📁 `importes/autres-transverse/productivite-tokens-caveman`) — Affiche l'usage réel de tokens et les économies estimées de la session. _(source : [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman))_ · **prérequis : Node.js + hooks caveman installés**
- **`cavecrew`** (📁 `importes/autres-transverse/productivite-tokens-caveman`) — Guide de délégation à 3 sous-agents caveman-compressés. _(source : [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman))_ · **prérequis : Aucun**
- **`think`** (📁 `importes/autres-transverse/recherche-productivite-generale`) — Remise en question du problème et planification stratégique. _(source : [tw93/Waza](https://github.com/tw93/Waza))_ · **prérequis : Aucun**
- **`read`** (📁 `importes/autres-transverse/recherche-productivite-generale`) — Lecture de pages web et PDF. _(source : [tw93/Waza](https://github.com/tw93/Waza))_ · **prérequis : Aucun**
- **`learn`** (📁 `importes/autres-transverse/recherche-productivite-generale`) — Recherche structurée en plusieurs phases. _(source : [tw93/Waza](https://github.com/tw93/Waza))_ · **prérequis : Recherche web**
- **`write`** (📁 `importes/autres-transverse/recherche-productivite-generale`) — Réécriture de textes naturels et fluides. _(source : [tw93/Waza](https://github.com/tw93/Waza))_ · **prérequis : Aucun**
- **`check`** (📁 `importes/autres-transverse/recherche-productivite-orientee-dev`) — Revue de livraison avant merge ou release. _(source : [tw93/Waza](https://github.com/tw93/Waza))_ · **prérequis : Aucun**
- **`hunt`** (📁 `importes/autres-transverse/recherche-productivite-orientee-dev`) — Recherche systématique de causes racines. _(source : [tw93/Waza](https://github.com/tw93/Waza))_ · **prérequis : Aucun**
- **`health`** (📁 `importes/autres-transverse/recherche-productivite-orientee-dev`) — Audit de santé d'agents IA. _(source : [tw93/Waza](https://github.com/tw93/Waza))_ · **prérequis : Python 3 (pour certains contrôles)**
- **`academic-pptx-skill`** (📁 `importes/autres-transverse/presentation-communication`) — Structure des présentations académiques et de recherche. _(source : [Gabberflast/academic-pptx-skill](https://github.com/Gabberflast/academic-pptx-skill))_ · **prérequis : Skill `pptx` d'Anthropic**
- **`speech-script`** (📁 `importes/autres-transverse/presentation-communication`) — Génération de scripts de discours naturels et fluides. _(source : [sgharlow/claude-code-recipes](https://github.com/sgharlow/claude-code-recipes))_ · **prérequis : Aucun**
- **`find-skills`** (📁 `importes/autres-transverse/decouverte-de-skills-meta`) — Aide à découvrir et installer des skills de l'écosystème open. _(source : [vercel-labs/skills](https://github.com/vercel-labs/skills) (officiel Vercel Labs))_ · **prérequis : Node.js (`npx skills`)**
