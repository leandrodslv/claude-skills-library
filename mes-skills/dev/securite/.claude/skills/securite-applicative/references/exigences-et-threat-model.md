# Cadrage : exigences de sécurité et threat model léger

Ce fichier sert au mode « cadrage ». Il produit deux livrables : une liste
d'exigences à intégrer au cahier des charges (ou au prompt de génération de
code), et un threat model court qui hiérarchise les menaces.

---

## 1. Questions de cadrage

Pose-les en une seule fois, en langage simple. Si une réponse manque, avance
avec une hypothèse prudente et écris-la.

1. **Quoi** : que fait l'appli en une phrase ? Qui l'utilise (public, clients,
   équipe interne) ?
2. **Données** : quelles informations sont saisies, stockées ou affichées ?
   Y a-t-il des données personnelles (nom, e-mail, adresse), sensibles (santé,
   opinions, mineurs, pièces d'identité) ou financières ?
3. **Comptes** : y a-t-il des comptes utilisateurs ? Plusieurs rôles
   (visiteur, membre, admin) ? Qui peut voir ou modifier quoi ?
4. **Fonctions à risque** : upload de fichiers, paiement, envoi d'e-mails,
   import d'URL ou de fichiers distants, API publique, intégration d'un LLM,
   espace d'administration, contenu publié par les utilisateurs ?
5. **Stack** : framework (Next.js, Astro, SvelteKit…), hébergeur (Vercel,
   Netlify…), base (Supabase, Firebase…), authentification (Supabase Auth,
   Clerk, Auth.js…), paiement (Stripe…), services tiers ?
6. **Exposition** : public sur internet, réservé à une équipe, ou prototype
   local ?
7. **Disponibilité** : que se passe-t-il si l'appli est indisponible une heure ?
   une journée ?
8. **Contraintes** : RGPD (oui, dès qu'il y a des personnes en Europe), règles
   d'un client, secteur réglementé ?

## 2. Classer les données

Chaque donnée reçoit une étiquette. Elle décide du niveau de protection.

| Classe | Exemples | Protection minimale |
|---|---|---|
| **Publique** | Textes du site, catalogue | Intégrité : personne ne peut la modifier sans droits |
| **Interne** | Statistiques, brouillons, notes d'équipe | Accès réservé aux comptes autorisés |
| **Personnelle** | Nom, e-mail, adresse, historique de commandes | Accès limité à la personne et aux admins, chiffrement en transit, durée de conservation définie |
| **Sensible** | Santé, identité, données de mineurs, moyens de paiement | Tout ce qui précède + minimisation stricte, journal des accès, délégation à un prestataire spécialisé quand c'est possible (ex. Stripe pour les cartes, ne jamais les stocker soi-même) |

Règle d'or : **la meilleure donnée protégée est celle qu'on ne collecte pas.**
Pour chaque champ de formulaire, demande « a-t-on vraiment besoin de ça ? ».

Prévois aussi la **fin de vie** des données : combien de temps on les garde,
comment on les supprime (y compris dans les sauvegardes), comment une personne
demande la suppression de son compte.

## 3. Exigences de base (tout projet web)

À recopier dans le cahier des charges, en cochant ce qui s'applique.

**Données et transport**
- [ ] Tout le trafic passe en HTTPS, la version HTTP redirige vers HTTPS, HSTS
      activé.
- [ ] Les données sont chiffrées au repos (c'est le cas par défaut chez les
      grands hébergeurs et bases managées : le vérifier).
- [ ] Chaque donnée est classée (cf. tableau ci-dessus).
- [ ] Les données de production ne servent ni aux tests ni au développement :
      on utilise des jeux de données fictifs ou anonymisés.

**Entrées et sorties**
- [ ] Toute entrée (formulaire, URL, cookie, en-tête, API tierce, webhook,
      fichier) est validée **côté serveur** par une liste de ce qui est
      autorisé (type, format, longueur, plage), pas par une liste de ce qui est
      interdit.
- [ ] Tout contenu affiché est échappé par le framework ; aucun HTML brut issu
      d'un utilisateur ou d'un LLM n'est injecté sans nettoyage.
- [ ] Les requêtes en base sont paramétrées (constructeur de requêtes ou
      requêtes préparées), jamais construites par concaténation.
- [ ] Aucune donnée importante ou sensible n'est passée dans l'URL.

**Identité et droits**
- [ ] L'authentification est confiée à un service éprouvé (Supabase Auth,
      Clerk, Auth.js…), pas codée à la main.
- [ ] Les rôles et ce que chacun peut faire sont écrits noir sur blanc dès
      maintenant (matrice rôle × action).
- [ ] Chaque requête serveur vérifie l'identité, puis les droits sur la
      ressource demandée. Refus par défaut.
- [ ] Les politiques RLS sont activées sur toutes les tables exposées
      (Supabase) ou l'accès à la base ne se fait que depuis le serveur.
- [ ] MFA disponible pour tous, obligatoire pour les administrateurs.
- [ ] Règles de mot de passe modernes (longueur, coller autorisé, pas de
      rotation forcée, refus des mots de passe ayant fuité).
- [ ] Les comptes techniques (clés d'API, comptes de service) ont le minimum
      de droits et sont propres à chaque usage.

**Secrets et dépendances**
- [ ] Aucun secret dans le code, les commentaires ou le dépôt : variables
      d'environnement ou coffre à secrets.
- [ ] Analyse automatique des dépendances (Dependabot ou équivalent) et des
      secrets (push protection, gitleaks) dès le premier commit.
- [ ] Framework et bibliothèques dans une version maintenue (la dernière ou
      l'avant-dernière), mis à jour régulièrement.

**Configuration et résilience**
- [ ] En-têtes de sécurité HTTP posés (CSP, HSTS, X-Content-Type-Options,
      Referrer-Policy, frame-ancestors, Permissions-Policy).
- [ ] Cookies de session `HttpOnly`, `Secure`, `SameSite`.
- [ ] Erreurs interceptées partout ; l'utilisateur voit un message générique,
      le détail part dans les logs.
- [ ] Événements de sécurité journalisés (connexions, échecs, refus d'accès,
      changements de droits) sans données personnelles ni secrets.
- [ ] Une alerte arrive à une adresse d'équipe (pas une boîte personnelle) en
      cas d'événement anormal.
- [ ] Sauvegardes automatiques, restauration testée au moins une fois.
- [ ] Code mort, routes de test et fonctions inachevées retirés avant la mise
      en ligne.

## 4. Exigences selon les fonctionnalités à risque

Ajoute les blocs correspondant aux réponses de cadrage.

**Upload de fichiers** (fonction la plus risquée d'une appli courante)
- Types autorisés limités à une liste courte, vérifiés côté serveur sur le
  contenu réel et pas seulement sur l'extension.
- Taille maximale ; nombre d'envois limité par utilisateur.
- Fichier renommé par le serveur ; l'utilisateur ne choisit jamais le chemin.
- Stockage séparé de l'appli (bucket dédié), privé par défaut, accès par URL
  signée à durée limitée.
- Pas de service des fichiers HTML ou SVG uploadés sur le domaine principal.
- Analyse antivirus si les fichiers sont ensuite ouverts par d'autres personnes.

**Paiement**
- Délégation complète à un prestataire (page ou composant hébergé). Aucune
  donnée de carte ne transite par le serveur de l'appli.
- Montant calculé côté serveur à partir du catalogue, jamais lu depuis la
  requête du navigateur.
- Confirmation de paiement lue depuis le webhook signé du prestataire, avec
  vérification de la signature.
- Opérations sur les soldes ou stocks protégées contre les requêtes
  simultanées (transaction, verrou ou mise à jour atomique).

**Espace d'administration**
- Séparé du reste (routes distinctes, vérification de rôle côté serveur sur
  chaque route), MFA obligatoire.
- Actions destructrices confirmées et journalisées.
- Nombre d'administrateurs minimal.

**Contenu publié par les utilisateurs** (commentaires, profils, messages)
- Échappement systématique ; si du formatage est nécessaire, Markdown converti
  puis nettoyé par une bibliothèque dédiée.
- Limitation de débit et modération.

**API publique ou appelée par une appli mobile**
- Authentification sur chaque route, quotas et limitation de débit, méthodes
  HTTP limitées à celles utilisées, réponses limitées aux champs utiles,
  messages d'erreur minimalistes.

**Récupération d'URL ou de fichiers distants** (aperçu de lien, import)
- Liste de domaines autorisés, refus des adresses internes et des schémas
  autres que `https`, délai et taille limités.

**Intégration d'un LLM**
- Le texte produit par le modèle est traité comme une entrée non fiable :
  échappé à l'affichage, jamais exécuté, jamais utilisé tel quel dans une
  requête ou une commande.
- Le modèle n'a accès qu'aux données de la personne qui l'interroge et qu'aux
  actions strictement nécessaires.
- Plafond de dépense et limitation de débit côté fournisseur.

## 5. User stories de sécurité et « abuse stories »

Pour chaque user story importante, écris son pendant malveillant. C'est la
façon la plus simple de faire réfléchir une équipe produit à la sécurité.

| User story | Abuse story | Critère d'acceptation |
|---|---|---|
| En tant que membre, je consulte mes factures. | En tant que membre curieux, je change le numéro dans l'URL pour voir celles des autres. | Un test automatisé vérifie qu'un membre reçoit une erreur 404 sur la facture d'un autre. |
| En tant que visiteur, je crée un compte. | En tant que robot, je crée 10 000 comptes pour spammer. | Limitation de débit par IP, vérification de l'e-mail avant activation. |
| En tant que client, je paie mon panier. | En tant que client malin, je modifie le prix dans la requête. | Le montant est recalculé côté serveur ; un test le prouve. |
| En tant qu'utilisateur, je réinitialise mon mot de passe. | En tant qu'attaquant, je teste quels e-mails ont un compte. | Réponse identique que le compte existe ou non. |

## 6. Threat model léger

Pas besoin d'outillage lourd. Une session d'une heure, idéalement avec la
personne qui conçoit, celle qui code et quelqu'un qui connaît le métier.
Le but : trouver tôt ce qui coûterait cher plus tard.

### Étape 1 : dessiner

Un schéma simple, même en texte : navigateur → front (Vercel) → API / Server
Actions → base (Supabase) → services tiers (Stripe, e-mail, LLM). Marque :
- où entrent les données externes (chaque flèche venant de l'extérieur) ;
- où sont stockées les données classées « personnelle » ou « sensible » ;
- les **frontières de confiance** : chaque passage où il faut vérifier
  identité et droits.

### Étape 2 : qu'est-ce qui a de la valeur ?

Trois réflexes, valables pour presque tout projet :
- s'il y a de l'**argent**, quelqu'un voudra le détourner ;
- s'il y a des **données**, quelqu'un voudra les lire, les modifier ou les
  effacer ;
- s'il y a des **niveaux d'accès**, quelqu'un voudra monter d'un cran.

Ajoute ce qui est propre au projet (réputation, temps d'équipe, facture
cloud, accès à un autre système).

### Étape 3 : qu'est-ce qui peut mal tourner ?

Pose les questions de la grille STRIDE, reformulées simplement :

| Lettre | Question | Exemple de parade |
|---|---|---|
| **S** usurpation | Quelqu'un peut-il se faire passer pour un autre utilisateur ou un autre service ? | Auth éprouvée, MFA, vérification des signatures de webhooks |
| **T** altération | Quelqu'un peut-il modifier des données qui ne sont pas les siennes, ou en transit ? | RLS, contrôle des droits côté serveur, HTTPS |
| **R** répudiation | Quelqu'un peut-il nier avoir fait une action, faute de traces ? | Journal des actions sensibles |
| **I** fuite d'information | Des données peuvent-elles sortir là où elles ne devraient pas (API, erreurs, logs, URL) ? | Réponses filtrées, erreurs génériques, logs sans données perso |
| **D** déni de service | Peut-on rendre le service indisponible ou exploser la facture ? | Limitation de débit, quotas, plafond de dépense, alertes de budget |
| **E** élévation de privilèges | Un utilisateur peut-il obtenir des droits qu'il n'a pas ? | Rôle lu en base côté serveur, jamais depuis la requête |

Questions bonus qui révèlent souvent le plus gros problème :
- « Si tu voulais attaquer ton appli, par où commencerais-tu ? »
- « Y a-t-il une porte que l'on a ajoutée pour se simplifier la vie (route de
  debug, compte de test, accès admin à distance) et qui n'est sur aucun
  schéma ? »
- « Que se passe-t-il si deux requêtes arrivent exactement en même temps ? »

### Étape 4 : noter et trier

Pour chaque menace retenue : **probabilité** (faible, moyenne, élevée) et
**impact** (faible, moyen, élevé). Élimine celles qui sont impossibles ou sans
conséquence.

| | Impact faible | Impact moyen | Impact élevé |
|---|---|---|---|
| **Probabilité élevée** | 🟡 | 🟠 | 🔴 |
| **Probabilité moyenne** | 🟢 | 🟡 | 🟠 |
| **Probabilité faible** | 🟢 | 🟢 | 🟡 |

Une menace à impact catastrophique mérite qu'on s'y arrête même si elle paraît
improbable.

### Étape 5 : décider

Pour chaque menace, une décision écrite :
- **corriger** : ajoute une exigence ou une tâche ;
- **surveiller** : log, alerte, revue périodique ;
- **accepter** : uniquement par quelqu'un qui a l'autorité de le faire (le
  client, le responsable du projet), par écrit, avec la raison.

Quand tu expliques un risque à une personne non technique, sois concret :
pas « risque critique d'IDOR », mais « n'importe quel client connecté
pourrait télécharger les factures de tous les autres clients, avec leurs
adresses ».

Refais un mini threat model à chaque nouvelle fonctionnalité à risque.

## 7. Livrable du mode cadrage

```markdown
# Cadrage sécurité : <projet>

## Contexte
<Une phrase sur l'appli, le public, la stack. Hypothèses prises.>

## Données
| Donnée | Classe | Où elle est stockée | Durée de conservation |

## Exigences
### Socle
<Liste cochable issue de la section 3, filtrée.>
### Spécifiques au projet
<Blocs de la section 4 qui s'appliquent.>

## Menaces principales
| # | Menace (en clair) | Probabilité | Impact | Niveau | Décision | Parade |

## À vérifier avant la mise en ligne
<Les 5 à 10 points qui découlent de ce cadrage.>

## Bloc à coller dans le prompt de génération de code
<Les exigences reformulées en consignes impératives pour l'IA :
« Active la RLS sur chaque table… », « Valide chaque entrée avec zod côté
serveur… », « N'utilise jamais la clé service_role côté client… ».>
```
