# Gabarits Lean UX

Gabarits rédigés pour ce skill, inspirés de la démarche décrite dans *Lean UX* (Jeff Gothelf, Josh
Seiden). Ce sont des points de départ : adapte les intitulés au vocabulaire de l'équipe.

---

## 1. Problem statement

### 1a. Produit ou service existant

```markdown
# Problem statement — <produit>

**Ce que le produit devait apporter** : <objectif d'origine, pour qui>
**Ce qui ne marche plus** : <écart constaté + signal observé : chiffre, tendance, retours support>
**Pourquoi c'est important maintenant** : <conséquence pour l'activité si rien ne change>
**Question de travail** : Comment pourrions-nous <changement de comportement visé>
pour <utilisateurs> afin que <résultat business observable> ?
**Contraintes connues** : <délai, budget, technique, réglementaire>
**Hors sujet** : <ce que l'équipe ne traitera pas>
```

### 1b. Nouveau produit ou service

```markdown
# Problem statement — <initiative>

**État du marché** : <comment le besoin est servi aujourd'hui, par qui>
**La faille** : <ce que les solutions actuelles ratent, pour qui>
**Notre intention** : <ce que nous voulons apporter, sans lister de fonctionnalités>
**Comment saurons-nous que ça prend** : <premier signal de comportement attendu>
**Contraintes connues** : <…>
```

### 1c. Détecter une exigence déguisée

| Indice dans l'énoncé | Question à poser |
|---|---|
| Une liste de fonctionnalités ou de canaux | « Quel problème chacune est-elle censée régler ? » |
| Une date de sortie comme seul objectif | « Qu'est-ce qui doit avoir changé chez les utilisateurs à cette date ? » |
| « Les concurrents l'ont » | « Qu'est-ce qu'on perd concrètement à ne pas l'avoir ? » |
| Aucun chiffre ni signal | « Comment voit-on aujourd'hui que ça ne va pas ? » |

---

## 2. Déclarer les hypothèses (questions de l'atelier)

Chacun répond seul (10 min), tour de table, regroupement par thèmes, puis on garde les thèmes les
plus partagés. Les désaccords forts sont notés tels quels.

**Côté activité**
- Quel problème l'activité cherche-t-elle à résoudre ?
- À quoi verra-t-on qu'on a réussi ? Quels comportements le montreraient ?
- Quel est le plus gros risque pour l'activité si on se trompe ?
- Qui sont les concurrents, y compris « ne rien faire » ou un tableur ?

**Côté utilisateurs**
- Qui sont les utilisateurs ? Dans quelle situation utilisent-ils le produit ?
- Qu'est-ce qui les fait venir, et qu'est-ce qui les ferait repartir ?
- Comment résolvent-ils le problème aujourd'hui ?

**Côté solution**
- Quelles fonctionnalités semblent indispensables ? Lesquelles sont « juste une bonne idée » ?
- Qu'est-ce qui coûterait le plus cher à construire pour rien ?

### Grille de résultats business (au choix)

| Étape | Question | Exemple de signal |
|---|---|---|
| Acquisition | Les gens arrivent-ils jusqu'à la fonctionnalité ? | visites de la page, installations |
| Activation | L'utilisent-ils une première fois ? | premier envoi, premier projet créé |
| Rétention | Reviennent-ils ? | usage à J+7, J+30 |
| Recommandation | En parlent-ils ? | invitations envoyées |
| Revenu | Paient-ils ? | conversion vers l'offre payante |

Niveau visé : **outcome** (comportement mesurable que l'équipe peut influencer). Trop bas =
output (« la fonction est en ligne ») ; trop haut = impact (« +10 % de chiffre d'affaires »).

### Résultats utilisateurs (trois niveaux)

| Niveau | Question | Exemple |
|---|---|---|
| Tâche | Qu'essaie-t-elle de faire ? | « Réserver un créneau sans appeler » |
| Ressenti | Comment veut-elle se sentir pendant et après ? | « Sûre que c'est bien enregistré » |
| But de vie | À quoi ça la rapproche ? | « Garder du temps pour sa famille » |

---

## 3. Proto-persona

```markdown
## <Prénom fictif> — <rôle ou situation>
> Proto-persona · NON VALIDÉ · v<n> · <date> · auteurs : <équipe>

| Esquisse et identité | Traits qui changent le comportement |
|---|---|
| <rôle, contexte en une phrase> | <équipement, fréquence d'usage, contraintes, habitudes pertinentes> |

**Besoins et buts** : <ce qu'elle cherche à obtenir, y compris émotionnellement>
**Obstacles** : <ce qui l'en empêche aujourd'hui>
**Solution actuelle** : <ce qu'elle utilise à la place, ce qu'il faudrait déloger>

**À vérifier sur le terrain**
- [ ] On la trouve au recrutement (elle existe)
- [ ] Elle a bien ces besoins et ces obstacles
- [ ] Elle accorderait de la valeur à une nouvelle solution
**Ce qui a changé depuis la version précédente** : <…>
```

Conseils : prénom fictif et neutre, aucune donnée réelle d'une personne identifiable ; 2 à 4
fiches maximum ; différencier par besoins et rôles, pas par démographie.

---

## 4. Tableau d'hypothèses et énoncés testables

### 4a. Tableau

| # | Résultat business | Persona | Résultat utilisateur | Fonctionnalité |
|---|---|---|---|---|
| H1 | <…> | <…> | <…> | <une seule> |

Cases vides = signal : soit on comble, soit on écarte la ligne.

### 4b. Énoncé testable

> **H<n>** — Nous croyons que nous atteindrons **<résultat business>** si **<persona>**
> parvient à **<résultat utilisateur>** grâce à **<fonctionnalité>**.
> Nous saurons que c'est vrai quand nous verrons **<signal quantitatif>** et/ou entendrons
> **<signal qualitatif>**.

Forme courte, pour une croyance isolée : « Nous croyons que <énoncé>. Nous saurons que nous avons
raison (ou tort) quand nous observerons <retour du terrain>. »

### 4c. Matrice de priorisation

```
                 VALEUR ATTENDUE FORTE
                        │
   Sûr + forte valeur   │   Risqué + forte valeur
   → construire et      │   → TESTER EN PREMIER
     surveiller         │
 ───────────────────────┼─────────────────────── RISQUE (coût d'une erreur / incertitude)
   Sûr + faible valeur  │   Risqué + faible valeur
   → plus tard          │   → au frigo
                        │
                 VALEUR ATTENDUE FAIBLE
```

### 4d. Backlog d'hypothèses

```markdown
| Ordre | Hypothèse | Risque (1-5) | Valeur (1-5) | Certitude actuelle | Preuves déjà là | Prochaine action | Statut |
|---|---|---|---|---|---|---|---|
| 1 | H3 … | 5 | 4 | faible | aucun retour terrain | landing page, 2 sem. | à tester |
```

Statuts : `à tester` · `en test` · `validée` · `invalidée` · `à reformuler` · `au frigo`.

---

## 5. Fiche de cadrage sur une page

Assemblage propre à ce skill (pas le Lean UX Canvas officiel, absent de l'édition utilisée).

```markdown
# Fiche de cadrage — <projet> · <date> · v<n>

| 1. Problème | 2. Résultats business visés |
|---|---|
| <problem statement résumé> | <2-3 outcomes mesurables> |

| 3. Pour qui (proto-personas) | 4. Résultats utilisateurs |
|---|---|
| <noms + une ligne chacun> | <tâche / ressenti / but> |

| 5. Pistes de solution | 6. Hypothèse prioritaire |
|---|---|
| <3-5 idées> | <énoncé H<n> complet> |

| 7. Le plus important à apprendre d'abord | 8. Le moyen le plus léger de l'apprendre |
|---|---|
| <la question qui ferait le plus mal si la réponse est non> | <type d'expérience, durée, critère> |

**Questions ouvertes** : <…>   **Prochaine révision** : <date>
```

---

## 6. Plan d'expérience

```markdown
# Plan d'expérience — <nom court>

**Hypothèse testée** : H<n> — <énoncé>
**Ce qu'on veut apprendre** : <valeur ? faisabilité ? utilisabilité ? prix ?>
**Pourquoi maintenant** : <place dans la matrice, risque visé>

## Dispositif
- Type : <landing page / feature fake / Magicien d'Oz / concierge / prototype / A/B / entretiens…>
- Public : <proto-persona visé, critères de recrutement ou segment de trafic>
- Taille / volume : <n participants ou trafic estimé, et pourquoi c'est suffisant>
- Canal : <où on trouve les gens>
- Durée : <dates>
- Responsable(s) : <binôme mixte>
- Effort estimé : <jours>

## Mesures
| Signal | Type | Comment on le capte | Vérifié avant lancement |
|---|---|---|---|
| <ex. taux de clic sur « Essayer »> | comportement | <outil> | [ ] |
| <ex. raisons citées en entretien> | qualitatif | <grille de notes> | [ ] |

## Critères de décision (fixés AVANT de lancer)
- Succès si : <seuil> → <on passe à l'étape suivante : …>
- Échec si : <seuil> → <on abandonne ou on reformule : …>
- Zone grise : <entre … et …> → <on relance avec … / on creuse en qualitatif>

## Précautions
- Honnêteté vis-à-vis des participants : <message affiché, retrait, compensation éventuelle>
- Données personnelles : <ce qui est collecté, durée de conservation>
- Équipes à prévenir : <support, ventes, marketing>

## Résultats (après)
- Observé : <chiffres, verbatims>
- Décision : <continuer / ajuster / abandonner> · Hypothèses mises à jour : <…>
```

---

## 7. Experiment story (pour le backlog du sprint)

```markdown
**Experiment story** — <titre>
- Hypothèse ou question : <…>
- Tactique d'apprentissage : <entretiens, prototype, A/B, landing page…>
- Qui : <personnes>
- Effort : <points ou jours>
- Fin quand : <critère de fin, restitution à l'équipe prévue le …>
```
