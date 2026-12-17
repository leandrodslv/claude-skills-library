# MVP et expériences : catalogue et choix

Synthèse reformulée à partir de *Lean UX* (Jeff Gothelf, Josh Seiden), complétée de pratiques
courantes de discovery. Un MVP est ici **le plus petit artefact qui permet d'apprendre la
prochaine chose importante** ; il n'a pas besoin d'être du code, ni même un produit.

## 1. Deux intentions différentes

| Intention | Question | Ce que doit être le MVP |
|---|---|---|
| Apprendre la **valeur** | « Est-ce que quelqu'un en veut ? » | Centré sur la proposition de valeur, avec un appel à l'action clair ; tout l'accessoire (connexion, navigation, mot de passe oublié) attend. |
| Apprendre la **mise en œuvre** | « Est-ce que ça marche dans le vrai parcours ? » | Intégré au produit existant, branché sur les analytics en place, cohérent avec le style actuel pour ne pas biaiser les réactions. |

Il est rare de ne tester qu'une chose à la fois ; l'important est de savoir laquelle on vise en
priorité et de le noter dans le plan.

## 2. Arbre de choix rapide

1. On ne sait pas si le problème existe ou si les personnes existent → **entretiens et
   observation** (pas encore de MVP, juste des conversations ciblées sur les proto-personas).
2. Le problème est confirmé, on ignore si la solution intéresse → **landing page**, **feature
   fake**, **vidéo ou maquette d'explication**, **précommande**.
3. L'intérêt est montré, on ignore comment le service doit fonctionner → **Magicien d'Oz** ou
   **concierge**.
4. Le fonctionnement est connu, on ignore si l'interface tient → **prototype** à la fidélité
   adaptée (voir § 4).
5. La solution est en production, on veut savoir si elle améliore le résultat → **A/B test**,
   **déploiement progressif**, suivi d'analytics.

Règle de proportion : plus les preuves sont minces, plus l'artefact doit être léger. On n'augmente
l'investissement que lorsque les résultats le justifient.

## 3. Catalogue

| Expérience | Principe | Quand l'utiliser | Ce qu'on mesure | Pièges |
|---|---|---|---|---|
| **Entretiens de problème** | Conversations sur la situation actuelle, sans montrer de solution | Tout début, proto-personas non vérifiés | Existence du profil, fréquence et intensité du problème, solutions de contournement | Questions orientées, recruter des proches |
| **Landing page** | Page qui présente l'offre avec un bouton (s'inscrire, réserver, payer) | Tester la demande avant de construire | Taux de conversion sur un trafic qualifié | Un échec peut venir d'un mauvais message, pas d'une mauvaise idée : tester plusieurs formulations ; il faut assez de trafic pertinent |
| **Feature fake** (« bouton vers nulle part ») | Un lien ou bouton visible pour une fonction qui n'existe pas encore ; au clic, message « bientôt disponible » et inscription | Fonction chère à construire, produit déjà fréquenté | Taux de clic selon l'emplacement et le libellé | À retirer dès le seuil atteint ; peut frustrer : prévenir honnêtement, éventuellement dédommager ; pas pour tous les contextes (santé, finance) |
| **Précommande / financement participatif** | Proposer d'acheter ou de soutenir avant la fabrication | Valider la disposition à payer | Engagements financiers réels | Promesse à tenir ou remboursement clair |
| **Magicien d'Oz** | L'utilisateur croit utiliser un service automatisé ; des humains font le travail en coulisses | La demande est montrée, la mécanique du service est incertaine | Ce que les gens demandent, délais attendus, étapes qui bloquent | Ne passe pas à l'échelle ; coût humain ; transparence à prévoir si des données sensibles circulent |
| **Concierge** | Rendre le service à la main, ouvertement, à quelques clients | Comprendre finement le besoin avant d'automatiser | Satisfaction, tâches répétitives à automatiser | Confondre la satisfaction due à l'attention humaine avec celle due au produit |
| **Outils existants détournés** | Tester avec e-mail, SMS, messagerie, groupe, formulaire, tableur | Éviter de coder ce qui existe déjà | Usage réel, rétention sur quelques semaines | Expérience brute qui peut sous-estimer l'intérêt |
| **Prototype** | Simulation cliquable (papier → code) | Tester flux, compréhension, utilisabilité | Réussite de tâche, hésitations, verbatims | Trop de finition trop tôt ; prototyper tout le produit au lieu du parcours clé |
| **A/B test** | Deux versions montrées à deux groupes comparables | Solution en production, question d'optimisation | Écart sur la métrique visée, avec un groupe témoin | Changer trop de choses à la fois ; échantillon trop petit ; conclure trop tôt |
| **Page de test + recherche interne** | Publier une page sur le sujet et observer les recherches qui suivent | Vérifier qu'un contenu répond au besoin | Les gens continuent-ils à chercher des variantes ? | Interprétation indirecte |
| **Script du support client** | Proposer l'idée comme solution aux clients qui appellent pour ce problème | Tester vite et gratuitement une réponse à une plainte fréquente | Acceptation, réactions | Échantillon biaisé vers les mécontents |

## 4. Choisir la fidélité d'un prototype

Quatre questions : qui va l'utiliser, que veut-on apprendre, que sait-on déjà, combien de temps
a-t-on ? Ne prototyper que les parcours qui servent l'hypothèse.

| Fidélité | Bon pour | Limites |
|---|---|---|
| **Papier** | Structure, flux, gestes tactiles ; faisable en une heure, jetable | Interaction artificielle ; peu itérable à grande échelle |
| **Maquettes basse fidélité cliquables** | Longueur du parcours, obstacles majeurs, trouvabilité | Les participants voient que c'est inachevé ; ils lisent beaucoup les libellés |
| **Moyenne / haute fidélité** | Marque, hiérarchie visuelle, micro-interactions | Pas de vraies données ; long à maintenir en phase avec le produit |
| **Codé (données figées ou réelles)** | Le plus réaliste ; peut servir à un A/B ; retours les plus fiables | Coûteux ; tentation de peaufiner ; débats sur des détails |

Ce que chaque artefact permet d'apprendre en test :
- **Croquis** : la valeur d'un concept, support de conversation ; rien sur l'utilisabilité.
- **Wireframes statiques** : hiérarchie, vocabulaire, navigation, premiers tests de textes.
- **Maquettes visuelles non cliquables** : marque, esthétique, clarté des appels à l'action ; on
  demande ce que la personne ferait au lieu de l'observer.
- **Maquettes cliquables** : déroulé du parcours, comportements réels de clic.
- **Prototype codé** : retours les plus proches du réel.

Politique « on teste ce qu'on a » : le jour du test, on montre ce qui est prêt, en ajustant ce
qu'on attend des retours à la fidélité de l'artefact.

## 5. Définir les critères de succès

1. **Partir du résultat visé** de l'hypothèse, pas de ce qui est facile à compter.
2. **Un comportement d'abord** (clic, inscription, retour, paiement), une déclaration ensuite ;
   ce que les gens font l'emporte sur ce qu'ils disent qu'ils feront.
3. **Toujours un volet qualitatif** : parler à ceux qui ont converti et à ceux qui n'ont pas
   converti, sinon on itère à l'aveugle.
4. **Fixer avant de lancer** : seuil de succès, seuil d'échec, zone grise, et la décision
   associée à chacun. Exemple : « au moins 8 % de clic sur 1 000 visiteurs du segment → on
   prototype ; moins de 3 % → on abandonne cette formulation ; entre les deux → 5 entretiens
   pour comprendre ».
5. **Comparer à une base** : valeur actuelle, groupe témoin ou référence du secteur.
6. **Vérifier l'instrumentation** avant de lancer : rien de pire que de découvrir après coup
   qu'un événement n'était pas enregistré.
7. **Penser aux contre-indicateurs** : un gain sur la métrique visée ne doit pas dégrader une
   autre (désinscriptions, appels au support).

## 6. Lire les résultats

- Résultat net et cohérent avec le qualitatif → décider (continuer, étendre, abandonner) et
  mettre à jour le backlog d'hypothèses.
- Résultat négatif sur une landing page ou une fausse porte → vérifier d'abord le message et le
  trafic avant de conclure que l'idée ne vaut rien.
- Retours contradictoires → chercher les motifs récurrents ; mettre les cas isolés dans un
  « parking » et voir s'ils se répètent les semaines suivantes ; recouper avec une autre source
  (support, analytics, autre segment).
- Toujours écrire la décision et sa raison dans `journal-apprentissages.md`.
