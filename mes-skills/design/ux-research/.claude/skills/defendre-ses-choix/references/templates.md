# Templates

Modèles à copier et remplir en Markdown. Les crochets indiquent les champs à compléter.

## Sommaire
1. Fiche de préparation de réunion
2. Carte des parties prenantes
3. Tableau de justification des choix
4. Trame de présentation
5. Fiche d'objections anticipées
6. Registre des retours
7. Journal de décisions
8. Compte rendu de réunion ou d'atelier
9. Mail de suivi

---

## 1. Fiche de préparation de réunion

```markdown
# Préparation : [nom du projet] · [type de réunion] · [date]

- **Pourquoi cette réunion** : [une phrase]
- **Ce qu'on veut avoir à la fin** : [validation de X / priorisation de Y / liste de retours triés]
- **Participants et rôle** : [rôle : décide / influence / consulté / informé]
- **Déroulé** : [étapes et durées]
- **Pièges** : [sujets hors périmètre, règles annoncées en début de séance]
- **À préparer** : [maquettes, prototype, données, jeux, matériel]
- **Logistique** : [lieu ou lien visio, outil, durée, qui prend les notes]
```

## 2. Carte des parties prenantes

```markdown
| Rôle | Pouvoir sur la décision (1-5) | Intérêt pour le projet (1-5) | Ce qui compte pour lui | Ce qu'il craint | Stratégie |
|---|---|---|---|---|---|
| [ex. directeur marketing] | 5 | 3 | [visibilité des offres] | [baisse des ventes] | Tenir satisfait, message court |
| [ex. responsable du support] | 2 | 5 | [moins d'appels] | [nouveaux tickets] | Consulter, allié potentiel |
```

Stratégies : fort pouvoir et fort intérêt, **impliquer** ; fort pouvoir et faible intérêt, **tenir satisfait** ; faible pouvoir et fort intérêt, **consulter** ; faible pouvoir et faible intérêt, **informer**.

## 3. Tableau de justification des choix

```markdown
| # | Choix de design | Ancrage (objectif / donnée / principe) | Preuve | Alternative écartée et pourquoi | Solidité |
|---|---|---|---|---|---|
| 1 | [CTA principal en bas d'écran sur mobile] | Principe : zone du pouce ; Donnée : 78 % du trafic mobile | [analytics, date] | [CTA en haut : moins accessible à une main] | Forte |
| 2 | [Pas de carrousel en accueil] | Objectif : rendre les 3 offres visibles | [test, 5 participants] | [Carrousel : 2e et 3e offres peu vues] | Moyenne |
| 3 | [Typographie X] | Principe : charte de marque | [charte p. 12] | — | Forte |
```

Solidité : **forte** (donnée du client ou obligation), **moyenne** (principe reconnu), **faible** (intuition à présenter comme hypothèse).

## 4. Trame de présentation

```markdown
# [Projet] · Présentation [étape] · [date]

1. **Le lien** (5 min)
   - Où on en est, ce qu'on a décidé ensemble la dernière fois (extrait du journal)
   - L'objectif du projet et l'utilisateur principal, en une phrase chacun
   - Ce qu'on attend de vous aujourd'hui : [type de retour, décisions à prendre]

2. **La focalisation** (10 min)
   - Ce qu'on a appris : 2 ou 3 faits utilisateurs, avec une citation ou une vidéo courte
   - Le parcours qu'on va regarder : [utilisateur] veut [tâche]

3. **La démonstration** (15 à 20 min)
   - Écrans montrés dans l'ordre du parcours
   - Pour chaque choix structurant : le choix, son ancrage, une phrase
   - Pas de débat pendant la démonstration ; chacun note ses retours

4. **Les retours** (15 min)
   - Plus/Delta ou tour de table structuré
   - Reformulation et tri des retours en direct

5. **L'action** (10 min)
   - Décisions prises (consensus à cinq doigts)
   - Points ouverts et comment on les tranchera
   - Qui/Quoi/Quand

Annexes : alternatives écartées, données détaillées, maquettes complémentaires.
```

## 5. Fiche d'objections anticipées

```markdown
| Objection probable | Qui risque de la porter | Besoin caché probable | Question à poser | Option A | Option B | Attitude (céder / négocier / tester / tenir) |
|---|---|---|---|---|---|---|
| [« le logo est trop petit »] | [direction] | [être reconnu] | [« à quel moment… ? »] | [renforcer l'identité dans le titre] | [logo +20 % sur l'accueil seulement] | Négocier |
```

Ajoute en tête les trois causes d'échec du pre-mortem et le jeu ou la réponse prévus pour chacune.

## 6. Registre des retours

```markdown
| # | Date | Source (personne, canal) | Retour tel quel | Reformulation | Besoin identifié | Type | Statut | Réponse / lien décision |
|---|---|---|---|---|---|---|---|---|
| R-01 | [jj/mm] | [rôle, mail] | « [texte exact] » | [ce qu'on a compris] | [besoin] | Goût / Besoin / Erreur / Contrainte | Intégré / Adapté / Refusé / À tester / En attente | [D-04] |
```

Un retour refusé porte toujours la raison du refus.

## 7. Journal de décisions

```markdown
## D-[numéro] · [titre court de la décision]

- **Date** : [jj/mm/aaaa]
- **Décidé par** : [rôle], en présence de [rôles]
- **Contexte** : [la question posée, en une ou deux phrases]
- **Options envisagées** : [A], [B], [C]
- **Décision** : [option retenue]
- **Raison et ancrage** : [objectif / donnée / principe]
- **Moyen de décision** : [discussion / consensus à cinq doigts : 4-5-5-3 / test des 100 euros / test utilisateur]
- **Risque signalé** : [s'il y a lieu, le risque exprimé par le designer et la réponse du client]
- **Ce qui ferait revenir dessus** : [donnée nouvelle, seuil, date de réévaluation]
- **Retours liés** : [R-01, R-05]
```

Version tableau pour un suivi rapide :

```markdown
| ID | Date | Décision | Décideur | Raison / ancrage | Risque signalé | Réévaluation |
|---|---|---|---|---|---|---|
```

## 8. Compte rendu de réunion ou d'atelier

```markdown
# Compte rendu · [Projet] · [type de réunion] · [date]

**Participants** : [rôles]
**Objectif de la séance** : [une phrase]

## Ce qu'on a décidé
- D-[n] : [décision], parce que [raison]
- D-[n] : …

## Retours traités
| Retour | Ce qu'on en fait |
|---|---|
| [retour reformulé] | [intégré / adapté / à tester / refusé, raison] |

## Ce qu'a produit l'atelier
[Photos ou captures des artefacts : problème dessiné, mood board, matrice, classement des 100 euros…]

## Points ouverts
- [question] : sera tranchée par [moyen] le [date]

## Actions
| Qui | Quoi | Quand |
|---|---|---|

## Prochaine échéance
[date, objet]

Sans retour de votre part d'ici le [date], nous considérons ces décisions comme validées.
```

## 9. Mail de suivi

```markdown
Objet : [Projet] · Décisions et prochaines étapes suite à notre réunion du [date]

Bonjour [prénom ou équipe],

Merci pour cet échange. Voici ce que nous retenons :

**Décisions**
- [décision 1]
- [décision 2]

**Ce que nous faisons de vos retours**
- [retour] → [ce qu'on en fait]

**À trancher**
- [point ouvert] : nous proposons [moyen] d'ici le [date].

**Actions**
- [Qui] : [Quoi], pour le [Quand]

Le compte rendu complet est en pièce jointe. Sans retour de votre part d'ici le [date], nous considérons ces décisions comme validées.

Bonne journée,
[signature]
```
