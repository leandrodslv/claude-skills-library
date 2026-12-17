# Checklist avant mise en ligne

Sert au mode « avant mise en ligne ». Adapte la liste au projet :

- **Niveau 1, site vitrine** (pas de comptes, formulaire de contact au plus) :
  sections A, B, D, F, H.
- **Niveau 2, appli avec comptes** : toutes les sections.
- **Niveau 3, paiement, données sensibles ou beaucoup d'utilisateurs** : toutes
  les sections + revue manuelle approfondie + pentest professionnel (section I).

Pour chaque point, indique **comment le vérifier** et ce qu'il faut faire si ça
coince. Termine par un verdict : prêt, prêt avec réserves, ou pas prêt.

---

## A. Secrets

- [ ] Aucun secret dans le dépôt ni dans son historique.
      Vérifier : `npx gitleaks detect --source . --log-opts="--all"` (ou
      trufflehog). Activer « Secret scanning » et « Push protection » dans les
      réglages GitHub du dépôt.
- [ ] `.env*` ignorés par git (`git check-ignore .env.local` doit répondre).
- [ ] Aucun secret dans le JavaScript envoyé au navigateur.
      Vérifier : après `npm run build`, chercher dans `.next/static` (ou
      `dist/`) les motifs `service_role`, `sk_live`, `secret`,
      `PRIVATE_KEY`. Seules la clé `anon` / publishable de Supabase et les
      clés publiques par nature peuvent y figurer.
- [ ] Variables d'environnement de production définies dans l'hébergeur,
      différentes de celles de dev et de preview.
- [ ] Clés tierces restreintes (droits, domaines, plafond de dépense).
- [ ] Toute clé ayant un jour été exposée a été **révoquée et remplacée**.

## B. HTTPS et en-têtes

- [ ] HTTPS partout, redirection HTTP → HTTPS (automatique sur Vercel,
      Netlify ; à vérifier sur un domaine personnalisé et ses sous-domaines).
- [ ] En-têtes posés (cf. `checklist-code.md`, thème 10).
      Vérifier : securityheaders.com (viser A au moins) et la note TLS sur
      SSL Labs (viser A).
- [ ] CSP passée de `Report-Only` à appliquée après une période sans erreur
      gênante dans la console.
- [ ] Cookies de session `HttpOnly`, `Secure`, `SameSite`.
      Vérifier : outils de développement du navigateur, onglet Application ou
      Stockage, Cookies.
- [ ] Pas de contenu mixte (ressource en `http://` dans une page `https://`).

## C. Supabase (ou base équivalente)

- [ ] RLS activée sur toutes les tables exposées, politiques relues table par
      table.
      Vérifier : tableau de bord, **Advisors → Security Advisor** : zéro
      alerte de niveau erreur. Et la requête :
      ```sql
      select schemaname, tablename, rowsecurity
      from pg_tables where schemaname = 'public' and rowsecurity = false;
      ```
      doit renvoyer zéro ligne (ou seulement des tables volontairement
      publiques en lecture, documentées).
- [ ] Test « deux comptes » : connecté en A, tenter de lire, modifier,
      supprimer une ressource de B via l'interface **et** via l'API. Tout doit
      échouer.
- [ ] Test « sans compte » : avec la seule clé `anon`, aucune donnée privée
      n'est lisible.
- [ ] Buckets Storage privés sauf contenu réellement public, politiques sur
      `storage.objects`, limites de taille et de type.
- [ ] Auth : confirmation d'e-mail activée, URL de redirection autorisées
      limitées aux domaines de prod, protection contre les mots de passe ayant
      fuité, longueur minimale, MFA disponible, limitation de débit par défaut
      conservée.
- [ ] Clé `service_role` / secrète uniquement côté serveur.
- [ ] Sauvegardes actives ; pour des données importantes, restauration à un
      instant donné (PITR) et **une restauration testée** sur un projet de test.
- [ ] Accès au tableau de bord Supabase : MFA activée pour chaque membre,
      membres limités au nécessaire.
- [ ] Données de prod absentes des environnements de dev et de preview.

## D. Hébergement (Vercel ou équivalent)

- [ ] MFA sur les comptes de l'hébergeur, du registrar du domaine, de GitHub,
      de Supabase et de tout service ayant accès à la prod.
- [ ] Déploiements de preview protégés (Vercel : « Deployment Protection »)
      et branchés sur une base de test, pas sur la prod.
- [ ] Variables sensibles marquées comme sensibles, limitées à l'environnement
      qui en a besoin.
- [ ] Limitation de débit ou pare-feu activés sur les routes exposées
      (connexion, inscription, formulaires, routes qui appellent un LLM ou
      envoient des e-mails).
- [ ] Alertes de budget et plafond de dépense configurés (hébergeur, LLM, SMS),
      pour qu'un afflux anormal ne devienne pas une facture énorme.
- [ ] Domaine : verrouillage contre le transfert, renouvellement automatique,
      enregistrements DNS inutiles supprimés (un sous-domaine pointant vers un
      service abandonné peut être récupéré par quelqu'un d'autre).

## E. Authentification et comptes

- [ ] Parcours testés à la main : inscription, connexion, déconnexion, mot de
      passe oublié, changement d'e-mail, suppression de compte.
- [ ] Messages d'erreur ne révélant pas si un compte existe.
- [ ] Déconnexion qui invalide réellement la session (bouton « retour » du
      navigateur ne redonne pas accès aux pages privées).
- [ ] Comptes de test, comptes « admin / admin » et identifiants de démo
      supprimés.
- [ ] Admins peu nombreux, avec MFA.

## F. Dépendances et code

- [ ] `npm audit --omit=dev` : aucune vulnérabilité haute ou critique non
      expliquée.
- [ ] Dependabot (ou Renovate) activé sur le dépôt.
- [ ] Framework à jour dans sa branche maintenue.
- [ ] Code mort, routes de debug, `console.log` de données, pages de test
      retirés.
- [ ] Sources maps de production non publiques si le code ne doit pas être
      lisible (option du framework ou de l'hébergeur).
- [ ] Revue du code selon `checklist-code.md` faite, constats 🔴 et 🟠 corrigés.

## G. Tests de sécurité automatisés

Choisis selon le temps disponible ; les deux premiers sont prioritaires car
rapides et fiables.

| Type | Ce que ça trouve | Outil gratuit | Où le lancer |
|---|---|---|---|
| **Secrets** | Clés et mots de passe dans le code | gitleaks, trufflehog, GitHub Secret scanning | À chaque push, en CI |
| **SCA** (dépendances) | Paquets avec failles connues | `npm audit`, Dependabot, OSV-Scanner | À chaque build + chaque semaine sur le dépôt |
| **SAST** (code statique) | Motifs dangereux dans ton code | Semgrep (règles `p/javascript`, `p/typescript`, `p/nextjs`), CodeQL | Sur les changements, résultats relus à la main |
| **DAST** (appli en marche) | Configuration, en-têtes, certaines injections | OWASP ZAP « baseline scan » (passif), securityheaders.com | Sur **ta** préproduction uniquement |
| **Tests négatifs** | Contrôles d'accès, validation | Tes propres tests (Vitest, Playwright) | En CI à chaque build |

Règles d'usage :
- Les outils produisent des **faux positifs** (SAST surtout) : chaque alerte
  est une piste à vérifier, pas une vérité. Ne transmets jamais un résultat
  brut sans l'avoir confirmé.
- Les outils produisent aussi des **faux négatifs** : aucun ne trouve les
  failles de logique métier (accès aux données d'un autre, coupon réutilisé).
  D'où les tests négatifs écrits à la main.
- Un scan actif (DAST, fuzzing) ne se lance **que** sur un environnement qui
  t'appartient, idéalement une copie de la prod avec des données fictives, et
  après sauvegarde. Jamais sur un site tiers sans autorisation écrite.
- En CI, garde les contrôles rapides (secrets, SCA) bloquants, et lance les
  analyses longues à part pour ne pas freiner chaque déploiement.
- Chaque faille trouvée et corrigée devient un test automatisé, pour qu'elle
  ne revienne pas.

Exemple de workflow GitHub Actions minimal :
```yaml
name: securite
on: [push, pull_request]
jobs:
  verifs:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with: { fetch-depth: 0 }
      - uses: gitleaks/gitleaks-action@v2
        env: { GITHUB_TOKEN: "${{ secrets.GITHUB_TOKEN }}" }
      - uses: actions/setup-node@v4
        with: { node-version: 22 }
      - run: npm ci
      - run: npm audit --omit=dev --audit-level=high
      - run: npm test
```

Exemple de test négatif (Vitest + Supabase, deux comptes de test) :
```ts
it("un utilisateur ne lit pas les factures d'un autre", async () => {
  const clientA = await connecter("a@test.local");
  const { data } = await clientA.from("factures").select("id").eq("user_id", ID_B);
  expect(data).toEqual([]); // la RLS doit tout filtrer
});
```

## H. Logs, surveillance, sauvegardes

- [ ] Logs applicatifs consultables (Vercel Logs, Supabase Logs, ou service
      dédié), avec une durée de conservation suffisante pour enquêter.
- [ ] Événements de sécurité journalisés (cf. `checklist-code.md`, thème 11).
- [ ] Au moins une alerte vers une adresse d'équipe : pic d'erreurs 500, pic
      d'échecs de connexion, dépassement de budget.
- [ ] Surveillance de disponibilité (service de « uptime » gratuit) qui
      prévient avant les utilisateurs.
- [ ] Sauvegardes de la base, du stockage de fichiers et de la configuration ;
      restauration testée ; procédure de retour à la version précédente du
      déploiement connue (Vercel : « Instant Rollback »).
- [ ] Fichier `/.well-known/security.txt` avec une adresse de contact pour
      signaler une faille.

## I. Pentest et revue humaine

Quand faire appel à un professionnel (test d'intrusion ou audit) :
- paiement en propre, données de santé, données de mineurs, données
  d'identité ;
- appli métier pour un client qui l'exige ;
- nombre important d'utilisateurs ou forte exposition médiatique.

Comment en tirer le maximum :
- définir le périmètre par écrit (URL, API, comptes de test, dates, ce qui est
  interdit), signé par la personne qui a autorité sur le système ;
- tester sur une préproduction identique à la prod, sauvegardée avant ;
- préférer un **audit** (chercher un maximum de failles) à un pentest
  « trophée » quand le but est d'améliorer l'appli ;
- transformer chaque constat en correctif **et** en test automatisé, puis
  chercher la même erreur ailleurs dans le code.

## J. RGPD et confiance (données personnelles en Europe)

- [ ] Données collectées limitées au nécessaire, durée de conservation fixée.
- [ ] Mentions d'information et politique de confidentialité à jour (quelles
      données, pourquoi, combien de temps, quels sous-traitants : hébergeur,
      base, e-mail, analytics, LLM).
- [ ] Région d'hébergement de la base connue et cohérente avec les
      engagements pris.
- [ ] Suppression de compte possible et effective.
- [ ] Bandeau cookies seulement si des traceurs non essentiels sont utilisés.
- [ ] Procédure en cas de violation de données connue (cf. `incident.md`).

---

## Verdict

```markdown
# Mise en ligne : <projet> — <date>

**Verdict** : ✅ prêt / ⚠️ prêt avec réserves / ⛔ pas prêt

## Bloquants (à régler avant d'ouvrir)
- …

## Réserves acceptées (avec qui a décidé et pourquoi)
- …

## À activer dès le premier jour
1. Alerte sur pic d'erreurs ou d'échecs de connexion
2. Alerte de budget
3. Surveillance de disponibilité

## À planifier dans le mois
- …
```
