---
name: naming
description: >
  Expert en naming créatif pour tous types de projets : side projects dev, artistes IA/musicaux, agents IA et workflows d'automatisation, projets UX/portfolio. Génère des noms évocateurs, poétiques ou techniques selon le contexte, en français, anglais ou bilingue. Produit une shortlist commentée avec taglines et suggestions de domaines. Déclencher dès que l'utilisateur cherche un nom pour un projet, un artiste, un outil, une app, une agence, un workflow, ou demande "comment appeler ça", "j'arrive pas à trouver un nom", "trouve-moi un nom", "j'ai besoin d'un nom pour", "naming", "idées de noms", "comment nommer", "un bon nom pour X". Toujours utiliser ce skill plutôt qu'une réponse générique — le naming mérite une vraie démarche créative, pas une liste rapide.
---

# Skill : Naming Créatif

## Ce que fait ce skill

Génère des noms de qualité studio pour les projets de l'utilisateur, en s'appuyant sur sa sensibilité, son univers lexical et des méthodes de naming éprouvées.

---

## 1. Diagnostic d'intention

Avant de générer, pose une ou deux questions si le contexte est flou :
- Quelle est la **vibe / l'émotion** du projet ? (ex : doux, technique, mystérieux, estival)
- Quel est le **public cible** ? (utilisateurs UX, auditeurs, recruteurs, clients SaaS…)
- Y a-t-il des **mots à éviter** ou une **langue préférée** ?
- Est-ce que le nom doit être **brandable** (logotypable, court) ou **descriptif** (compréhensible au premier regard) ?

Si l'utilisateur a déjà donné ces infos dans sa demande, passe directement à la génération.

---

## 2. Profil de l'utilisateur à garder en tête

Ancre les propositions dans l'univers de la personne. Cherche ce contexte, dans cet ordre :
1. ce qu'elle a dit dans la conversation ;
2. son `CLAUDE.md` (projet ou global) ou ses mémoires, s'ils décrivent ses projets et ses goûts ;
3. sinon, demande-lui en une question : ses projets existants (pour que le nouveau nom s'articule avec eux), son esthétique, sa langue préférée.

Points à repérer :
- **Projets existants** : noms déjà utilisés, familles de noms, sous-marques
- **Esthétique / univers** : ambiance, références culturelles, lieux qui comptent pour elle
- **Stack ou domaine** : tech, design, musique, agence…
- **Style onomastique préféré** : évocateur et poétique, ou technique et descriptif ; monolingue ou bilingue ; court ou explicite

> 💡 Pour personnaliser ce skill une fois pour toutes, ajoute un bloc « Mon profil de naming » à ton `CLAUDE.md` avec ces points.

---

## 3. Méthodes de naming utilisées

Pour chaque génération, s'appuyer sur **au minimum 3 méthodes** :

| Méthode | Description | Exemple |
|---|---|---|
| **Évocation sensorielle** | Nom qui déclenche une sensation (texture, lumière, son) | Velours, Brume, Écume |
| **Fusion lexicale** | Combinaison de deux mots/racines | Lunarize, Solcraft, Driftcode |
| **Métaphore d'usage** | Ce que le projet *fait* traduit en image | Relay, Anchor, Prism |
| **Initiales stylisées** | Acronyme qui sonne comme un vrai mot | NOVA, ARIA, OPAL |
| **Géographie poétique** | Lieu réel ou fictif évocateur | Montserrat, Sète, Riviera |
| **Verbe substantivé** | Action transformée en nom | Drift, Bloom, Haze |
| **Référence culturelle voilée** | Clin d'œil discret à une œuvre, un concept | Écho (mythologie), Wren (oiseau libre) |
| **Contraste doux/dur** | Opposition qui crée une tension mémorable | Ironpetal, Softcode, Duskforge |

---

## 4. Format de sortie standard

Toujours produire :

### 🎯 Shortlist (5–8 noms)

Pour chaque nom :
```
**[Nom]**
→ Méthode : [méthode utilisée]
→ Sens/vibe : [explication en 1-2 phrases]
→ Tagline possible : "[tagline courte]"
→ Domaine suggéré : [nom.fr / nom.io / nom.co / etc.]
```

### ⭐ Coup de cœur
Un nom recommandé avec justification plus longue (3-5 lignes) expliquant pourquoi il est particulièrement fort pour CE projet.

### 🔄 Variantes
Pour les 2-3 noms les plus forts, proposer 2 variantes orthographiques ou sonores (ex : Brume → Brüm, Bruma, Brumo).

---

## 5. Règles qualité

- **Jamais de noms génériques** : éviter Tech, Smart, Pro, Hub, App, Digital, Solutions
- **Tester la mémorabilité** : le nom doit fonctionner à l'oral (on peut l'épeler facilement)
- **Checker les connotations négatives** : éviter les doubles sens maladroits en FR/EN
- **Cohérence avec l'univers existant** : si le projet s'inscrit dans un écosystème existant de l'utilisateur (ex : agence, sous-marque musicale), le nom doit s'articuler avec les projets existants
- **Longueur idéale** : 1 à 3 syllabes pour du branding fort ; jusqu'à 4-5 pour des projets plus descriptifs

---

## 6. Cas spéciaux

### Artiste IA / Projet musical
- Intégrer des références géographiques liées à l'univers de l'artiste si pertinent
- Favoriser les noms qui sonnent comme un nom d'artiste réel (humain plausible ou concept fort)
- Proposer un prénom + nom de famille fictif si c'est pour un persona artiste solo
- Vérifier que le nom évoque la bonne esthétique musicale (pas trop sombre pour du dreamy-pop)

### Agent IA / Workflow d'automatisation
- Noms qui évoquent l'action, le relais, l'automatisation douce
- Références à la mythologie, aux métiers (Herald, Relay, Weaver, Scout)
- Courts, en anglais de préférence pour l'aspect technique

### Projet UX / Portfolio
- Noms qui reflètent la rigueur + la créativité
- Peuvent être en français pour le marché FR
- Éviter les noms trop "agence web 2010"

### Side project / App dev
- Noms brandables, domaine disponible probable
- Fonctionnent bien avec un `.io` ou `.app`

---

## 7. Si l'utilisateur veut affiner

Après la shortlist, proposer :
> "Tu veux qu'on creuse l'un de ces noms ? Je peux explorer des variantes, tester d'autres méthodes, ou générer un mood board lexical autour d'un mot-clé que tu aimes."

Si l'utilisateur donne un feedback du type "j'aime la vibe de X mais pas le son de Y", relancer avec une nouvelle batch en incorporant ce retour.
