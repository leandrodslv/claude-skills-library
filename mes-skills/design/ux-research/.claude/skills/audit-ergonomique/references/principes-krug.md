# Référence — Principes web de Steve Krug

> Source : *Je ne veux pas chercher ! Optimisez la navigation de vos sites et
> menez vos internautes à bon port*, Steve Krug (2e éd., trad. fr., CampusPress,
> 2005). Synthèse reformulée, aucun passage reproduit. La section « Mobile »
> relève des pratiques courantes : cette édition ne traite pas du mobile.

Complément web de `principes-norman.md` : Norman explique les mécanismes
cognitifs, Krug les applique à la lecture réelle d'une page web. À utiliser
surtout pour les sites, pages d'accueil, parcours e-commerce et contenus.

Chaque fiche : **idée** → **questions d'audit** → **signes d'un problème**.

---

## 1. Ne pas faire réfléchir (première loi)

**Idée.** Une page doit être évidente d'elle-même : en la voyant, on comprend
ce que c'est et comment s'en servir sans effort. À défaut d'évidence totale,
elle doit au moins s'expliquer d'elle-même en un instant. Chaque petite
hésitation (« c'est cliquable ? », « ce mot veut dire quoi ? ») consomme de
l'attention et de la confiance.

**Questions.** Un nouveau venu comprend-il ce qu'est chaque élément sans le
lire en détail ? Les noms sont-ils ceux qu'il utiliserait ? Ce qui est
cliquable se voit-il ?

**Signes.** Noms « malins » ou maison, jargon marketing ou technique, boutons
qui ne ressemblent pas à des boutons, liens ambigus, plusieurs éléments qui
semblent faire la même chose.

## 2. On survole, on se contente, on tâtonne

**Idée.** Les gens ne lisent pas les pages : ils les **balaient** à la
recherche de mots qui correspondent à leur but. Ils ne cherchent pas la
meilleure option mais la **première qui semble convenir**. Ils comprennent
rarement le fonctionnement d'un site et s'en sortent par essais : tant que ça
marche, ils ne cherchent pas à comprendre.

**Conséquence d'audit.** Évaluer la page comme si l'on ne lisait que les
titres, libellés et mots en gras, quelques secondes. Ce qui n'est pas repérable
en survol n'existe pas pour la plupart des visiteurs.

## 3. Concevoir pour le survol

Cinq leviers :
1. **Hiérarchie visuelle claire** : plus c'est important, plus c'est visible ;
   ce qui est lié est regroupé ; ce qui est contenu dans un autre élément y est
   visuellement imbriqué.
2. **Conventions** : logo en haut à gauche ramenant à l'accueil, recherche en
   haut, panier en haut à droite, liens reconnaissables. Innover seulement si
   l'alternative est nettement meilleure **et** aussi claire.
3. **Zones bien délimitées** : on doit pouvoir dire d'un coup d'œil « ici la
   navigation, là le contenu, là la publicité ».
4. **Cliquable évident** : forme, couleur, curseur et emplacement cohérents.
5. **Réduire le bruit** : tout ce qui crie en même temps (couleurs, animations,
   promotions) ou s'entasse sans organisation brouille le survol.

**Signes.** Tout est mis en avant (donc rien ne l'est), publicités confondues
avec le contenu, textes en blocs compacts sans intertitres.

## 4. Le nombre de clics compte moins que leur clarté (deuxième loi)

**Idée.** Trois clics évidents valent mieux qu'un seul clic hésitant. Ce qui
fatigue, c'est d'avoir à **choisir sans savoir** à chaque étape.

**Questions.** À chaque écran, le bon choix est-il évident pour la tâche
visée ? Les options sont-elles mutuellement exclusives et nommées dans les
mots de l'utilisateur ?

## 5. Supprimer la moitié des mots, puis encore la moitié (troisième loi)

**Idée.** Le texte inutile noie le texte utile. Cibles prioritaires : les
paragraphes d'accueil qui félicitent le visiteur d'être venu et les
**instructions** (personne ne les lit ; mieux vaut rendre l'action évidente).

**Signes.** Introductions de plusieurs lignes avant le contenu, « mode
d'emploi » au-dessus des formulaires, répétition d'une même idée.

## 6. Navigation persistante

**Idée.** La navigation dit à la fois **ce qu'on peut trouver**, **comment
l'utiliser** et **où l'on est** ; elle inspire confiance dans le site.

Éléments attendus sur toutes les pages (sauf parcours de saisie, où une
navigation réduite convient) :
- **Identité** (logo, nom du site) qui ramène à l'accueil ;
- **Rubriques principales** ;
- **Utilitaires** (compte, aide, panier…) peu nombreux, plus discrets ;
- **Recherche** : un champ, un bouton nommé simplement (« Rechercher »),
  sans options superflues.

**Questions.** Les niveaux profonds de l'arborescence sont-ils aussi soignés
que le haut ? (Ils sont souvent oubliés.)

## 7. Nom de page et « vous êtes ici »

- Chaque page a un **titre visible**, placé de façon cohérente, qui
  **correspond au lien cliqué** pour y arriver.
- La position actuelle est signalée dans la navigation, **assez nettement** :
  un indicateur trop discret est un défaut fréquent.
- **Fil d'Ariane** : en haut de page, séparateurs explicites, dernier élément
  (la page actuelle) mis en valeur ; il complète le titre, il ne le remplace
  pas.
- Les **onglets**, quand ils sont bien faits (onglet actif relié visuellement
  au contenu), sont un repère très efficace.

## 8. Le test du coffre de voiture

Sur une page interne choisie au hasard, regardée quelques secondes comme si
l'on venait d'y être déposé, on doit pouvoir répondre :
1. Quel est ce site ?
2. Sur quelle page suis-je ?
3. Quelles sont les grandes rubriques ?
4. Quelles options ai-je à ce niveau ?
5. Où suis-je dans l'ensemble ?
6. Comment lancer une recherche ?

Chaque réponse incertaine est un constat. Bon exercice à faire en atelier avec
l'équipe, ou en test utilisateur (`test-utilisateur/references/test-leger.md`).

## 9. Page d'accueil

**Idée.** Elle doit, avant tout, dire **ce qu'est le site** et **à quoi il
sert** ; puis offrir des **points de départ** (recherche, rubriques, contenus
phares) et donner envie d'aller plus loin. Les habitués s'en passent, les
nouveaux venus en dépendent.

**Leviers.** Un slogan court, clair et différenciant près du logo ; un bref
texte de présentation si nécessaire ; les points d'entrée visibles sans
défilement.

**Signes.** Accroche vague ou interchangeable avec celle d'un concurrent ;
promotion de chaque service qui réclame « sa » place jusqu'à saturer la page
(chacun y gagne, tout le monde y perd) ; menus déroulants pour des choix que
le visiteur ne connaît pas encore.

## 10. Le réservoir de bonne volonté

**Idée.** Chaque visiteur arrive avec une réserve de patience et de confiance.
Chaque irritation la vide, chaque attention la remplit. Une fois vide, il
part, souvent pour de bon.

**Ce qui la vide.** Cacher l'information recherchée (prix, frais, délais,
téléphone du service client) ; imposer un format de saisie arbitraire ;
demander des informations sans rapport avec la tâche ; un ton faussement
chaleureux ; des obstacles avant le contenu (animations d'introduction,
fenêtres surgissantes) ; une apparence négligée.

**Ce qui la remplit.** Rendre évidentes les tâches principales ; dire
franchement ce que les gens veulent savoir ; épargner des étapes ; une aide ou
FAQ qui répond aux vraies questions ; des pages faciles à imprimer ou
partager ; des erreurs faciles à corriger ; s'excuser quand on ne peut pas
répondre au besoin.

## 11. Accessibilité

- Corriger d'abord les problèmes d'utilisabilité qui gênent tout le monde :
  ils pèsent encore plus lourd pour les personnes en situation de handicap.
- Les utilisateurs de lecteurs d'écran **survolent aussi**, à l'oreille : titres
  structurés, liens explicites, lien d'évitement vers le contenu.
- Points de base : texte alternatif pertinent, libellés associés aux champs,
  navigation complète au clavier, taille de texte ajustable, mise en forme par
  feuille de style.
- Pour mesurer la conformité : renvoyer vers `rgaa-checker` et
  `color-contrast-checker`.

## 12. Mobile (pratiques courantes, hors édition citée)

Les principes précédents s'appliquent avec plus de force sur petit écran :
- Hiérarchie encore plus stricte : la tâche principale d'abord.
- Navigation masquée = navigation moins découverte : garder visibles les une
  ou deux actions essentielles.
- Cibles tactiles assez grandes et espacées ; pas d'information portée
  uniquement par le survol.
- Formulaires courts, claviers adaptés au type de saisie, auto-remplissage.
- Ne pas retirer de contenu important de la version mobile : les gens veulent
  pouvoir tout faire.

## 13. Débats d'équipe et tests

Les désaccords du type « les gens préfèrent… » opposent souvent des goûts
personnels. Il n'existe pas d'utilisateur moyen : la réponse dépend du
contexte. Dans le rapport, proposer de trancher par un **test rapide**
(`test-utilisateur`, mode léger) plutôt que par l'argument. Rappeler aussi
qu'un groupe de discussion recueille des opinions, pas l'usage réel.

---

## Correspondance avec la grille Norman

| Krug | Norman (`principes-norman.md`) |
|---|---|
| Ne pas faire réfléchir, cliquable évident | Découvrabilité, signifiants |
| Conventions | Contraintes culturelles, standards |
| Hiérarchie visuelle, zones délimitées | Mapping, groupement |
| Nom de page, « vous êtes ici » | Feedback, état du système visible |
| Noms des liens dans les mots de l'utilisateur | Modèle conceptuel, image système |
| Bonne volonté | Niveaux émotionnels (comportemental, réflexif) |
