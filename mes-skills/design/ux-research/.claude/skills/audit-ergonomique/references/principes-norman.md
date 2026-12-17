# Fiches principes — design centré humain

Synthèse reformulée des concepts de *Le Design des objets du quotidien* (Don Norman), adaptée à
l'audit d'interfaces numériques. Chaque fiche suit le même format :
**Définition** · **Questions à se poser** · **Signes d'un problème** · **Exemple numérique** (et,
quand c'est utile, un exemple physique pour fixer l'idée).

Sommaire :

1. Découvrabilité et compréhension
2. Affordance
3. Signifiant
4. Mapping (correspondance)
5. Contraintes (physiques, logiques, sémantiques, culturelles)
6. Fonctions de forçage (verrouillage d'ordre, de sortie, d'accès)
7. Feedback
8. Feedforward
9. Modèle conceptuel, modèle mental et image système
10. Les 7 étapes de l'action et les deux fossés
11. Connaissance dans le monde vs dans la tête (et mémoire de travail)
12. Mémoire prospective : rappels et reprise après interruption
13. Ratés (erreurs d'exécution)
14. Méprises (erreurs d'intention)
15. Concevoir pour l'erreur
16. Conventions et standardisation
17. Les trois niveaux de traitement (viscéral, comportemental, réflexif)
18. Auto-accusation et impuissance apprise
19. Activité vs tâche, et commandes centrées sur l'activité
20. Complexité vs confusion, fonctionnalitite
21. Conception inclusive et stigmatisation
22. Difficulté volontaire
23. Automatisation et changements de mode silencieux
24. Le son (et l'haptique) comme signifiant
25. Résoudre le bon problème

---

## 1. Découvrabilité et compréhension

**Définition.** Les deux qualités de base d'un bon design. *Découvrabilité* : en regardant, la
personne peut savoir quelles actions sont possibles, où et comment, et dans quel état se trouve
le système. *Compréhension* : elle saisit ce que fait le produit et ce que signifient les
commandes et réglages. La découvrabilité découle des autres principes (signifiants, contraintes,
mapping, feedback, modèle conceptuel).

**Questions à se poser.**
- Sans instructions, une personne nouvelle trouve-t-elle les 3 actions principales en moins de
  quelques secondes ?
- L'état courant (connecté, en brouillon, synchronisé, filtré, en mode édition) est-il visible ?
- Les fonctions importantes sont-elles cachées derrière un geste, un survol, un appui long ou un
  menu « ⋯ » sans indice ?

**Signes d'un problème.** Les gens tâtonnent, cliquent partout, demandent « où est… ? » ; le
support reçoit des questions sur des fonctions qui existent déjà ; les fonctions dépendent d'un
geste caché (balayage, appui long, double tap) sans indice.

**Exemple numérique.** Une appli de messagerie permet d'archiver en balayant une conversation vers
la gauche, mais rien ne le suggère : 80 % des personnes ne découvrent jamais l'archivage et se
plaignent d'une boîte encombrée. Correction : action visible dans le menu de la conversation +
indice animé du balayage au premier usage + barre d'action en sélection multiple.

---

## 2. Affordance

**Définition.** Une *relation* entre ce que permet un objet et ce dont la personne
(ou l'agent) est capable : ce que l'objet **permet** de faire à **cette** personne. Ce n'est pas une
propriété de l'objet seul : un champ permet la saisie à qui a un clavier, pas forcément à qui
utilise une commande vocale. Une *anti-affordance* empêche une action (une vitre empêche de
passer). Une affordance existe même invisible ; pour le design, ce qui compte est qu'elle soit
**perçue** — d'où les signifiants.

**Questions à se poser.**
- L'action est-elle **réellement possible** pour toutes les personnes ciblées (taille de cible
  tactile, clavier, lecteur d'écran, une seule main, gants, soleil) ?
- Un élément permet-il une action qu'on ne veut pas (ex. : glisser-déposer qui déplace des
  données par accident) ?
- Un élément semble-t-il permettre une action qui n'existe pas (affordance trompeuse) ?

**Signes d'un problème.** Cibles trop petites ou trop proches, actions impossibles au clavier,
zone cliquable plus petite que l'élément visuel, image qui ressemble à un carrousel mais ne
défile pas.

**Exemple numérique.** Une liste où seule l'icône de 16 px est cliquable alors que toute la ligne
ressemble à une carte : sur mobile, une tentative sur trois échoue. Correction : rendre toute la
ligne activable (zone d'au moins 44×44 px) et réserver l'icône à une action secondaire distincte.

---

## 3. Signifiant

**Définition.** Tout indice perceptible (forme, libellé, icône, couleur, curseur, son, vibration,
trace laissée par d'autres) qui indique **où** agir et **quoi** faire. Les affordances disent ce
qui est possible ; les signifiants le communiquent. Ils peuvent être voulus (un bouton en relief)
ou accidentels (un compteur « 12 personnes regardent ce produit »). En design, **ce sont les
signifiants qu'on conçoit**. Un signifiant trompeur est pire qu'un signifiant absent.

**Questions à se poser.**
- Chaque élément interactif se distingue-t-il clairement du contenu statique ?
- Les éléments statiques (titres soulignés, badges, étiquettes colorées) ne ressemblent-ils pas à
  des boutons ou des liens ?
- Les icônes seules sont-elles compréhensibles sans libellé ? Le libellé décrit-il le résultat
  (« Envoyer la facture ») plutôt qu'une mécanique (« OK ») ?
- Les signifiants restent-ils perceptibles pour tous (contraste, lecteur d'écran → renvoyer vers
  `color-contrast-checker` / `rgaa-checker` pour mesurer) ?

**Signes d'un problème.** Clics sur des éléments non cliquables ; liens jamais cliqués ; une
étiquette ou une infobulle ajoutée pour expliquer un élément simple ; boutons « fantômes » à peine
visibles pour l'action principale.

**Exemple numérique.** Sur un tableau de bord, les chiffres-clés sont des cartes cliquables qui
ouvrent le détail, mais elles ont exactement le même style que des cartes purement informatives.
Personne ne clique. Correction : chevron « › », survol avec élévation, curseur main, libellé
« Voir le détail », et cartes non cliquables visuellement plus plates.

---

## 4. Mapping (correspondance)

**Définition.** La relation entre une commande et ce qu'elle contrôle, et entre le geste et
l'effet. Un mapping est *naturel* quand cette relation se lit directement, idéalement par
l'espace. Du meilleur au moins bon : commande **sur** l'objet contrôlé ; commande **juste à
côté** ; commande disposée **dans la même configuration** que les objets. Les principes de
proximité et de regroupement (Gestalt) servent le mapping. Attention : beaucoup de mappings
jugés naturels sont **culturels** (sens de lecture, direction du temps, défilement).

**Questions à se poser.**
- Chaque commande est-elle placée près de ce qu'elle modifie ?
- La disposition des commandes reproduit-elle celle des objets (ordre, orientation) ?
- Le sens du geste correspond-il au sens de l'effet (glisser vers le haut = augmenter) ?
- Les flèches « précédent / suivant », le défilement, les chronologies sont-ils cohérents avec la
  langue et la plateforme (gauche-droite vs droite-gauche) ?

**Signes d'un problème.** Barre d'actions globale en haut qui agit sur un élément sélectionné en
bas ; bouton « Supprimer » qui supprime l'élément actif alors que l'attention est ailleurs ;
curseurs dont le sens est ambigu ; réglages éloignés de leur aperçu.

**Exemple numérique.** Un éditeur affiche 4 calques en grille 2×2 mais leurs interrupteurs de
visibilité sont dans une liste verticale de 4 lignes sans vignette : les gens masquent le mauvais
calque. Correction : interrupteur directement sur chaque calque, ou liste avec vignette et même
ordre spatial. (Équivalent physique : 4 feux en carré pilotés par 4 boutons en ligne.)

---

## 5. Contraintes

**Définition.** Ce qui limite les actions possibles et réduit ce qu'il faut savoir. Quatre familles :
- **Physiques** : on ne peut pas faire autrement (en numérique : champ qui n'accepte que des
  chiffres, sélecteur au lieu de saisie libre, bouton inactif tant que le formulaire est incomplet).
- **Logiques** : il ne reste qu'une possibilité raisonnable (dernière étape restante, un seul
  emplacement vide).
- **Sémantiques** : le sens de la situation impose la réponse (le bouton « Payer » vient après le
  récapitulatif).
- **Culturelles** : conventions apprises (rouge = danger/stop, logo en haut à gauche ramène à
  l'accueil, panier en haut à droite). Elles varient selon les cultures et évoluent.

**Questions à se poser.**
- Quelles erreurs l'interface laisse-t-elle commettre alors qu'elle pourrait les empêcher ?
- Une contrainte est-elle **visible avant** l'action ou découverte seulement après l'échec ?
- Les contraintes culturelles utilisées sont-elles partagées par le public cible ?

**Signes d'un problème.** Messages d'erreur après soumission pour des formats qu'on aurait pu
guider ; saisies libres là où la liste des valeurs est connue ; contraintes cachées (« mot de passe
invalide » sans dire les règles avant).

**Exemple numérique.** Un champ « Date de naissance » en saisie libre accepte « 31/02/2024 » et une
date future ; l'erreur n'apparaît qu'au paiement. Correction : saisie tolérante (accepter plusieurs
formats), contrôle immédiat, bornes logiques (pas de date future), affichage du format attendu
dans le champ.

---

## 6. Fonctions de forçage

**Définition.** Contraintes fortes qui empêchent de passer à l'étape suivante tant qu'une condition
n'est pas remplie. Trois formes :
- **Verrouillage d'ordre** (*interlock*) : impose une séquence (on ne peut pas lancer l'envoi avant
  d'avoir choisi un destinataire).
- **Verrouillage de sortie** (*lock-in*) : empêche d'arrêter prématurément (« Enregistrer avant de
  quitter ? »).
- **Verrouillage d'accès** (*lockout*) : empêche d'entrer dans une zone ou de déclencher une action
  dangereuse (double validation, saisie du nom de la ressource avant suppression).

Trop pénibles, elles sont contournées : il faut les doser.

**Questions à se poser.**
- Les actions à conséquences graves (supprimer, payer, publier, envoyer à tous) ont-elles une
  barrière proportionnée ?
- Le forçage protège-t-il sans gêner l'usage normal ? Peut-on le contourner trop facilement ?
- L'ordre imposé correspond-il à l'objectif de la personne (exemple du distributeur qui rend la
  carte **avant** les billets, car on oublie rarement le but mais souvent l'étape d'après) ?

**Signes d'un problème.** Pertes de travail à la fermeture ; actions irréversibles en un clic ;
confirmations systématiques sur tout (donc ignorées) ; étape de fin oubliée (pièce jointe
annoncée mais absente).

**Exemple numérique.** Un client mail détecte « ci-joint » dans le texte sans pièce jointe et
bloque l'envoi avec « Vous mentionnez une pièce jointe : ajouter un fichier / envoyer quand
même ». Autre exemple : supprimer un projet exige de retaper son nom ; supprimer un brouillon
d'une ligne n'exige rien mais propose « Annuler » pendant 10 s.

---

## 7. Feedback

**Définition.** L'information qui revient après une action : elle a été prise en compte, voici
l'effet, voici le nouvel état. Il doit être **immédiat** (un délai d'environ un dixième de
seconde se perçoit déjà ; au-delà d'une seconde, il faut un indicateur de progression),
**informatif** (dire quoi et que faire, pas seulement « erreur »), **proportionné** (discret pour le
banal, saillant pour l'important), **priorisé** (pas de cacophonie d'alertes). Trop de feedback
devient du bruit qu'on finit par ignorer ou désactiver. Sans feedback, les gens répètent l'action,
souvent plus fort.

**Questions à se poser.**
- Chaque action produit-elle une réaction visible en moins de 100 ms (état pressé, chargement) ?
- Les opérations longues affichent-elles une progression et une estimation (mieux vaut surestimer
  légèrement la durée) ?
- Le message dit-il ce qui s'est passé, pourquoi, et comment réparer ?
- Le feedback est-il là où regarde la personne, et persiste-t-il assez longtemps pour être lu ?
- Les notifications sont-elles hiérarchisées, ou tout clignote-t-il au même niveau ?

**Signes d'un problème.** Doubles commandes, doubles paiements, clics répétés ; toasts qui
disparaissent avant lecture ; « Une erreur est survenue » générique ; badges rouges partout ;
utilisateurs qui désactivent les notifications.

**Exemple numérique.** Le bouton « Payer » ne change pas d'état pendant les 4 s d'appel au
prestataire : une partie des clients clique 2 ou 3 fois et le support traite des doubles
débits. Correction : bouton désactivé avec indicateur « Paiement en cours… », idempotence côté
serveur, puis écran de confirmation avec montant, référence et prochaine étape.

---

## 8. Feedforward

**Définition.** L'information disponible **avant** d'agir et qui répond à « que puis-je faire ? » et
« que va-t-il se passer si je le fais ? ». Elle vient des signifiants, contraintes, mappings et du
modèle conceptuel. C'est le pendant du feedback pour le fossé d'exécution.

**Questions à se poser.**
- Les libellés annoncent-ils le résultat (« Supprimer 3 fichiers »), y compris la portée (pour
  moi / pour tout le monde) ?
- Peut-on prévisualiser l'effet (aperçu, simulation, récapitulatif du prix total) ?
- Les règles (format, longueur, frais, délais) sont-elles connues avant la saisie ?

**Signes d'un problème.** Surprises après validation (« je ne savais pas que ça publiait »),
frais révélés à la fin, boutons « Continuer » qui déclenchent en réalité un engagement.

**Exemple numérique.** Dans un outil de partage, le bouton « Partager » publie le lien à toute
l'organisation par défaut. Correction : bouton libellé selon la portée réelle (« Partager avec
l'équipe Marketing (14) »), sélecteur de portée visible avant, aperçu de qui aura accès.

---

## 9. Modèle conceptuel, modèle mental et image système

**Définition.** Un *modèle conceptuel* est une explication simplifiée de « comment ça marche » qui
suffit pour prévoir l'effet de ses actions et se débrouiller quand ça déraille. Le *modèle mental*
est celui que la personne se construit réellement. Le concepteur a son propre modèle ; il ne
communique avec la personne qu'à travers l'**image système** : tout ce qui est perceptible
(l'interface, ses messages, la doc, l'aide, les avis, ce qu'on lit en ligne). Si l'image système est
incohérente ou suggère un faux modèle, les gens construisent une explication fausse — et agissent
en conséquence. Un modèle peut être approximatif ou même techniquement faux, s'il fait prédire
correctement.

**Questions à se poser.**
- Quelle explication une personne se ferait-elle en regardant l'écran ? Est-ce la bonne ?
- Les métaphores (dossier, panier, corbeille, brouillon) se comportent-elles comme promis ?
- Deux réglages qui semblent indépendants interagissent-ils en réalité ?
- Que se passe-t-il quand l'hypothèse du modèle tombe (hors ligne, synchronisation, quota) ?

**Signes d'un problème.** Comportements « superstitieux » (régler au maximum pour aller plus vite,
rafraîchir en boucle) ; confusion entre local et cloud ; surprise quand une modification se
propage ailleurs ; gens qui suivent une recette sans comprendre et sont perdus au premier imprévu.

**Exemple numérique.** Un service de stockage affiche les fichiers comme s'ils étaient sur
l'ordinateur ; en mode hors ligne, ils restent visibles mais ne s'ouvrent pas, et une
suppression locale efface aussi la copie en ligne. Correction : état de chaque fichier visible
(disponible hors ligne / en ligne seulement), message explicite à la suppression (« supprimé sur
tous vos appareils »), aperçu du modèle à l'installation. (Équivalent physique : deux molettes
« congélateur » et « réfrigérateur » qui pilotent en réalité un thermostat unique et une
répartition du froid.)

---

## 10. Les 7 étapes de l'action et les deux fossés

**Définition.** Toute action se décompose en : **but** ; trois étapes d'exécution — **planifier**
(choisir parmi les options), **préciser** (la séquence exacte), **exécuter** ; trois étapes
d'évaluation — **percevoir** l'état du monde, **l'interpréter**, **comparer** au but. Le cycle peut
partir d'un but (orienté objectif) ou d'un événement (une notification, un changement). Il se
répète, avec des sous-buts. Le **fossé d'exécution** mesure l'effort pour passer de l'intention à
l'action ; le **fossé d'évaluation** l'effort pour savoir ce qui s'est passé. Le travail du
designer est de jeter des ponts : signifiants, contraintes, mapping et modèle conceptuel pour le
premier ; feedback et modèle conceptuel pour le second. Les 7 questions servent de checklist.

**Questions à se poser.** Pour chaque tâche clé : Que puis-je faire ? Quelles options ? Quelle
action précise ? Comment la réaliser ? Que s'est-il passé ? Qu'est-ce que ça signifie ? Est-ce
que c'est bon / ai-je fini ?

**Signes d'un problème.** Fossé d'exécution large : hésitation avant d'agir, recherche, aide
consultée. Fossé d'évaluation large : action répétée, vérification ailleurs (« est-ce que mon
virement est parti ? »), appels au support pour confirmer.

**Exemple numérique.** Une appli bancaire : envoyer un virement est simple (fossé d'exécution
étroit) mais après validation l'écran revient à l'accueil sans trace ; le virement « en attente »
n'apparaît que le lendemain. Les gens refont le virement. Fossé d'évaluation → correction : écran
de confirmation avec statut, date d'exécution prévue, virement visible immédiatement dans
l'historique avec l'étiquette « programmé ».

---

## 11. Connaissance dans le monde vs dans la tête

**Définition.** On agit correctement sans tout savoir, en combinant ce qu'on a en mémoire et ce que
l'environnement montre ou impose (signifiants, contraintes, mapping). La connaissance **dans le
monde** est disponible tout de suite, sans apprentissage, mais ralentit l'expert et encombre
l'écran. La connaissance **dans la tête** est rapide une fois apprise, permet une interface épurée,
mais coûte cher à apprendre et se perd. La **mémoire de travail** est minuscule (compter 3 à 5
éléments en pratique) et fragile : la moindre interruption l'efface. Les informations
arbitraires (codes, formats, combinaisons de touches) s'apprennent mal ; ce qui a une structure
qui fait sens s'apprend bien. La meilleure aide à la mémoire est de rendre le souvenir inutile.

**Questions à se poser.**
- Que faut-il retenir d'un écran à l'autre (référence, montant, code reçu par SMS, règle de mot
  de passe) ?
- L'information utile disparaît-elle au moment où on en a besoin (toast, message éphémère) ?
- Les raccourcis experts existent-ils **en plus** d'un chemin visible pour le novice ?
- Les exigences (mots de passe changeants, identifiants multiples) poussent-elles à noter des
  secrets sur un post-it, donc à réduire la sécurité ?

**Signes d'un problème.** Les gens recopient sur papier, font des captures d'écran, ouvrent deux
onglets pour comparer ; erreurs de recopie d'un code ; oubli des formats ; demandes de
réinitialisation de mot de passe en masse.

**Exemple numérique.** Un formulaire demande à l'étape 3 « le numéro de contrat affiché à l'étape
1 ». Correction : le reprendre automatiquement, ou l'afficher en rappel ; autoriser le collage ;
pour un code reçu par SMS, proposer le remplissage automatique.

---

## 12. Mémoire prospective : rappels et reprise après interruption

**Définition.** Se souvenir de faire quelque chose plus tard. Un bon rappel combine un **signal**
(il y a quelque chose à faire, au bon moment, au bon endroit) et un **message** (quoi faire).
L'un sans l'autre échoue. Les interruptions coûtent plus que leur durée : il faut ensuite
reconstruire où l'on en était (but, étape, décisions prises).

**Questions à se poser.**
- Si la personne est interrompue au milieu, que retrouve-t-elle en revenant (brouillon,
  progression, contexte) ?
- Les déconnexions automatiques font-elles perdre le travail en cours ?
- Les rappels arrivent-ils au bon moment et disent-ils quoi faire ?

**Signes d'un problème.** Formulaires longs qui se vident à l'expiration de session ; paniers
perdus ; tâches commencées jamais finies ; notifications « Vous avez une tâche en attente » sans
dire laquelle.

**Exemple numérique.** Une démarche administrative en 6 étapes déconnecte après 10 minutes
d'inactivité et efface tout. Correction : sauvegarde automatique, reprise à l'étape exacte avec
récapitulatif de ce qui est déjà rempli, avertissement avant expiration avec bouton « Rester
connecté ».

---

## 13. Ratés (erreurs d'exécution)

**Définition.** Le but est bon, mais l'action réalisée n'est pas celle voulue. Ils naissent des
automatismes et touchent **surtout les experts**. Ils se produisent dans l'exécution, la
perception ou l'interprétation. Ils sont relativement faciles à détecter… si le feedback les
montre. Principaux types :
- **Capture** : une séquence fréquente prend le dessus sur une séquence rare qui commence pareil.
- **Description similaire** : la bonne action sur le mauvais objet, parce que deux cibles se
  ressemblent ou sont proches.
- **Oubli (défaillance de mémoire)** : une étape sautée, répétée, ou le résultat jamais vérifié,
  souvent après une interruption.
- **Mode** : la même commande fait autre chose selon un état qu'on a oublié ou qu'on ne voit pas.

**Questions à se poser.**
- Deux parcours commencent-ils par les mêmes étapes puis divergent-ils ?
- Des boutons aux effets opposés sont-ils identiques visuellement ou voisins ?
- L'interface a-t-elle des modes (édition/lecture, test/production, compte perso/pro,
  majuscules, sélection active) ? Le mode courant est-il impossible à manquer ?
- Une étape finale facile à oublier existe-t-elle après l'atteinte du but ?

**Signes d'un problème.** « J'ai cliqué sans faire attention » ; actions faites dans le mauvais
compte ou le mauvais environnement ; « Répondre à tous » au lieu de « Répondre » ; « Supprimer »
collé à « Enregistrer ».

**Exemple numérique.** Un back-office montre la même interface en recette et en production, seul
un petit libellé change en bas de page : des opérateurs suppriment des données réelles. Correction
(mode) : bandeau de couleur permanent et explicite en production, titre d'onglet préfixé, et
confirmation renforcée pour les actions destructrices en production uniquement. Autre exemple
(capture) : « Enregistrer » et « Enregistrer et publier » commencent au même endroit d'un menu ;
séparer les deux et rendre la publication visuellement distincte.

---

## 14. Méprises (erreurs d'intention)

**Définition.** L'action est exécutée comme prévu, mais le but ou le plan est mauvais. Elles
viennent du raisonnement conscient et touchent **surtout les novices** (ou tout le monde face à
l'inédit). Elles sont **difficiles à détecter** : les actions sont cohérentes avec le mauvais
diagnostic, donc semblent confirmer qu'on a raison. Types :
- **Fondées sur une règle** : situation mal identifiée, ou bonne règle appliquée hors contexte,
  ou résultat mal évalué.
- **Fondées sur la connaissance** : situation inconnue, modèle conceptuel absent ou faux.
- **Défaillance de mémoire** : oubli du but, du plan ou d'une évaluation déjà faite.

**Questions à se poser.**
- L'interface laisse-t-elle croire à une situation différente de la réalité (unité, devise,
  fuseau horaire, période) ?
- Les règles implicites du domaine sont-elles montrées au moment de décider ?
- L'état du système est-il présenté de façon synthétique et graphique pour poser le bon diagnostic ?
- Propose-t-on des interprétations alternatives quand une situation est ambiguë ?

**Signes d'un problème.** Erreurs « logiques » répétées par des gens compétents ; mauvaise unité
saisie ; décisions prises sur un indicateur mal compris ; longues sessions de support pour
démêler un malentendu.

**Exemple numérique.** Un formulaire de virement international demande « Montant » sans afficher
la devise à côté du champ : une personne saisit en devise locale une somme pensée en euros, soit
1 000 fois trop. Correction : devise affichée dans le champ, conversion en direct, contrôle de
vraisemblance (« ce montant dépasse de loin vos virements habituels »).

---

## 15. Concevoir pour l'erreur

**Définition.** Partir du principe que toutes les erreurs possibles arriveront, et organiser la
défense en couches : **prévenir** (contraintes, forçage), **détecter** (feedback, contrôle de
vraisemblance), **récupérer** (annuler, versions, corbeille), **ne pas punir** (traiter une saisie
imparfaite comme une approximation à compléter, pas comme une faute). Les confirmations
systématiques sont faibles : on confirme par réflexe, et on regarde l'action, pas l'objet. Une
confirmation utile montre **l'objet** concerné et **les conséquences**. Les accidents viennent
souvent de plusieurs failles qui s'alignent : ajouter des barrières indépendantes, réduire les
failles, alerter quand plusieurs s'alignent.

**Questions à se poser.**
- Chaque action destructrice est-elle annulable ? Sinon, la barrière est-elle proportionnée ?
- Les valeurs aberrantes (montant, dose, quantité, date) sont-elles détectées avant exécution ?
- Les messages d'erreur aident-ils à continuer sans tout recommencer ?
- La saisie est-elle tolérante (espaces, tirets, majuscules, formats de date variés) ?

**Signes d'un problème.** Formulaires vidés après une erreur ; messages accusateurs
(« saisie invalide ») ; confirmations à tous les clics ; absence de corbeille ou d'historique.

**Exemple numérique.** Fermer un onglet d'éditeur avec du texte non enregistré : au lieu d'une
boîte « Voulez-vous vraiment… ? », enregistrer automatiquement un brouillon et proposer
« Restaurer » à la réouverture. Pour un numéro de téléphone, accepter `06 12 34 56 78`,
`0612345678` et `+33 6 12…` et normaliser soi-même.

---

## 16. Conventions et standardisation

**Définition.** Les conventions sont des contraintes culturelles : apprises une fois, elles
servent partout. La cohérence est précieuse : si une nouvelle manière n'est que légèrement
meilleure, rester cohérent. Si elle est nettement meilleure, changer, mais **partout** — les
systèmes mixtes sont les pires. Tout changement de convention provoque une période de confusion
et des protestations, même s'il est meilleur. Quand on ne peut pas rendre l'information visible,
**standardiser** est le dernier recours : tout le monde n'apprend qu'une fois. Une norme doit
refléter le modèle mental des gens, pas la mécanique interne. Les métaphores héritées
(skeuomorphisme) facilitent la transition vers du nouveau.

**Questions à se poser.**
- L'interface respecte-t-elle les conventions de la plateforme (iOS, Android, web, bureau) et du
  secteur ?
- Le même geste ou la même icône a-t-il le même sens dans tout le produit ?
- Une rupture de convention est-elle justifiée par un gain net et accompagnée ?

**Signes d'un problème.** Icônes maison pour des actions standard ; « Annuler » à gauche sur un
écran et à droite sur l'autre ; geste de retour détourné ; deux composants différents pour la même
chose dans un même produit.

**Exemple numérique.** Une appli place « Valider » en gris à gauche et « Annuler » en couleur à
droite, contrairement au reste du produit : les gens annulent leurs saisies. Correction :
aligner sur la convention du design system et de la plateforme, documenter la règle.

---

## 17. Les trois niveaux de traitement

**Définition.** Trois niveaux travaillent ensemble :
- **Viscéral** : réaction immédiate et inconsciente à l'apparence, au son, au toucher (attirance,
  rejet, sentiment de sécurité ou de danger).
- **Comportemental** : l'usage, les automatismes et surtout les **attentes** : chaque action
  attend un résultat ; attente confirmée = sentiment de contrôle ; attente déçue sans explication =
  frustration. Le *flow* naît d'un défi juste au-dessus du niveau de compétence.
- **Réflexif** : la pensée consciente après coup, l'attribution des causes, la fierté ou la honte,
  le souvenir qu'on garde et qu'on raconte. Le souvenir pèse souvent plus que l'expérience vécue,
  et la fin d'un parcours marque particulièrement.

**Questions à se poser.**
- La première impression inspire-t-elle confiance (surtout pour l'argent, la santé, les données) ?
- Les attentes créées sont-elles tenues (temps annoncé, prix affiché, résultat promis) ?
- Comment se termine le parcours : sur une confirmation rassurante ou sur un écran vide ?
- La personne se sent-elle compétente ou bête en utilisant le produit ?

**Signes d'un problème.** Avis du type « joli mais pénible » ou « efficace mais austère et pas
rassurant » ; abandon à la dernière étape ; parcours qui finit sur une erreur ou une page
générique.

**Exemple numérique.** Une appli de déclaration en ligne est fonctionnelle, mais l'envoi final
affiche seulement « Opération effectuée » : les gens doutent, rappellent, gardent un souvenir
anxieux. Correction : écran de fin avec récapitulatif, accusé de réception téléchargeable,
prochaines étapes datées, ton chaleureux.

---

## 18. Auto-accusation et impuissance apprise

**Définition.** Face à un objet du quotidien qui résiste, les gens se blâment (« je suis nul avec
la technologie ») et le cachent ; après quelques échecs, certains renoncent à essayer
(impuissance apprise). Conséquence pour l'audit : **les problèmes ne remontent pas** dans les
retours, car les gens les attribuent à eux-mêmes. À l'inverse, quand quelque chose se produit
juste après une action, on croit l'avoir causé, même à tort.

**Questions à se poser.**
- Les messages d'erreur culpabilisent-ils (« vous avez saisi un mauvais… ») ?
- Une difficulté précoce bloque-t-elle tout le reste (comme un cours où l'on décroche à la
  troisième leçon) ?
- Les données de support sous-estiment-elles un problème parce que les gens n'osent pas le signaler ?

**Signes d'un problème.** Faible taux de signalement malgré des abandons élevés ; verbatims
d'autodépréciation ; segments entiers qui n'utilisent jamais une fonctionnalité.

**Exemple numérique.** Un logiciel de compta en ligne : l'import bancaire échoue silencieusement
pour un format de fichier ; les gens pensent avoir mal fait et ressaisissent tout à la main sans
contacter le support. Correction : détection et explication du format, conversion automatique,
message qui assume (« Nous n'avons pas pu lire ce fichier. Voici comment l'obtenir dans le bon
format »).

---

## 19. Activité vs tâche, commandes centrées sur l'activité

**Définition.** Une *activité* est un ensemble de tâches au service d'un but de plus haut niveau
(« organiser un voyage ») ; une *tâche* est une étape (« réserver un vol »). Concevoir pour
l'activité entière évite les ruptures entre outils et fait accepter la complexité nécessaire.
Les *commandes centrées sur l'activité* regroupent ce qui sert un même usage au lieu de séparer
par composant technique ; mais elles doivent toujours laisser un **réglage manuel** pour les cas
imprévus, sans casser l'activité en cours. Les gens apprennent volontiers ce qui leur paraît
essentiel à l'activité, pas ce qui leur paraît arbitraire.

**Questions à se poser.**
- La navigation suit-elle les activités des gens ou l'organigramme / l'architecture technique ?
- Une activité oblige-t-elle à jongler entre plusieurs écrans ou applis pour une même intention ?
- Les « modes scénario » laissent-ils des réglages fins sans tout réinitialiser ?

**Signes d'un problème.** Menus par module interne (« Référentiel », « Moteur », « Paramétrage ») ;
copier-coller entre écrans ; cas particuliers impossibles (« ce cas n'est pas prévu »).

**Exemple numérique.** Un outil de visioconférence sépare réglages audio, vidéo et partage dans
trois panneaux ; pour présenter, il faut passer par les trois. Correction : action « Présenter »
qui coupe les notifications, partage l'écran choisi et garde la caméra en vignette — avec un
accès direct à chaque réglage sans quitter la présentation.

---

## 20. Complexité vs confusion, fonctionnalitite

**Définition.** La complexité vient du monde et des tâches : elle est souvent légitime. Ce qui
est mauvais, c'est la **confusion** (compliqué = déroutant). Un bon modèle conceptuel rend le
complexe compréhensible. La *fonctionnalitite* est la tendance à ajouter des fonctions à chaque
version (pression des concurrents, demandes clients, saturation du marché) sans en retirer :
le produit devient incompréhensible. Copier la liste de fonctions des concurrents rend les
produits interchangeables ; mieux vaut renforcer ses points forts.

**Questions à se poser.**
- La complexité visible est-elle justifiée par l'activité, ou par l'histoire du produit ?
- Les fonctions rares sont-elles au même niveau que les fonctions fréquentes ?
- Une structure (regroupements, progressivité, valeurs par défaut) rend-elle la richesse lisible ?

**Signes d'un problème.** Barres d'outils surchargées ; paramètres dont personne ne connaît
l'effet ; « on a ajouté une option pour ce client » ; besoin d'une notice pour une action simple.

**Exemple numérique.** Une appli de notes passe de 5 à 40 options dans sa barre d'édition en trois
versions ; la majorité n'utilise que gras, liste et lien. Correction : barre minimale
contextuelle, commande « / » pour le reste, options avancées regroupées et cherchables — sans
supprimer les capacités.

---

## 21. Conception inclusive et stigmatisation

**Définition.** La personne moyenne n'existe pas : concevoir pour la moyenne exclut beaucoup de
monde. La **flexibilité** (taille de texte, contraste, orientation, vitesse, modes de saisie) est
la meilleure réponse. Ce qui aide les personnes ayant des besoins particuliers sert souvent tout
le monde. Une aide qui **stigmatise** est rejetée par ceux qui en ont besoin : mieux vaut une
fonction présentée comme un confort pour tous.

**Questions à se poser.**
- Le produit s'adapte-t-il (zoom, police, mode sombre, réduction des animations, saisie vocale) ?
- Les options d'aide sont-elles présentées comme des préférences normales ou comme un « mode
  handicap » ?
- Les cas limites (gauchers, petits écrans, connexion lente, autre langue) sont-ils pris en compte ?

**Signes d'un problème.** Mise en page qui casse au-delà de 150 % de zoom ; « version simplifiée »
séparée et moins bien tenue ; options d'accessibilité enfouies.
→ Pour la conformité, renvoyer vers `rgaa-checker` et `color-contrast-checker`.

**Exemple numérique.** Un site de transport propose un « mode malvoyant » séparé, peu utilisé.
Correction : réglages d'affichage (taille, contraste, espacement) intégrés à tous les profils et
mémorisés, présentés comme « Préférences d'affichage ».

---

## 22. Difficulté volontaire

**Définition.** Certaines choses doivent être difficiles pour certaines personnes ou à certains
moments : sécurité, actions dangereuses, contrôle parental, secrets, jeux. On utilise alors les
principes à l'envers (masquer, mapping non naturel, effort physique, délais, pas de feedback) —
**uniquement sur le point protégé** : le reste doit rester facile. Une sécurité trop pénible est
contournée (mot de passe sur post-it) et devient moins sûre.

**Questions à se poser.**
- La friction est-elle ciblée sur le bon geste et la bonne personne ?
- Les utilisateurs légitimes ont-ils un chemin simple (second facteur pratique, appareil de
  confiance) ?
- La mesure de sécurité crée-t-elle un nouveau risque (contournement, oubli, blocage) ?

**Signes d'un problème.** Règles de mot de passe extrêmes et renouvellements fréquents ;
captchas à chaque connexion ; utilisateurs qui partagent des comptes pour aller plus vite.

**Exemple numérique.** Supprimer définitivement un espace de travail : exiger la saisie de son nom
et un délai de 7 jours avec possibilité d'annuler est une bonne friction ; exiger la même chose
pour archiver une simple note serait une mauvaise friction.

---

## 23. Automatisation et changements de mode silencieux

**Définition.** L'automatisation fait très bien le routinier mais lâche sur les cas difficiles,
souvent sans prévenir — précisément quand on en a besoin. La personne, qui ne surveillait plus,
met du temps à comprendre ce qui se passe. Un passage silencieux à un mode dégradé est une erreur
de mode particulièrement dangereuse. Humains et machines doivent être pensés comme une équipe :
la machine calcule et exécute, la personne juge et formule le problème.

**Questions à se poser.**
- Quand l'automatisme (IA, synchronisation, règle, pilote automatique) change de mode ou échoue,
  est-ce visible immédiatement ?
- La personne peut-elle comprendre pourquoi le système a agi ainsi, et reprendre la main ?
- Le niveau de confiance ou la source des données est-il affiché ?

**Signes d'un problème.** Données périmées affichées comme fraîches ; suggestions automatiques
acceptées sans vérification ; tri ou filtrage automatique invisible ; « ça marchait depuis des
mois, personne n'a vu que ça s'était arrêté ».

**Exemple numérique.** Un tableau de bord passe en données en cache quand l'API tombe, sans
indication : les équipes pilotent sur des chiffres de la veille. Correction : horodatage
« Données à jour au… », bandeau d'alerte en mode dégradé, valeurs grisées au-delà d'un seuil.

---

## 24. Le son (et l'haptique) comme signifiant

**Définition.** Le son renseigne sur ce qu'on ne voit pas et quand les yeux sont occupés ailleurs
(un déclic de verrouillage, un bruit qui change quand quelque chose coince). Un bip générique
informe peu et agace ; un son doit dire quelque chose sur sa source et l'événement. L'absence de
son peut être dangereuse quand on comptait dessus. Combiner les modalités (vue, son, toucher)
soulage la mémoire de travail car elles interfèrent peu entre elles.

**Questions à se poser.**
- Les sons et vibrations distinguent-ils les événements (succès, erreur, message, alerte urgente) ?
- Sont-ils supprimables, et l'information reste-t-elle disponible visuellement ?
- Se déclenchent-ils au mauvais moment (la nuit, en réunion) ?

**Signes d'un problème.** Même son pour tout ; notifications sonores coupées par tous ; information
critique transmise uniquement par le son ou uniquement par la couleur.

**Exemple numérique.** Une appli de paiement sans contact sur montre : vibration courte unique
pour un paiement accepté et double vibration pour un refus, plus l'écran de statut — l'information
passe même sans regarder.

---

## 25. Résoudre le bon problème

**Définition.** La demande initiale est souvent un symptôme. Avant de corriger, remonter les causes
en enchaînant les « pourquoi » jusqu'à une cause sur laquelle on peut agir, sans s'arrêter à
« erreur humaine » (c'est le point de départ de l'analyse, pas sa conclusion). Les accidents ont
rarement une cause unique. En conception, alterner divergence et convergence : d'abord explorer
le problème, s'accorder sur le vrai problème, puis explorer les solutions et converger. Le
cycle centré humain — observer, générer des idées, prototyper, tester, recommencer — vérifie à
chaque tour qu'on traite le bon problème. Les gens décrivent mal leur propre façon de faire :
observer vaut mieux que demander.

**Questions à se poser.**
- Le problème signalé est-il la cause ou une conséquence ?
- Le but réel de la personne (le « pour quoi faire ») est-il mieux servi par une autre solution ?
- Qu'est-ce qui a été observé vs supposé ? Quel test simple permettrait de trancher ?

**Signes d'un problème.** Corrections successives d'un même écran sans effet ; demande formulée
comme une solution (« ajoutez un bouton ») ; conclusions de type « les utilisateurs doivent faire
attention ».

**Exemple numérique.** Demande : « ajouter une infobulle sur le champ IBAN car beaucoup d'erreurs ».
Pourquoi des erreurs ? Recopie depuis un PDF. Pourquoi recopier ? Le RIB n'est pas importable.
Pourquoi ? Personne ne l'a demandé. Correction proposée : import du RIB (photo ou fichier) et
vérification automatique de la clé, l'infobulle devient secondaire.
→ Pour vérifier les hypothèses avec de vrais utilisateurs : `test-utilisateur` (préparation, animation, analyse), puis `uxr-synthese` si besoin.
