# Préparer et gérer un incident de sécurité

Un incident, c'est quand la confidentialité, l'intégrité ou la disponibilité
de l'appli ou de ses données a été (ou a pu être) atteinte : clé publiée,
compte piraté, données lisibles par erreur, site défiguré, facture qui
explose. Ce fichier sert à deux moments : **avant** (se préparer en une
heure) et **pendant** (savoir quoi faire, dans quel ordre).

Attitude à tenir avec l'utilisateur pendant un incident : calme, concret, pas
de reproche. Une découverte d'incident est une bonne nouvelle par rapport à
l'alternative, qui est de ne jamais savoir.

---

## 1. Se préparer (à faire une fois, à revoir chaque année)

### Fiche réflexe (une page, accessible hors de l'appli)
- **Qui décide** et qui prévenir : responsable du projet, client, développeur,
  hébergeur, prestataire. Avec numéros de téléphone, pas seulement des e-mails
  (la messagerie peut être touchée).
- **Où sont les accès** : hébergeur, base, registrar, GitHub, fournisseurs de
  clés. Accès de secours stockés dans un gestionnaire de mots de passe partagé,
  avec MFA et codes de secours.
- **Liste des secrets** : quelles clés existent, où elles sont utilisées,
  comment on les fait tourner. C'est ce qui fait gagner le plus de temps le
  jour J.
- **Inventaire** : chaque appli, son URL de prod, son dépôt, sa base, le
  niveau de sensibilité des données, la personne responsable.
- **Contacts externes** : support de l'hébergeur et de la base, CNIL
  (notification de violation), dispositif d'assistance aux victimes
  (cybermalveillance.gouv.fr en France), assureur si contrat cyber.

### Prérequis techniques
- Logs conservés hors de l'appli, assez longtemps pour remonter quelques
  semaines en arrière.
- Sauvegardes automatiques **et restauration déjà testée**.
- Retour arrière du déploiement connu (un clic sur Vercel).
- Possibilité de passer l'appli en maintenance rapidement (variable
  d'environnement, page statique, règle de pare-feu).
- Contact public pour signaler une faille : `/.well-known/security.txt`.

### Exercice
Une fois par an, simule un scénario (par exemple « la clé `service_role` est
sur GitHub depuis ce matin ») et chronomètre : trouver la clé, la révoquer, la
remplacer, redéployer, vérifier les logs. Ce qui coince à l'exercice aurait
coincé pour de vrai. Teste aussi une restauration de sauvegarde.

---

## 2. Pendant l'incident : les trois gestes immédiats

1. **Arrêter l'hémorragie** : révoquer la clé exposée, désactiver le compte
   compromis, couper la route ou la fonction fautive, passer en maintenance si
   des données fuient encore.
2. **Préserver les traces** : ne pas effacer les logs, ne pas réinstaller
   avant d'avoir exporté ce qui est utile (logs de l'hébergeur, de la base,
   historique git, captures d'écran). Noter l'heure de chaque action.
3. **Prévenir la personne qui décide** et ouvrir un journal d'incident
   (document partagé : chronologie, actions, décisions).

## 3. Déroulé complet

| Étape | Question | Actions |
|---|---|---|
| **Détecter** | Que s'est-il passé, depuis quand, est-ce encore en cours ? | Rassembler alertes, signalements, logs ; fixer l'heure de début probable |
| **Contenir** | Comment empêcher que ça continue ou s'étende ? | Révocations, blocages, maintenance, isolation de la ressource touchée |
| **Évaluer** | Quelles données, combien de personnes, quel impact ? | Lire les logs d'accès sur la période, identifier les enregistrements touchés |
| **Éradiquer** | Quelle est la cause et comment la supprimer ? | Corriger le code ou la config, chercher la même erreur ailleurs |
| **Restaurer** | Comment revenir à un état sain ? | Redéployer, restaurer les données altérées, surveiller de près |
| **Communiquer** | Qui doit savoir, quand, quoi ? | Client, utilisateurs, autorité de contrôle si données personnelles |
| **Apprendre** | Comment éviter que ça se reproduise ? | Post-mortem sans recherche de coupable, actions datées, nouveau test automatisé |

Si une faille t'est signalée par quelqu'un d'extérieur, pars du principe
qu'elle a peut-être déjà été utilisée par d'autres : vérifie les logs comme
pour un incident avéré, et remercie la personne qui l'a signalée.

---

## 4. Scénarios fréquents

### Clé ou secret exposé (GitHub, bundle JS, capture d'écran, prompt partagé)
1. **Révoquer** la clé chez le fournisseur et en générer une nouvelle. Ne pas
   se contenter de supprimer le fichier : la clé reste dans l'historique et
   a pu être copiée en quelques minutes par des robots.
   - Supabase : régénérer la clé concernée dans les réglages d'API (ou le
     secret JWT selon le type de clé), puis mettre à jour toutes les variables
     d'environnement qui l'utilisent.
   - Stripe, OpenAI, e-mail, etc. : « roll » ou « revoke » dans le tableau de
     bord.
2. Mettre à jour la variable dans l'hébergeur, **redéployer**.
3. Lire les logs du fournisseur depuis la date d'exposition : appels inconnus,
   consommation anormale, données lues ou modifiées.
4. Si la clé était la `service_role` Supabase : considérer que toute la base a
   pu être lue et modifiée ; vérifier les tables sensibles, les comptes
   administrateurs, les fonctions et politiques (une politique ajoutée en
   douce est une porte dérobée).
5. Nettoyer l'historique git si le dépôt est public (outil `git filter-repo`),
   **en plus** de la révocation, jamais à la place.
6. Ajouter la détection de secrets en CI si elle manquait.

### Données lisibles par erreur (RLS absente, bucket public, API trop bavarde)
1. Fermer l'accès : activer la RLS, rendre le bucket privé, corriger la route.
2. Vérifier avec un compte de test que c'est bien fermé.
3. Dans les logs (API Supabase, Storage, hébergeur), chercher les accès sur la
   période d'exposition : volume inhabituel, adresses inconnues,
   énumération de ressources.
4. Établir la liste des données et des personnes potentiellement concernées.
5. Évaluer l'obligation de notification (section 5).

### Compte administrateur ou utilisateur compromis
1. Fermer toutes les sessions du compte, réinitialiser le mot de passe,
   réinitialiser ou réenrôler la MFA.
2. Vérifier ce qui a été fait depuis ce compte (logs d'actions d'admin,
   modifications de rôles, nouvelles clés créées, nouvelles personnes invitées
   dans l'équipe de l'hébergeur ou de la base).
3. Annuler ce qui doit l'être, révoquer les accès ajoutés.
4. Imposer la MFA si elle ne l'était pas.

### Contenu piégé stocké (script injecté dans un commentaire, un profil…)
1. Identifier et neutraliser le contenu en base (le masquer, le nettoyer).
2. Corriger l'affichage (échappement, nettoyage HTML) et durcir la CSP.
3. Si des sessions ont pu être détournées, forcer la déconnexion de tous les
   utilisateurs.

### Dépendance compromise ou faille critique dans le framework
1. Vérifier si la version utilisée est concernée (`npm ls <paquet>`, fichier
   de verrouillage) et si la partie fautive est utilisée.
2. Mettre à jour ou retirer le paquet, redéployer.
3. Si le paquet était malveillant : traiter comme une fuite de secrets (toutes
   les variables accessibles au build et à l'exécution sont à faire tourner).

### Facture qui explose ou service saturé
1. Plafonner : limite de dépense, quota, désactivation temporaire de la
   fonction coûteuse (LLM, SMS, e-mail, auto-scaling).
2. Identifier la source (route, clé, adresse) et bloquer (pare-feu, limitation
   de débit, révocation de clé).
3. Contacter le support du fournisseur : un geste commercial est parfois
   possible en cas d'abus avéré.

### Site défiguré ou code de prod modifié
1. Revenir au dernier déploiement sain.
2. Chercher comment la modification a été faite (accès au dépôt, au compte
   d'hébergement, à la CI) et fermer ce chemin.
3. Faire tourner les jetons de CI et d'accès au dépôt.

---

## 5. Données personnelles : obligations (RGPD)

Si des données personnelles ont pu être lues, modifiées, perdues ou rendues
indisponibles sans autorisation, il s'agit d'une **violation de données**.

- **Documenter** toute violation, même mineure, dans un registre interne
  (faits, effets, mesures prises).
- **Notifier l'autorité de contrôle** (la CNIL en France) dans les **72 heures**
  après en avoir pris connaissance, sauf si la violation ne présente
  vraisemblablement pas de risque pour les personnes. Une notification
  incomplète peut être complétée ensuite : mieux vaut notifier à temps.
- **Informer les personnes concernées** sans tarder si le risque pour elles
  est élevé (données sensibles, mots de passe, données permettant une
  usurpation d'identité), en langage clair : ce qui s'est passé, ce qui est
  concerné, ce qu'on a fait, ce qu'elles peuvent faire (changer leur mot de
  passe, se méfier des e-mails frauduleux).
- Si l'appli est réalisée pour un client, c'est en général lui le responsable
  de traitement : le prévenir immédiatement, il lui revient de notifier.

Ce rappel n'est pas un conseil juridique : en cas de doute, s'appuyer sur la
documentation de la CNIL ou un conseil spécialisé.

---

## 6. Post-mortem (dans la semaine)

Format court, sans chercher de coupable : on cherche ce qui a permis l'erreur,
pas qui l'a faite.

```markdown
# Post-mortem : <titre> — <date>

## Résumé
<Trois phrases : ce qui s'est passé, impact, état actuel.>

## Chronologie
| Heure | Événement / action |

## Impact
<Données, personnes, durée d'indisponibilité, coût.>

## Cause racine
<La vraie cause, souvent un manque de barrière plutôt qu'une erreur isolée.>

## Ce qui a bien marché / ce qui a coincé

## Actions
| Action | Responsable | Échéance |
<Toujours au moins : un test automatisé qui aurait détecté le problème,
et une recherche de la même erreur dans les autres projets.>
```
