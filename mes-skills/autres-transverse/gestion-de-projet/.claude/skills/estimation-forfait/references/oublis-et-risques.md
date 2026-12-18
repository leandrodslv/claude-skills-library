# Oublis, biais et risques

À passer sur chaque décomposition avant d'agréger (étape 4 du skill). Les activités oubliées sont l'une des premières sources de dépassement : sur un projet logiciel, elles représentent couramment un cinquième à près d'un tiers de l'écart final. La plupart ne sont pas de la « production », c'est pour cela qu'on les oublie.

Mode d'emploi : pour chaque ligne, coche « inclus » (avec la ligne du tableau d'estimation qui la couvre), « exclu » (à écrire dans les exclusions du devis) ou « sans objet ». Une ligne laissée vide est un risque.

## 1. Checklist d'oublis pour les projets design et web

### Avant-vente et cadrage
- [ ] Temps passé sur l'avant-vente : rendez-vous, analyse de l'existant, rédaction du devis (facturé ou absorbé, mais décidé)
- [ ] Réunion de lancement et préparation
- [ ] Ateliers avec le client (préparation, animation, synthèse)
- [ ] Analyse du site ou de l'application existante, audit, benchmark
- [ ] Recherche utilisateur : recrutement, entretiens, tests, synthèse
- [ ] Arborescence, parcours, inventaire des contenus
- [ ] Rédaction ou relecture du cahier des charges ou du PRD

### Design UX et UI
- [ ] Wireframes et prototypes cliquables
- [ ] Direction artistique, pistes graphiques (combien ?)
- [ ] Maquettes pour chaque taille d'écran (mobile, tablette, ordinateur)
- [ ] États des écrans : vide, chargement, erreur, succès, cas limites (textes longs, absence d'image)
- [ ] Micro-interactions et animations
- [ ] Design system ou bibliothèque de composants, documentation
- [ ] Micro-textes de l'interface (boutons, messages d'erreur, e-mails)
- [ ] Accessibilité : contrastes, navigation clavier, alternatives textuelles, conformité au référentiel visé (RGAA ou WCAG)
- [ ] Itérations de maquettes après retours client (nombre prévu ?)
- [ ] Préparation de la passation aux développeurs : annotations, export des ressources, spécifications

### Contenus et médias
- [ ] Rédaction des textes ou adaptation de textes fournis
- [ ] Collecte des contenus auprès du client et relances
- [ ] Reprise des contenus de l'ancien site (migration, nettoyage)
- [ ] Intégration des contenus dans le CMS
- [ ] Photos, illustrations, icônes : achat, création, retouche, droits d'usage
- [ ] Licences de polices et de ressources graphiques
- [ ] Traductions et vérification des versions linguistiques
- [ ] Optimisation des images et vidéos

### Développement
- [ ] Mise en place des environnements (local, préproduction, production)
- [ ] Gestion de versions et déploiement
- [ ] Configuration du CMS, des types de contenus, des rôles et droits
- [ ] Back-office et outils d'administration pour le client
- [ ] Formulaires : validations, anti-spam, e-mails de notification
- [ ] E-mails transactionnels et leur mise en forme
- [ ] Intégrations tierces : paiement, CRM, newsletter, cartographie, API métier (documentation souvent incomplète)
- [ ] Recherche, filtres, pagination
- [ ] Performance : poids des pages, cache, temps de chargement
- [ ] Sécurité : mises à jour, sauvegardes, protection des formulaires, comptes
- [ ] Données personnelles : bandeau de consentement, mentions légales, politique de confidentialité (intégration, pas rédaction juridique)
- [ ] Référencement technique : balises, plan du site, redirections depuis l'ancien site, données structurées
- [ ] Mesure d'audience et objectifs de conversion

### Qualité et recette
- [ ] Tests sur navigateurs et appareils réels (liste convenue)
- [ ] Tests d'accessibilité
- [ ] Recette interne avant livraison au client
- [ ] Recette client : accompagnement, réponses aux questions
- [ ] Corrections suite à la recette (souvent sous-estimées)
- [ ] Vérification des contenus définitifs une fois intégrés

### Mise en ligne et après
- [ ] Hébergement, nom de domaine, DNS, certificat, messagerie
- [ ] Bascule de l'ancien vers le nouveau site, gel des contenus
- [ ] Vérifications après mise en ligne (formulaires, redirections, mesure d'audience)
- [ ] Formation du client au back-office, support de formation
- [ ] Documentation technique et transfert des sources
- [ ] Période de garantie : corrections après livraison
- [ ] Maintenance (souvent à exclure du forfait et à proposer à part)

### Gestion de projet et relation client
- [ ] Réunions de suivi régulières et comptes rendus
- [ ] Présentations des livrables (préparation incluse)
- [ ] Allers-retours de validation par e-mail ou messagerie
- [ ] Temps d'attente des validations et des contenus (impact sur la durée, parfois sur l'effort)
- [ ] Clarifications d'exigences en cours de route
- [ ] Coordination avec d'autres prestataires (développeur, rédacteur, photographe, agence média)
- [ ] Estimation et traitement des demandes de changement
- [ ] Administratif : facturation, relances, suivi du devis

### Capacité et imprévus
- [ ] Prise en main d'un outil, d'un CMS ou d'un langage nouveau
- [ ] Congés, jours fériés, maladie
- [ ] Autres clients en parallèle et interruptions
- [ ] Départ ou indisponibilité d'un membre de l'équipe
- [ ] Changement d'interlocuteur côté client

## 2. Biais à surveiller

| Biais | Comment il se manifeste | Parade |
|---|---|---|
| Optimisme | On imagine le déroulement idéal ; le premier chiffre qui vient est proche du meilleur cas. | Estimer en trois points ; se demander « qu'est-ce qui a mal tourné la dernière fois ? ». |
| Ancrage | Un chiffre entendu (« on pensait à 3 000 », « deux semaines ? ») tire toute l'estimation. | Estimer avant de connaître le budget, ou en ignorant le chiffre annoncé, puis comparer. |
| Pression | Une date ou un budget imposé devient l'estimation. | Séparer les deux : « mon estimation est X ; ta cible est Y ; voyons comment combler l'écart. » |
| Estimation de couloir | Un chiffre lâché sans réflexion devient un engagement. | Toujours différer la réponse, même de quelques minutes. |
| Fausse précision | Un chiffre très précis inspire une confiance qu'il ne mérite pas. | Arrondir, donner une fourchette. |
| Confiance dans les chiffres | Un résultat calculé paraît plus vrai qu'un jugement. | Un modèle n'est qu'une hypothèse ; le comparer au réel. |
| Confirmation | On cherche les signes que tout va bien. | Chercher activement ce qui pourrait invalider l'estimation. |
| Coût déjà engagé | On continue un projet ou une piste parce qu'on y a déjà passé du temps. | Décider sur ce qui reste à faire, pas sur ce qui est fait. |
| « Cette fois c'était exceptionnel » | Chaque retard est attribué à un cas unique, donc rien n'est corrigé. | Les imprévus sont toujours différents, mais il y en a toujours : les budgéter. |

Ne coupe pas l'estimation d'un collègue parce qu'elle paraît haute : les gens qui produisent sont en moyenne trop optimistes, pas trop pessimistes. Et méfie-toi de ta propre tentation de rabaisser le chiffre « pour que ça passe ».

## 3. Registre des risques et provision

Pour chaque risque identifié :

| Risque | Probabilité (0 à 1) | Impact si survient (jours) | Exposition (probabilité × impact) | Parade ou réponse |
|---|---|---|---|---|
| Le client fournit les contenus en retard | [p] | [j] | [p × j] | Date limite dans le devis, contenus provisoires |
| L'API du partenaire est mal documentée | [p] | [j] | [p × j] | Exploration bornée avant le forfait |
| Plus d'itérations de maquettes que prévu | [p] | [j] | [p × j] | Nombre d'itérations écrit, au-delà en avenant |
| ... | | | | |

La **somme des expositions** donne un ordre de grandeur de la provision de risque, à comparer à l'écart entre l'estimation probable et l'estimation prudente. Garde la plus élevée des deux si tu portes seul le risque du forfait. Rends cette provision visible dans ton calcul interne plutôt que de la répartir en douce sur chaque ligne.

Les risques à fort impact méritent une **réponse** plutôt qu'une provision : les traiter en premier dans le planning, les exclure, ou les transformer en option chiffrée à part.

## 4. Contrôle de cohérence avant d'envoyer

Réponds par oui ou non. Chaque « non » appelle une correction ou une mention dans le devis.

1. Ce qui est estimé est défini : je sais ce que comprend « le site » ou « l'application ».
2. L'estimation intègre toutes les activités de la checklist, ou celles exclues sont écrites.
3. J'ai utilisé au moins deux techniques, et elles sont cohérentes entre elles.
4. Les chiffres viennent de données (mes projets passés, ce projet) plutôt que d'impressions, au moins pour les plus gros postes.
5. Les personnes qui réaliseront le travail ont estimé leur part.
6. L'estimation n'a pas été modifiée pour coller à une cible.
7. J'ai une fourchette, et je sais à quel niveau de confiance correspond le prix proposé.
8. La largeur de ma fourchette est cohérente avec le stade du projet dans le cône.
9. Les hypothèses principales sont écrites et seront communiquées au client.
10. Les principaux risques sont listés, avec une provision ou une réponse.
11. La précision affichée n'est pas plus fine que la précision réelle.
12. Je sais quand et à quelle occasion je réestimerai.
