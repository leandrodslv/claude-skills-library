# Gabarit — Plan de test (protocole)

Une à deux pages. À faire valider par les parties prenantes avant le
recrutement : il sert de filtre pendant l'observation et de rappel du périmètre
au moment du rapport.

> Structure inspirée des principes de planification de *UX Research: Practical
> Techniques for Designing Better Products*, David Farkas et Brad Nunnally
> (O'Reilly), complétée par les pratiques courantes du test d'utilisabilité.

---

```
PLAN DE TEST UTILISATEUR — [Projet] · [date] · v1

1. CONTEXTE ET OBJECTIFS
   Produit / fonctionnalité testé(e) : [...]
   Version ou lien du prototype       : [...] (figé le [date])
   Fidélité                           : papier / maquette cliquable / produit en ligne
   Décision que le test doit éclairer : [...]
   Type : formatif (trouver les problèmes) / sommatif (mesurer, comparer)

2. QUESTIONS DU TEST
   Q1 : Les utilisateurs parviennent-ils à [...] ?
   Q2 : Où et pourquoi bloquent-ils dans [...] ?
   Q3 : Comprennent-ils [libellé / concept] ?
   Hors périmètre : [...]

3. HYPOTHÈSES (à chercher à réfuter)
   H1 : [ex. l'étape de connexion freine plus que l'étape de paiement]
   H2 : [...]

4. FORMAT
   Modéré présentiel / modéré à distance / non modéré
   Durée par séance : [..] min · Appareil : ordinateur / mobile / les deux
   Outil : [visio, plateforme de test, prototype]
   Réflexion à voix haute : simultanée (par défaut) / rétrospective

5. PARTICIPANTS
   Profils et quotas : [Profil A : n] · [Profil B : n] · remplaçants : [n]
   Critères d'inclusion / exclusion : voir screener
   Recrutement : [canal] · Dédommagement : [...]

6. TÂCHES
   | ID | Scénario (résumé) | Critère de réussite | Temps limite | Priorité |
   |----|-------------------|---------------------|--------------|----------|
   | T1 | [...]             | [...]               | [..] min     | haute    |

7. MÉTRIQUES
   Par tâche : réussite (succès / succès avec aide / échec / abandon), temps,
   erreurs, difficulté perçue (1-7)
   Fin de séance : SUS (si utile) + questions ouvertes
   Qualitatif : problèmes observés, verbatims

8. DÉROULÉ MINUTÉ (séance de 60 min)
   00-05  Accueil, consentement, rappel du dédommagement
   05-10  Questions préliminaires (profil, habitudes)
   10-12  Consigne de réflexion à voix haute + démonstration
   12-45  Tâches T1 à T[n] + question après chaque tâche
   45-52  Questionnaire final + questions ouvertes
   52-57  Questions des observateurs, échange libre
   57-60  Remerciements, clôture

9. RÔLES
   Animateur : [...] · Preneur de notes : [...] · Observateurs : [...]
   Règles observateurs : ne pas interrompre, noter questions et moments forts

10. RISQUES ET PARADES
   Zones fragiles du prototype : [...] → que dire / où rediriger
   Panne technique : lien de secours, téléphone, captures en PDF
   Participant absent : remplaçant prévu à [...]

11. CALENDRIER
   Recrutement : [..] · Répétition : [..] · Séances : [..]
   Analyse : [..] (compter au moins 3 h par heure de séance) · Restitution : [..]

12. LIVRABLES
   Résumé décideurs, rapport, journal des problèmes, extraits vidéo (si consentement)

13. JOURNAL DES CHANGEMENTS DE PROTOCOLE
   | Date | Après la séance | Changement | Raison |
```

---

## Points de vigilance

- **Figer le prototype** pour la campagne. Corriger entre deux séances fausse la
  comparaison ; si un bug bloque tout, corriger et le consigner au journal.
- **Une campagne = une question principale.** Tester à la fois l'arborescence
  et un parcours de paiement donne deux études moyennes : faire deux pistes.
- **Test non modéré** : chaque consigne doit être compréhensible sans aide.
  Tester le parcours complet avec 1 ou 2 personnes avant d'ouvrir à tous.
- **Mobile** : tester sur l'appareil du participant quand c'est possible
  (habitudes, taille d'écran réelle), et vérifier que le partage d'écran mobile
  fonctionne.
- **Accessibilité** : inclure si possible des participants utilisant des
  technologies d'assistance ; prévoir plus de temps et vérifier la
  compatibilité du prototype.
