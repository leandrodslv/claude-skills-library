# Référence — Choisir la bonne méthode de recherche

> Source d'inspiration : *UX Research: Practical Techniques for Designing Better
> Products*, David Farkas et Brad Nunnally (O'Reilly), chapitres 2 à 5 et 15.
> Synthèse et adaptation, complétées par les pratiques courantes du métier.
> Section 4 bis : complétée à partir de *Méthodes de design UX : 30 méthodes
> fondamentales pour concevoir et évaluer les systèmes interactifs*, Carine
> Lallemand et Guillaume Gronier (Eyrolles, 2016), reformulé.

À lire avant de générer un guide ou un questionnaire quand l'utilisateur n'a pas
fixé la méthode, ou quand la méthode demandée semble mal adaptée à la question.

---

## 1. Partir de la question, pas de la méthode

Écrire la question de recherche en une phrase, puis identifier ce qu'elle cherche :

| La question porte sur… | Nature | Familles de méthodes adaptées |
|---|---|---|
| **Combien, quand, où, quel parcours** (abandon, fréquence, appareil) | Mesure | Analytics, enquête, test A/B, tests de navigation |
| **Pourquoi, comment, ce que vivent les gens** (motivations, contournements) | Compréhension | Entretien, observation en contexte, étude journal |
| **Est-ce que ça marche** (une interface, un parcours, des libellés) | Évaluation | Test utilisateur → skill `test-utilisateur` |
| **Qui** sont les utilisateurs, **pourquoi** ils agissent ainsi | Les deux | Combiner une méthode qualitative et une quantitative |
| **Comment les gens rangent l'information** | Structure | Tri de cartes (ouvert ou fermé), test d'arborescence |

Règle pratique : les chiffres disent **ce qui se passe**, pas **pourquoi** ni
**comment le corriger**. Les entretiens disent **pourquoi**, pas **combien**.

---

## 2. Situer le stade du projet

Trois grands moments, qui se chevauchent souvent :

| Stade | Objectif | Méthodes typiques | Orientation |
|---|---|---|---|
| **Cadrage / planification** | Comprendre l'espace du problème, repérer les opportunités | Recherche secondaire, analyse de paysage concurrentiel, revue heuristique de l'existant, entretiens parties prenantes, analytics existants | Exploratoire |
| **Découverte / exploration** | Comprendre les besoins, le contexte réel d'usage | Entretiens, observation en contexte (« à côté » de l'utilisateur pendant qu'il travaille), étude journal, conception participative, tri de cartes ouvert | **Génératif** |
| **Test / validation** | Vérifier qu'une solution fonctionne et la comparer à des objectifs | Test utilisateur modéré ou non modéré, test A/B, test d'arborescence, enquête de satisfaction, analytics avant / après | **Évaluatif** |

- **Génératif** : ouvrir des pistes, produire de la compréhension et des idées.
- **Évaluatif** : mesurer une solution existante ou proposée par rapport à des
  critères (taux de réussite, indicateurs clés, temps, satisfaction).

Un même projet enchaîne les deux en boucle : la validation fait émerger de
nouvelles questions de découverte, et inversement.

---

## 3. Les six critères de choix

Pour chaque méthode candidate, vérifier :

1. **La question** : la méthode y répond-elle vraiment ? (Un tri de cartes
   éclaire une structure, pas un enchaînement de tâches.)
2. **Les parties prenantes** : qu'est-ce qui les convaincra ? Des chiffres, ou
   le fait d'assister aux séances ? Veulent-elles valider une intuition, ouvrir
   un marché, prouver leur valeur en interne ?
3. **L'échantillon accessible** : peu de participants disponibles → qualitatif.
   Population large et accessible → enquête ou intercept possible.
4. **La localisation** : participants dispersés ou à l'étranger → distanciel,
   test non modéré, ou combinaison.
5. **Le budget** : analytics et outils en ligne coûtent peu ; une observation
   en contexte coûte cher (souvent 1 h 30 à 2 h par séance, plus le trajet).
6. **Le délai** : les méthodes quantitatives tournent « toutes seules » en
   parallèle ; les méthodes qualitatives demandent du temps de chercheur par
   participant.

**Le triangle délai / budget / périmètre** : on ne tient jamais les trois.
Demander lesquels sont non négociables et ajuster le troisième.

---

## 4. Tableau de repérage des méthodes

| Méthode | Quali / quanti | Stade | Taille indicative | Coût |
|---|---|---|---|---|
| Analyse de paysage concurrentiel | Quali | Cadrage | — | Faible |
| Revue heuristique (expert) → skill `audit-ergonomique` | Quali | Cadrage, validation | 1-3 évaluateurs | Faible |
| Analytics / données d'usage | Quanti | Cadrage, validation | Tout le trafic | Faible si déjà en place |
| Enquête / questionnaire | Quanti (+ quali) | Cadrage, validation | 100+ | Faible à moyen |
| Entretien semi-directif | Quali | Découverte | 5-8 par profil | Moyen |
| Observation en contexte | Quali | Découverte, validation | 5 à 50 selon le périmètre | Élevé |
| Étude journal (diary study) | Quali | Découverte, validation | 8-15 | Moyen |
| Tri de cartes | Quali ou quanti | Découverte, validation | 15-30 (quanti), 5-10 (quali) | Faible |
| Test d'arborescence | Quanti | Découverte, validation | 30-50 | Faible |
| Test utilisateur modéré | Quali (+ mesures) | Validation | 5 par profil et par itération | Moyen |
| Test utilisateur non modéré | Quali ou quanti | Validation | 5-20+ | Faible à moyen |
| Test A/B | Quanti | Validation | Trafic suffisant | Moyen |
| Oculométrie (eye tracking) | Quanti | Validation | Petit groupe, en labo | Élevé |
| Atelier parties prenantes / co-conception | Quali | Cadrage, découverte | 4-12 | Faible |

Tailles indicatives seulement : elles dépendent de la variété des profils et de
l'enjeu. En qualitatif, viser 3 à 5 personnes **par profil**, et s'arrêter quand
on entend les mêmes choses (saturation).

---

## 4 bis. Méthodes complémentaires : quand et pour quel livrable

Lallemand et Gronier organisent la démarche en cinq phases : **planification,
exploration, idéation, génération (conception), évaluation**. Les méthodes
ci-dessous complètent le tableau précédent.

### Planification
| Méthode | Quand l'utiliser | Livrable |
|---|---|---|
| Définition du projet (parties prenantes, objectifs, contraintes) | Tout début de projet, avant de choisir les méthodes | Fiche de cadrage : objectifs, utilisateurs visés, contraintes, critères de succès |
| Recrutement des participants | Dès qu'une méthode implique des utilisateurs | Screener, planning, base de volontaires → `uxr-preparation` |
| Cadre déontologique | Avant toute collecte | Consentement, règles d'anonymisation et de conservation |

### Exploration (comprendre les gens et leur contexte)
| Méthode | Quand l'utiliser | Livrable |
|---|---|---|
| Focus group (4 à 7 personnes, ~2 h) | Recueillir des opinions, des réactions croisées, faire émerger un vocabulaire ; **pas** pour évaluer l'utilisabilité | Synthèse des thèmes, points d'accord et de désaccord |
| Questionnaire exploratoire | Explorer des pratiques ou attitudes sur un public large avant de cibler | Résultats descriptifs + pistes à creuser en entretien |
| Sondes culturelles (kits envoyés sur des jours ou semaines) | Accéder à l'intime ou au quotidien difficilement observable ; nourrir l'inspiration | Corpus d'artefacts (photos, carnets, cartes) et pistes d'inspiration |

### Idéation (produire des idées)
| Méthode | Quand l'utiliser | Livrable |
|---|---|---|
| Brainstorming (10 à 60 min) | Générer beaucoup d'idées vite, en groupe, après l'exploration | Liste d'idées regroupées et priorisées → skill `brainstorming` |
| Cartes d'idéation | Relancer un groupe à court d'idées, appliquer des principes (UX, persuasion, jeu) | Idées structurées par carte ou principe |
| Design studio (cycles esquisser / présenter / critiquer) | Explorer vite plusieurs pistes d'interface avec une équipe pluridisciplinaire | Esquisses convergentes, pistes retenues |

### Génération (formaliser et concevoir)
| Méthode | Quand l'utiliser | Livrable |
|---|---|---|
| Carte d'expérience (experience map) | Représenter un parcours de bout en bout avec émotions et points de friction | Carte du parcours, moments critiques, opportunités |
| Personas | Synthétiser des profils issus de la recherche pour aligner l'équipe | 3 à 5 fiches personas fondées sur des données → `uxr-synthese` |
| Techniques génératives (collage, cartes, maquettes faites par les participants) | Faire exprimer des besoins latents, difficilement verbalisables | Artefacts des participants + analyse des besoins |
| Design persuasif | Concevoir pour encourager un comportement (santé, engagement) ; à évaluer avec une grille dédiée | Principes persuasifs retenus, garde-fous éthiques |
| Gamification | Motiver l'usage par des mécaniques de jeu, si le contexte s'y prête | Mécaniques retenues, liens avec les motivations observées |
| Conception d'icônes (recueil de représentations, test de compréhension) | Créer ou vérifier des pictogrammes sans texte | Icônes retenues + taux de compréhension |
| Maquettage (esquisse, wireframe, prototype) | Rendre une idée testable, du papier au prototype interactif | Maquettes au niveau de fidélité adapté au test prévu |
| Storyboarding | Raconter un scénario d'usage en images pour discuter d'un concept | Planches de scénario, usages clés |
| Tri de cartes (ouvert, fermé, inversé) | Organiser des contenus selon la logique des utilisateurs | Arborescence proposée, regroupements, libellés |
| Complétion de phrases | Recueillir vite des perceptions et attentes à l'écrit | Thèmes et vocabulaire des participants |

### Évaluation
| Méthode | Quand l'utiliser | Livrable |
|---|---|---|
| Évaluation experte (heuristiques, critères ergonomiques) | Avant de mobiliser des utilisateurs, ou faute de moyens ; à compléter par des tests | Liste de problèmes classés par gravité + recommandations → `audit-ergonomique` |
| Inspection cognitive (cognitive walkthrough) | Vérifier pas à pas qu'un nouvel utilisateur trouverait seul l'action à faire, sur des tâches précises | Tableau action par action des échecs probables |
| Test des 5 secondes | Vérifier la première impression et la compréhension d'un écran clé | Ce qui est retenu, compris, mal compris |
| Test du « coffre de voiture » (Steve Krug) | Vérifier vite qu'une page interne dit où l'on est et comment naviguer | Réponses aux 6 questions d'orientation par page → `test-utilisateur/references/test-leger.md` |
| Test utilisateur (dont guérilla, à distance, RITE, comparatif) | Observer l'utilisation réelle sur des tâches | Problèmes, gravité, métriques → `test-utilisateur` |
| Échelles d'utilisabilité (SUS, etc.) | Après un test ou en enquête, pour un score comparable | Score et comparaison entre versions |
| Échelles d'expérience (qualités pragmatiques et hédoniques) | Mesurer l'attrait, la stimulation, au-delà de l'efficacité | Profil UX du produit, comparaison |
| Évaluation des émotions (échelles visuelles, auto-évaluation) | Quand le ressenti est un enjeu (loisir, santé, marque) | Profil émotionnel par moment ou écran |
| Courbes d'évaluation UX | Retracer l'évolution du ressenti dans le temps, a posteriori | Courbes commentées, moments clés |
| Journal de bord UX | Suivre l'expérience sur des jours ou semaines d'usage réel | Évolution de l'expérience, incidents, moments forts → `uxr-preparation` (étude journal) |

---

## 5. Combiner les méthodes

**Ce qui marche :** pour une même question, associer une mesure quantitative et
une exploration qualitative.
- Parcours / workflow → analytics + observation en contexte
- Désirabilité / attentes → enquête + entretiens
- Structure de navigation → tri de cartes + test d'arborescence
- Personas → données d'usage (qui) + entretiens (besoins, motivations)
- Parcours client → étapes mesurées (temps, abandons) + émotions recueillies

Les résultats de l'une nourrissent les questions de l'autre.

**Ce qui marche mal :**
- Mélanger dans une même séance deux objectifs sans rapport (structure de
  l'information ET analyse de tâches) → prévoir deux pistes distinctes.
- Réutiliser une méthode pour une question qu'elle ne sait pas traiter.
- Se limiter à la seule méthode qu'on maîtrise.

Si une question imprévue surgit pendant une collecte, la noter et l'explorer
plutôt que l'ignorer parce que « ce n'était pas la méthode prévue ».

---

## 6. Faire de la recherche avec peu de budget

Les vrais freins sont souvent des excuses plutôt que l'argent :

| Excuse | Réponse |
|---|---|
| « On n'a pas encore d'utilisateurs » | Le produit résout un problème qui existe déjà : étudier comment les gens s'en sortent aujourd'hui (concurrents, solutions analogiques, bricolages). |
| « Tout le monde est utilisateur » | Non : découper en groupes selon comment, quand et pourquoi ils utiliseraient le produit. |
| « C'est confidentiel » | Accord de confidentialité, prototype sans marque ni nom de produit. |
| « Le public est trop restreint » | Un public restreint est plus facile à cibler : passer par les responsables ou les assistants qui gèrent les agendas. |

**Méthodes à faible coût** : recherche secondaire (skill
`uxr-recherche-secondaire`), analyse de paysage, revue heuristique, analytics
existants, test non modéré en ligne, tri de cartes en ligne, 5 entretiens à
distance, retours du support client.

**Gagner des alliés** (plus efficace qu'un budget) :
- Inviter les décideurs à **observer** les séances : ils vivent les « déclics »
  eux-mêmes et deviennent défenseurs plutôt que bloqueurs.
- Partager de courts débriefs au fil de l'eau (un message après chaque séance).
- Chiffrer ce que la recherche évite : une hypothèse fausse coûte du
  développement inutile.
- Terminer chaque étude en proposant la suivante (voir
  `uxr-synthese/references/restitution-parties-prenantes.md`).
