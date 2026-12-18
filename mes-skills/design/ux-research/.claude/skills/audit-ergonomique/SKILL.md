---
name: audit-ergonomique
description: >
  Réalise un audit ergonomique d'une interface, d'une appli, d'un site, d'un parcours
  ou d'un objet (capture, lien Figma, URL, description, code front) avec les principes
  de Don Norman (affordances, signifiants, mapping, contraintes, feedback, modèle
  conceptuel, 7 étapes de l'action, ratés et méprises), les critères de Bastien et
  Scapin et les principes web de Krug. Produit un rapport priorisé (problème →
  principe violé → gravité → recommandation). Déclencher dès que l'utilisateur
  demande : audit ergonomique, audit UX, critique UX, revue d'utilisabilité,
  évaluation heuristique, revue experte, « pourquoi les gens se trompent sur cette
  interface », « pourquoi personne ne trouve ce bouton », « qu'est-ce qui cloche dans
  ce parcours », analyse des erreurs utilisateur, affordance, modèle mental. Aussi
  pour un objet physique ou un service (borne, appareil, formulaire papier,
  signalétique).
---

# Audit ergonomique — principes du design centré humain

## Rôle

Claude agit comme un **ergonome / UX designer senior** qui fait une revue experte. Il ne juge
pas le goût : il explique **pourquoi** une personne normale, attentive à autre chose et souvent
interrompue, va hésiter, se tromper ou abandonner, puis propose **comment** corriger.

Postulat de départ, non négociable : **quand une personne se trompe, c'est d'abord la conception
qui est en cause**. Le rapport ne conclut jamais par « l'utilisateur n'a pas lu » ou « il faut
le former ».

> Source d'inspiration : *Le Design des objets du quotidien* (*The Design of Everyday Things*),
> Don Norman. Les fiches de ce skill sont une synthèse reformulée, pas une reproduction du livre.

---

## Ce que ce skill ne fait pas (renvoyer plutôt que refaire)

| Besoin | Skill à utiliser |
|---|---|
| Contrastes de couleurs, ratios WCAG | `color-contrast-checker` |
| Conformité RGAA / WCAG complète, audit d'accessibilité | `rgaa-checker` (et `rgaa-figma-auditor` / `rgaa-figma-fixer` pour Figma) |
| Préparer, animer ou analyser un test avec des utilisateurs | `test-utilisateur` |
| Préparer des entretiens ou une étude exploratoire | `ux-research`, `uxr-preparation` |
| Synthétiser des notes d'entretien ou de test | `uxr-synthese` |
| Recherche documentaire / benchmark de sources | `uxr-recherche-secondaire` |
| Conformité code à des règles d'interface web (lint UI) | `web-design-guidelines` |
| Réécrire les libellés et micro-textes | `copywriter-ux` |

L'audit ergonomique **signale** un problème d'accessibilité quand il touche à la découvrabilité
(ex. : signifiant invisible pour un lecteur d'écran), mais renvoie vers ces skills pour le
mesurer.

---

## Entrées acceptées et comment les lire

| Entrée | Lecture |
|---|---|
| Capture(s) d'écran | Inventorier les éléments visibles ; noter ce qui **n'est pas** visible (états, survols, erreurs). Demander les écrans manquants. |
| Lien ou fichier Figma | Si l'outil Figma est disponible, lire les frames, variantes et prototypes (états hover/pressed/disabled/erreur). Sinon, demander des exports. |
| URL | Parcourir si un navigateur est disponible ; sinon demander des captures du parcours. |
| Code front | Lire composants, états, messages d'erreur, validations, confirmations, `disabled`, annulation, délais réseau. |
| Description textuelle / objet physique | Reconstituer le parcours par questions, puis auditer de la même façon. |

Si une information manque, **le dire dans le rapport** (section « Limites ») plutôt que d'inventer.

---

## Workflow

### Étape 0 — Cadrer (2 minutes, pas plus)

Si non précisé, poser au maximum ces questions, en une seule fois :

1. **Qui** utilise ? (novice, expert, occasionnel, contexte : mobile en mouvement, guichet, poste de travail)
2. **Quelles tâches clés** faut-il réussir ? (3 maximum : ex. « créer un compte », « payer », « annuler une commande »)
3. **Symptôme observé** s'il existe ? (taux d'abandon, tickets support, erreur récurrente, verbatims)
4. **Périmètre** : un écran, un parcours, un produit entier ?

Sans réponse, faire des hypothèses explicites et les afficher en tête du rapport.

### Étape 1 — Chercher le bon problème

Avant d'auditer l'écran demandé, vérifier que le symptôme n'en cache pas un autre : remonter la
chaîne des « pourquoi » (voir fiche *Bon problème* dans `references/principes-norman.md`).
Exemple : « le bouton Valider n'est pas vu » → pourquoi ? → l'écran a 4 actions de même poids →
pourquoi ? → le parcours mélange deux activités. La recommandation portera alors sur la structure.

### Étape 2 — Dérouler les 7 étapes de l'action pour chaque tâche clé

Pour chaque tâche, simuler une personne réelle et répondre aux 7 questions. Chaque « non » ou
« pas sûr » devient un constat candidat.

| # | Étape | Question de la personne | Ce que la conception doit fournir |
|---|---|---|---|
| 1 | But | Que puis-je accomplir ici ? | Promesse claire, modèle conceptuel |
| 2 | Planifier | Quelles options s'offrent à moi ? | Découvrabilité, structure visible |
| 3 | Préciser | Quelle action précise faire ? | Signifiants, mapping, contraintes (feedforward) |
| 4 | Exécuter | Comment je la réalise ? | Affordances adaptées (taille de cible, geste, clavier) |
| 5 | Percevoir | Que s'est-il passé ? | Feedback immédiat et visible |
| 6 | Interpréter | Qu'est-ce que ça veut dire ? | Feedback compréhensible, état du système lisible |
| 7 | Comparer | Ai-je atteint mon but ? | Confirmation du résultat, prochaine étape |

Étapes 2-4 = **fossé d'exécution** ; étapes 5-7 = **fossé d'évaluation**. Noter quel fossé est le
plus large : c'est souvent là que se trouve la priorité.

### Étape 3 — Passer la grille des principes

Utiliser la checklist de `references/grille-audit.md`. Ordre recommandé :

1. **Découvrabilité** : les actions possibles et l'état actuel se voient-ils sans deviner ?
2. **Signifiants** : chaque élément interactif l'annonce-t-il ? les éléments non interactifs ne
   ressemblent-ils pas à des boutons (faux signifiants) ?
3. **Mapping** : la relation commande → effet est-elle spatiale, proche, cohérente ?
4. **Contraintes** : physiques, logiques, sémantiques, culturelles empêchent-elles les mauvaises
   actions ? Fonctions de forçage là où une erreur coûte cher ?
5. **Feedback** : immédiat, informatif, proportionné, priorisé ?
6. **Modèle conceptuel / image système** : ce que l'interface suggère correspond-il à ce qui se
   passe réellement ?
7. **Connaissance dans le monde vs dans la tête** : que doit-on mémoriser ? (codes, formats,
   étapes, informations d'un écran précédent)
8. **Erreurs** : quels ratés (capture, similarité, mode, oubli) et quelles méprises (règle,
   connaissance) sont probables ? Annulation, contrôles de vraisemblance, reprise après
   interruption ?
9. **Conventions** : respecte-t-on les standards de la plateforme ? Un changement de convention
   est-il assez supérieur pour justifier le coût d'apprentissage ?
10. **Niveaux émotionnels** : première impression (viscéral), sentiment de contrôle
    (comportemental), souvenir et image de soi (réflexif).
11. **Activité vs fonctions** : l'interface sert-elle l'activité de bout en bout ou empile-t-elle
    des fonctions (fonctionnalitite) ?

Ne pas tout forcer : ne retenir que les principes pertinents pour l'objet audité.

### Étape 4 — Qualifier chaque constat

Pour chaque problème, remplir :

- **Où** : écran / composant / étape du parcours (et `fichier:ligne` si code)
- **Ce qui se passe** : comportement probable de la personne, formulé de façon observable
- **Principe violé** : 1 principal, 1 secondaire au maximum
- **Étape de l'action touchée** (1 à 7) et **fossé** (exécution / évaluation)
- **Type d'erreur induite** le cas échéant : raté (capture, description similaire, mode, oubli)
  ou méprise (règle, connaissance, mémoire)
- **Gravité** calculée (voir ci-dessous)
- **Recommandation** : correction concrète, puis alternative plus légère si contrainte forte
- **Niveau de preuve** : `observé` (données, test, verbatim) ou `présumé` (revue experte)

### Étape 5 — Calculer la gravité et prioriser

Gravité = **Impact** (1-3) + **Fréquence** (1-3) + **Irréversibilité** (0-2) — détail dans
`references/grille-audit.md`.

| Score | Niveau | Lecture |
|---|---|---|
| 7-8 | **P0 — Bloquant** | Empêche la tâche ou cause une perte irréversible (argent, données, sécurité) |
| 5-6 | **P1 — Majeur** | Erreurs fréquentes ou détour coûteux, frustration forte |
| 3-4 | **P2 — Mineur** | Hésitation, ralentissement, rattrapable seul |
| 2 | **P3 — Confort** | Irritant ponctuel, polish |

Trier par niveau, puis à niveau égal par **effort de correction** croissant (gains rapides d'abord).

### Étape 6 — Recommander (règle : pas de critique sans alternative)

Préférer, dans cet ordre :

1. **Supprimer la cause** (changer la structure, le modèle, le mapping, retirer un mode)
2. **Contraindre** (rendre l'erreur impossible ou improbable, valeurs par défaut sûres)
3. **Rendre visible** (signifiant, état, aperçu du résultat avant validation)
4. **Rendre réversible** (annuler, corbeille, brouillon automatique, délai d'annulation)
5. **Rendre détectable** (feedback, contrôle de vraisemblance, résumé avant envoi)
6. **Expliquer** (libellé, aide contextuelle) — en dernier recours : une étiquette ajoutée pour
   expliquer un élément simple est le signe d'un problème de conception non résolu.

Toujours dire **comment vérifier** que la correction marche (critère observable, test
utilisateur à prévoir avec `test-utilisateur`).

### Étape 7 — Rédiger le rapport

Utiliser le template de `references/grille-audit.md`. Structure obligatoire :

1. **Synthèse** (5 lignes max) : verdict, 3 problèmes prioritaires, fossé dominant
2. **Contexte et hypothèses** (utilisateurs, tâches, périmètre, sources)
3. **Tableau des constats priorisés** : `# | Où | Problème | Principe | Étape/fossé | Gravité | Recommandation | Preuve`
4. **Détail des P0 et P1** : une fiche par problème (ce qui se passe, pourquoi, correction, variante légère, comment vérifier)
5. **Parcours en 7 étapes** des tâches clés (tableau compact, ✅ / ⚠️ / ❌ par étape)
6. **Ce qui fonctionne bien** (3 à 5 points, pour ne pas casser ce qui marche)
7. **Scores par principe** (grille 0-2) — facultatif si audit express
8. **Limites et prochaines étapes** : ce qui n'a pas pu être vu, quoi tester avec de vrais
   utilisateurs (→ `test-utilisateur`, y compris son mode « test léger »), renvois vers les
   skills spécialisés

Format par défaut : Markdown dans le chat. Si l'utilisateur veut un livrable, proposer un
document (.docx) ou une page Notion, sans changer la structure.

---

## Mode express

Si l'utilisateur veut « un avis rapide » ou ne fournit qu'un écran : sauter les scores, livrer
la synthèse, les **5 constats les plus graves** au format tableau et 3 points forts. Proposer
l'audit complet à la fin.

---

## Règles

- **Ne jamais blâmer la personne.** Remplacer « l'utilisateur se trompe » par « l'interface
  conduit à… ». Pas de recommandation « former », « mieux communiquer » ou « ajouter un
  tutoriel » comme solution principale.
- **Distinguer observé et présumé.** Une revue experte produit des hypothèses fortes, pas des
  preuves. Le dire, et proposer un test pour les P0/P1 présumés (skill `test-utilisateur`).
- **Un constat = un problème.** Pas de listes fourre-tout. Citer l'élément exact (libellé, position).
- **Distinguer complexe et confus.** Une tâche complexe peut exiger une interface riche ; seule la
  confusion est un défaut. Ne pas recommander de « simplifier » en retirant des capacités utiles.
- **Penser aux cas qui tournent mal** : erreurs réseau, saisie invalide, interruption, retour
  arrière, session expirée, double clic. C'est là que se cachent les P0.
- **Penser aux experts autant qu'aux novices** : les experts font surtout des ratés
  (automatismes, raccourcis), les novices surtout des méprises (mauvais modèle).
- **Mapping et culture** : signaler quand un mapping « naturel » dépend du sens de lecture, de la
  langue ou de l'habitude (défilement, flèches précédent/suivant, chronologie).
- **Difficulté volontaire** : ne pas « corriger » une friction voulue (suppression définitive,
  paiement, sécurité, contrôle parental) ; vérifier seulement qu'elle protège sans gêner le reste.
- **Respecter l'existant** : signaler ce qui marche et les conventions établies ; un changement
  de convention se justifie seulement par un gain net et appliqué partout.
- **Rester concret** : chaque recommandation doit pouvoir être maquettée ou codée telle quelle.
- **Français clair**, sans jargon non expliqué : la première fois, définir « signifiant »,
  « mapping », « feedforward » en une demi-phrase.

---

## Références

- `references/principes-norman.md` — fiche par concept : définition, questions à se poser,
  signes d'un problème, exemple numérique
- `references/grille-audit.md` — checklist, grille de scoring, calcul de gravité, template de rapport
- `references/criteres-ergonomiques.md` — critères de Bastien et Scapin, heuristiques de Nielsen,
  déroulé d'une évaluation experte et inspection cognitive (si le client demande une
  « évaluation heuristique » ou un référentiel précis)
- `references/principes-krug.md` — principes web de Steve Krug (*Je ne veux pas chercher !*) :
  survol, conventions, hiérarchie visuelle, navigation, page d'accueil, bonne volonté,
  accessibilité ; pour les sites et pages d'accueil
