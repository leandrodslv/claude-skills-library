# Référence — Recrutement et screener

> Source d'inspiration : *UX Research: Practical Techniques for Designing Better
> Products*, David Farkas et Brad Nunnally (O'Reilly), chapitres 6 et 7.
> Synthèse et adaptation, complétées par les pratiques courantes du métier.

Le recrutement est le premier risque d'une étude : avec les mauvaises personnes,
même un excellent guide ne produit rien d'utilisable. À utiliser pour enrichir
le LIVRABLE 2 (profil participant) ou quand l'utilisateur demande un screener.

---

## 1. Identifier qui recruter

**Partir de ce qui existe déjà** avant d'inventer des profils :
- études qualitatives passées (qui manquait ? que referait l'équipe autrement ?) ;
- analytics (zones géographiques, usages, groupes sous-représentés) ;
- segments marketing (à compléter : ils décrivent des achats, pas des usages) ;
- personas existants.

**Sinon, écrire un profil utilisateur de base** par groupe : objectifs, contexte,
comportements clés, quelques repères démographiques. Le faire valider par les
parties prenantes **avant** de recruter : c'est le bon moment pour régler un
désaccord sur la cible.

**Prioriser les profils** : on ne peut pas tous les recruter. Critères possibles :
fréquence d'usage attendue, poids business, risque, ou au contraire non-usagers
à conquérir. Toujours garder au moins un profil « résistant » ou peu utilisateur
(règle du skill).

**Lister les comportements clés** à filtrer, dérivés des objectifs que le produit
aide à atteindre. Exemples : achète plutôt sur mobile ou sur ordinateur ; compare
des avis avant d'acheter ; cherche d'abord une réponse en ligne avant d'appeler un
humain ; utilise le service chez soi, au bureau, en déplacement.

---

## 2. Rédiger le screener

Le screener est un **document interne** (questionnaire de sélection) qui sert de
base commune à l'équipe ou au prestataire de recrutement.

**Règles :**
- 10 à 15 min maximum à remplir ; plus court = mieux.
- Majorité de questions à choix multiples : chaque réponse **qualifie**,
  **disqualifie** ou **alimente un quota**.
- D'abord quelques filtres démographiques larges (âge, situation, métier) pour
  réduire le vivier, puis les **filtres comportementaux**, qui comptent le plus.
- Ne pas révéler la bonne réponse : proposer plusieurs options plausibles,
  dont celles qui disqualifient.
- Exclure par défaut les personnes travaillant dans le domaine étudié, en
  études de marché, en UX ou dans l'entreprise commanditaire (sauf étude
  interne), et les « participants professionnels » (étude récente).
- Une question ouverte de contrôle pour vérifier l'aisance à s'exprimer
  (entretien) : « Décrivez la dernière fois que vous avez… ».
- Jamais de recrutement « au hasard » (proches, collègues) sans screener :
  quelqu'un sans le contexte ni l'expérience du sujet ne produit pas de
  données utiles.

**Gabarit :**

```
SCREENER — [Nom de l'étude]
Objectif (interne) : [ce qu'on cherche à apprendre]
Profils et quotas : [Profil A : n] · [Profil B : n] · [backup : n]

Intro lue / affichée : présentation courte, durée, dédommagement, confidentialité.

Q1. [Filtre d'exclusion secteur]       → si [réponse X] : STOP
Q2. [Tranche d'âge / situation]        → quota [..]
Q3. [Fréquence du comportement clé]    → "jamais" : STOP · "souvent" : profil A
Q4. [Contexte d'usage]                 → quota mixité
Q5. [Outil / canal utilisé aujourd'hui] → au moins [n] sur [canal]
Q6. [Dernière étude à laquelle participé] → < 6 mois : STOP
Q7. [Question ouverte d'articulation]  → réponse vague : à éviter
Q8. Disponibilités + format (présentiel / visio) + équipement (caméra, micro)

Fiche participant retenue : code P#, profil, réponses clés (pour l'animateur).
```

**Quotas** : en qualitatif, viser 3 à 5 personnes par profil, à ajuster selon
l'importance du profil et la difficulté à le trouver. Les quotas évitent un
échantillon déséquilibré (ex. 5 gros acheteurs en ligne, 3 modérés).

---

## 3. Canaux de recrutement

| Canal | Atout | Point de vigilance |
|---|---|---|
| **Interne** (salariés, conseillers) | Accès direct | Impliquer tôt les managers, sinon ils bloquent l'accès ; rassurer sur l'objectif |
| **En propre** (réseau, formulaire + email) | Gratuit | Lent : compter au moins 2 semaines ; screener obligatoire |
| **Intercept en ligne** (bandeau ou fenêtre sur le site / l'app) | Vrais utilisateurs, flux régulier | Message court : activité, durée, dédommagement |
| **Intercept sur place** (là où sont les gens) | Contexte réel | Pitch de 5-10 secondes, support visible qui rassure ; beaucoup de refus, c'est normal |
| **Liste de contacts ayant accepté d'être sollicités** | Rapide | Dire d'emblée pourquoi on appelle et d'où vient le numéro |
| **Prestataire de recrutement** | Profils mieux ciblés | Coût ; un membre de l'équipe doit piloter et vérifier |
| **Recrutement par le client** | Utile quand tout passe par la relation | Le client propose les plus disponibles, pas les plus pertinents : contrôler |
| **Emailing, bannières** | Complément passif | Jamais comme canal principal |

Public restreint ou difficile d'accès (cadres dirigeants, experts) : passer par
les personnes qui gèrent leur agenda plutôt que de les contacter directement.

---

## 4. Planifier les séances

- Séances intensives (entretien long, observation) : **3 à 4 par jour** maximum.
  Séances plus légères : 5 à 6. Au-delà, la qualité d'écoute baisse.
- Test non modéré : 15 à 30 min par participant ; au-delà, l'attention décroche.
- Prévoir du temps entre deux séances : sauvegarder, réinitialiser le prototype,
  débriefer, souffler. Prévoir aussi le déjeuner.
- Envoyer confirmation + rappel la veille (lien, adresse, durée, contact).

**Absences et « mauvais » participants :**
- Sur 10 personnes planifiées, compter environ 8 présentes. Recruter 1 à 2
  **remplaçants**, éventuellement un remplaçant disponible sur plusieurs
  créneaux, dédommagé lui aussi.
- Un participant qui ne correspond pas au profil malgré le screener reste utile :
  recentrer sur les objectifs clés, traiter ses données comme **complémentaires**
  et le signaler dans les notes (ou l'utiliser comme cas limite).
- Si le client s'inquiète des absences : c'est normal, ce n'est pas un signe de
  désintérêt.

---

## 5. Dédommagement

- Annoncer le montant et la forme **avant** la séance (email de recrutement).
- Formes : virement ou carte cadeau générique, bon d'achat, produit de
  l'entreprise. Si envoi par email : dire quand, depuis quelle adresse, comment
  l'utiliser.
- Préciser que le dédommagement est acquis même si le participant arrête en
  cours de route.
- Faire signer ou confirmer la réception (trace comptable, évite les litiges).
- En interne (salariés), vérifier les règles de l'entreprise : souvent pas de
  dédommagement financier, mais une reconnaissance ou un temps dédié.
