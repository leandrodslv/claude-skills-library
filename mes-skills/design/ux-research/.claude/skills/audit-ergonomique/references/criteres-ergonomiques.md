# Référence — Critères ergonomiques et évaluation heuristique

> Sources : *Méthodes de design UX : 30 méthodes fondamentales pour concevoir et
> évaluer les systèmes interactifs*, Carine Lallemand et Guillaume Gronier
> (Eyrolles, 2016), fiches « Évaluation experte » et « Inspection cognitive » ;
> critères ergonomiques de Bastien et Scapin (1993) ;
> heuristiques d'utilisabilité de Jakob Nielsen. Le livre se contente de lister
> ces référentiels : les définitions ci-dessous sont reformulées à partir des
> pratiques courantes du métier.

Ce fichier complète `principes-norman.md` (le **pourquoi** cognitif) par des
**grilles d'inspection** directement utilisables pour une évaluation experte.

---

## 1. Quel référentiel choisir

| Référentiel | Atout | Quand le préférer |
|---|---|---|
| **Critères de Bastien et Scapin** (8 critères, 18 sous-critères) | Très structuré, francophone, bon pour classer les problèmes | Audit détaillé, rapport à un client francophone, logiciels métiers |
| **10 heuristiques de Nielsen** | Court, connu de tous, rapide à appliquer | Revue rapide, équipe déjà familière, sites et applications grand public |
| **Principes de Norman** (`principes-norman.md`) | Explique la cause cognitive | Expliquer **pourquoi** un problème survient et convaincre |
| **Principes de Krug** (`principes-krug.md`) | Centré web : survol, navigation, page d'accueil | Sites éditoriaux, e-commerce, pages d'accueil |
| Check-lists (ex. bonnes pratiques qualité web, ISO 9241) | Exhaustives, vérifiables oui/non | Contrôle qualité systématique, en complément |

On peut combiner : relever les problèmes avec Bastien et Scapin ou Nielsen,
les expliquer avec Norman. Ne pas multiplier les référentiels dans un même
rapport au point de rendre le classement illisible : en choisir **un** pour
étiqueter chaque problème.

---

## 2. Les 8 critères ergonomiques de Bastien et Scapin

### 1. Guidage
Tout ce qui oriente, informe et conduit l'utilisateur.
- **Incitation** : l'interface indique ce qu'on peut faire et comment
  (libellés de champs, formats attendus, actions disponibles).
- **Groupement et distinction entre éléments** : ce qui va ensemble est
  regroupé et visuellement distinct du reste, par la position et par le format
  (couleur, forme, typographie).
- **Retour immédiat (feedback)** : chaque action produit une réponse visible et
  rapide (chargement, confirmation, changement d'état).
- **Lisibilité** : texte et éléments faciles à lire (contraste, taille,
  longueur de ligne, casse).

### 2. Charge de travail
Réduire l'effort perceptif, mental et moteur.
- **Brièveté** : *concision* (libellés et saisies courts) et *actions minimales*
  (le moins d'étapes possible pour atteindre le but).
- **Densité informationnelle** : n'afficher que ce qui est utile à la tâche ;
  ne pas obliger à mémoriser une information d'un écran à l'autre.

### 3. Contrôle explicite
L'utilisateur garde la main.
- **Actions explicites** : le système n'agit que sur demande claire de
  l'utilisateur (pas de validation implicite, pas d'action surprise).
- **Contrôle utilisateur** : possibilité d'interrompre, d'annuler, de
  reprendre, de régler le rythme.

### 4. Adaptabilité
L'interface s'ajuste aux contextes et aux personnes.
- **Flexibilité** : plusieurs façons d'atteindre un même but, personnalisation.
- **Prise en compte de l'expérience** : guidage pour les novices, raccourcis
  pour les habitués.

### 5. Gestion des erreurs
- **Protection contre les erreurs** : prévenir plutôt que guérir (contraintes,
  valeurs par défaut, confirmation des actions destructrices).
- **Qualité des messages d'erreur** : dire précisément ce qui ne va pas et
  comment corriger, en langage clair et sans culpabiliser.
- **Correction des erreurs** : corriger seulement ce qui est faux, sans tout
  ressaisir ; annuler facilement.

### 6. Homogénéité / cohérence
Les mêmes choses ont la même apparence, le même nom, la même place et le même
comportement partout (et d'un écran à l'autre).

### 7. Signifiance des codes et dénominations
Les libellés, icônes, couleurs et abréviations ont un sens évident pour
l'utilisateur et correspondent à ce qu'ils désignent.

### 8. Compatibilité
L'interface correspond aux caractéristiques des utilisateurs (vocabulaire,
habitudes, capacités) et à leurs tâches réelles (ordre des étapes, formats
de données, documents de référence).

---

## 3. Les 10 heuristiques de Nielsen (reformulées)

| # | Heuristique | Question d'inspection |
|---|---|---|
| H1 | Visibilité de l'état du système | L'utilisateur sait-il toujours ce qui se passe ? |
| H2 | Correspondance avec le monde réel | Les mots et l'ordre des choses sont-ils ceux de l'utilisateur ? |
| H3 | Contrôle et liberté | Peut-il sortir, annuler, revenir facilement ? |
| H4 | Cohérence et standards | Les conventions de la plateforme et du produit sont-elles respectées ? |
| H5 | Prévention des erreurs | L'interface empêche-t-elle les erreurs probables ? |
| H6 | Reconnaître plutôt que se souvenir | Les options sont-elles visibles plutôt qu'à mémoriser ? |
| H7 | Flexibilité et efficacité | Les habitués disposent-ils de raccourcis ? |
| H8 | Esthétique et sobriété | Chaque élément affiché est-il utile ? |
| H9 | Aide à reconnaître, diagnostiquer et corriger les erreurs | Les messages expliquent-ils le problème et la solution ? |
| H10 | Aide et documentation | Une aide ciblée est-elle disponible si nécessaire ? |

Correspondance indicative : H1 ↔ retour immédiat ; H2 ↔ compatibilité et
signifiance ; H3 ↔ contrôle explicite ; H4 ↔ homogénéité ; H5, H9 ↔ gestion
des erreurs ; H6, H8 ↔ charge de travail ; H7 ↔ adaptabilité.

---

## 4. Déroulé d'une évaluation experte

D'après la fiche « Évaluation experte » de Lallemand et Gronier, reformulée :

1. **Cadrer** : objectifs, publics, tâches principales, périmètre (écrans,
   parcours), référentiel choisi.
2. **Inspecter individuellement** : idéalement plusieurs évaluateurs (souvent
   3 à 5) travaillent séparément, car chacun repère des problèmes différents.
   Deux façons de procéder : **écran par écran** (en passant chaque critère)
   ou **critère par critère** (en parcourant tous les écrans). Prévoir un
   premier passage libre, puis un passage par tâche.
3. **Consigner chaque problème** : capture, localisation, critère enfreint,
   description factuelle, gravité, recommandation. Relever aussi les **points
   forts** (en pratique, la grande majorité des constats sont négatifs ; garder
   quelques positifs aide l'équipe à savoir quoi préserver).
4. **Consolider** : fusionner les doublons, harmoniser les gravités en
   discutant les désaccords.
5. **Restituer** : rapport numéroté par problème, trié par gravité, avec
   recommandations concrètes. Gravité selon la grille de ce skill (impact,
   fréquence, irréversibilité → P0-P3, voir `grille-audit.md`).
6. **Vérifier avec des utilisateurs** : l'évaluation experte prédit des
   problèmes, elle ne les prouve pas. Confirmer les P0/P1 présumés par un test
   → skill `test-utilisateur`.

### Variante express (environ 30 minutes)
Pour une revue « de couloir » : définir un persona et une tâche, parcourir le
produit en se mettant à sa place, noter les obstacles au fil de l'eau, puis
retenir les 3 à 5 plus graves. Raconter le parcours du persona (« elle
cherche… elle ne voit pas… ») rend le constat plus parlant pour l'équipe.

---

## 5. Inspection cognitive (cognitive walkthrough)

Méthode experte centrée sur **l'apprentissage par l'exploration** : un nouvel
utilisateur trouverait-il seul, à chaque étape, la bonne action ?

**Préparation** : choisir des tâches représentatives (une dizaine au plus),
décrire pour chacune la suite d'actions correcte, préciser le profil visé, et
disposer d'une maquette ou d'un prototype suffisamment complet.

**Analyse** : pour chaque action de la séquence, chaque évaluateur se pose
quatre questions (formulation libre) :
1. L'utilisateur cherchera-t-il à faire cette action à ce moment-là ?
2. Remarquera-t-il que l'élément permettant de la faire est disponible ?
3. Fera-t-il le lien entre cet élément et ce qu'il veut obtenir ?
4. Après l'action, comprendra-t-il, grâce au retour du système, qu'il progresse ?

Chaque « non » est un problème probable, consigné avec sa justification.

**Suivi** : consolidation en groupe, recommandations, puis test utilisateur
pour confirmer.

Bien adaptée aux produits grand public utilisés sans formation ; peu adaptée
aux outils experts. Elle trouve en général moins de problèmes que l'évaluation
heuristique, mais mieux argumentés. Les deux questions centrales recoupent les
« gouffres » de l'exécution et de l'évaluation de Norman
(`principes-norman.md`).

---

## 6. Limites à rappeler dans le rapport

- Les experts trouvent des problèmes que les utilisateurs ne rencontrent pas,
  et en ratent d'autres : toujours présenter les constats comme **présumés**.
- Un évaluateur seul ne voit qu'une partie des problèmes : le dire si c'est le
  cas.
- Un critère non respecté n'est pas forcément grave : la gravité dépend de la
  tâche et de la fréquence, pas du critère.
