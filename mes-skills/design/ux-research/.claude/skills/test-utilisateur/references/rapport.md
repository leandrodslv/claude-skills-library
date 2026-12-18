# Gabarit — Rapport de test utilisateur

> Structure en deux niveaux (résumé décideurs + rapport complet) et principe du
> « Et alors ? » inspirés de *UX Research: Practical Techniques for Designing
> Better Products*, David Farkas et Brad Nunnally (O'Reilly), chapitre 14.
> Synthèse et adaptation au test d'utilisabilité.

Deux documents, deux publics. Chaque constat doit répondre à « Et alors ? » :
quelle décision cela éclaire-t-il ?

---

## 1. Résumé décideurs (1 page ou 5 diapositives)

```
TEST UTILISATEUR — [Produit / parcours] · [dates] · [n] participants

CE QU'ON A TESTÉ
[Prototype / version] · [format] · [profils] · [n tâches]

EN BREF
[2-3 phrases : le parcours fonctionne-t-il ? où ça casse ?]

RÉSULTATS PAR TÂCHE
T1 [nom] : 5/5 ✔   T2 [nom] : 2/5 ✖ (bloquant)   T3 [nom] : 4/5
SUS : [score] (n = [..], indicatif si < 10)

LES 3 PROBLÈMES À CORRIGER EN PRIORITÉ
1. [Problème] — [n/N] participants — gravité [4] — [piste en 1 ligne]
2. [...]
3. [...]

CE QUI MARCHE (à préserver)
- [...]

PROCHAINE ÉTAPE PROPOSÉE
[Corriger P1-P3 puis retester avec 5 participants le [date] / autre étude]
```

---

## 2. Rapport complet

### 1. Introduction
Contexte, décision à éclairer, questions du test, équipe.

### 2. Points saillants
Reprise du résumé décideurs.

### 3. Méthode
Format (modéré / non modéré, présentiel / distanciel), prototype et version,
appareils, déroulé, métriques recueillies, réflexion à voix haute simultanée ou
rétrospective.

### 4. Participants
Tableau anonymisé : code, profil, critères clés, appareil. Écarts au plan
(absences, participant hors profil, remplaçant) et leur effet possible.

### 5. Résultats par tâche
Pour chaque tâche :

| Tâche | Réussites | Avec aide | Échecs / abandons | Temps médian (réussites) | Difficulté moyenne (1-7) |
|---|---|---|---|---|---|

Puis 3 à 5 lignes : ce qui s'est passé, chemins suivis, erreurs typiques,
verbatim représentatif.

### 6. Problèmes d'utilisabilité
Classés par gravité décroissante, une fiche par problème :

```
P# — [Titre court et factuel]
Gravité        : [0-4] · Fréquence : [n/N] · Tâche(s) : [T#]
Observé        : [ce que les participants ont fait]
Dit            : "[verbatim exact]" (P#)
Cause probable : [interprétation + niveau : certain / probable / supposé]
Piste          : [direction de correction]
Capture        : [image annotée]
```

### 7. Points positifs
Ce qui a fonctionné, avec preuves : à ne pas casser à l'itération suivante.

### 8. Mesures globales
SUS (score, effectif, étendue), questions ouvertes de fin de séance
regroupées par thème.

### 9. Recommandations
Une par problème ou groupe de problèmes, reliée à son P#. Indiquer la gravité
et laisser l'effort de correction à estimer avec l'équipe (matrice gravité ×
effort pour prioriser). Ne pas imposer de maquette : proposer une direction.

### 10. Limites
Taille et composition de l'échantillon, fidélité du prototype, zones non
testées, biais possibles (contexte de test artificiel, désirabilité sociale,
réflexion à voix haute qui ralentit), changements de protocole en cours de
campagne.

### 11. Prochaines étapes
Corrections à faire, nouveau test (quand, sur quoi), questions restées
ouvertes, études complémentaires (entretiens si le problème est un besoin mal
compris → `uxr-preparation`).

### Annexes
Plan de test, script, tâches, tableau tâches × participants, journal complet
des problèmes, journal des changements de protocole, questionnaire.

---

## 3. Bonnes pratiques de restitution

- **Montrer plutôt que dire** : un montage de 3 à 5 minutes d'extraits (avec
  consentement) convainc plus que dix diapositives. Repérer les moments forts
  horodatés pendant les séances.
- **Citations** anonymes (P#), avec le contexte (tâche en cours).
- **S'appuyer sur les observateurs** : rappeler ce qu'ils ont vu eux-mêmes.
- **Pas de pourcentages** sous 10 participants ; toujours l'effectif.
- **Transformer chaque problème retenu en ticket de backlog** qui renvoie à la
  fiche P# (justification, capture, extrait).
- **Tracer les itérations** : garder un tableau « version testée → problèmes →
  correction → résultat au test suivant » pour montrer les progrès.
- Pour un rendu Word, lire le skill `docx` avant de construire le fichier et
  vérifier le rendu (tableaux, numérotation) avant envoi.
