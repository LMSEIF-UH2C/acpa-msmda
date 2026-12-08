# Portail GoEPS sur Cloudflare : publication et exploitation

Portail en production : `https://go-eps.space`, depuis le 8 décembre 2026.
Architecture et historique : [GOEPS_PORTAL.md](GOEPS_PORTAL.md).

## 1. Principe

Le portail est un site statique, sans serveur d’application. Cloudflare le construit et le sert depuis le dépôt `LMSEIF-UH2C/acpa-msmda`, branche `deploy/goeps-portal` :

| Élément | Valeur |
|---|---|
| Service Cloudflare | Worker `goeps` (offre gratuite) |
| Branche de production | `deploy/goeps-portal` |
| Dossier publié | `goeps-public/` |
| Configuration | `wrangler.jsonc`, à la racine de la branche |
| Commande de déploiement | `npx wrangler deploy` (lit `wrangler.jsonc`) |
| Adresse technique | `https://goeps.younessyoun.workers.dev` |
| Domaine | `go-eps.space` (domaine personnalisé du Worker) |

Seul le dossier `goeps-public/` est publié. Les autres fichiers de la branche, dont `wrangler.jsonc` et la documentation, ne sont pas accessibles en ligne.

`wrangler.jsonc` :

```jsonc
{
  "name": "goeps",
  "compatibility_date": "2026-12-01",
  "assets": {
    "directory": "./goeps-public",
    "not_found_handling": "404-page"
  }
}
```

`not_found_handling: "404-page"` sert `404.html` pour toute adresse inconnue. Sans ce fichier, la page 404 était vide : Wrangler n’offre pas cette option en ligne de commande.

## 2. Contenu de `goeps-public/`

| Fichier | Rôle |
|---|---|
| `index.html` | portail en français (`/`) |
| `ar/index.html` | portail en arabe, RTL (`/ar/`) |
| `en/index.html` | portail en anglais (`/en/`) |
| `404.html` | page introuvable, en trois langues |
| `assets/goeps.css` | feuille de style |
| `assets/goeps.js` | détection et mémorisation de la langue et du thème |
| `assets/goeps.svg`, `favicon.svg` | logo |
| `_headers` | en-têtes de sécurité (CSP stricte, HSTS, `nosniff`, `DENY`) et de cache |
| `_redirects` | `/fr`, `/fr/` et `/index.html` redirigés en 301 vers `/` |
| `robots.txt`, `sitemap.xml` | référencement |

Comportement :
- **Langue :** à la première visite de `/`, la langue du navigateur est appliquée (arabe vers `/ar/`, anglais vers `/en/`, sinon français). Un choix manuel est ensuite mémorisé dans le navigateur (`localStorage`, clé `goeps_lang`).
- **Thème :** boutons Automatique, Clair et Sombre ; choix mémorisé (`goeps_theme`).
- **Sans JavaScript :** contenu et liens de langue fonctionnent, le thème suit le réglage du téléphone.
- **Confidentialité :** aucune ressource externe, aucun cookie, aucune mesure d’audience.

## 3. Mettre à jour le portail

1. Modifier les fichiers de `goeps-public/` sur la branche `deploy/goeps-portal`, puis pousser.
2. Cloudflare construit et déploie automatiquement ; suivre l’état dans **Workers & Pages > goeps > Deployments**.
3. Vérifier `https://go-eps.space` (voir la section 6).

Les autres branches (`main`, `deploy/v030-preview`) ne sont pas concernées et ne déclenchent aucun déploiement du portail. Les versions de prévisualisation sont désactivées.

## 4. Configuration DNS et domaine (zone Cloudflare `go-eps.space`)

| Nom | Type | Cible | Mode |
|---|---|---|---|
| `go-eps.space` | géré par le Worker | domaine personnalisé du Worker `goeps` | Proxied (automatique, non listé dans DNS) |
| `www` | CNAME | `go-eps.space` | Proxied |
| `v2` | CNAME | Railway | DNS only |
| `v3` | CNAME | Railway | DNS only |
| `endurance` | CNAME | Railway | DNS only |
| `_railway-verify.*` | TXT | vérification Railway | DNS only |
| `@` | MX, TXT (SPF) | messagerie Nominalia | DNS only |
| `_dmarc`, `pop`, `ftp`, `autoconfig` | divers | inchangés | DNS only |

Les sous-domaines Railway doivent rester en **DNS only** pour que leurs certificats continuent de fonctionner.

### Association du domaine (déjà faite)

1. Supprimer l’ancien enregistrement `A @ 81.88.48.71` (page de courtoisie Nominalia), sinon l’association est refusée.
2. **Workers & Pages > goeps > Domains > Add Domain**, choisir `go-eps.space`, laisser le sous-domaine vide, environnement Production, **Add domain**. Cloudflare crée l’enregistrement et émet le certificat.

### Redirection de `www` (déjà faite)

1. **DNS > Records** : `www` (CNAME vers `go-eps.space`) en **Proxied**.
2. **Rules > Create rule > Redirect Rule**, type **Wildcard pattern** :
   - nom : `www vers go-eps.space` ;
   - Request URL : `https://www.go-eps.space/*` ;
   - Target URL : `https://go-eps.space/${1}` ;
   - statut : 301 ; **Preserve query string** coché.

Cette règle simple remplace la redirection groupée (Bulk Redirect) envisagée au départ.

### Mesure d’audience (désactivée)

Pour un domaine qui passe par Cloudflare, Web Analytics (RUM) est activé d’office et injecte un script dans chaque page. Ce script est bloqué par la CSP du portail et provoquait des erreurs dans Safari. Il a été désactivé :

**Web Analytics > go-eps.space > ⚙ (Manage site) > Real User Measurements (RUM) > Disable > Update.**

Si le script réapparaît (`static.cloudflareinsights.com/beacon.min.js` dans le code des pages vu par un navigateur), refaire cette manipulation.

## 5. Retour arrière

- **Version précédente du portail :** **Workers & Pages > goeps > Deployments**, puis **Rollback** sur le déploiement voulu. On peut aussi annuler le commit concerné sur `deploy/goeps-portal`.
- **Retirer le portail du domaine :** **goeps > Domains**, supprimer `go-eps.space`. Railway n’est pas concerné.
- **Annuler la redirection de `www` :** **Rules**, supprimer la règle `www vers go-eps.space`.
- **Revenir à la page Nominalia :** recréer l’enregistrement `A @ 81.88.48.71`, après avoir retiré le domaine du Worker.

## 6. Recette

| Contrôle | Résultat attendu |
|---|---|
| `https://go-eps.space` | portail, certificat valide |
| `/ar/` et `/en/` | arabe (RTL) et anglais |
| adresse inconnue | page 404 trilingue, statut 404 |
| `/fr`, `/index.html` | 301 vers `/` |
| `/wrangler.jsonc`, `/_headers` | 404 |
| en-têtes | `strict-transport-security`, `content-security-policy`, `x-content-type-options` |
| `https://www.go-eps.space/ar/?x=1` | 301 vers `https://go-eps.space/ar/?x=1` |
| `v2`, `v3`, `endurance` | applications Railway inchangées |
| navigateurs | aucune erreur JavaScript ni script externe injecté |

Recette du 8 décembre 2026 : tous les contrôles réussis ; fichiers servis identiques octet par octet à l’archive livrée ; recette Playwright (langues, RTL, thèmes, mémorisation, liens, largeur iPhone) réussie sur WebKit, Chromium et Firefox, 0 violation axe. Non testé : accès `http://www` sans HTTPS (environnement de test limité à HTTPS).
