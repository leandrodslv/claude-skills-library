# Checklist de code sécurisé (mode « revue »)

Organisée par thème. Pour chaque thème : pourquoi c'est important, ce qu'il
faut vérifier, un exemple court de mauvais code et sa version corrigée
(JS/TS, Next.js, Supabase, SQL). Les exemples montrent la **correction**,
jamais une manière d'exploiter.

Pendant la revue, note chaque point : ✅ conforme, ❌ problème (avec niveau
🔴🟠🟡🟢), ❔ non vérifiable depuis le code.

Sommaire :
1. Validation des entrées
2. Encodage des sorties (XSS)
3. Injection SQL et requêtes
4. Authentification et mots de passe
5. Autorisation (droits d'accès, RLS)
6. Sessions et cookies
7. CSRF (actions déclenchées à l'insu de l'utilisateur)
8. Secrets et clés d'API
9. Dépendances
10. En-têtes HTTP
11. Erreurs et logs
12. Upload de fichiers
13. API et routes serveur
14. Redirections et requêtes sortantes (SSRF)
15. Logique métier et requêtes simultanées
16. Désérialisation et formats de données

---

## 1. Validation des entrées

**Pourquoi** : une donnée inattendue met l'appli dans un état imprévu, et c'est
là que naissent la plupart des failles. La validation côté navigateur aide
l'utilisateur, mais n'importe qui peut envoyer une requête directement au
serveur en la contournant.

**À vérifier**
- [ ] Chaque route d'API, Server Action, webhook et fonction serveur valide ses
      entrées **côté serveur**.
- [ ] Validation par liste autorisée : type, format, longueur min et max,
      plage de valeurs, valeurs énumérées. Pas de liste noire de caractères.
- [ ] Les objets reçus sont filtrés : seuls les champs attendus sont gardés
      (pas de `...req.body` envoyé tel quel en base).
- [ ] Les noms propres acceptent accents, apostrophes et traits d'union : on
      les accepte, puis on les échappe à l'affichage.
- [ ] Les données lues depuis sa propre base ou une API tierce sont aussi
      traitées comme non fiables à l'affichage.
- [ ] Les expressions régulières sont simples et bornées (une regex mal
      écrite peut bloquer le serveur sur une entrée longue).

❌ Mauvais : le serveur fait confiance à ce qu'il reçoit.
```ts
// app/api/profil/route.ts
export async function POST(req: Request) {
  const body = await req.json();
  await supabase.from("profils").update(body).eq("id", body.id); // tout passe, même "role"
}
```

✅ Correct : schéma strict, champs explicites, identité lue côté serveur.
```ts
import { z } from "zod";

const ProfilSchema = z.object({
  prenom: z.string().trim().min(1).max(80),
  ville: z.string().trim().max(120).optional(),
  dateNaissance: z.coerce.date().min(new Date("1900-01-01")).max(new Date()),
}).strict(); // refuse tout champ inattendu

export async function POST(req: Request) {
  const { data: { user } } = await supabase.auth.getUser();
  if (!user) return new Response("Non autorisé", { status: 401 });

  const parsed = ProfilSchema.safeParse(await req.json());
  if (!parsed.success) {
    return Response.json({ erreur: "Données invalides" }, { status: 400 });
  }
  await supabase.from("profils").update(parsed.data).eq("id", user.id);
  return Response.json({ ok: true });
}
```

---

## 2. Encodage des sorties (XSS)

**Pourquoi** : une XSS (cross-site scripting), c'est du script injecté via une
donnée et exécuté dans le navigateur d'une autre personne. Il peut agir à sa
place, lire ce qu'elle voit, la rediriger. Trois barrières se complètent :
validation des entrées, échappement à l'affichage, en-tête CSP.

**À vérifier**
- [ ] Les frameworks modernes (React, Vue, Svelte) échappent par défaut le
      texte affiché : vérifier qu'on ne contourne pas ce mécanisme.
- [ ] Aucun `dangerouslySetInnerHTML`, `innerHTML`, `v-html`, `{@html}` avec du
      contenu venant d'un utilisateur, d'une API ou d'un LLM, sauf après
      nettoyage par une bibliothèque dédiée (DOMPurify).
- [ ] Les liens dont l'URL vient d'un utilisateur n'acceptent que `https:` (ou
      `http:`, `mailto:`) : le schéma `javascript:` est refusé.
- [ ] Pas d'`eval`, `new Function`, `setTimeout("chaîne")` sur des données.
- [ ] Pas de données utilisateur concaténées dans un `<script>` ou un attribut
      d'événement (`onclick`).
- [ ] Le Markdown utilisateur est converti puis nettoyé.

❌ Mauvais
```tsx
<div dangerouslySetInnerHTML={{ __html: commentaire.texte }} />
<a href={profil.siteWeb}>Site</a>
```

✅ Correct
```tsx
import DOMPurify from "isomorphic-dompurify";

// Cas courant : du texte, pas de HTML. React échappe tout seul.
<p>{commentaire.texte}</p>

// Si du formatage est vraiment nécessaire :
<div dangerouslySetInnerHTML={{ __html: DOMPurify.sanitize(commentaire.html) }} />

// Liens : on n'accepte que des schémas sûrs.
function lienSur(url: string): string | undefined {
  try {
    const u = new URL(url);
    return ["https:", "http:"].includes(u.protocol) ? u.toString() : undefined;
  } catch { return undefined; }
}
const href = lienSur(profil.siteWeb);
{href && <a href={href} rel="noopener noreferrer nofollow">Site</a>}
```

---

## 3. Injection SQL et requêtes

**Pourquoi** : si une donnée est collée dans le texte d'une requête, la base
peut la lire comme une commande. Les requêtes paramétrées séparent
définitivement la commande (écrite par le développeur) des valeurs (fournies
par l'utilisateur).

**À vérifier**
- [ ] Aucune requête construite par concaténation ou gabarit de chaîne avec une
      variable (`` `... ${x}` ``).
- [ ] Utilisation du constructeur de requêtes (client Supabase, Prisma,
      Drizzle) ou de requêtes préparées avec paramètres.
- [ ] Les méthodes « brutes » (`$queryRawUnsafe`, `sql.raw`, `.raw()`) sont
      absentes ou n'utilisent que des valeurs fixes.
- [ ] Dans les fonctions PostgreSQL, le SQL dynamique (`EXECUTE`) utilise
      `format()` avec `%L` / `%I` ou `USING`.
- [ ] Le compte qui se connecte à la base a seulement les droits nécessaires
      (lecture seule quand c'est possible, jamais propriétaire de la base).
- [ ] Les noms de colonnes ou de tri venant de l'utilisateur sont choisis dans
      une liste fermée.

❌ Mauvais
```ts
const rows = await sql.unsafe(`SELECT * FROM produits WHERE nom = '${recherche}'`);
await prisma.$queryRawUnsafe(`SELECT * FROM users ORDER BY ${req.query.tri}`);
```

✅ Correct
```ts
// Client Supabase : les valeurs sont toujours transmises comme données.
const { data } = await supabase.from("produits").select("id, nom, prix").eq("nom", recherche);

// postgres.js / Prisma : gabarit étiqueté = paramètres automatiques.
const rows = await sql`SELECT id, nom FROM produits WHERE nom = ${recherche}`;

// Tri : liste fermée.
const TRIS = { nom: "nom", prix: "prix", date: "created_at" } as const;
const colonne = TRIS[req.query.tri as keyof typeof TRIS] ?? "created_at";
```

Dans une fonction SQL :
```sql
-- ❌ EXECUTE 'SELECT * FROM ' || nom_table || ' WHERE id = ' || id_param;
-- ✅
EXECUTE format('SELECT * FROM %I WHERE id = $1', nom_table) USING id_param;
```

---

## 4. Authentification et mots de passe

**Pourquoi** : s'authentifier, c'est prouver qui on est. C'est un domaine où les
erreurs sont subtiles : on le confie à un service spécialisé.

**À vérifier**
- [ ] Authentification déléguée (Supabase Auth, Clerk, Auth.js, fournisseur
      OAuth). Aucun stockage maison de mots de passe.
- [ ] Si des mots de passe sont stockés malgré tout : algorithme de hachage
      dédié et lent (Argon2id, ou bcrypt / scrypt), avec sel unique géré par
      la bibliothèque. Jamais MD5, SHA-1 ou SHA-256 seul, jamais de
      chiffrement réversible.
- [ ] Longueur minimale de 12 caractères (8 si MFA imposée), maximum d'au moins
      64, coller autorisé, pas de règle de composition imposée, pas de
      rotation forcée, refus des mots de passe ayant fuité (option « leaked
      password protection » de Supabase, ou API Pwned Passwords en mode
      k-anonymat).
- [ ] Message d'échec identique quel que soit le champ erroné ; parcours
      « mot de passe oublié » identique que le compte existe ou non.
- [ ] Limitation de débit sur connexion, inscription et réinitialisation
      (par IP et par compte), avec alerte au-delà d'un seuil (par exemple
      10 échecs en une minute).
- [ ] Lien de réinitialisation à usage unique, valable peu de temps (1 heure au
      plus), et e-mail de confirmation après changement de mot de passe.
- [ ] MFA disponible, obligatoire pour les rôles admin.
- [ ] Vérification de l'e-mail avant activation du compte si l'e-mail donne des
      droits.
- [ ] Pas de questions secrètes.

❌ Mauvais
```ts
if (!user) return { erreur: "Aucun compte avec cet e-mail" };
if (!motDePasseOk) return { erreur: "Mot de passe incorrect" };
```

✅ Correct
```ts
const { error } = await supabase.auth.signInWithPassword({ email, password });
if (error) return { erreur: "Identifiant ou mot de passe incorrect." };
```

---

## 5. Autorisation (droits d'accès, RLS)

**Pourquoi** : être connecté ne veut pas dire avoir le droit. C'est la famille de
failles la plus fréquente dans les applis web : un utilisateur accède à des
données ou des actions qui ne sont pas les siennes. Masquer un bouton ne
protège rien, seule la vérification côté serveur compte.

**À vérifier**
- [ ] Refus par défaut : toute route ou action vérifie l'identité **puis** les
      droits sur la ressource précise demandée.
- [ ] Les requêtes filtrent par propriétaire (`user_id = utilisateur connecté`)
      ou passent par des politiques RLS.
- [ ] **Supabase** : RLS activée sur **toutes** les tables du schéma `public`
      (et tout schéma exposé), politiques distinctes pour `select`, `insert`,
      `update`, `delete`, aucune politique `using (true)` sur des données non
      publiques. Le « Security Advisor » du tableau de bord ne signale rien.
- [ ] Les vues et fonctions SQL exposées respectent la RLS (`security_invoker`
      pour les vues, `security definer` réservé aux cas maîtrisés, avec
      `search_path` fixé).
- [ ] Le rôle (admin, membre…) est lu côté serveur depuis la base ou les
      métadonnées non modifiables par l'utilisateur (`app_metadata`), jamais
      depuis la requête ou `user_metadata`.
- [ ] Côté serveur Supabase, l'utilisateur est obtenu avec `getUser()` (ou
      `getClaims()` selon la version), qui vérifie le jeton, et non avec
      `getSession()`, qui lit le cookie sans le valider.
- [ ] Le middleware Next.js n'est pas la seule barrière : chaque route
      sensible revérifie.
- [ ] Les identifiants exposés dans les URL sont de préférence des UUID, mais
      ça ne remplace pas le contrôle d'accès.
- [ ] Des tests automatisés prouvent qu'un utilisateur A ne peut ni lire ni
      modifier les données d'un utilisateur B.

❌ Mauvais : n'importe qui peut lire n'importe quelle facture.
```ts
// app/api/factures/[id]/route.ts
export async function GET(_: Request, { params }: { params: { id: string } }) {
  const { data } = await supabaseAdmin.from("factures").select("*").eq("id", params.id).single();
  return Response.json(data);
}
```

✅ Correct : client lié à l'utilisateur + RLS + contrôle explicite.
```ts
export async function GET(_: Request, { params }: { params: { id: string } }) {
  const supabase = await createClient(); // client serveur avec le cookie de l'utilisateur
  const { data: { user } } = await supabase.auth.getUser();
  if (!user) return new Response("Non autorisé", { status: 401 });

  const { data } = await supabase
    .from("factures")
    .select("id, montant, date")
    .eq("id", params.id)
    .eq("user_id", user.id) // ceinture…
    .single();               // …et bretelles : la RLS filtre aussi
  if (!data) return new Response("Introuvable", { status: 404 });
  return Response.json(data);
}
```

Politiques RLS correspondantes :
```sql
alter table public.factures enable row level security;

create policy "Lire ses factures"
  on public.factures for select to authenticated
  using ( (select auth.uid()) = user_id );

create policy "Créer ses factures"
  on public.factures for insert to authenticated
  with check ( (select auth.uid()) = user_id );

-- Pas de politique update/delete = interdit par défaut pour ces rôles.
```

---

## 6. Sessions et cookies

**Pourquoi** : HTTP ne se souvient de rien ; la session est le fil qui relie les
requêtes d'une même personne. Voler ce fil, c'est voler l'identité.

**À vérifier**
- [ ] Gestion de session fournie par le framework ou le service d'auth.
- [ ] Cookie de session : `HttpOnly` (illisible par JavaScript), `Secure`
      (HTTPS uniquement), `SameSite=Lax` ou `Strict`, `Path=/`, pas de
      `Domain` large si des sous-domaines ne sont pas de confiance. Préfixe
      `__Host-` quand c'est possible.
- [ ] Identifiant de session long, aléatoire, généré par le framework, renouvelé
      à la connexion et à tout changement de privilège.
- [ ] Expiration (inactivité et durée maximale), invalidation réelle côté
      serveur à la déconnexion.
- [ ] Jamais de jeton de session dans l'URL ; éviter `localStorage` pour des
      jetons à longue durée.
- [ ] Pages contenant des données personnelles servies avec
      `Cache-Control: no-store`.

❌ Mauvais
```ts
localStorage.setItem("token", jwt);
cookies().set("session", id); // aucun attribut de sécurité
```

✅ Correct
```ts
cookies().set("session", id, {
  httpOnly: true,
  secure: true,
  sameSite: "lax",
  path: "/",
  maxAge: 60 * 60 * 8, // 8 h
});
```
Avec Supabase et `@supabase/ssr`, les cookies sont gérés par la bibliothèque :
vérifier simplement qu'on n'a pas recopié les jetons ailleurs.

---

## 7. CSRF (actions déclenchées à l'insu de l'utilisateur)

**Pourquoi** : un site piégé peut pousser le navigateur d'une personne
connectée à envoyer une requête vers ton appli, qui l'exécute en croyant
qu'elle vient de cette personne.

**À vérifier**
- [ ] Cookies en `SameSite=Lax` ou `Strict`.
- [ ] Aucune action qui modifie des données sur une requête `GET`.
- [ ] Protection anti-CSRF du framework activée (les Server Actions de Next.js
      comparent l'origine ; ne pas désactiver ce contrôle et renseigner
      `allowedOrigins` avec soin).
- [ ] Routes d'API utilisant des cookies : vérification de l'en-tête `Origin`
      ou jeton anti-CSRF.
- [ ] Actions sensibles : nouvelle confirmation (mot de passe, second facteur).

✅ Exemple de contrôle d'origine sur une route d'API :
```ts
const ORIGINES = new Set(["https://monappli.fr"]);
export async function POST(req: Request) {
  const origin = req.headers.get("origin");
  if (!origin || !ORIGINES.has(origin)) return new Response("Interdit", { status: 403 });
  // …
}
```

---

## 8. Secrets et clés d'API

**Pourquoi** : une clé dans le code finit tôt ou tard publiée (dépôt public,
bundle JavaScript, capture d'écran, historique git). Des robots parcourent
GitHub en permanence à la recherche de clés.

**À vérifier**
- [ ] Aucun secret dans le code, les commentaires, les tests, les fichiers de
      config versionnés ou l'historique git.
- [ ] `.env`, `.env.local`, `.env.*.local` dans `.gitignore` ; un
      `.env.example` sans valeurs réelles.
- [ ] **Next.js** : seules les variables **publiques par nature** portent le
      préfixe `NEXT_PUBLIC_` (URL Supabase, clé `anon` / publishable). Tout ce
      qui est secret reste sans préfixe et n'est lu que côté serveur.
- [ ] **Supabase** : la clé `service_role` / secrète n'est utilisée que dans du
      code serveur (route d'API, Server Action, Edge Function), jamais dans un
      composant client. Le fichier qui l'importe contient
      `import "server-only"`.
- [ ] Clés tierces (Stripe, OpenAI, e-mail) restreintes : droits minimaux,
      domaines ou IP autorisés, plafond de dépense.
- [ ] Une clé par environnement (dev, preview, prod) et par usage.
- [ ] Push protection GitHub et scan de secrets actifs.
- [ ] Procédure de rotation connue (cf. `incident.md`).

❌ Mauvais
```ts
// lib/supabase.ts, importé par un composant "use client"
export const supabase = createClient(URL, "eyJhbGciOi...service_role...");
// .env
NEXT_PUBLIC_OPENAI_API_KEY=sk-...
```

✅ Correct
```ts
// lib/supabase-admin.ts
import "server-only";
import { createClient } from "@supabase/supabase-js";
export const supabaseAdmin = createClient(
  process.env.NEXT_PUBLIC_SUPABASE_URL!,
  process.env.SUPABASE_SERVICE_ROLE_KEY!, // sans NEXT_PUBLIC_
  { auth: { persistSession: false } }
);
```

Un secret commité puis supprimé reste dans l'historique : **on le révoque et
on en génère un nouveau**, la suppression ne suffit pas.

---

## 9. Dépendances

**Pourquoi** : chaque paquet ajouté apporte ses failles et celles de ses propres
dépendances. Des paquets populaires ont déjà été piégés après un changement de
mainteneur.

**À vérifier**
- [ ] Fichier de verrouillage (`package-lock.json`, `pnpm-lock.yaml`) versionné ;
      installation en CI avec `npm ci`.
- [ ] `npm audit --omit=dev` sans vulnérabilité haute ou critique non traitée.
- [ ] Dependabot ou Renovate activé.
- [ ] Framework dans une version maintenue (dernière ou avant-dernière majeure).
- [ ] Chaque nouvelle dépendance vérifiée : elle existe vraiment (les IA
      inventent parfois des noms), nom exact, éditeur, activité récente,
      nombre de téléchargements, licence.
- [ ] Pas de dépendance pour trois lignes de code.
- [ ] Scripts chargés depuis un CDN tiers : version fixée et attribut
      `integrity` (SRI), ou mieux, auto-hébergés.

```bash
npm audit --omit=dev            # failles connues des dépendances de prod
npm outdated                    # retard de versions
npx depcheck                    # dépendances inutilisées
```

Une alerte de dépendance ne veut pas toujours dire que l'appli est vulnérable
(la partie fautive n'est peut-être pas utilisée), mais on vérifie avant de
l'ignorer, et on note pourquoi.

---

## 10. En-têtes HTTP

**Pourquoi** : ce sont des consignes envoyées au navigateur. Peu coûteuses à
poser, elles ajoutent une barrière quand le reste a échoué.

**À vérifier**
- [ ] `Strict-Transport-Security: max-age=63072000; includeSubDomains` (HTTPS
      imposé ; ajouter `preload` seulement en connaissance de cause).
- [ ] `Content-Security-Policy` : sources de scripts, styles, images limitées ;
      `frame-ancestors` pour interdire l'intégration dans un iframe ; pas de
      `'unsafe-inline'` ni `'unsafe-eval'` pour les scripts en version finale
      (utiliser des nonces). Commencer en `Content-Security-Policy-Report-Only`
      pour ne rien casser.
- [ ] `X-Content-Type-Options: nosniff`.
- [ ] `Referrer-Policy: strict-origin-when-cross-origin` (ou `no-referrer` sur
      un site sensible).
- [ ] `Permissions-Policy` coupant caméra, micro, géolocalisation si inutiles.
- [ ] `X-Frame-Options: DENY` en complément pour les vieux navigateurs.
- [ ] En-têtes qui trahissent la techno retirés (`X-Powered-By` :
      `poweredByHeader: false` dans Next.js).
- [ ] À ne **pas** utiliser : `X-XSS-Protection` (obsolète, désactiver avec `0`
      si présent), `Expect-CT` et `Public-Key-Pins` (abandonnés),
      `Feature-Policy` (remplacé par `Permissions-Policy`).
- [ ] CORS : pas de `Access-Control-Allow-Origin: *` sur une API qui utilise
      des cookies ou renvoie des données privées.

✅ Exemple `next.config.ts` (CSP de départ à adapter, en mode rapport) :
```ts
const securityHeaders = [
  { key: "Strict-Transport-Security", value: "max-age=63072000; includeSubDomains" },
  { key: "X-Content-Type-Options", value: "nosniff" },
  { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" },
  { key: "X-Frame-Options", value: "DENY" },
  { key: "Permissions-Policy", value: "camera=(), microphone=(), geolocation=()" },
  {
    key: "Content-Security-Policy-Report-Only",
    value: "default-src 'self'; img-src 'self' data: https:; connect-src 'self' https://*.supabase.co; frame-ancestors 'none'; object-src 'none'; base-uri 'self'",
  },
];

const nextConfig = {
  poweredByHeader: false,
  async headers() {
    return [{ source: "/(.*)", headers: securityHeaders }];
  },
};
export default nextConfig;
```
Sur un site statique Vercel, la même liste se place dans `vercel.json`
(clé `headers`). Vérification : securityheaders.com.

---

## 11. Erreurs et logs

**Pourquoi** : une erreur technique affichée aide un attaquant à comprendre
l'appli ; une erreur non journalisée empêche de comprendre ce qui s'est passé.

**À vérifier**
- [ ] Toutes les erreurs sont interceptées ; un gestionnaire global existe
      (`error.tsx`, `global-error.tsx`, middleware d'erreur de l'API).
- [ ] L'utilisateur voit un message générique et utile, sans pile d'appels,
      requête SQL, chemin de fichier ni version de serveur.
- [ ] En cas d'erreur, l'opération est annulée (transaction) et l'accès refusé.
- [ ] Événements journalisés : connexions réussies et échouées, verrouillages,
      refus d'accès, échecs de validation côté serveur, changements de droits,
      réinitialisations de mot de passe, actions d'admin.
- [ ] Chaque entrée de log indique quoi, quand, où (route), d'où (IP, en se
      méfiant de `X-Forwarded-For` hors plateforme de confiance), qui
      (identifiant interne) et le résultat.
- [ ] Jamais dans les logs : mots de passe, jetons, clés, numéros de carte
      complets, données de santé, ou combinaison permettant d'identifier une
      personne sans nécessité.
- [ ] Les valeurs externes écrites dans les logs sont tronquées et nettoyées des
      retours à la ligne (sinon on peut fabriquer de fausses lignes de log).
- [ ] Les logs sont conservés hors de l'appli, accessibles à peu de personnes,
      et une alerte part vers une adresse d'équipe en cas d'anomalie.

❌ Mauvais
```ts
catch (e) {
  console.log("login", email, password);
  return Response.json(e, { status: 500 });
}
```

✅ Correct
```ts
catch (e) {
  const ref = crypto.randomUUID();
  logger.error({ ref, route: "/api/login", userId: user?.id, err: String(e).slice(0, 500) });
  return Response.json({ erreur: "Une erreur est survenue.", ref }, { status: 500 });
}
```
La référence permet au support de retrouver le log sans rien révéler.

---

## 12. Upload de fichiers

**Pourquoi** : accepter un fichier d'un inconnu est l'opération la plus risquée
d'une appli ordinaire : contenu piégé, fichier énorme, faux type, nom de
fichier malveillant.

**À vérifier**
- [ ] Liste courte de types autorisés, vérifiée côté serveur sur le contenu
      réel (signature du fichier), pas seulement l'extension ou le
      `Content-Type` envoyé par le navigateur.
- [ ] Taille maximale côté serveur (et dans la config du bucket).
- [ ] Nom de fichier généré par le serveur (UUID) ; le chemin ne dépend jamais
      de ce que l'utilisateur envoie.
- [ ] **Supabase Storage** : bucket privé par défaut, politiques RLS sur
      `storage.objects` limitant chaque utilisateur à son dossier, types MIME
      et taille limités dans la config du bucket, accès par URL signée de
      courte durée.
- [ ] Pas de HTML ni de SVG servis depuis le domaine de l'appli (ils peuvent
      contenir du script) ; servir en `Content-Disposition: attachment` ou
      depuis un domaine séparé.
- [ ] Images ré-encodées si possible (supprime aussi les métadonnées comme la
      géolocalisation).
- [ ] Analyse antivirus si les fichiers sont partagés avec d'autres personnes.
- [ ] Limitation du nombre d'uploads par utilisateur.

✅ Exemple de contrôle côté serveur :
```ts
import { fileTypeFromBuffer } from "file-type";

const TYPES = new Set(["image/png", "image/jpeg", "image/webp"]);
const MAX = 5 * 1024 * 1024; // 5 Mo

const buf = Buffer.from(await fichier.arrayBuffer());
if (buf.length > MAX) return erreur("Fichier trop lourd (5 Mo max).");
const type = await fileTypeFromBuffer(buf);
if (!type || !TYPES.has(type.mime)) return erreur("Formats acceptés : PNG, JPEG, WebP.");

const chemin = `${user.id}/${crypto.randomUUID()}.${type.ext}`;
await supabase.storage.from("avatars").upload(chemin, buf, { contentType: type.mime });
```

Politique de stockage associée :
```sql
create policy "Chacun gère son dossier"
  on storage.objects for all to authenticated
  using ( bucket_id = 'avatars' and (storage.foldername(name))[1] = (select auth.uid())::text )
  with check ( bucket_id = 'avatars' and (storage.foldername(name))[1] = (select auth.uid())::text );
```

---

## 13. API et routes serveur

**Pourquoi** : une API n'a pas d'écran, donc on oublie qu'elle est aussi
exposée qu'une page. Une route appelée « seulement par notre front » est
joignable par n'importe qui.

**À vérifier**
- [ ] Inventaire de toutes les routes (`app/api/**`, Server Actions, Edge
      Functions, webhooks) : chacune a un propriétaire et un niveau d'accès
      défini.
- [ ] Authentification **puis** autorisation sur chaque route, y compris les
      appels de service à service (pas de confiance implicite entre fonctions).
- [ ] Méthodes HTTP limitées à celles utilisées (dans Next.js, n'exporter que
      les handlers nécessaires).
- [ ] Limitation de débit et quotas (Vercel Firewall, Upstash Ratelimit,
      API gateway), surtout sur les routes coûteuses (LLM, e-mail, SMS).
- [ ] Réponses limitées aux champs utiles (`select("id, nom")` plutôt que
      `select("*")`), pas de données internes renvoyées « au cas où ».
- [ ] Erreurs minimales : une API parle à des programmes, inutile d'expliquer
      comment former une requête valide.
- [ ] Webhooks : signature vérifiée avec le secret du fournisseur, corps brut
      utilisé pour la vérification, rejet des événements rejoués.
- [ ] Routes de debug, de seed ou de test absentes en production.

✅ Webhook Stripe vérifié :
```ts
export async function POST(req: Request) {
  const sig = req.headers.get("stripe-signature");
  const corps = await req.text(); // corps brut, pas req.json()
  let event;
  try {
    event = stripe.webhooks.constructEvent(corps, sig!, process.env.STRIPE_WEBHOOK_SECRET!);
  } catch {
    return new Response("Signature invalide", { status: 400 });
  }
  // traiter event.type…
}
```

---

## 14. Redirections et requêtes sortantes (SSRF)

**Pourquoi** : rediriger vers une URL fournie par l'utilisateur permet des
hameçonnages crédibles (« le lien commence bien par monappli.fr »). Laisser
le serveur aller chercher une URL fournie par l'utilisateur peut lui faire
interroger des services internes qu'il ne devrait jamais toucher.

**À vérifier**
- [ ] Redirection après connexion : seulement vers un chemin relatif interne
      ou une liste fermée de destinations.
- [ ] Requêtes sortantes vers des URL fournies par l'utilisateur : liste de
      domaines autorisés, `https` seulement, refus des adresses privées,
      locales et des métadonnées cloud, délai et taille de réponse limités.
- [ ] La réponse obtenue n'est pas renvoyée telle quelle au client.

✅ Redirection sûre :
```ts
function cheminSur(next: string | null): string {
  if (!next || !next.startsWith("/") || next.startsWith("//") || next.includes("\\")) return "/";
  return next;
}
redirect(cheminSur(searchParams.get("next")));
```

---

## 15. Logique métier et requêtes simultanées

**Pourquoi** : aucun outil automatique ne sait qu'un coupon ne doit servir
qu'une fois. Ces failles se trouvent en lisant le code avec la question « et
si quelqu'un faisait ça dans le désordre, deux fois, ou en même temps ? ».

**À vérifier**
- [ ] Les prix, remises, quantités, droits sont calculés côté serveur.
- [ ] Les étapes d'un parcours (panier → paiement → confirmation) ne peuvent
      pas être sautées en appelant directement la dernière.
- [ ] Opérations sur un solde, un stock, un coupon : mise à jour atomique ou
      transaction avec verrou, et contrainte en base.
- [ ] En cas d'échec au milieu, tout est annulé (pas de débit sans commande).

❌ Mauvais : lire puis écrire, deux requêtes simultanées passent toutes les deux.
```ts
const { data } = await supabase.from("coupons").select("utilise").eq("code", code).single();
if (!data.utilise) {
  await appliquerRemise();
  await supabase.from("coupons").update({ utilise: true }).eq("code", code);
}
```

✅ Correct : une seule opération atomique côté base.
```sql
create function utiliser_coupon(p_code text) returns boolean
language sql security invoker as $$
  update coupons set utilise = true, utilise_par = auth.uid()
  where code = p_code and utilise = false
  returning true;
$$;
```
```ts
const { data: ok } = await supabase.rpc("utiliser_coupon", { p_code: code });
if (!ok) return erreur("Coupon invalide ou déjà utilisé.");
```

---

## 16. Désérialisation et formats de données

**Pourquoi** : reconstruire des objets à partir de données reçues peut exécuter
du code si le format le permet.

**À vérifier**
- [ ] Échanges en JSON simple, validé par schéma (cf. thème 1).
- [ ] Aucune bibliothèque de sérialisation d'objets complets (`node-serialize`,
      `eval` de JSON, `pickle` côté Python) sur des données externes.
- [ ] YAML chargé en mode sûr ; XML traité avec un parseur dont les entités
      externes et les DTD sont désactivées, ou mieux, pas de XML.
- [ ] Pas de fusion récursive d'objets reçus dans des objets de config
      (attention aux clés `__proto__`, `constructor`).

---

## Rappel : ce que la revue ne voit pas

Le code ne dit rien de certains réglages. Signale-les comme « à vérifier dans
le tableau de bord » :
- Supabase : RLS effective en production, Security Advisor, confirmation
  d'e-mail, MFA, protection contre les mots de passe fuités, URL de
  redirection autorisées, sauvegardes (PITR).
- Vercel : variables d'environnement par environnement, protection des
  déploiements de préversion, pare-feu et limitation de débit, accès à
  l'équipe avec MFA.
- Fournisseurs tiers : restrictions et plafonds des clés.
