# Modèles : estimation, devis, suivi, hors périmètre, bilan

Tous les montants sont des **variables à remplir** par l'utilisateur. Aucun taux ni prix n'est donné comme référence. Les tableaux sont en Markdown et se collent tels quels dans un tableur.

## 1. Tableau d'estimation trois points

O = optimiste, M = le plus probable, P = pessimiste, en jours. E = attendu PERT `(O + 4M + P) / 6`. σ = `(P − O) / d`, avec `d` choisi selon la calibration (voir `techniques.md`, section 5).

| # | Lot | Tâche (livrable vérifiable) | Qui | O | M | P | E (PERT) | σ | Hypothèses de la ligne |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Cadrage | Atelier de lancement et synthèse | [nom du rôle] | | | | | | Un seul atelier d'une demi-journée, à distance |
| 2 | UX | Arborescence et parcours clés | | | | | | | Moins de [N] pages |
| 3 | UI | Maquettes du gabarit « accueil », 3 tailles d'écran | | | | | | | [N] itérations incluses |
| 4 | UI | Maquettes des [N] autres gabarits | | | | | | | Réutilisent les composants de l'accueil |
| 5 | Dev | Intégration des gabarits dans le CMS | | | | | | | CMS [nom], thème sur mesure |
| 6 | Dev | Formulaire de contact avec notifications | | | | | | | Pas d'intégration CRM |
| 7 | Contenus | Intégration de [N] pages fournies par le client | | | | | | | Textes et images fournis au format convenu |
| 8 | Qualité | Tests navigateurs et appareils, corrections | | | | | | | Liste de [N] navigateurs et appareils |
| 9 | Qualité | Recette client et corrections | | | | | | | Un cycle de recette, retours groupés |
| 10 | Mise en ligne | Bascule, redirections, vérifications | | | | | | | Hébergement fourni par le client |
| 11 | Gestion | Réunions de suivi, comptes rendus, échanges | | | | | | | [N] réunions de [durée] |
| | | **Total** | | Σ O | Σ M | Σ P | **Σ E** | **σ total** | |

Sous le tableau, ajoute toujours :

```
Effort probable (50 %)      : Σ E = [x] jours
Effort prudent (≈ 85-90 %)  : Σ E + [1 à 1,28] × σ total = [y] jours
Fourchette à annoncer       : [x arrondi] à [y arrondi] jours
Stade dans le cône          : [cadrage / exigences validées / maquettes validées]
Techniques utilisées        : [décomposition + analogie avec le projet X / comptage]
Écart entre techniques      : [z %] ; explication si l'écart est important
Hypothèses structurantes    : [les 3 à 5 qui pèsent le plus]
Risques principaux          : [voir registre des risques]
```

## 2. Modèle de devis au forfait

À adapter à la forme habituelle de l'utilisateur. Les mentions légales obligatoires (identification, numéro d'entreprise, TVA, conditions de paiement réglementaires) et les conditions générales relèvent de son modèle habituel et d'une relecture par un professionnel : ce modèle n'est pas un conseil juridique.

```markdown
# Proposition [numéro] — [Nom du projet]

Client : [organisation], interlocuteur décisionnaire : [rôle]
Date : [date]   Validité de l'offre : [N] jours

## 1. Contexte et objectif
[Deux ou trois phrases : le besoin, l'objectif mesurable, la date visée si elle existe.]

## 2. Périmètre inclus
| Lot | Livrables | Quantités | Itérations incluses |
|---|---|---|---|
| Cadrage | Atelier, arborescence, synthèse | [N] atelier(s), [N] pages dans l'arborescence | [N] |
| Design UX/UI | Wireframes, maquettes, bibliothèque de composants | [N] gabarits × [N] tailles d'écran | [N] par gabarit |
| Développement | Intégration, CMS, formulaires | [N] gabarits, [N] formulaires | — |
| Contenus | Intégration des contenus fournis | [N] pages, [N] langue(s) | — |
| Qualité | Tests et recette | [liste des navigateurs et appareils] | [N] cycle(s) de recette |
| Mise en ligne | Bascule, redirections, formation | [N] heure(s) de formation | — |

Définition d'une itération : une série de retours consolidés, transmise en une seule fois par l'interlocuteur décisionnaire, suivie d'une version corrigée.

## 3. Hypothèses sur lesquelles repose le prix
- Le client désigne un interlocuteur unique qui centralise les retours et décide.
- Les retours et validations sont transmis sous [N] jours ouvrés.
- Les contenus définitifs (textes, images) sont fournis avant le [date ou jalon], au format [format].
- [Technologie, CMS ou hébergement] tels que décrits ; accès fournis au démarrage.
- [Autres hypothèses issues du tableau d'estimation.]

Si une hypothèse ne se vérifie pas, l'impact sur le délai et le prix est chiffré et proposé avant d'être engagé.

## 4. Exclusions
- Rédaction des contenus, traductions, achat de photos (sauf mention dans le périmètre)
- Maintenance, mises à jour et hébergement après la période de garantie
- Intégrations non listées au périmètre
- Fonctionnalités ou gabarits supplémentaires
- [Autres exclusions décidées avec la checklist d'oublis]

## 5. Provisions
Certains postes sont trop variables pour un prix ferme. Ils sont inclus jusqu'à un plafond :
| Poste | Inclus | Au-delà |
|---|---|---|
| Exploration graphique (pistes, ajustements esthétiques) | [N] jours | facturé au temps passé, [TJM] par jour, après accord |
| Accompagnement à la saisie de contenus | [N] heures | idem |

## 6. Planning et jalons
| Jalon | Livrable | Condition de validation | Date prévue | Paiement |
|---|---|---|---|---|
| J0 | Signature | Devis signé, acompte reçu | [date] | [acompte %] |
| J1 | Maquettes validées | Validation écrite du décisionnaire | [date] | [%] |
| J2 | Site en préproduction | Recette ouverte | [date] | [%] |
| J3 | Mise en ligne | Recette validée | [date] | [solde %] |

Les dates supposent le respect des délais de retour du §3. Un retard de validation décale les jalons suivants d'autant.

## 7. Recette et garantie
- Recette : [N] jours ouvrés après livraison en préproduction ; les anomalies sont listées en une fois.
- Sans retour dans ce délai, le livrable est considéré comme validé [à valider avec le modèle juridique de l'utilisateur].
- Garantie : correction des anomalies par rapport au périmètre pendant [N] jours après la mise en ligne. Les évolutions ne sont pas des anomalies.

## 8. Changements de périmètre
Toute demande hors du périmètre décrit au §2 est :
1. notée et confirmée par écrit ;
2. estimée (délai et prix) sous [N] jours ouvrés ;
3. réalisée uniquement après accord écrit (avenant), ou reportée à une phase ultérieure.
Une demande peut aussi en remplacer une autre de taille équivalente, sur accord écrit.

## 9. Prix
| Lot | Montant HT |
|---|---|
| [Lot] | [montant] |
| **Total forfait** | **[total]** |
| Frais (licences, achats, déplacements) | [refacturés au réel / forfait de X] |

## 10. Options (facultatif)
| Option | Contenu | Montant | Effet sur le délai |
|---|---|---|---|
| Essentiel | [périmètre réduit] | [montant] | [délai] |
| Recommandé | [périmètre ci-dessus] | [montant] | [délai] |
| Complet | [ajouts] | [montant] | [délai] |
```

### Calcul interne du prix (à ne pas joindre au devis)

```
Jours au niveau de confiance retenu (prudent)  : [y] jours
  dont gestion de projet                        : [g] jours (vérifier qu'elle figure bien)
Heures réellement productives par jour          : [H]
Provision de risque (registre ou écart prudent - probable) : [r] jours ou [provision de risque %]
Jours facturables                               : [y + r si non déjà inclus]
Prix forfait                                    : jours facturables × [TJM] + [frais directs]
Vérification : prix ÷ [TJM] = nombre de jours ; ce nombre est-il dans ma fourchette prudente ?
```

Le forfait transfère le risque sur le prestataire : la provision rémunère ce risque. Plus le projet est tôt dans le cône, plus elle doit être large, ou plus il vaut la peine de vendre d'abord un cadrage.

## 3. Tableau de suivi : estimé contre réel

À mettre à jour chaque semaine (ou à chaque jalon sur un projet court). L'avancement se mesure en livrables **terminés et validés**, jamais en pourcentage ressenti : un livrable est fait ou pas fait.

| Lot | Tâche | Estimé (E) | Consommé | Reste à faire réestimé | Projection finale (consommé + reste) | Écart (projection − E) | Statut | Commentaire |
|---|---|---|---|---|---|---|---|---|
| UI | Maquettes accueil | | | | | | Validé / En cours / Pas commencé | |
| ... | | | | | | | | |
| **Total** | | Σ E | Σ consommé | Σ reste | **Σ projection** | **écart total** | | |

Indicateurs à suivre en bas du tableau :

```
Livrables validés / total          : [n] / [N]   (le total peut changer : noter pourquoi)
Écart total en jours et en %       : [écart] / [écart ÷ Σ E]
Provision de risque restante       : [r − provision consommée]
Jours d'attente client cumulés     : [a]
Demandes hors périmètre ouvertes   : [nombre] (voir registre)
Prochain seuil d'alerte            : [livrable] validé au plus tard le [date]
```

**Seuils d'alerte** (à poser dès le lancement) :
- Premier point de contrôle tôt, dans les 10 premiers pour cent du projet : par exemple, la page d'accueil maquettée et validée en [N] jours. Si ce n'est pas le cas, l'estimation est suspecte.
- Pour chaque jalon : « si [livrable] n'est pas validé au [date], je réestime et j'informe le client ».
- Seuil sur la provision : si plus de la moitié de la provision est consommée avant la moitié du projet, réestimer.

**Burn-up** : trace dans le tableur deux séries, le nombre de livrables validés (cumulé) et le nombre total de livrables prévus. Les ajouts de périmètre font monter la seconde ; la projection du rythme réel montre la date probable de fin. Si la ligne du total monte plus vite que celle du fait, il faut arbitrer.

**Réestimer**
- Le retard accumulé ne se rattrape pas : la fin se projette au rythme réellement observé, appliqué au reste à faire.
- Réestime en priorité les lots dont les hypothèses ont changé, et de temps en temps un lot pris au hasard pour vérifier que rien n'a bougé sans que tu le voies.
- Méfie-toi des mesures flatteuses : un écran « fini » mais pas testé, une intégration qui marche en local mais pas en préproduction, un livrable que le client n'a pas encore vu. Ils cachent du travail restant.
- Si l'équipe compense par des heures supplémentaires, le rythme observé est trompeur et ne durera pas.

## 4. Registre des demandes hors périmètre et alerte client

| N° | Date | Demande (telle que formulée) | Demandeur | Dans le périmètre ? | Estimation (jours) | Impact délai | Décision (accepté, refusé, reporté, échangé) | Avenant n° | Date de l'accord écrit |
|---|---|---|---|---|---|---|---|---|---|
| 1 | | | | Oui / Non / À clarifier | | | | | |

Règles :
- Toute demande, même « petite » ou orale, entre au registre le jour même.
- Réponse type pour une demande hors périmètre : « Bonne idée. Ce n'est pas dans le périmètre signé ; je te l'estime d'ici [délai] et tu choisis : on l'ajoute avec un avenant, on l'échange contre [élément de taille équivalente], ou on la garde pour une phase suivante. »
- Ne commence jamais le travail avant l'accord écrit, même par e-mail.

**Message d'alerte au client** (dès que l'écart est connu, pas au jalon) :

```
Objet : [Projet] — point d'étape et décision à prendre

Bonjour [prénom],

Point rapide sur [projet]. [Livrable] a demandé plus de temps que prévu, parce que [cause factuelle, sans reproche : hypothèse qui ne s'est pas vérifiée].

Ce que ça change : au rythme actuel, la mise en ligne glisse d'environ [fourchette] par rapport au [date prévue].

Les options que je vois :
1. Garder la date en reportant [éléments] à une deuxième phase.
2. Garder tout le périmètre et décaler la mise en ligne au [nouvelle fourchette].
3. [Option intermédiaire, par exemple simplifier tel élément.]

Je te propose d'en parler [créneau]. D'ici là, je continue sur [ce qui n'est pas impacté].

[Signature]
```

## 5. Fiche bilan post-projet (historique)

À remplir dans la semaine qui suit la clôture, pendant que les souvenirs sont frais, et à conserver dans un même fichier pour tous les projets.

```
Projet : [nom de code]        Type : [vitrine / e-commerce / app / refonte / mission UX]
Dates : [début] → [fin]       Durée prévue / réelle : [x] / [y] semaines
Équipe : [rôles]              Technologies : [CMS, framework, outils]

Taille
- Pages / gabarits / écrans : [N] / [N] / [N]
- Composants du design system : [N]
- Formulaires / intégrations / langues : [N] / [N] / [N]

Effort par lot (jours)
| Lot | Estimé (E) | Réel | Écart | Erreur relative = |réel − E| ÷ réel |
|---|---|---|---|---|
| ... | | | | |
| Total | | | | |

Ratios à réutiliser
- Jours de design par gabarit (toutes tailles d'écran) : [r1]
- Jours d'intégration par gabarit : [r2]
- Jours de gestion de projet ÷ jours totaux : [r3]
- Jours de recette et corrections ÷ jours de développement : [r4]

Déroulement
- Itérations réelles par livrable (prévu / réel) : [x] / [y]
- Jours d'attente client cumulés : [a]
- Demandes hors périmètre : [n], dont acceptées en avenant [m]
- Le réel est-il tombé dans ma fourchette annoncée ? oui / non

Ce qui avait été oublié dans l'estimation
- [élément] → ajouté à la checklist d'oublis ? oui / non

Hypothèses qui ne se sont pas vérifiées
- [hypothèse] → conséquence → comment la formuler ou la protéger la prochaine fois

Ce que je referais / ce que je changerais
- [...]
```

Une erreur relative moyenne qui reste haute d'un projet à l'autre, toujours dans le même sens, est le signe d'un biais à corriger (en général l'optimisme) : ajuste tes ratios ou utilise la variante de PERT qui corrige l'optimisme.
