# Portail GoEPS : architecture, mise en production et rapport

Portail général **GoEPS**, « L’EPS pour tous », en production à l’adresse `https://go-eps.space` depuis le 8 décembre 2026.

**Production actuelle :** site statique servi par Cloudflare (Worker `goeps`, offre gratuite), construit depuis le dossier `goeps-public/` de la branche `deploy/goeps-portal`. Le guide de publication et d’exploitation est [GOEPS_CLOUDFLARE.md](GOEPS_CLOUDFLARE.md).

ACPA/MSMDA V3 (`v3.go-eps.space`), ACPA/MSMDA V2 (`v2.go-eps.space`) et EPS Endurance (`endurance.go-eps.space`) restent servies par Railway, sans modification.

**Version Railway (sections 1 et 2 ci-dessous) :** première réalisation, fusionnée par la PR #85 dans `deploy/v030-preview`, mais jamais activée. Railway Trial ne permet pas d’ajouter un second domaine au service V3. Le lanceur `goeps_app.py` reste inactif tant que la commande de démarrage du service V3 n’est pas modifiée. Ces sections sont conservées comme solution de repli documentée.

Coordination : tâche A8-GOEPS, interventions INT-APP-GOEPS-0001 (révisions 166 et 167) et INT-APP-GOEPS-0002 (révisions 168 et 169), registre `research/ecosystem-mapping/coordination`.

## 1. Architecture de la version Railway (inactive)

Le service garde un seul processus Streamlit. Un lanceur ASGI (`goeps_app.py`) utilise l’API officielle `st.App` de Streamlit 1.67, version épinglée dans `requirements.txt`. Il place un middleware (`src/goeps_portal`) devant l’application V3 :

| Domaine demandé | Réponse |
|---|---|
| `go-eps.space` | portail GoEPS (HTML rendu côté serveur, sans JavaScript) |
| `www.go-eps.space` | redirection 301 vers `https://go-eps.space` |
| tout autre domaine (`v3.go-eps.space`, domaine `*.up.railway.app`, local) | application V3 inchangée |

Depuis Streamlit 1.67, `streamlit run` utilise déjà le serveur Starlette/Uvicorn ; le lanceur ne change donc pas la pile serveur de la V3. Le script V3 servi est `app_preview.py` par défaut (point d’entrée de la branche `deploy/v030-preview`), ou celui qu’indique `GOEPS_V3_SCRIPT`. Ni `app.py`, ni `app_preview.py`, ni aucun moteur, catalogue, jeu de données ou résultat scientifique n’est modifié.

Sur le domaine du portail, les routes internes de Streamlit (`/_stcore`, WebSocket) sont fermées (404, fermeture 1008).

Le portail ne charge aucun script, aucune police ni aucune ressource externe. Il envoie les en-têtes de sécurité suivants :
- CSP `default-src 'none'` ;
- `nosniff`, `DENY` et `Referrer-Policy` ;
- HSTS sur 180 jours, sans `includeSubDomains`.

### Langue et thème

- **Langue :** le paramètre `?lang=fr|ar|en` passe en premier, puis le choix mémorisé (cookie `goeps_lang`, un an), puis la langue du navigateur (`Accept-Language`), puis le français par défaut.
- **Arabe :** `dir="rtl"`, propriétés CSS logiques, noms d’applications isolés en LTR.
- **Thème :** `?theme=auto|light|dark`, mémorisé dans le cookie `goeps_theme`. Le mode automatique suit le réglage du système (`prefers-color-scheme`).
- **Cookies :** `HttpOnly`, `SameSite=Lax`, `Secure` en HTTPS ; aucun autre cookie, aucune mesure d’audience.

### Mise en page

- Bleu marine `#142348`, typographie système (San Francisco sur iPhone, Arabic UI sur iOS).
- Deux colonnes de cartes à partir de 340 px de large (iPhone standard), une colonne en dessous (iPhone SE), trois colonnes à partir de 900 px.
- Marges de sécurité iOS (`safe-area-inset`).
- Cibles tactiles d’au moins 36 px de haut.

### Variables d’environnement (facultatives)

| Variable | Défaut | Rôle |
|---|---|---|
| `GOEPS_V3_SCRIPT` | `app_preview.py` | script V3 servi derrière le portail |
| `GOEPS_PORTAL_HOSTS` | `go-eps.space,www.go-eps.space` | domaines qui reçoivent le portail |
| `GOEPS_CANONICAL_HOST` | `go-eps.space` | adresse canonique ; les autres domaines du portail y redirigent |

### Extensibilité

Le contenu se trouve dans `src/goeps_portal/content.py` :
- pour ajouter une application, il suffit d’ajouter une entrée à `APPS` (nom, adresse, version, description en FR/AR/EN) ;
- pour ouvrir un espace, il suffit de renseigner la liste `apps` de cet espace.

Un espace sans application reste affiché « À venir », sans lien ni fonctionnalité fictive. Les espaces Sport scolaire, Recherche, Institutions et Inspection sont dans ce cas ; leurs descriptions désignent un public, pas une affiliation.

## 2. Mise en production de la version Railway (non appliquée)

### Railway (service V3 existant, aucune création)

1. Commande de démarrage : `streamlit run goeps_app.py --server.port $PORT --server.address 0.0.0.0 --server.headless true`. Conserver toute option présente dans l’ancienne commande. Si l’ancienne commande lançait un autre script que `app_preview.py`, définir `GOEPS_V3_SCRIPT` avec ce script.
2. Ajouter les domaines personnalisés `go-eps.space` et `www.go-eps.space` au même service. Railway affiche, pour chacun, une cible CNAME et un enregistrement TXT de vérification.

### DNS (zone `go-eps.space`, actuellement chez Nominalia)

Pour un domaine racine, Railway exige un fournisseur DNS qui pratique l’aplatissement de CNAME (*CNAME flattening*) ou un ALIAS dynamique. Railway ne fournit pas d’adresse IP pour un enregistrement A.

| Nom | Type | Valeur |
|---|---|---|
| `@` | CNAME aplati ou ALIAS | cible affichée par Railway pour `go-eps.space` |
| `www` | CNAME | cible affichée par Railway pour `www.go-eps.space` |
| `_railway-verify` | TXT | valeur affichée par Railway pour `go-eps.space` |
| `_railway-verify.www` | TXT | valeur affichée par Railway pour `www.go-eps.space` |

Les enregistrements existants restent identiques :
- `v2`, `v3`, `endurance` et leurs TXT `_railway-verify` ;
- MX `10 mail.nominalia.com` ;
- SPF, DMARC ;
- `pop`, `ftp`, `autoconfig`.

L’enregistrement A actuel de l’apex (`81.88.48.71`, page de courtoisie Nominalia) est remplacé.

Si la zone Nominalia ne propose pas d’ALIAS, il faut transférer la gestion DNS (et non le domaine) vers un fournisseur qui pratique l’aplatissement, par exemple Cloudflare, dont l’offre gratuite suffit. Il faut alors recréer les enregistrements à l’identique, en mode « DNS only », puis remplacer les serveurs de noms chez Nominalia.

Solution de repli sans changement de DNS :
- servir le portail sur `www.go-eps.space`, avec `GOEPS_CANONICAL_HOST=www.go-eps.space` ;
- rediriger l’apex vers `www` depuis Nominalia ;
- la disponibilité de HTTPS sur l’apex dépend alors de Nominalia.

### Retour arrière

- **Immédiat :** remettre l’ancienne commande de démarrage du service V3, puis redéployer. La V3 redevient identique à son état antérieur ; le code ajouté est inactif.
- **Code :** dernier commit opérationnel avant le portail : `51781611b0bb3524daba432bde63c7e544575c76` (`deploy/v030-preview`). Le portail n’ajoute que des fichiers nouveaux, plus une ligne dans `.gitignore`.
- **DNS :** l’enregistrement A d’origine de l’apex est `81.88.48.71`.

## 3. Tests

- `tests/test_goeps_portal.py` vérifie :
  - le routage par domaine (V3 inchangée pour tout autre domaine, routes Streamlit fermées sur le portail) ;
  - les redirections `www` et HTTPS ;
  - la langue détectée puis mémorisée, et le thème ;
  - les traductions complètes, le contenu exigé et les espaces « À venir » sans lien ;
  - les en-têtes de sécurité ;
  - la détection du lanceur par Streamlit.
- La suite complète doit rester verte : 357 tests avant le portail.
- `scripts/goeps_portal_recipe.py` est une recette navigateur sur Chromium, WebKit et Firefox, en largeur iPhone (390 px). Elle contrôle :
  - les trois langues, le RTL et l’absence de débordement ;
  - les deux colonnes et les neuf cartes ;
  - la mémorisation de la langue et du thème, et le thème sombre ;
  - les liens des trois applications ;
  - l’audit axe, si `AXE_JS` est défini.

  Elle s’utilise en local (`--local hôte:port`) ou en production.
- `.github/workflows/goeps-portal.yml` exécute :
  - la suite complète sur Python 3.12 et 3.14 ;
  - le démarrage réel du lanceur ;
  - les contrôles de routage par `curl` ;
  - la recette des trois navigateurs.

## 4. Rapport évolutif

| Date (UTC) | Étape | Fait | Preuves |
|---|---|---|---|
| 2026-12-08 | G1 | Verrou réservé (rev166). Branche `deploy/v030-preview` à `5178161`. DNS chez Nominalia. `v3` en CNAME vers `w2se8bby.up.railway.app`. Apex sur la page de courtoisie Nominalia, sans HTTPS. Messagerie Nominalia présente. Commande de démarrage Railway non visible depuis le dépôt. | registre de coordination, requêtes DNS publiques |
| 2026-12-08 | G2 | Portail trilingue, lanceur `st.App`, routage par domaine, thèmes, sécurité. | branche `feature/goeps-portal` |
| 2026-12-08 | G3 | 370 tests réussis (357 + 13). Recette locale réussie sur Chromium, WebKit et Firefox, avec 0 violation axe. V3 servie par le lanceur identique à la V3 lancée directement : accueil, trois langues, modules Évaluer, Explorer et Scénario, aucune exception, aucune erreur JavaScript. | sorties de tests, captures locales |
| 2026-12-08 | G3 (CI) | Workflow « Portail GoEPS » vert : tests 3.12 et 3.14, démarrage réel, routage, recette des trois navigateurs. Anomalie corrigée : Playwright 1.52 indisponible sur l’image ubuntu-latest (26.04), job fixé sur ubuntu-24.04 avec Playwright 1.63. | PR #85 |
| 2026-12-08 | G4 | En attente : fusion de la PR #85 dans `deploy/v030-preview` par le porteur (refusée à l’assistant par l’environnement), puis commande de démarrage Railway. | registre rev167 |
| 2026-12-08 | Changement d’hébergement | Railway Trial ne permet pas d’ajouter un second domaine au service V3. Le porteur active Cloudflare (offre gratuite) sur `go-eps.space` et demande une version statique. Archive `goeps-cloudflare-pages.zip` (12 fichiers, SHA-256 `d0c1755b71e0ba80c324dcf1e591321b4c17fcbbb0d079f2d5961cfc1ab6fd3c`) : trois pages fixes FR/AR/EN, script local pour la langue et le thème, `_headers`, `_redirects`, 404 trilingue. Recette locale réussie sous `wrangler pages dev` (Chromium, WebKit, Firefox, 0 violation axe). | archive livrée au porteur |
| 2026-12-08 | G4 | Branche dédiée `deploy/goeps-portal` (depuis `ee5b26f`) : `df49c86` dossier `goeps-public/` (12 fichiers vérifiés octet par octet après envoi), `a1e1329` déclenchement du build, `4eb8b9d` `wrangler.jsonc`. Worker `goeps` relié au dépôt, branche de production `deploy/goeps-portal`. Anomalies corrigées : premier build lancé sur `main` (échec attendu) ; page 404 vide car Wrangler n’a pas d’option en ligne de commande pour `not_found_handling`, d’où le fichier `wrangler.jsonc`. | Cloudflare, déploiements du Worker |
| 2026-12-08 | G5 | DNS géré par Cloudflare : enregistrement A de l’apex (`81.88.48.71`) supprimé ; domaine personnalisé `go-eps.space` associé au Worker ; `www` passé en Proxied avec une règle de redirection 301 vers `https://go-eps.space/${1}` ; `v2`, `v3`, `endurance`, messagerie et TXT Railway inchangés en « DNS only ». Web Analytics (RUM), activé d’office par Cloudflare, désactivé : son script injecté était bloqué par la CSP et produisait des erreurs dans WebKit. | captures du porteur, en-têtes HTTP |
| 2026-12-08 | G6 | Recette en production réussie : certificat Let’s Encrypt valide jusqu’au 8 mars 2027 ; 9 fichiers publics identiques octet par octet au ZIP ; 404 trilingue ; `/fr` et `/index.html` en 301 ; `wrangler.jsonc` et `_headers` non exposés ; HSTS, CSP, `nosniff` présents ; `www` en 301 avec chemin et paramètres conservés ; v2, v3 et endurance servies par Railway ; recette Playwright réussie sur WebKit, Chromium et Firefox, 0 violation axe. Limite : accès `http://www` non testé (environnement de test limité à HTTPS). | registre rev169 |
