---
name: estimation-forfait
description: "Estime, chiffre et pilote un projet au forfait (design UX/UI, site web, application) en freelance ou en agence. Distingue estimation, cible et engagement, donne une fourchette avec niveau de confiance (cône d'incertitude), choisit la technique adaptée (décomposition en tâches design et dev, analogie, comptage, PERT 3 points, estimation de groupe, historique), traque les oublis (réunions, recette, allers-retours client, contenus, mise en ligne) et les biais, puis transforme l'estimation en devis : hypothèses, exclusions, nombre d'itérations, provision de risque, jalons, règles d'avenant. Suit le réel contre l'estimé, réestime, alerte tôt, gère le hors périmètre et prépare le bilan post-projet. Fournit tableau d'estimation, modèle de devis, tableau de suivi, checklist d'oublis et script pour « c'est trop cher ». Déclencheurs : estimer un projet, chiffrer, devis, forfait, combien de temps, combien ça coûte, planning, budget, dépassement, retard, hors périmètre, avenant, négocier un prix."
---

# Estimation au forfait : estimer, chiffrer, piloter

Ce skill aide un designer UX/UI qui fait aussi du développement web, en freelance ou en agence, à répondre honnêtement à « combien de temps ? » et « combien ça coûte ? », puis à tenir le forfait jusqu'à la livraison. Il produit des documents en Markdown, prêts à coller dans un devis, un tableur ou un outil de notes.

Sources d'inspiration : *Software Estimation: Demystifying the Black Art* de Steve McConnell, et *Software Estimation Without Guessing* de George Dinwiddie. Les idées sont reformulées avec nos propres mots et transposées aux projets de design et de web ; les modèles de devis, de suivi et de négociation sont des adaptations propres à ce skill.

## Quand l'utiliser

- Un prospect demande un prix ou un délai, même « à la louche ».
- Il faut transformer un brief, un cahier des charges ou un PRD en devis au forfait.
- Un projet en cours dérape, le client ajoute des demandes, ou une date paraît intenable.
- Le client trouve le devis trop cher, ou impose une date ou un budget.
- Un projet se termine et il faut en tirer des chiffres pour les prochains devis.

Si les exigences sont encore éparpillées dans des notes ou des documents, commence par le skill `prd-from-sources` : un PRD propre est la meilleure entrée pour une estimation. Ce skill ne rédige pas le PRD ; il le chiffre.

## Les règles de base (à garder en tête à chaque étape)

1. **Trois mots, trois choses.** L'*estimation* dit ce que le travail coûtera probablement, sans complaisance. La *cible* est ce que le client ou l'agence souhaite (une date, un budget). L'*engagement* est ce que tu promets par écrit. On négocie l'engagement et le périmètre, jamais l'estimation.
2. **Un chiffre seul est presque toujours une cible déguisée.** Une estimation honnête est une fourchette accompagnée d'un niveau de confiance et des hypothèses qui la soutiennent.
3. **Le cône d'incertitude.** Au premier appel, l'écart possible va de un quart à quatre fois le résultat final. Il ne se resserre que par des décisions : périmètre validé, maquettes validées, exclusions écrites. Ne prends pas d'engagement ferme tant que le cône est large ; vends plutôt une phase de cadrage.
4. **Les erreurs ne sont pas symétriques.** Un projet ne peut pas aller beaucoup mieux que prévu, mais il peut aller bien plus mal. Sous-estimer coûte beaucoup plus cher (rush, qualité, relation, marge) que surestimer. Ne sous-estime jamais volontairement pour décrocher un projet.
5. **Compter, calculer, juger en dernier.** Si tu peux compter quelque chose (pages, gabarits, écrans, composants, formulaires, intégrations), compte-le et multiplie par un ratio issu de tes projets passés. Le jugement pur vient en dernier recours.
6. **Celui qui fait estime.** Si un développeur, un rédacteur ou un autre designer réalise une partie, c'est lui qui l'estime. On ne rabote pas son estimation.
7. **Pas d'estimation à chaud.** Même un quart d'heure de réflexion améliore nettement le résultat. « Je te réponds d'ici [délai] avec une fourchette sérieuse » vaut mieux qu'un chiffre lâché en réunion, qui deviendra une promesse.
8. **La précision affichée doit refléter la précision réelle.** « 12 à 18 jours » est plus honnête que « 14,5 jours ». Deux chiffres significatifs suffisent.
9. **Le réel a toujours raison.** Quand le suivi contredit l'estimation, c'est l'estimation qui est périmée. On réestime, on prévient tôt, on ajuste le périmètre.
10. **Aucun taux ni prix de référence.** Le skill ne fournit ni taux journalier ni prix de marché. Les montants restent des variables : `[TJM]`, `[provision de risque %]`, `[acompte %]`, etc., remplies par l'utilisateur.

## Workflow

### Étape 0 : poser les questions de cadrage

Pose ces questions en une ou deux salves (avec AskUserQuestion si l'outil existe). Ne redemande pas ce qui figure déjà dans la demande.

1. **Ce que tu veux maintenant** : une estimation, un devis complet, un point d'étape sur un projet en cours, une préparation de négociation ou un bilan de fin de projet.
2. **Le projet** : type (site vitrine, e-commerce, application web ou mobile, refonte, design system, mission UX seule), livrables attendus, technologies ou outils imposés (CMS, framework, Figma).
3. **Les sources disponibles** : brief, cahier des charges, PRD, maquettes existantes, arborescence, site actuel, échanges avec le client.
4. **La décision qui dépend de l'estimation** : répondre à un appel d'offres, fixer un budget, choisir entre deux projets, savoir si une date est tenable. Elle détermine la précision nécessaire et le sens d'erreur acceptable.
5. **Les contraintes** : date imposée, budget annoncé, nombre d'interlocuteurs côté client, disponibilité réelle de l'équipe.
6. **L'historique** : projets comparables déjà réalisés, avec les jours réellement passés si possible.

### Étape 1 : situer la demande dans le cône

Repère où en est le projet et annonce la largeur de fourchette qui va avec (tableau complet dans `references/techniques.md`).

| Avancement du projet | Fourchette réaliste au mieux |
|---|---|
| Idée, premier échange | de 0,25 à 4 fois |
| Objectifs et périmètre général validés | de 0,5 à 2 fois |
| Exigences détaillées ou PRD validés | de 0,67 à 1,5 fois |
| Maquettes UI validées | de 0,8 à 1,25 fois |
| Conception technique détaillée faite | de 0,9 à 1,1 fois |

Ces écarts sont des minimums : un projet mal piloté reste au large même tard. Si la demande arrive au stade « idée », propose un **devis en deux temps** : un cadrage au forfait court (ateliers, arborescence, wireframes clés, PRD), puis un forfait de réalisation chiffré sur une base solide.

### Étape 2 : choisir la technique

Choisis selon ce que tu sais et ce que tu peux compter. Détails, formules et exemples dans `references/techniques.md`.

| Situation | Technique principale | Contrôle croisé |
|---|---|---|
| Projet proche d'un projet déjà fait | Analogie pièce par pièce | Comptage avec ratio historique |
| Périmètre listable (pages, écrans, gabarits) | Comptage puis calcul | Décomposition en tâches |
| Périmètre détaillé, besoin d'un devis serré | Décomposition en tâches (WBS) et estimation 3 points | Analogie |
| Projet très flou ou inédit | Tailles relatives (XS à XL), cadrage payant, exploration bornée dans le temps | Estimation de groupe |
| Plusieurs personnes impliquées | Estimation de groupe (delphi, planning poker) | Décomposition |
| Projet en cours | Projection à partir du rythme réel | Réestimation ponctuelle |

Utilise au moins deux techniques. Si elles convergent, la confiance monte. Si elles divergent fortement, cherche l'hypothèse qui les sépare au lieu de faire la moyenne.

### Étape 3 : décomposer et estimer en trois points

1. Découpe par **livrable ou tranche fonctionnelle** (« page produit maquettée, intégrée, testée ») plutôt que par phase (« design », « dev »), qu'on ne peut vérifier qu'à la fin.
2. Descends jusqu'à des tâches de deux jours au plus.
3. Pour chaque tâche : optimiste (O), probable (M), pessimiste (P), puis l'attendu PERT `(O + 4M + P) / 6`, et les hypothèses de la ligne.
4. Remplis le **tableau d'estimation** (modèle dans `references/devis-et-pilotage.md`, section 1).

### Étape 4 : chasser les oublis et les biais

Passe la décomposition au crible de la **checklist d'oublis** de `references/oublis-et-risques.md`. Les activités oubliées (réunions, allers-retours de validation, contenus, recette, mise en ligne, gestion de projet) font partie des premières causes de dépassement. Vérifie aussi l'optimisme, l'ancrage sur un chiffre entendu et la pression d'une date imposée. Termine par le contrôle de cohérence en fin de fichier.

### Étape 5 : agréger et choisir le niveau de confiance

- Additionne les **attendus**, jamais les optimistes ni les pessimistes : tout ne va pas bien (ni mal) en même temps.
- Calcule l'écart type global et les niveaux de confiance (formules dans `references/techniques.md`).
- Présente au moins le probable (50 %) et un niveau prudent (80 à 90 %). Pour un forfait, c'est toi qui portes le risque : le prix se bâtit sur le niveau prudent, pas sur le probable.
- Convertis l'effort en calendrier : durée = effort ÷ heures réellement productives par jour, plus les temps d'attente du client (validations, contenus). Un planning ne se comprime pas indéfiniment : au-delà d'environ un quart de réduction, on entre dans une zone irréaliste.

### Étape 6 : transformer l'estimation en devis

Utilise le **modèle de devis** (`references/devis-et-pilotage.md`, section 2). Il doit contenir au minimum :

- le périmètre en quantités (nombre de pages, de gabarits, d'écrans, de langues) ;
- les **hypothèses** écrites, sur lesquelles repose le prix ;
- les **exclusions** explicites ;
- le **nombre d'itérations** inclus par livrable et ce qu'on appelle une itération ;
- les **provisions** pour les postes très variables (exploration graphique, contenus), avec ce qui se passe au-delà ;
- les **jalons** avec livrables, validations et échéancier de paiement ;
- la **règle de changement** : toute demande hors périmètre est estimée puis validée par écrit avant d'être faite ;
- le calcul du prix : `jours au niveau de confiance retenu × [TJM] + [provision de risque] + [frais]`.

Propose si possible deux ou trois options (essentiel, recommandé, complet) : c'est le meilleur outil de négociation qui existe.

### Étape 7 : présenter et négocier

Présente une fourchette, ses hypothèses et ses principaux risques, puis l'engagement que tu proposes. Si le client conteste, applique `references/negocier.md` : comprendre ce qui fixe sa date ou son budget, proposer des options qui changent le périmètre et non l'estimation, et suivre le **script « c'est trop cher »**. Ne baisse jamais un prix sans retirer quelque chose.

### Étape 8 : piloter pendant le projet

Utilise le **tableau de suivi** et le **registre des demandes hors périmètre** (`references/devis-et-pilotage.md`, sections 3 et 4).

- Mesure l'avancement en livrables **terminés et validés**, pas en pourcentages ressentis.
- Pose un premier point de contrôle tôt (dans les 10 premiers pour cent du projet) et des **seuils d'alerte** : « si tel livrable n'est pas validé au [date], l'estimation est à revoir ».
- Quand un écart apparaît, le temps perdu ne se rattrape pas : projette le reste au rythme réel.
- Préviens le client dès que tu sais, avec des options. Une mauvaise nouvelle annoncée tôt est un problème de pilotage ; annoncée tard, c'est une crise de confiance.
- Toute nouvelle demande passe par le registre : dans le périmètre, ou avenant chiffré, ou report en phase suivante.

### Étape 9 : faire le bilan et nourrir l'historique

À la clôture, remplis la **fiche bilan** (`references/devis-et-pilotage.md`, section 5) : estimé contre réel par lot, ratios par unité (jours par gabarit, par écran), oublis constatés, temps d'attente client, demandes hors périmètre. Ajoute les oublis à la checklist. C'est cette fiche qui rendra le prochain devis plus juste.

## Livrables disponibles

| Livrable | Où le trouver |
|---|---|
| Tableau d'estimation 3 points (tâche, optimiste, probable, pessimiste, PERT, hypothèses) | `references/devis-et-pilotage.md`, section 1 |
| Modèle de devis avec hypothèses, exclusions, itérations, provisions, jalons, avenants | `references/devis-et-pilotage.md`, section 2 |
| Tableau de suivi estimé contre réel, avec seuils d'alerte | `references/devis-et-pilotage.md`, section 3 |
| Registre des demandes hors périmètre et message d'alerte au client | `references/devis-et-pilotage.md`, section 4 |
| Fiche bilan post-projet (historique) | `references/devis-et-pilotage.md`, section 5 |
| Checklist d'oublis pour projets design et web, biais, contrôle de cohérence | `references/oublis-et-risques.md` |
| Techniques, cône, formules PERT et niveaux de confiance | `references/techniques.md` |
| Questions de négociation, options, script « c'est trop cher » | `references/negocier.md` |

## Format de réponse attendu

- Commence par une phrase qui situe la demande dans le cône et dit ce que vaut l'estimation à ce stade.
- Donne la fourchette (probable et prudente) avant tout détail, en jours, avec les hypothèses clés juste en dessous.
- Mets les tableaux en Markdown ; les montants restent en variables tant que l'utilisateur ne les fournit pas.
- Termine par les trois risques principaux et la prochaine décision qui resserrera le cône.
- Si une information manque, ne l'invente pas : écris-la comme hypothèse à faire valider.

## Erreurs à éviter

- Donner un chiffre unique en premier rendez-vous ; il servira d'ancre pour toute la suite.
- Additionner les meilleurs cas de chaque tâche.
- Estimer seulement la production (maquettes, code) et oublier tout ce qui l'entoure.
- Gonfler en cachette chaque ligne au lieu de montrer une provision de risque explicite.
- Ajuster le résultat d'un calcul « parce qu'il paraît trop haut » : si le chiffre gêne, change les entrées (le périmètre), pas la sortie.
- Réutiliser une estimation faite pour un autre usage (ordre de grandeur pour un budget annuel) comme base d'un forfait.
- Accepter une demande « rapide » en cours de projet sans la noter au registre.

## Ce que le skill ne fait pas

Il ne donne ni taux journalier ni prix de marché, ne rédige pas de conditions générales de vente et ne remplace pas un conseil juridique ou comptable : les clauses du devis sont des pistes à faire relire. Il ne rédige pas le cahier des charges ni le PRD (voir `prd-from-sources`).
