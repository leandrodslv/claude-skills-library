# Stress cases — méthode, questions, exemples

Synthèse reformulée à partir des livres cités dans `SKILL.md`. Les exemples sont des situations
numériques génériques inventées pour illustrer, pas des cas tirés des livres.

---

## 1. Pourquoi parler de « stress cases » plutôt que de « cas limites »

- Qualifier une situation de **cas limite** revient à la ranger hors du périmètre : on décide
  implicitement qu'elle compte moins. Or ces situations sont fréquentes à l'échelle d'un service
  utilisé par des milliers de personnes, et ce sont souvent elles qui font le plus de dégâts.
- Un **stress case** est une situation réelle où la personne arrive avec peu de ressources
  (temps, attention, énergie, émotion, argent, réseau) et où un défaut du produit pèse lourd.
- Sous stress, les capacités cognitives baissent pour **tout le monde** : on lit moins, on
  comprend plus lentement, on se trompe plus. Un parcours qui fonctionne pour une personne
  détendue peut devenir infranchissable pour la même personne un mauvais jour.
- Principe : **concevoir d'abord pour la situation de stress** (« stress first »), puis vérifier
  que l'expérience reste agréable dans le cas nominal. L'inverse marche rarement.

### Distinguer l'urgent du confortable

| Le besoin est urgent | Le besoin est une amélioration |
|---|---|
| Résilier, signaler, récupérer un accès, déclarer un sinistre, annuler un paiement | Découvrir une fonction, personnaliser, monter en gamme |
| Priorité : aller vite, sans détour ni vente additionnelle | Place possible pour la découverte et la mise en avant |
| Ton : sobre, factuel, rassurant | Ton : peut être plus chaleureux ou ludique |

Un même écran mélange souvent les deux (une page « Mon compte » qui pousse une offre au-dessus
du bouton « Signaler une fraude »). Le repérer est une des premières sources de recommandations.

---

## 2. Atelier stress cases (90 à 120 minutes)

**Participants** : 4 à 8 personnes mêlant design, contenu, produit, développement, support client
(indispensable : le support connaît les situations réelles). Idéalement une ou deux personnes
concernées ou leurs représentants, avec consentement et rémunération.

**Matériel** : le parcours (maquettes, captures, ou parcours décrit), post-it ou tableau partagé,
la grille de la section 3.

**Règle d'ouverture** : on parle de situations, pas de personnes « à problème » ; on peut faire
une pause à tout moment ; aucun participant n'a à partager sa propre expérience difficile.

| Temps | Étape | Production |
|---|---|---|
| 10 min | **Nommer la vision implicite** : décrire la personne et le moment pour lesquels le parcours a été pensé (humeur, temps disponible, appareil, contexte) | Une phrase « Ce parcours suppose que… » |
| 15 min | **Lister les hypothèses** cachées dans cette vision : la personne est seule, a le temps, est contente, a un compte bancaire, comprend le vocabulaire, a un nom « standard », une famille « classique »… | 10 à 20 hypothèses |
| 15 min | **Renverser** chaque hypothèse : et si c'était l'inverse ? Imaginer la personne qui ressemble le moins à l'équipe | Une liste de situations opposées |
| 20 min | **Matrice personas × contextes** (section 3) : croiser 3 à 4 profils avec 3 à 4 contextes (heure, lieu, émotion, appareil) | 6 à 10 stress cases retenus |
| 25 min | **Parcourir** le produit écran par écran pour chaque stress case retenu, en notant les points de friction, les ruptures de parcours et les **manques de contenu** | Carte des points douloureux |
| 15 min | **Premortem** : « Le service a fait la une pour avoir blessé ou exclu quelqu'un. Que s'est-il passé ? » | 3 à 5 scénarios d'échec |
| 15 min | **Décider** pour chaque problème : changer le comportement par défaut, ajouter une issue (sortie, contact humain, saut d'étape), modifier le ton, supprimer une question, ou assumer et documenter un renoncement | Plan d'action priorisé |

Variante courte (45 min) : sauter la matrice, choisir directement 3 stress cases, parcourir,
décider.

---

## 3. Outils de l'atelier

### Matrice personas × contextes

Mettre en ligne des profils réalistes (pas des archétypes de marketing), en colonne des contextes.
Chaque case se lit : « Que vit cette personne à ce moment-là, et que lui demande le produit ? »

| | Fin de soirée, fatigué | Dans les transports, une main | Au milieu d'une crise | Sur un appareil partagé |
|---|---|---|---|---|
| Personne qui découvre le service | | | | |
| Personne habituée mais en difficulté financière | | | | |
| Proche qui agit pour quelqu'un d'autre | | | | |
| Personne qui utilise une aide technique | | | | |

### Questions de renversement

- Et si la personne venait d'apprendre une mauvaise nouvelle ?
- Et si elle remplissait ce formulaire pour quelqu'un qui est décédé, malade ou absent ?
- Et si elle n'avait que deux minutes, une batterie à 5 %, une connexion instable ?
- Et si quelqu'un d'autre lisait l'écran par-dessus son épaule ?
- Et si la réponse « évidente » à cette question n'existait pas pour elle (pas d'adresse fixe,
  pas de numéro de téléphone personnel, deux pays, deux noms, aucun genre listé) ?
- Et si le souvenir, la statistique ou l'image mise en avant rappelait un événement douloureux ?
- Et si elle n'avait pas choisi d'utiliser ce service (imposé par un employeur, une
  administration, une école) ?
- Et si elle se trompait, comment revient-elle en arrière ? Le saurait-elle ?
- Et si elle était en danger à cause de quelqu'un de proche qui a accès à son compte ou à son
  appareil ?

### Questions pour chaque écran du parcours

1. Qu'est-ce que la personne cherche **vraiment** à accomplir ici, dans son état du moment ?
2. Qu'est-ce que l'écran lui demande en plus (saisie, choix, lecture, décision) ? Est-ce
   indispensable maintenant ?
3. Que se passe-t-il si elle s'arrête au milieu ? Retrouve-t-elle ses données ?
4. Le texte serait-il acceptable lu à voix haute à une personne en larmes ?
5. Existe-t-il une issue humaine (contact, rappel, aide) visible sans fouiller ?
6. L'interface célèbre-t-elle, plaisante-t-elle ou pousse-t-elle une offre à un moment où cela
   pourrait blesser ?

---

## 4. Autres techniques de test et d'anticipation

- **Assurance qualité émotionnelle** : avant de livrer une fonction automatique (tri, tags,
  résumés, mise en avant de contenus), la tester volontairement sur du contenu sensible : photos
  d'hôpital, d'obsèques, d'accident, messages de rupture, transactions liées à une dette. Si le
  résultat serait blessant pour une personne, la fonction n'est pas prête.
- **Lecture à voix haute** : lire les textes d'interface comme si on parlait à la personne en
  face, dans son pire moment. Ce qui sonne faux, sec ou moqueur se repère immédiatement.
- **Contradicteur désigné** : à chaque revue, une personne a pour mission explicite de défendre
  les publics oubliés et de chercher les failles. Le rôle tourne pour ne pas user une seule
  personne ni l'étiqueter comme « celle qui freine ».
- **Tests sous charge cognitive** : en test utilisateur, ajouter une contrainte (minuterie,
  tâche parallèle, bruit) pour approcher une situation de stress. Toujours avec consentement
  éclairé, possibilité d'arrêter, et sans manipuler les émotions des participants.
- **Jeu de rôle de crise** : faire jouer à l'équipe une situation de crise (un proche appelle
  pour signaler un décès, une personne victime de fraude à 23 h) et dérouler le parcours réel,
  y compris les canaux hors écran (courriel, SMS, support).
- **Cartes de parcours avec scénarios de stress** : ajouter aux cartes d'expérience classiques
  une ligne « si ça tourne mal », avec les points douloureux, les ruptures et les contenus
  manquants.
- **Imaginer l'opposé** : se forcer à décrire la personne la plus éloignée de soi, puis vérifier
  le parcours avec ses yeux. Utile contre le biais de disponibilité (on imagine d'abord les cas
  qu'on connaît).

### Éthique

- Ne jamais simuler un handicap en bandant les yeux de l'équipe en guise de compréhension :
  cela renseigne sur la peur de perdre une capacité, pas sur la vie avec elle.
- Ne pas recruter des personnes en crise pour les observer dans leur crise ; s'appuyer sur des
  personnes ayant vécu la situation et sur les équipes de support.
- Prévoir une ressource d'aide si un sujet de test touche à une expérience douloureuse.

---

## 5. Exemples numériques illustratifs

| Fonction | Stress case | Défaut typique | Piste |
|---|---|---|---|
| Rétrospective annuelle automatique (« votre année en images ») | L'année a été marquée par un deuil, une séparation, une maladie | Photo choisie par l'algorithme = la plus commentée = la plus douloureuse, entourée de confettis | Aperçu avant publication, aucune publication automatique, cadrage neutre, possibilité de désactiver |
| « Souvenirs » du jour (« il y a 3 ans… ») | Ex-partenaire, animal ou proche disparu | Rappel imposé au réveil | Réglage pour exclure des personnes ou des périodes, « ne plus me montrer », ton neutre |
| Suppression de compte | Personne harcelée qui doit disparaître vite | Parcours en 6 écrans, offres de rétention, attente de 30 jours sans option de masquage immédiat | Masquage immédiat, explication claire de ce qui est supprimé et quand, pas de culpabilisation |
| Paiement refusé | Fin de mois difficile, carte bloquée | Message « Transaction refusée. Erreur 402 » et panier vidé | Garder le panier, expliquer les causes possibles sans accuser, proposer d'autres moyens |
| Déclaration de sinistre en ligne | Dégât des eaux à 2 h du matin, sur mobile, mains mouillées | Formulaire long, numéro de contrat exigé d'entrée, session qui expire | Commencer par l'essentiel, sauvegarde automatique, contrat retrouvable autrement, contact d'urgence visible |
| Classement ou tags automatiques de photos | Photos d'hôpital ou d'obsèques classées « fête » ou « sortie » | Étiquettes et suggestions de partage hors sujet | Tests sur contenus sensibles, possibilité de corriger et de masquer |
| Appli de suivi santé avec séries (« 30 jours d'affilée ! ») | Hospitalisation qui casse la série | Message « Vous avez perdu votre série » culpabilisant | Mettre en pause, pas de reproche, valoriser le retour |
| Page d'un service d'urgence ou d'hôpital | Proche angoissé qui cherche l'adresse et l'accès des urgences | Actualités et campagnes en tête de page | Adresse, accès, téléphone d'urgence en premier, lisibles et cliquables |
| Notification commerciale (« Fête des mères : gâtez-la ! ») | Personne en deuil ou en rupture familiale | Campagne envoyée à toute la base | Permettre de se désinscrire d'un événement précis avant l'envoi |
| Service public en ligne | Connexion lente, vieux téléphone, forfait limité | Page lourde, vidéo en lecture automatique | Version légère, pièces jointes compressées, poids affiché avant téléchargement |
| Chatbot de support | Personne qui vient de subir une fraude | Réponses enjouées et émojis, boucle sans conseiller | Ton sobre, accès à un humain détecté sur mots-clés sensibles |
