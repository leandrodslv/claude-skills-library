# Gabarits — Grille d'observation et journal des problèmes

Préparer la grille **avant** les séances, avec une colonne par point
d'attention de chaque tâche : le preneur de notes sait quoi regarder, et
l'analyse démarre déjà structurée. Un tableur partagé (ou une base Notion)
permet aux observateurs à distance de remplir en parallèle.

> Principes de prise de notes et de débrief inspirés de *UX Research: Practical
> Techniques for Designing Better Products*, David Farkas et Brad Nunnally
> (O'Reilly), chapitres 8, 12 et 13.

---

## 1. Fiche participant × tâche (preneur de notes)

```
Participant : P[#] · Profil : [..] · Date : [..] · Appareil : [..]
Animateur : [..] · Preneur de notes : [..]

TÂCHE T[#] — [nom court]
Début : [hh:mm:ss]   Fin : [hh:mm:ss]   Durée : [mm:ss]
Résultat : ☐ Succès  ☐ Succès avec aide (niveau 1 / 2 / 3)  ☐ Échec  ☐ Abandon
Chemin suivi       : [écran A → B → retour A → C]
Erreurs            : [clic sur mauvais élément, saisie refusée…]  Nb : [..]
Hésitations        : [où, combien de temps]
Verbatims          : "[citation exacte]" [hh:mm]
Réactions          : [surprise, agacement, soulagement… + moment]
Difficulté perçue  : [1-7]  Raison donnée : "[..]"
Problèmes repérés  : [P# du journal, ou nouveau]
Moment fort vidéo  : [hh:mm] [pourquoi]
Remarques          : [..]
```

Règles :
- Noter ce qui est **observé**, pas l'interprétation (« revient 3 fois au menu »
  plutôt que « est perdu »). L'interprétation se fait au débrief.
- Verbatims mot pour mot, entre guillemets, avec l'heure.
- Une idée par ligne : cela évite de devoir redécouper à l'analyse.
- Prise de notes sur ordinateur : garder un rythme de frappe régulier, pour que
  le participant ne devine pas ce qui « intéresse ».

---

## 2. Tableau de synthèse tâches × participants

À remplir après chaque séance (5 min de débrief).

| Tâche | P1 | P2 | P3 | P4 | P5 | Réussites | Temps médian (réussites) | Difficulté moyenne |
|---|---|---|---|---|---|---|---|---|
| T1 | ✔ 1:12 · 6 | ✔ 0:58 · 7 | A 2:40 · 4 | ✔ 1:30 · 5 | ✖ — · 2 | 3/5 | 1:12 | 4,8 |
| T2 | … | | | | | | | |

Légende : ✔ succès · A succès avec aide · ✖ échec · ⊘ abandon ; puis temps ·
difficulté perçue (1-7).

---

## 3. Journal des problèmes (commun à l'équipe)

Une ligne par **problème**, pas par occurrence : on ajoute les participants au
fur et à mesure.

| ID | Problème (observable) | Tâche(s) | Participants concernés | Fréquence | Impact (bloque / ralentit / gêne) | Gravité (0-4) | Preuve (verbatim, minutage) | Piste |
|---|---|---|---|---|---|---|---|---|
| P1 | Le bouton de validation n'est pas repéré sous le pli | T2 | P1, P3, P5 | 3/5 | Ralentit (> 1 min) | 3 | P3 « il est où le bouton ? » 14:20 | Rendre l'action principale visible sans défiler |

La gravité se fixe **après** toutes les séances, à plusieurs (voir
`metriques.md`).

---

## 4. Fiche observateur (version courte)

À distribuer aux observateurs pour qu'ils restent actifs sans interrompre :

```
Séance : P[#] · Observateur : [..]
3 choses qui m'ont surpris·e :
1. [..]  2. [..]  3. [..]
Citations marquantes (avec heure) :
Questions à poser en fin de séance :
```

---

## 5. Débrief

**Après chaque séance (5 min)** : compléter le tableau de synthèse ; ajouter ou
mettre à jour les lignes du journal des problèmes ; noter si une consigne ou une
tâche a posé problème en tant que consigne (et non à cause de l'interface).

**En fin de journée** : chacun écrit en silence 3 à 5 observations, tour de
table, mise à jour du journal, décision sur d'éventuels ajustements (consignés
au journal des changements de protocole), court message aux parties prenantes
absentes.

**Signe de saturation** : à partir d'une certaine séance, plus aucun problème
nouveau n'apparaît, seulement des répétitions : le dire, et décider avec
l'équipe s'il faut continuer ou passer à l'itération suivante.
