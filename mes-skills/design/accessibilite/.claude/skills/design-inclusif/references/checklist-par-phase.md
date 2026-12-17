# Checklist d'inclusion par phase de projet

Synthèse reformulée à partir des livres cités dans `SKILL.md`. Cocher ce qui est fait, noter
« N/A » avec une justification si un point ne s'applique pas. Pour la conformité RGAA, la phase
« Développement et recette » renvoie aux skills dédiés.

---

## 1. Cadrage

- [ ] La vision du produit est écrite, et ses **hypothèses implicites** sur les personnes
      (humeur, temps, capacités, situation) sont listées et discutées.
- [ ] Les **moments à risque** du parcours (argent, santé, identité, perte, urgence, sécurité)
      sont identifiés.
- [ ] Le public visé inclut explicitement des personnes en situation de handicap, âgées, peu à
      l'aise avec le numérique ou la langue, en contexte contraint (réseau, appareil, lieu).
- [ ] L'équipe connaît ses **biais de capacité** et sait qui manque autour de la table.
- [ ] Une **politique d'inclusion et d'accessibilité** existe ou est prévue (voir section 8).
- [ ] Le budget intègre l'inclusion **dans chaque poste** (recherche, design, dev, test), pas en
      ligne séparée qu'on supprime en fin de projet.
- [ ] Les indicateurs de succès comprennent au moins un indicateur d'inclusion (taux de
      réussite des personnes utilisant une aide technique, abandons sur les moments à risque,
      plaintes ou contacts support liés à l'exclusion).

## 2. Recherche

- [ ] Des personnes concernées (handicaps, situations de stress, minorités du public) sont
      **recrutées et rémunérées** ; on conçoit avec elles, pas seulement pour elles.
- [ ] Le recrutement passe par des questions ouvertes et des relais de confiance (associations,
      équipes support), pas uniquement par un questionnaire filtrant.
- [ ] Les personnes utilisant des technologies d'assistance sont recrutées parmi le **public
      visé** et maîtrisent leur outil (on ne teste pas la prise en main du lecteur d'écran).
- [ ] Les entretiens laissent de la place : questions ouvertes, posture de débutant, silences
      acceptés, relances du type « racontez-moi la dernière fois que… », « comment avez-vous
      décidé ? », « qu'est-ce que ça représente pour vous ? », « qu'aimeriez-vous qu'il se
      passe ? ».
- [ ] L'observation en contexte (domicile, travail, déplacement) complète les entretiens.
- [ ] Les **contournements** observés sont collectés comme des indices de conception.
- [ ] Les données quantitatives servent à repérer où regarder ; les données qualitatives
      expliquent pourquoi.
- [ ] Le consentement est éclairé, la personne sait qu'elle peut arrêter à tout moment, une
      ressource d'aide est prévue si un sujet est douloureux.
- [ ] Les besoins des personnes sont **séparés des solutions techniques** qu'elles citent.

→ Préparation détaillée : `uxr-preparation`, `test-utilisateur` ; synthèse : `uxr-synthese`.

## 3. Conception

- [ ] Personas **réalistes** : situations, contraintes, émotions, aides techniques ; pas de
      persona « moyenne ». Au moins un persona en situation de stress.
- [ ] Spectre permanent / temporaire / situationnel appliqué aux fonctions clés
      (`principes-inclusion.md`).
- [ ] Atelier stress cases mené sur les parcours critiques (`stress-cases.md`).
- [ ] **Plusieurs manières de participer** pour chaque tâche clé (voir, entendre, lire, parler,
      toucher, déléguer à un proche).
- [ ] Solutions **intégrées** par défaut plutôt que modes séparés (texte lisible pour tous plutôt
      qu'un bouton « mode accessible »).
- [ ] Conventions respectées : ce qui ressemble à un bouton se comporte comme un bouton ;
      navigation qui n'a pas besoin de mode d'emploi.
- [ ] Information jamais portée par la couleur seule ; contraste vérifié
      (`color-contrast-checker`).
- [ ] Contrôle du mouvement prévu avant toute animation ; rien ne clignote.
- [ ] Chaque champ de formulaire est justifié par le **protocole de questions**
      (`formulaires-et-contenus.md`).
- [ ] Textes des moments sensibles relus à voix haute ; ton neutre là où il le faut.
- [ ] Les changements par rapport à l'existant sont accompagnés (repères, aide, transition).

## 4. Prototype et test

- [ ] Tests avec des personnes concernées, à chaque itération, pas seulement en fin de projet.
- [ ] Revue heuristique et **parcours cognitif** (se mettre dans la peau d'une personne qui
      découvre, tâche par tâche) sur les parcours critiques.
- [ ] Au moins un test en **condition de stress simulée**, avec consentement.
- [ ] **Assurance qualité émotionnelle** sur les fonctions automatiques (tags, souvenirs,
      recommandations) avec du contenu sensible.
- [ ] **Premortem** réalisé et ses scénarios traités ou assumés.
- [ ] Un **contradicteur désigné** (rôle tournant) a relu les choix.

## 5. Développement et recette

- [ ] Les **critères d'acceptation** des récits utilisateur incluent l'inclusion (exemples en
      section 7).
- [ ] La définition de « terminé » inclut : navigable au clavier, compatible lecteur d'écran,
      zoom à 200 %, textes relus, cas de stress vérifiés.
- [ ] Audit de conformité sur maquettes (`rgaa-figma-auditor`, corrections avec
      `rgaa-figma-fixer`) et sur code (`rgaa-checker`).
- [ ] Tests sur appareils anciens, connexion lente, navigateurs variés, sens de lecture
      droite-gauche si pertinent.
- [ ] Contenus alternatifs livrés en même temps que les médias (alternatives, sous-titres,
      transcriptions), pas « plus tard ».

## 6. Lancement et vie du produit

- [ ] Une **déclaration** d'accessibilité et d'inclusion indique ce qui est fait, ce qui ne l'est
      pas encore, et comment signaler un problème.
- [ ] Les canaux de retour sont **multiples** (écrit, téléphone, formulaire simple, relais
      associatifs) pour entendre aussi les voix absentes.
- [ ] Les retours liés à l'exclusion sont tracés, priorisés et suivis d'effet.
- [ ] Les **promesses** faites aux personnes consultées sont tenues, et on leur dit ce qui a
      changé grâce à elles.
- [ ] Chaque nouvelle fonction passe par la même checklist ; l'inclusion se maintient comme une
      hygiène, pas comme un projet ponctuel.
- [ ] Les campagnes et communications sensibles (fêtes, anniversaires, rétrospectives) offrent
      une désinscription ciblée.

---

## 7. Exemples de critères d'acceptation

Format : **Étant donné** [contexte], **quand** [action], **alors** [résultat attendu].

- Étant donné une personne qui navigue au clavier, quand elle parcourt le formulaire
  d'inscription, alors elle atteint et active chaque champ et bouton dans un ordre logique, avec
  un focus visible.
- Étant donné une personne qui a quitté le formulaire de déclaration à mi-parcours, quand elle
  revient dans les 7 jours, alors elle retrouve ses réponses déjà saisies.
- Étant donné une personne qui ne se reconnaît dans aucune option de genre, quand elle remplit son
  profil, alors elle peut ne pas répondre ou écrire sa propre réponse, sans blocage.
- Étant donné un paiement refusé, quand le message s'affiche, alors il explique les causes
  possibles sans accuser, propose un autre moyen de paiement et conserve le panier.
- Étant donné une personne ayant activé la réduction des animations dans son système, quand elle
  ouvre la page d'accueil, alors aucune animation de défilement ou de parallaxe ne se déclenche.
- Étant donné une fonction « souvenirs », quand un souvenir est proposé, alors la personne peut
  le masquer, exclure la période ou la personne concernée, et désactiver la fonction en deux
  actions maximum.
- Étant donné une personne qui demande la suppression de son compte, quand elle confirme, alors
  son profil devient invisible immédiatement et le message indique précisément ce qui sera
  supprimé et à quelle date.

## 8. Documentation à produire

- **Politique d'inclusion et d'accessibilité** : claire (compréhensible par toute l'équipe),
  hiérarchisée (ce qui est non négociable / ce qui est visé), testable (chaque engagement peut
  être vérifié). Elle dit aussi qui est responsable et comment les arbitrages sont tranchés.
- **Personas réalistes** et cartes de parcours avec scénarios de stress.
- **Protocole de questions** annexé à chaque spécification de formulaire.
- **Journal des décisions d'inclusion** : problème, options, choix, renoncements assumés et
  date de réexamen.
- **Charte de contenu** précisant les situations où le ton doit être neutre.

---

## 9. Convaincre une équipe ou une direction

### Comprendre avant d'argumenter

- Interroger les parties prenantes sur **leurs propres difficultés** (objectifs, pressions,
  indicateurs) et relier l'inclusion à ce qui les préoccupe déjà.
- Traduire en termes d'organisation : **gagner** (public élargi, fidélité, innovation),
  **économiser** (moins de contacts support, moins de reprises tardives coûteuses, moins
  d'abandons), **réduire les risques** (juridique, réputation, crise médiatique).

### Construire l'argument

| Élément | Contenu | Exemple |
|---|---|---|
| Affirmation | Ce qu'on propose | « Rendre facultatif le champ civilité » |
| Données | Ce qu'on a observé | « 12 % d'abandons sur cet écran, 40 réclamations par mois » |
| Lien | Pourquoi les données soutiennent l'affirmation | « Le champ bloque les personnes qui ne se reconnaissent pas dans les options » |
| Appui | Ce qui rend le lien crédible | Résultats de tests, retours support, normes |
| Limite | Jusqu'où l'argument tient | « Sauf pour les courriers juridiques où la civilité est imposée » |
| Réponse aux objections | Anticiper le contre-argument | « Le coût de développement est d'une demi-journée » |

### Faire ressentir

- Montrer de **courts extraits** de tests (vidéo, citations, avec consentement) : voir une
  personne bloquée convainc plus qu'un tableau.
- Organiser des tournées de présentation courtes auprès des équipes plutôt qu'un seul grand
  rapport.
- Pratiquer le « oui, et… » : partir de la proposition de l'autre et l'enrichir plutôt que de la
  contredire de front.
- S'appuyer sur des **relais** internes (support client, juridique, marque) qui portent le sujet
  avec vous.
- Mettre en place des **incitations** : l'inclusion figure dans les objectifs, les revues et
  les célébrations de l'équipe, pas seulement dans les discours.
- Viser le long terme : des engagements tenus, petits mais réguliers, valent mieux qu'une grande
  annonce sans suite.
