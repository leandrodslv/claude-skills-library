# Référence — Analyse de paysage et revue heuristique

> Source d'inspiration : *UX Research: Practical Techniques for Designing Better
> Products*, David Farkas et Brad Nunnally (O'Reilly), chapitre 4 (méthodes de
> cadrage à faible coût). Synthèse et adaptation.

Deux méthodes de bureau, rapides et peu coûteuses, qui complètent la recherche
secondaire au stade du cadrage. Elles ne remplacent pas les sources : elles
produisent des **observations de l'équipe**, à traiter comme des INFÉRENCES
(confiance plafonnée à « moyen ») tant qu'aucune source externe ou recherche
terrain ne les confirme.

---

## 1. Analyse de paysage (concurrents et alternatives)

**But :** repérer les grands manques et opportunités d'un domaine en regardant
comment d'autres répondent déjà, en partie, au même besoin.

**Quoi regarder :**
- concurrents directs (même offre, même public) ;
- alternatives indirectes ou non numériques (pour un nouveau service de
  mobilité : autopartage, vélos en libre-service, covoiturage, transports en
  commun) ;
- contournements que les gens ont déjà inventés (tableurs, groupes de
  messagerie, papier).

**Grille de relevé (une ligne par acteur) :**

| Acteur | Type (direct / indirect / contournement) | Public visé | Promesse | Fonctionnalités clés | Parcours observé (étapes, frictions) | Modèle économique | Date du relevé | Source (URL publique) |
|---|---|---|---|---|---|---|---|---|

**Limites à signaler :**
- seulement ce qui est visible publiquement (pas les données d'usage) ;
- vision biaisée par ce que l'équipe juge important, sans les utilisateurs ni
  les parties prenantes ;
- une fonctionnalité présente chez tous n'est pas forcément utile, une absente
  n'est pas forcément une opportunité.

Au registre : une ligne par acteur, type « contenu d'acteur », notes selon
`grille-fiabilite.md` (B pour un fait vérifiable et daté, C pour une pratique
déclarée).

---

## 2. Revue heuristique (évaluation experte de l'existant)

**But :** relever, sans utilisateurs, les écarts évidents d'un produit existant
(le nôtre de préférence, éventuellement un concurrent) par rapport à des
principes reconnus d'utilisabilité. À faire en tout début de projet.

**Référentiels possibles :** les 10 heuristiques d'utilisabilité les plus
répandues dans le métier (visibilité de l'état du système, langage de
l'utilisateur, contrôle et liberté, cohérence, prévention des erreurs,
reconnaissance plutôt que mémorisation, flexibilité, design épuré, aide à la
récupération après erreur, aide et documentation), des heuristiques
d'architecture de l'information, ou des principes d'ingénierie cognitive.
Pour l'accessibilité, s'appuyer sur le RGAA ou les WCAG (normatifs).

**Fiche par problème relevé :**

```
H# — [Résumé en 1 phrase de la tâche concernée]
Écran / URL        : [...]
Points positifs    : [ce qui fonctionne bien à cet endroit]
Heuristique(s)     : [référence de la ou des heuristiques non respectées]
Détail             : [description factuelle du problème]
Gravité estimée    : 0 à 4 (voir skill test-utilisateur)
Capture            : [image]
```

Pour un audit expert complet et priorisé d'une interface, utiliser le skill
`audit-ergonomique` ; la fiche ci-dessus suffit pour un repérage rapide au
cadrage.

**Bonnes pratiques :**
- 2 à 3 évaluateurs indépendants, puis mise en commun : un seul évaluateur
  rate une bonne partie des problèmes.
- Évaluer le long de tâches réelles, pas écran par écran.
- Une revue heuristique produit des **hypothèses de problèmes** : les vérifier
  ensuite par un test utilisateur (skill `test-utilisateur`).
