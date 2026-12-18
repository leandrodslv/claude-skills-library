# Formulaires, identité et contenus sensibles

Synthèse reformulée à partir des livres cités dans `SKILL.md`. Pour la conformité technique des
formulaires (étiquettes liées, messages d'erreur annoncés aux technologies d'assistance), voir
`rgaa-checker` ; ici on traite de **ce qu'on demande, comment on le dit, et ce qu'on en fait**.

---

## 1. Protocole de questions : chaque champ doit se justifier

Pour **chaque** champ ou question d'un formulaire, répondre par écrit :

| Question | Si la réponse est floue… |
|---|---|
| Qui, dans l'organisation, utilise cette réponse ? | Personne → supprimer le champ |
| Pour quoi faire, précisément ? | « Ça pourrait servir » → supprimer ou rendre facultatif |
| Est-ce obligatoire ? Pourquoi ? | Obligatoire « par habitude » → rendre facultatif |
| Que se passe-t-il si la personne saisit n'importe quoi pour avancer ? | Si rien ne casse, la donnée n'était pas indispensable |
| Où est-elle stockée, qui la voit, combien de temps ? | À expliquer à la personne |

Ajouter ce tableau dans la **spécification** de chaque formulaire : il rend les choix visibles et
discutables.

### Tableau raisons / conséquences

Avant de rendre une donnée obligatoire, mettre en face :

| Donnée exigée | Raison invoquée | Conséquence pour qui ne peut pas répondre honnêtement |
|---|---|---|
| Civilité (M. / Mme) | Personnaliser les courriers | Personne non binaire bloquée ou forcée de mentir |
| Téléphone mobile | Double authentification | Personne sans mobile personnel exclue du service |
| Adresse postale fixe | Facturation | Personne sans domicile, en hébergement d'urgence, ou qui fuit un danger |
| Date de naissance complète | Vérifier la majorité | Collecte excessive ; une case « j'ai plus de 18 ans » suffirait parfois |

Si la conséquence est plus lourde que la raison, revoir l'exigence.

---

## 2. Champs d'identité

Principe général : **demander le moins possible, accepter le plus largement possible, expliquer
pourquoi, permettre de modifier ensuite.**

### Nom

- Un seul champ « Nom complet » est souvent plus juste que prénom + nom, surtout dans un
  contexte international.
- Accepter accents, apostrophes, traits d'union, espaces, noms très courts ou très longs, nom
  unique, caractères non latins.
- Si un nom d'usage diffère du nom légal, prévoir les deux et utiliser le nom d'usage partout où
  le légal n'est pas requis.
- Ne jamais refuser un nom parce qu'il « ne semble pas réel ». Les filtres de « vrais noms »
  excluent d'abord les personnes aux noms minoritaires.

### Genre, civilité, pronoms

- D'abord : **en a-t-on besoin ?** Souvent non. Une formule neutre (« Bonjour » suivi du prénom) évite la
  question.
- Si nécessaire : proposer plus de deux options, une option « je préfère ne pas répondre », et
  si possible un champ libre. Distinguer genre, civilité et pronoms : ce ne sont pas les mêmes
  informations.
- Expliquer l'usage (« pour adapter les formules de politesse »).

### Origine, ethnicité, nationalité

- Autoriser plusieurs réponses : une liste à choix unique force les personnes métisses ou
  binationales à renier une partie d'elles-mêmes.
- Toujours une option « autre » avec champ libre et une option « ne pas répondre ».

### Situation familiale et relationnelle

- Prévoir les familles recomposées, monoparentales, homoparentales, les proches aidants, les
  tuteurs, les personnes qui gèrent le compte d'un proche décédé.
- Éviter « père / mère » quand « parent ou représentant légal » suffit.

### Santé, poids, âge, revenus

- Ce sont des sujets à charge émotionnelle forte : n'en parler que si c'est indispensable,
  expliquer pourquoi, éviter les jugements implicites (« objectif idéal », « surpoids » en rouge).
- Donner à la personne le contrôle sur ce qui est affiché, notamment sur un écran qui peut être
  vu par d'autres.

---

## 3. Principe de robustesse : être tolérant dans ce qu'on accepte

- Accepter les formats variés et **convertir** soi-même : numéros avec ou sans espaces, dates
  saisies de plusieurs façons, codes postaux étrangers.
- Ne pas faire porter à la personne les limites de la base de données.
- Prévoir des réponses « je ne sais pas », « ne s'applique pas », « autre ».
- Prévoir une **voie pour les situations particulières** : un lien « Ma situation ne correspond
  pas » qui mène vers un humain ou un formulaire libre.
- Indiquer « obligatoire » ou « facultatif » **en toutes lettres**, pas seulement par un astérisque
  ou une couleur.
- Aide en ligne à côté du champ, au moment où on en a besoin, plutôt qu'une page d'aide séparée.
- Pas de limite de temps, ou une limite annoncée, prolongeable, avec sauvegarde.
- Étape de **relecture** avant envoi pour les démarches importantes, avec possibilité de
  corriger chaque bloc.

---

## 4. Transparence et contrôle

- Dire **qui verra** l'information (public, contacts, organisation seulement) au moment où on la
  demande, pas dans une politique de confidentialité.
- Annoncer si une action est **réversible** ou non avant que la personne la fasse (« Vous pourrez
  modifier cela plus tard » / « Cette suppression est définitive »).
- Expliquer précisément ce qui va se passer : « Votre profil sera masqué immédiatement et
  supprimé sous 30 jours » plutôt que « Votre demande a été prise en compte ».
- Prévoir les **appareils partagés** : déconnexion facile, pas d'aperçu de contenu sensible dans
  les notifications, historique effaçable.
- Pour les sujets qui exposent à un danger (violences, santé, aide sociale) : bouton de **sortie
  rapide** qui quitte le site vers une page neutre, conseils pour effacer ses traces, pas de
  courriel automatique non sollicité.

---

## 5. Messages d'erreur et moments sensibles

### Écrire une erreur humaine

1. Dire ce qui s'est passé, sans jargon ni code technique seul.
2. Ne pas accuser (« Vous avez saisi une date invalide » → « Cette date n'est pas reconnue,
   essayez le format 14/07/2025 »).
3. Dire quoi faire, et proposer une issue si on ne peut pas corriger seul.
4. Conserver tout ce qui a déjà été saisi.
5. Ne pas porter l'information **par la couleur seule**.

### Liste des moments à traiter avec soin

Messages d'erreur, avertissements, alertes de sécurité, échecs de connexion, coupure d'accès ou
de service, argent (paiement refusé, découvert, relance), vie privée, aspects juridiques,
identité, famille, santé, poids, décès, fin de relation, résiliation.

Sur ces moments :

- **Pas d'humour, pas de jeux de mots, pas d'émojis.** Un ton neutre et direct n'est pas froid :
  c'est une forme de respect.
- La compassion n'est pas la gentillesse appuyée : elle consiste à comprendre la situation et à
  enlever des obstacles, pas à multiplier les formules chaleureuses.
- Ne pas mettre en avant d'offre commerciale ni de demande d'avis.
- Vérifier le texte par la **lecture à voix haute** (voir `stress-cases.md`).

### Voix et ton

- Définir une voix de marque qui sait **se mettre en retrait** : préciser dans la charte de
  contenu quelles situations imposent un ton neutre.
- Écrire pour la personne la plus fatiguée, la plus pressée, la moins à l'aise avec la langue.
- Le courage éditorial compte : oser retirer une blague appréciée de l'équipe si elle peut
  blesser une minorité d'utilisateurs.

---

## 6. Contenus déclencheurs, souvenirs et célébrations

On ne peut pas connaître tous les déclencheurs de chacun. On peut en revanche **être intentionnel** :

- Ne pas imposer de contenu émotionnel non sollicité (souvenirs, rétrospectives, anniversaires,
  campagnes de fête des pères ou des mères).
- Proposer avant d'afficher : aperçu, choix, possibilité de refuser.
- Cadrer neutre : « Voici des photos de cette période » plutôt que « Quelle année géniale ! ».
- Offrir des réglages fins : exclure une personne, une période, un type d'événement ; se
  désinscrire d'une campagne précise.
- Prévoir un bouton « ne plus me montrer » et respecter ce choix durablement.
- Si une fonction a blessé : reconnaître, s'excuser sincèrement, corriger, et documenter la
  correction pour les fonctions futures.
- Avertir avant un contenu difficile (violence, deuil, maladie) et permettre de l'éviter.

---

## 7. Contenus accessibles à tous (côté rédaction)

- **Langage clair** : phrases courtes, un message par phrase, mots courants, verbes actifs,
  sigles développés, nombres écrits simplement.
- **Structure** : titres explicites, listes, paragraphes courts, informations essentielles en
  premier.
- **Lisibilité** : lignes d'environ 60 à 75 caractères, texte de taille confortable, interlignage
  généreux, alignement à gauche (pas de justification).
- **Liens explicites** : le libellé dit où il mène (« Télécharger le formulaire de résiliation
  (PDF, 120 Ko) »), jamais « cliquez ici ».
- **Images** : alternative textuelle qui transmet l'information utile ; alternative vide pour une
  image décorative.
- **Audio et vidéo** : sous-titres, transcription, audiodescription si l'image porte du sens.
- **Données** : un graphique doit être accompagné d'un texte qui en donne la conclusion.
- **Langue** : prévoir la traduction et le sens de lecture droite-gauche dès la conception
  (longueur des textes variable, icônes directionnelles à inverser).
- Ne pas promettre plus que le produit ne tient : une consigne d'aide non suivie d'effet détruit
  la confiance plus vite qu'une absence d'aide.
