# Grille d'audit, scoring et template de rapport

Trois outils :
1. **Checklist par principe** (à passer écran par écran ou tâche par tâche)
2. **Grille de scoring** (score par principe + calcul de gravité de chaque constat)
3. **Template de rapport** (à copier tel quel)

Les numéros entre crochets renvoient aux fiches de `principes-norman.md`.

---

## 1. Checklist par principe

Pour chaque ligne : ✅ conforme · ⚠️ partiel · ❌ non conforme · — non applicable.
Chaque ⚠️ ou ❌ devient un constat dans le tableau du rapport.

### A. Découvrabilité et signifiants [1, 2, 3]
- [ ] Les 3 actions principales sont visibles sans survol, geste caché ni menu « ⋯ ».
- [ ] L'action principale de chaque écran est unique et visuellement dominante.
- [ ] Tout élément interactif a un signifiant (forme, état de survol/focus, curseur, libellé).
- [ ] Aucun élément statique ne ressemble à un bouton ou un lien (pas de faux signifiant).
- [ ] Les icônes non universelles ont un libellé ; les libellés décrivent le résultat.
- [ ] Les gestes (balayage, appui long, glisser-déposer) ont un équivalent visible.
- [ ] Les zones activables sont assez grandes et espacées (≈ 44 px en tactile) et utilisables au clavier.
- [ ] Aucune étiquette ou infobulle n'a été ajoutée pour « expliquer » un élément simple.

### B. Mapping [4]
- [ ] Chaque commande est sur, ou juste à côté de, ce qu'elle modifie.
- [ ] L'ordre et l'orientation des commandes reproduisent ceux des objets contrôlés.
- [ ] Le sens des gestes et curseurs correspond au sens de l'effet.
- [ ] Les actions groupées s'appliquent visiblement à la sélection (compteur « 3 sélectionnés »).
- [ ] Les mappings dépendants de la culture (sens de lecture, flèches, chronologie) sont cohérents avec le public.

### C. Contraintes et fonctions de forçage [5, 6]
- [ ] Les valeurs connues sont proposées en choix plutôt qu'en saisie libre.
- [ ] Les formats et règles sont annoncés **avant** la saisie.
- [ ] Les combinaisons impossibles ou dangereuses sont empêchées, pas seulement signalées.
- [ ] Les actions graves ont une barrière proportionnée (montrer l'objet et la conséquence).
- [ ] La sortie avec travail non enregistré est protégée (ou le travail est sauvegardé automatiquement).
- [ ] Les barrières ne gênent pas l'usage courant (sinon elles seront contournées).

### D. Feedback et feedforward [7, 8]
- [ ] Toute action produit une réaction perceptible quasi immédiate (état pressé, chargement).
- [ ] Les opérations de plus d'une seconde affichent une progression ; au-delà, une estimation.
- [ ] Le résultat d'une action est confirmé là où regarde la personne et reste lisible assez longtemps.
- [ ] Les messages d'erreur disent quoi, pourquoi, et comment réparer, sans culpabiliser.
- [ ] Les alertes sont hiérarchisées (pas de cacophonie, pas de badge partout).
- [ ] Les boutons annoncent l'effet et la portée (« Envoyer à 120 contacts »).
- [ ] Coûts, délais et engagements sont visibles avant validation (aperçu, récapitulatif).
- [ ] Le double clic / la double soumission ne produit pas de double effet.

### E. Modèle conceptuel et image système [9]
- [ ] L'écran suggère un fonctionnement qui correspond à la réalité.
- [ ] Les métaphores (dossier, panier, brouillon, corbeille) se comportent comme promis.
- [ ] Les dépendances entre réglages sont visibles.
- [ ] L'état du système (synchronisé, hors ligne, en attente, programmé, brouillon) est affiché.
- [ ] L'aide, les e-mails, la doc et l'interface racontent la même histoire (image système cohérente).

### F. Connaissance dans le monde vs dans la tête [11, 12]
- [ ] Rien d'utile n'est à retenir d'un écran à l'autre (référence, code, montant).
- [ ] Les informations utiles ne disparaissent pas avant d'avoir servi (toasts, messages éphémères).
- [ ] La saisie est tolérante (espaces, tirets, formats multiples) et accepte le collage / remplissage auto.
- [ ] Un novice a un chemin visible ; un expert a des raccourcis **en plus**.
- [ ] Après interruption ou expiration de session, on reprend là où on en était.
- [ ] Les rappels combinent signal (au bon moment) et message (quoi faire).

### G. Erreurs [13, 14, 15]
- [ ] Les parcours rares ne commencent pas comme des parcours fréquents (risque de capture).
- [ ] Les actions aux effets opposés sont visuellement distinctes et éloignées (risque de similarité).
- [ ] Les modes sont évités ; sinon, le mode courant est impossible à manquer (risque de mode).
- [ ] Les étapes finales faciles à oublier sont forcées ou automatisées (risque d'oubli).
- [ ] Les unités, devises, fuseaux et périodes sont affichés là où l'on décide (risque de méprise).
- [ ] Les valeurs aberrantes sont détectées avant exécution (contrôle de vraisemblance).
- [ ] Annuler / restaurer existe pour toute action qui le permet techniquement.
- [ ] Une erreur ne vide pas le formulaire et n'oblige pas à recommencer.

### H. Conventions et cohérence [16]
- [ ] Conventions de la plateforme et du secteur respectées (position des boutons, icônes, gestes).
- [ ] Même composant, même comportement partout dans le produit.
- [ ] Toute rupture de convention est justifiée par un gain net et appliquée partout.

### I. Émotion et confiance [17, 18]
- [ ] Première impression cohérente avec l'enjeu (sérieux pour l'argent, la santé, les données).
- [ ] Les attentes créées sont tenues (délais, prix, résultat).
- [ ] La fin du parcours rassure (récapitulatif, preuve, prochaines étapes).
- [ ] Le ton ne fait jamais sentir la personne incompétente.

### J. Activité, complexité, inclusion, automatisation [19, 20, 21, 22, 23]
- [ ] La navigation suit les activités des gens, pas l'architecture technique.
- [ ] Une activité ne force pas à jongler entre écrans ou outils.
- [ ] La complexité visible est justifiée ; fonctions rares au second plan, mais trouvables.
- [ ] L'interface s'adapte (zoom, taille de texte, contraste, saisie) sans « mode spécial » stigmatisant.
- [ ] Les frictions de sécurité sont ciblées et proportionnées.
- [ ] Les automatismes signalent leurs changements de mode, leurs échecs et la fraîcheur des données.

---

## 2. Grille de scoring

### 2.1 Score par principe (facultatif en mode express)

| Note | Signification |
|---|---|
| 2 | Conforme : aucun constat au-delà de P3 |
| 1 | Partiel : au moins un P2, aucun P0/P1 |
| 0 | Défaillant : au moins un P0 ou P1 |

| Principe | Note /2 | Constats liés |
|---|---|---|
| A. Découvrabilité et signifiants | | |
| B. Mapping | | |
| C. Contraintes et forçage | | |
| D. Feedback et feedforward | | |
| E. Modèle conceptuel | | |
| F. Monde vs tête | | |
| G. Erreurs | | |
| H. Conventions | | |
| I. Émotion et confiance | | |
| J. Activité, complexité, inclusion, automatisation | | |
| **Total** | **/20** | |

Lecture : 17-20 solide · 12-16 correct avec chantiers ciblés · 7-11 fragile · 0-6 à repenser.
Le total sert à suivre l'évolution entre deux audits ; **la priorisation se fait sur les constats,
pas sur le score**.

### 2.2 Calcul de la gravité d'un constat

**Gravité = Impact + Fréquence + Irréversibilité** (de 2 à 8)

| Critère | 1 | 2 | 3 |
|---|---|---|---|
| **Impact** sur la tâche | Hésitation, ralentissement | Détour, erreur rattrapable, aide nécessaire | Tâche impossible ou abandonnée, résultat faux |
| **Fréquence** (part des personnes ou des occurrences concernées) | Rare / cas limite | Régulier / un segment | Quasi systématique / tâche clé |

| Critère | 0 | 1 | 2 |
|---|---|---|---|
| **Irréversibilité** | Annulable sans coût | Rattrapable avec effort (support, ressaisie) | Irréversible : perte d'argent, de données, atteinte à la sécurité ou à la vie privée |

| Score | Niveau |
|---|---|
| 7-8 | **P0 — Bloquant** : à corriger avant mise en production / en urgence |
| 5-6 | **P1 — Majeur** : à planifier dans le prochain cycle |
| 3-4 | **P2 — Mineur** : à traiter avec le backlog courant |
| 2 | **P3 — Confort** : polish, si le temps le permet |

Règle de sécurité : tout constat avec Irréversibilité = 2 et Fréquence ≥ 2 est au minimum **P1**,
même si l'impact apparent est faible.

### 2.3 Effort de correction (pour trier à gravité égale)

| Effort | Exemples |
|---|---|
| **S** | Libellé, état visuel, ordre de boutons, valeur par défaut |
| **M** | Nouveau composant, validation en direct, sauvegarde auto, écran de confirmation |
| **L** | Refonte de parcours, changement de modèle conceptuel, architecture de navigation |

---

## 3. Template de rapport

Copier et remplir. Supprimer les sections facultatives en mode express.

```markdown
# Audit ergonomique — [Nom du produit / parcours]

**Date :** [jj/mm/aaaa] · **Périmètre :** [écrans / parcours] · **Sources :** [captures, Figma, URL, code, données]
**Méthode :** revue experte fondée sur les principes du design centré humain (Don Norman, *Le Design des objets du quotidien*)

## 1. Synthèse
- **Verdict :** [une phrase]
- **Fossé dominant :** [exécution / évaluation] — [pourquoi en une phrase]
- **3 priorités :**
  1. [P0/P1] [problème] → [correction]
  2. [P0/P1] [problème] → [correction]
  3. [P0/P1] [problème] → [correction]

## 2. Contexte et hypothèses
- **Utilisateurs :** [profil, niveau, contexte d'usage]
- **Tâches clés auditées :** [1], [2], [3]
- **Hypothèses faites faute d'information :** [...]

## 3. Constats priorisés

| # | Où | Problème (ce qui se passe) | Principe violé | Étape / fossé | Erreur induite | Gravité | Effort | Recommandation | Preuve |
|---|---|---|---|---|---|---|---|---|---|
| 1 | [écran > composant] | [comportement probable] | [principe] | [n° étape] / [exéc. ou éval.] | [type ou —] | P0 (8) | M | [correction] | présumé |
| 2 | | | | | | | | | |

## 4. Détail des problèmes P0 et P1

### #1 — [Titre court du problème]
- **Ce qui se passe :** [scénario concret, du point de vue de la personne]
- **Pourquoi :** [principe(s) violé(s), mécanisme, type d'erreur]
- **Gravité :** Impact [x] + Fréquence [x] + Irréversibilité [x] = [score] → [P0/P1]
- **Recommandation :** [correction structurelle]
- **Variante légère :** [si contrainte de délai ou technique]
- **Comment vérifier :** [critère observable / test à mener]

## 5. Parcours en 7 étapes

| Tâche | But | Planifier | Préciser | Exécuter | Percevoir | Interpréter | Comparer |
|---|---|---|---|---|---|---|---|
| [Tâche 1] | ✅ | ⚠️ #3 | ❌ #1 | ✅ | ⚠️ #2 | ✅ | ✅ |

## 6. Ce qui fonctionne bien
- [point fort à préserver]
- [point fort à préserver]
- [point fort à préserver]

## 7. Scores par principe (facultatif)
[tableau de la section 2.1]

## 8. Limites et prochaines étapes
- **Non vu :** [états, écrans, cas d'erreur non fournis]
- **À tester avec de vrais utilisateurs :** [hypothèses P0/P1 présumées] → `test-utilisateur`
- **Hors périmètre, à auditer à part :** accessibilité → `rgaa-checker`, contrastes → `color-contrast-checker`, libellés → `copywriter-ux`
```

---

## 4. Exemple de constat bien rédigé

| # | Où | Problème | Principe violé | Étape / fossé | Erreur induite | Gravité | Effort | Recommandation | Preuve |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Paiement > bouton « Payer » | Pendant les 3-5 s de traitement, le bouton ne change pas : une partie des clients reclique et se fait débiter deux fois. | Feedback (immédiateté) | 5 Percevoir / évaluation | Raté (action répétée faute de retour) | Impact 3 + Fréquence 2 + Irréversibilité 2 = **7 → P0** | S | Bouton désactivé avec indicateur « Paiement en cours… », idempotence serveur, écran de confirmation avec référence. | observé (tickets support) |

Contre-exemple à éviter : « Le bouton n'est pas clair, les utilisateurs devraient attendre. »
→ vague, sans principe, sans gravité, et rejette la faute sur la personne.
