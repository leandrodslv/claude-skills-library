# Product Design Research — module communautaire pour BMad Method v7

> Module communautaire, compatible avec BMad Method v7. Il n'est ni officiel ni approuvé par BMad Code, LLC.

Ce module ajoute à BMad Method ce qui lui manque : la **recherche utilisateur**. Il apporte un agent, **Echo**, UX Researcher (`bmad-agent-ux-researcher`), qui fournit la **preuve** : ce que les utilisateurs disent, font et réussissent, et la mesure d'une interface avec de vrais utilisateurs ou de vraies données. La **solution** reste à Sally, la UX Designer : écrans, `DESIGN.md`, `EXPERIENCE.md` et audit d'expert.

## À quoi il sert

- Préparer une étude à partir de la décision qu'elle doit éclairer, avec des hypothèses testables classées par risque et par certitude.
- Produire des instruments neutres : guide d'entretien avec screener et consentement RGPD, questionnaire, protocoles de test.
- Analyser les séances et en tirer des insights traçables jusqu'au `#id` du participant.
- Faire décider les équipes : restitution, objections, journal de décisions.
- Garder ce que l'équipe sait de ses utilisateurs dans un **registre de recherche**, avec un niveau de confiance pour chaque connaissance.

Les documents sont coachés par le moteur `bmad-facilitate`, ce qui apporte la reprise de session, la relecture par rubric et la vue HTML. Les chiffres (SUS, taux de réussite et intervalle de confiance, temps médian, gravité, significativité A/B, accord en tri de cartes, tree test) sont calculés par script, jamais estimés.

## Catalogue par famille

| Famille | Templates `bmad-facilitate` |
|---|---|
| Planifier | `research-plan` (hypothèses Lean UX, matrice risque × certitude), `secondary-research` (complète, express ou aucune : c'est à l'utilisateur de choisir ; web en lecture seule, sources notées de A à D avec URL) |
| Collecter | `interview-guide` (screener, quotas, consentement), `survey` |
| Comprendre | `research-synthesis`, `evidence-persona`, `jobs-to-be-done`, `empathy-map`, `journey-map`, `service-blueprint` |
| Architecture de l'information | `card-sort` (matrice de similarité), `tree-test` (taux de réussite, directness) |
| Évaluer | `usability-test` (think-aloud, SUS, gravité, variante légère à 3 participants), `preference-test`, `five-second-test`, `ab-test-readout` (Echo lit le résultat mais ne lance pas l'expérience), `ux-metrics` (HEART, objectifs, signaux et métriques) |
| Inclure | `inclusive-research` (personnes concernées, adaptations, stress cases) |
| Faire décider | `design-sprint` (5 jours, piloté par la recherche ; le prototype est fait par Sally), `prioritization-workshop` (matrice effort × impact, test des 100 €), `research-readout` (résumé décideurs, objections, journal de décisions) |
| Capitaliser | registre de recherche, `knowledge-review` (connaissances périmées depuis plus de 12 mois ou contredites) |

Le module fournit aussi des ingest-templates pour `bmad-ingest` (`research-interview`, `usability-session`) et une salle `bmad-party-mode`, **The Readout Room**, où l'on répète une restitution devant des parties prenantes sceptiques.

## Prérequis

- BMad Method v7, avec les skills `bmad` et `bmad-facilitate` (core-tools 7.0.0 ou plus récent).
- `uv`, pour les scripts.
- Recommandés : `bmad-ingest`, `bmad-party-mode`, et Sally et John (module `method`).

## Installation

```bash
npx skills add leandrodslv/claude-skills-library/bmad-modules/product-design/skills/product-design --skill '*'
```

Ensuite, demandez à `bmad` de lancer `bmad setup product-design`. La seule question posée porte sur l'emplacement du registre de recherche (par défaut `{project-root}/research`).

## Frontières

| Besoin | Qui |
|---|---|
| Recherche utilisateur, tests avec des utilisateurs ou des données | Echo |
| Écrans, flows, `DESIGN.md`, `EXPERIENCE.md`, audit UI d'expert, prototype de sprint | Sally (`bmad-agent-ux-designer`) |
| PRD, exigences, lancement d'expériences | John (`bmad-agent-pm`) |
| Marché, concurrence, business case | Mary (`bmad-agent-analyst`) |
| Découpage en tickets, backlog | Sofia (`bmad-agent-po`) |

Pour les citations, les insights portent un identifiant `INS-n`, les problèmes d'utilisabilité `P-n`, et les connaissances validées du registre `K-n`. Le PRD et `EXPERIENCE.md` les citent sous la forme `libellé (INS-3)`, avec un lien vers le fichier.

## Règles

- Les participants ne sont désignés que par un `#id`. Noms, contacts, formulaires signés et table de correspondance restent chez la personne qui recrute.
- Aucune donnée de recherche ni information interne ne part dans une requête web.
- Pas de pourcentage sur un échantillon qualitatif ni sur un test de moins de 10 personnes.
- Une connaissance ne passe en version validée qu'après confirmation humaine.

## Exemples de demandes

- « Echo, prépare une étude sur l'abandon au moment du paiement. »
- « Écris le guide d'entretien, avec le screener et le consentement. »
- « Voici les notes de mes 6 entretiens, fais la synthèse. »
- « Calcule le SUS et les taux de réussite de mon test. »
- « Que sait-on déjà sur la lecture de la grille tarifaire ? »
- « Prépare la restitution pour le comité, puis fais-moi répéter devant la Readout Room. »

## English (short)

A community module for BMad Method v7. It adds **Echo, the UX Researcher**. Echo plans hypothesis-led studies, writes neutral instruments (interview guide with screener and consent, survey, usability, card-sort, tree, preference and five-second tests), synthesises sessions into insights with stable `INS-n` ids, and builds evidence-based personas, JTBD, journey maps and service blueprints. Echo also reads A/B results, tracks UX metrics, runs research-led design sprints and readouts, and keeps a research record of `K-n` knowledge with confidence levels. Echo produces the evidence; Sally produces the solution. Install with the command above, then run `bmad setup product-design`. Requires `bmad` and `bmad-facilitate` 7.0.0 or newer, and `uv`.

## Licence

MIT. Voir [LICENSE](LICENSE). « BMad » est une marque de BMad Code, LLC et n'est pas couverte par cette licence.
