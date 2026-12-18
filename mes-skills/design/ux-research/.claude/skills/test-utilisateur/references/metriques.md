# Référence — Métriques et gravité des problèmes

Métriques classiques du test d'utilisabilité (pratiques reconnues du métier).
L'échelle de gravité en 5 niveaux est aussi présentée dans *UX Research:
Practical Techniques for Designing Better Products*, David Farkas et Brad
Nunnally (O'Reilly), chapitre 14, comme outil de priorisation.

Principe : en test **formatif** (5 à 8 participants), les chiffres décrivent
l'échantillon et aident à prioriser ; ils ne prouvent rien sur l'ensemble des
utilisateurs. En test **sommatif** (20+ par groupe), on peut estimer et comparer,
avec des intervalles de confiance.

---

## 1. Réussite de la tâche

**Niveaux à noter :**
- **Succès** : critère de réussite atteint, sans aide.
- **Succès avec aide** : atteint après une aide de l'animateur → compté comme
  **non-réussite** dans le taux, mais signalé à part (il montre où l'aide a été
  nécessaire).
- **Échec** : le participant croit avoir fini mais le critère n'est pas atteint,
  ou temps limite dépassé.
- **Abandon** : le participant renonce.

**Présentation :**
- Moins de 10 participants : effectifs uniquement, « 3/5 réussites ».
- 10 participants ou plus : on peut ajouter un pourcentage **avec son intervalle
  de confiance**. Pour de petits échantillons, la méthode de Wald ajustée est
  simple et fiable :

```
p_ajusté = (réussites + 1,92) / (n + 3,84)
marge    = 1,96 × √( p_ajusté × (1 − p_ajusté) / (n + 3,84) )
IC 95 %  = p_ajusté ± marge   (borner entre 0 et 100 %)
```

Exemple : 8 réussites sur 10 → p_ajusté ≈ 0,72, marge ≈ 0,24 → l'intervalle
va d'environ 48 % à 95 %. Le dire : sur 10 personnes, « 80 % » est très imprécis.

---

## 2. Temps sur la tâche

- Mesurer du début de la lecture du scénario (ou du premier clic, à fixer
  dans le protocole et garder constant) jusqu'au critère de réussite.
- Calculer **uniquement sur les réussites** ; les échecs et abandons se
  rapportent à part.
- Petits échantillons : **médiane** et étendue (min-max). Les temps sont
  asymétriques (quelques personnes très lentes) : la moyenne arithmétique est
  trompeuse. Pour comparer deux versions, utiliser la moyenne géométrique
  (moyenne des logarithmes, puis exponentielle).
- La réflexion à voix haute ralentit : pour un test centré sur le temps,
  préférer la variante rétrospective.

---

## 3. Erreurs

- Une erreur = une action qui n'avance pas vers le but (mauvais clic, saisie
  refusée, retour arrière, mauvais choix dans une liste).
- Compter par tâche et décrire leur **type** : c'est le type qui guide la
  correction, plus que le nombre.

---

## 4. Difficulté perçue après chaque tâche (1 question)

« Globalement, cette tâche a été : 1 = très difficile … 7 = très facile », puis
« Qu'est-ce qui explique votre note ? » (la raison vaut plus que la note).
- Rapporter la moyenne par tâche et l'étendue.
- Comparer les tâches entre elles et les versions entre elles plutôt qu'à un
  seuil absolu.
- Un écart entre une note élevée et un échec observé est un signal à commenter
  (le participant ne s'est pas aperçu de son erreur).

---

## 5. SUS (System Usability Scale)

Questionnaire standard de 10 affirmations, libre d'usage, à remplir en fin de
séance, seul·e, sans discussion. Échelle de 1 (pas du tout d'accord) à 5 (tout
à fait d'accord). Adaptation française indicative ci-dessous ; pour une
publication ou une comparaison externe, utiliser une version française validée
(il en existe).

1. Je pense que j'aimerais utiliser ce système fréquemment.
2. J'ai trouvé ce système inutilement complexe.
3. J'ai trouvé ce système facile à utiliser.
4. Je pense que j'aurais besoin de l'aide d'une personne technique pour pouvoir
   utiliser ce système.
5. J'ai trouvé que les différentes fonctions de ce système étaient bien intégrées.
6. J'ai trouvé qu'il y avait trop d'incohérences dans ce système.
7. J'imagine que la plupart des gens apprendraient à utiliser ce système très
   rapidement.
8. J'ai trouvé ce système très lourd à utiliser.
9. Je me suis senti·e très en confiance en utilisant ce système.
10. J'ai dû apprendre beaucoup de choses avant de pouvoir utiliser ce système.

Remplacer « système » par le nom du produit si besoin, mais garder les
affirmations dans cet ordre (l'alternance positif / négatif est voulue).

**Calcul :**
```
Items impairs (1, 3, 5, 7, 9)  : note − 1
Items pairs   (2, 4, 6, 8, 10) : 5 − note
Score SUS = somme des 10 contributions × 2,5   → de 0 à 100
```
Exemple : contributions 3+3+3+2+3+2+3+3+3+2 = 27 → score 67,5.

**Lecture :**
- Un score sur 100 **n'est pas un pourcentage**.
- La moyenne observée sur un grand nombre d'études se situe autour de 68 :
  au-dessus, plutôt mieux que la moyenne ; au-dessous de 50, signal d'alerte
  sérieux ; au-dessus de 80, très bon niveau.
- Ne jamais interpréter les items un par un : seul le score global a du sens.
- Moins de 10 répondants : score indicatif, à présenter avec l'effectif et
  l'étendue, et à ne pas comparer finement à un autre produit.

---

## 6. Gravité des problèmes

**Échelle (0 à 4) :**

| Note | Niveau | Signification | Action |
|---|---|---|---|
| 0 | Pas un problème | Désaccord de l'équipe, cas non reproductible | Aucune |
| 1 | Cosmétique | Gêne légère, n'affecte pas la réussite | Si le temps le permet |
| 2 | Mineur | Ralentit ou agace, contourné seul | Priorité basse |
| 3 | Majeur | Ralentit fortement, erreurs, aide souvent nécessaire | Priorité haute |
| 4 | Bloquant | Empêche de réussir la tâche | À corriger avant mise en production |

**Règle de décision proposée** (à ajuster avec l'équipe) : croiser l'**impact**
sur la tâche et la **fréquence** dans l'échantillon.

| Impact \ Fréquence | 1 participant | Quelques-uns | La moitié ou plus |
|---|---|---|---|
| **Bloque** (échec, abandon) | 3 | 3 | 4 |
| **Ralentit / erreurs / aide** | 2 | 2 | 3 |
| **Gêne légère** | 1 | 1 | 2 |

Monter d'un niveau (maximum 4) si le problème est **persistant** (il se
reproduit à chaque usage, l'utilisateur ne peut pas apprendre à le contourner)
ou s'il touche une tâche critique pour le business ou la sécurité (paiement,
données personnelles, santé).

Bonnes pratiques :
- Noter la gravité **après** toutes les séances, à 2 ou 3 personnes
  indépendamment, puis confronter.
- Un problème rencontré par un seul participant n'est pas négligeable s'il est
  bloquant : en formatif, la fréquence dans 5 personnes est un indice, pas une
  mesure.
- Garder la gravité (impact sur l'utilisateur) séparée de l'**effort** de
  correction : la priorisation croise les deux ensuite.

---

## 7. Combien de participants

| Objectif | Ordre de grandeur |
|---|---|
| Trouver les problèmes les plus fréquents (formatif) | 5 par profil et par itération |
| Plusieurs profils très différents | 3 à 5 par profil |
| Mesurer un taux de réussite avec une précision acceptable | 20 ou plus |
| Comparer deux versions (sommatif) | 20+ par version, idéalement les mêmes tâches pour tous |
| Test non modéré quantitatif | 30 ou plus, après nettoyage des réponses inexploitables |

Prévoir 1 à 2 remplaçants (environ 2 absents sur 10 planifiés).
