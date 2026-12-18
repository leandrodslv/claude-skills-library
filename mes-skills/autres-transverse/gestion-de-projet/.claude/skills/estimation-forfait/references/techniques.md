# Techniques d'estimation

Boîte à outils détaillée pour les étapes 1 à 5 du skill. Les idées viennent des deux livres cités dans `SKILL.md`, reformulées et appliquées aux projets de design et de web.

## 1. Avant de calculer : quelle question, quelle précision ?

Une estimation sert une décision. Avant de compter quoi que ce soit, clarifie :

- **La décision** : accepter ou non le projet, fixer un prix ferme, donner un ordre de grandeur pour un budget, vérifier qu'une date est tenable, choisir entre deux pistes.
- **Le sens d'erreur acceptable** : pour un forfait, se tromper à la baisse coûte cher, donc on vise haut. Pour savoir si un projet mérite même d'être étudié, un minimum plausible suffit (« au moins 20 jours, donc hors de ton budget de 5 »).
- **La précision utile** : un ordre de grandeur (« entre un et trois mois ») suffit souvent pour décider de poursuivre. Inutile de détailler à la demi-journée une estimation qui servira à dire oui ou non.

Questions utiles à poser au client, formulées en « quoi » plutôt qu'en « pourquoi » pour ne pas le mettre sur la défensive :
- Qu'est-ce qui se passe si le site sort un mois plus tard ?
- Qu'est-ce qui pourrait attendre une deuxième version ?
- Qu'est-ce qui fixe ce budget ou cette date ?
- Qui valide, et en combien de temps en général ?

## 2. Le cône d'incertitude en détail

| Moment du projet | Ce qui est décidé | Écart minimal autour du résultat final |
|---|---|---|
| Premier contact | Une intention, un besoin vague | ×0,25 à ×4 |
| Cadrage validé | Objectifs, cibles, grandes fonctions, ce qui est exclu | ×0,5 à ×2 |
| Exigences validées (PRD, cahier des charges détaillé) | Liste des fonctions et contenus, contraintes | ×0,67 à ×1,5 |
| Maquettes UI validées | Écrans, gabarits, composants, comportements | ×0,8 à ×1,25 |
| Conception technique détaillée | Architecture, modèles de données, intégrations | ×0,9 à ×1,1 |

À retenir :
- Le cône décrit le **meilleur** cas d'un estimateur compétent. Il ne se resserre pas tout seul avec le temps, seulement avec des décisions.
- Exclure explicitement quelque chose est aussi une décision qui resserre le cône.
- Le flou du côté client (exigences qui bougent, interlocuteurs multiples) n'est pas un problème d'estimation mais de pilotage : on le traite par des règles d'avenant et des provisions, pas en élargissant indéfiniment la fourchette.
- Usage pratique : au stade du cadrage, une estimation ponctuelle de 20 jours se présente comme « 10 à 40 jours », et c'est le bon moment pour vendre une phase de cadrage plutôt qu'un forfait global.

## 3. Choisir sa technique : critères

- **Ce qui est estimé** : taille (combien de choses à produire), effort (jours), calendrier (date), prix.
- **Taille du projet** : en solo ou à deux, l'estimation individuelle par décomposition est le cœur ; en agence, les estimations de groupe et l'historique d'équipe prennent le relais.
- **Stade** : tôt, analogie et tailles relatives ; une fois les maquettes faites, décomposition fine ; en cours de projet, projection du rythme réel.
- **Précision nécessaire** : forfait ferme, décomposition plus deux contrôles ; ordre de grandeur, analogie seule.

Ordre de préférence pour les sources de données : tes chiffres sur **ce projet** (quand il a commencé), puis tes chiffres sur tes **projets passés**, puis des repères généraux. Des chiffres « du secteur » ne remplacent pas ton historique.

## 4. Décomposition en tâches (WBS)

**Comment découper**
- Par **tranche fonctionnelle** de préférence : « tunnel de commande maquetté, intégré, testé ». Chaque tranche se vérifie seule, ce qui permet de mesurer l'avancement.
- Par **composant** (header, grille produit, back-office) : pratique, mais les jonctions entre composants sont souvent oubliées.
- Par **phase** (recherche, design, dev, recette) : à éviter comme découpage principal, car on ne sait si la phase « design » est vraiment finie qu'au moment du développement.

**Granularité**
- Tâches de deux jours au plus, estimées au quart ou à la demi-journée.
- Pour un projet long vu de loin, 6 à 36 morceaux de taille comparable suffisent ; trop de morceaux noient l'estimation et donnent une fausse impression de précision.
- Estimer à plusieurs niveaux : gros blocs grossièrement pour l'ensemble, détail fin seulement pour les prochaines semaines.

**Les pièges**
- L'optimisme se répète sur chaque ligne : il ne se compense pas.
- Les interstices : mise en route, relecture, changement de contexte, préparation des fichiers, export. Chaque petite tâche a un coût minimal incompressible.
- Les petites pièces oubliées : la reprise des contenus de l'ancien site est un classique.
- Figer trop tôt une solution naïve parce qu'elle a été décomposée en premier.

**Squelette générique de décomposition d'un projet design et web**
1. Avant-vente et cadrage : ateliers, analyse de l'existant, benchmark, arborescence, PRD.
2. UX : parcours, wireframes, prototypes, tests utilisateurs.
3. UI : direction artistique, maquettes par gabarit et par taille d'écran, design system, états.
4. Contenus : collecte, rédaction, intégration, médias, traductions.
5. Développement : environnement, intégration des gabarits, fonctionnalités, back-office, intégrations tierces.
6. Qualité : tests multi-navigateurs et appareils, accessibilité, performance, recette et corrections.
7. Mise en ligne : hébergement, domaine, redirections, analytics, sauvegardes, formation.
8. Gestion de projet : réunions, comptes rendus, suivi, facturation.
9. Après livraison : garantie, corrections, transfert des sources.

## 5. Estimation trois points et PERT

Pour chaque tâche, trois valeurs : **O** (optimiste, tout se passe bien), **M** (le plus probable), **P** (pessimiste, plausible, pas catastrophique).

- Attendu par tâche : `E = (O + 4M + P) / 6`
- Variante si ton historique montre que tu es régulièrement optimiste : `E = (O + 3M + 2P) / 6`
- Astuce : la valeur qui te vient spontanément est en général proche de l'optimiste, pas du probable. Pense explicitement au pire plausible pour chaque ligne.

**Écart type par tâche**
- `σ = (P − O) / d`
- Le diviseur `d` dépend de ta calibration : si quasiment tous tes résultats réels tombent entre O et P, `d` vaut 6. Si environ 7 ou 8 sur 10 seulement y tombent (cas courant), `d` est plutôt autour de 2 à 2,6. Sans historique, reste prudent avec un petit diviseur.

**Agrégation**
- Effort total attendu = somme des `E`.
- Écart type total : pour une dizaine de tâches ou moins, `σ ≈ (somme des P − somme des O) / d` ; au-delà, `σ = racine carrée de la somme des σ²` de chaque tâche.
- Ne jamais additionner les optimistes pour donner un « minimum », ni les pessimistes pour un « maximum » : la probabilité que tout aille bien ou mal en même temps est infime.

**Niveaux de confiance (sur l'effort total)**

| Confiance | Formule |
|---|---|
| 50 % (probable) | E |
| 75 % | E + 0,67 σ |
| 84 % | E + σ |
| 90 % | E + 1,28 σ |
| 98 % | E + 2 σ |

Ces pourcentages ne valent que si les estimations individuelles sont calibrées. N'affiche pas « 90 % de confiance » au client sans historique pour l'étayer ; parle plutôt de « fourchette prudente ».

**Calibrer ses fourchettes** : la plupart des gens qui pensent donner une fourchette sûre à 90 % ont en réalité raison bien moins souvent. Vérifie sur tes projets passés combien de fois le réel est tombé dans ta fourchette, et élargis en conséquence.

## 6. Analogie

Pour un projet proche d'un projet déjà réalisé et dont tu connais les jours réels :

1. Récupère les chiffres réels du projet de référence, par lot.
2. Compare lot par lot (nombre de gabarits, d'écrans, d'intégrations, de langues).
3. Calcule le rapport de taille de chaque lot et applique-le à l'effort réel correspondant.
4. Additionne pour obtenir une estimation globale.
5. Vérifie les hypothèses : même type de technologie, même équipe, taille comparable (pas plus de trois fois plus grand ou plus petit), même type de client.

Ajustements possibles : multiplicatifs (« deux fois plus de gabarits ») ou additifs (« plus trois jours pour apprendre ce CMS que je ne connais pas »).

Méfie-toi de ta mémoire : on se souvient mal des heures supplémentaires, des réunions passées sur un autre budget ou des corrections après livraison. Seules les données notées pendant le projet sont fiables.

Aspects à comparer entre l'ancien et le nouveau projet :
- quantités : pages, gabarits, écrans, formulaires, intégrations, langues, volume de contenus ;
- exigences de qualité, d'accessibilité, de performance, de sécurité et de données personnelles ;
- familiarité avec la technologie, l'outil, le secteur ;
- relation client : un seul interlocuteur ou un comité, délai de réponse habituel, qui décide vraiment, ce que « terminé » veut dire pour lui ;
- interruptions et autres projets menés en parallèle.

## 7. Compter puis calculer

C'est souvent la technique la plus fiable pour le web. Trouve une unité **dénombrable tôt**, corrélée à l'effort, et dont tu as l'historique :

- design : gabarits de page, écrans par taille, composants du design system, états (vide, erreur, chargement) ;
- développement : gabarits intégrés, types de contenus du CMS, formulaires, intégrations API, rôles utilisateurs ;
- contenus : pages à rédiger ou migrer, médias à traiter, langues.

Calcul : `effort = nombre d'unités × ratio historique (jours par unité)`, par catégorie. Avec une vingtaine d'unités ou plus, les écarts se compensent bien. N'ajuste pas ensuite le résultat au jugé : si tu penses qu'il est faux, revois les comptes ou le ratio.

Sans historique, construis un ratio provisoire en chronométrant un premier gabarit ou un premier écran, puis révise-le au fil du projet.

## 8. Tailles relatives (affinité)

Pour un projet encore flou :

1. Liste 6 à 30 grands blocs fonctionnels.
2. Classe-les côte à côte du plus petit au plus gros, sans chiffres.
3. Regroupe-les en tailles (XS, S, M, L, XL) et garde une case « je ne sais pas » pour les blocs trop flous : ce sont les candidats à une exploration.
4. Fixe un rapport entre tailles (par exemple chaque taille vaut à peu près le double de la précédente) et un effort de référence pour une taille, tiré d'un bloc que tu connais bien.
5. Après le premier bloc réalisé, recalibre le rapport et l'effort de référence.

Les tailles servent aussi à trier le périmètre tôt : un bloc de forte valeur et de petite taille entre dans la version 1, un bloc de faible valeur et de grande taille part en version 2.

## 9. Explorations bornées et prototypes

Quand une inconnue bloque l'estimation (API mal documentée, CMS inconnu, animation complexe) :
- formule une **question précise** (« le plugin de paiement gère-t-il les abonnements ? ») ;
- fixe un **budget de temps** (une demi-journée, un jour) ;
- arrête-toi au budget, même sans réponse complète, et décide avec ce que tu sais.

Cette exploration peut être facturée à part, avant le forfait principal.

## 10. Estimation de groupe

**Version simple (agence, petite équipe)**
1. Chacun estime seul, sans voir les autres.
2. On révèle en même temps.
3. Les personnes aux extrêmes expliquent leurs hypothèses.
4. On réestime ; on cherche un accord, pas une moyenne.

L'erreur se réduit nettement par rapport à une estimation individuelle, surtout avec 3 à 5 personnes de profils différents (designer, développeur, chef de projet).

**Delphi large bande** : même principe, avec des tours anonymes animés par une personne neutre et, si besoin, quelqu'un chargé de jouer l'avocat du diable. Utile tôt dans le projet, sur un sujet nouveau ou risqué.

**Planning poker** : variante en cartes (par exemple 1, 2, 3, 5, 8, 13 et « ? ») pour des stories. Utile pour lancer la discussion ; pour prévoir à moyen terme, compter les stories terminées donne souvent un résultat aussi bon pour bien moins de temps.

**En freelance seul** : demande à un pair d'estimer à l'aveugle les trois postes les plus incertains, ou estime toi-même deux fois à quelques jours d'intervalle sans regarder la première estimation.

**Estimation d'expérience (coup d'œil)** : des personnes expérimentées qui révèlent simultanément un ordre de grandeur peuvent donner une bonne première approche, à condition de la vérifier ensuite par une autre technique.

## 11. Projection pendant le projet

- **Projection linéaire** : rythme observé (livrables terminés par semaine) prolongé jusqu'au périmètre total. Trace deux lignes, optimiste et pessimiste, plutôt qu'une seule.
- **Burn-up** : une courbe du travail terminé et une ligne du périmètre total. Quand le client ajoute des demandes, la ligne du périmètre monte : le graphique montre l'effet des ajouts sans débat. Si la ligne du périmètre monte plus vite que la courbe du travail fait, le projet ne finira pas sans arbitrage.
- **Simulation probabiliste** (de type Monte-Carlo) : utile pour une agence qui a beaucoup d'historique ; on simule des milliers de déroulements à partir des fourchettes et des délais observés. Pour un freelance, la projection linéaire à deux lignes suffit presque toujours.
- **Modèles maison** : un modèle avec coefficients (« complexité », « nouveauté ») ne vaut que s'il a été comparé au réel. Des coefficients trop ronds trahissent un modèle jamais vérifié.

## 12. Du jour idéal au calendrier

- **Effort idéal** : jours de travail concentré sur la tâche.
- **Effort planifié** : effort idéal majoré du temps non productif (mails, administratif, autres clients). Personne ne produit huit heures par jour ; note ton nombre réel d'heures productives `[H]` par jour.
- **Durée** : effort planifié plus attentes (validations client, réception des contenus, accès techniques). Dans beaucoup de projets web, l'attente pèse autant que le travail.
- **Compression** : raccourcir un planning augmente l'effort total (coordination, erreurs). Au-delà d'un quart de réduction environ, c'est irréaliste. Ajouter une personne tard dans le projet ralentit d'abord.

## 13. Combiner et converger

- Fais au moins deux estimations par des techniques différentes.
- Si elles sont proches, la confiance augmente. Si elles divergent, cherche l'hypothèse qui les oppose (un lot oublié, un ratio inadapté).
- Si plusieurs estimations convergent et que la cible du client est loin en dessous, ce sont les estimations qu'il faut croire ; l'écart est une information sur le risque, à traiter par le périmètre.
- Estime d'abord la taille, puis l'effort, puis le calendrier, puis le prix, dans cet ordre.
