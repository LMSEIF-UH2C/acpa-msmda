# Sécurité de la démonstration ACPA/MSMDA

État documentaire : 29 novembre 2026, candidat expérimental v0.3.0 (non publié). Les résultats de recette s'appliquent uniquement aux scénarios et SHA vérifiés.

## Périmètre et modèle de menace

L'application publique est un démonstrateur de recherche **sans authentification**. Tout visiteur peut décrire un contexte d'enseignement, consulter le répertoire, préparer des séances et charger certains fichiers. Elle n'est **pas** autorisée pour les données d'élèves (noms, codes Massar, dates de naissance), les dossiers médicaux, les identifiants ou les informations confidentielles. Une publication sur Streamlit Community Cloud n'est pas une certification de sécurité.

## Mesures en place

**Données et stockage**
- Aucun compte, secret ni jeton d'API n'est requis pour la démonstration stable. Les parcours expérimentaux sont opt-in côté serveur ; le registre séparé est en lecture seule pour la consultation. La revue interne doit rester désactivée publiquement et nécessite un contrôle d'accès indépendant.
- Les données saisies restent dans la session Streamlit du serveur, de façon temporaire ; pas de sauvegarde applicative persistante volontaire de ces données. Les avis communautaires constituent un stockage distinct sur fichier JSONL (fiche, choix/variation, date), dont la persistance dépend de l'hébergement. L'absence d'identifiant dans ce fichier ne garantit pas un anonymat absolu. L'enseignant conserve ses données en téléchargeant des classeurs Excel.
- Le répertoire de 2 466 applications réelles (`data/real_tools_catalog.json`) est lu localement ; l'interface n'accepte aucun chemin de fichier fourni par l'utilisateur.
- Les interfaces invitent à utiliser des codes de groupe non nominatifs et à ne saisir ni nom ni identifiant d'élève.

**Fichiers chargés (5 champs)**

| Champ | Formats | Contrôles |
|---|---|---|
| Reprise des évaluations formatives | XLSX | 10 Mo au plus ; feuilles et colonnes attendues seulement ; refus des formules, macros, liens externes, cellules d'erreur, de date ou booléennes ; limite d'expansion de l'archive et de nombre de lignes |
| Restauration du cahier journalier | XLSX | mêmes contrôles |
| Restauration des projets de cycle | XLSX | mêmes contrôles |
| Import d'une étude dans le Laboratoire | CSV ou XLSX | 4 Mo et 30 000 lignes au plus ; classeur limité à une seule feuille, refus des cellules contenant une formule, limite d'expansion de l'archive ; mêmes colonnes et contrôles que le CSV |
| Photo d'une situation (Studio) | JPEG ou PNG | 5 Mo au plus ; image décodée, réduite à 1 600 px au plus puis réencodée en JPEG dans une image neuve, ce qui retire ses métadonnées (dont la géolocalisation) ; refus des images au nombre de pixels excessif |

La taille maximale de chargement est fixée à 10 Mo dans `.streamlit/config.toml`.

**Exports**
- Les textes commençant par `=`, `+`, `-` ou `@` sont écrits dans les classeurs comme du texte, jamais comme des formules.
- Les exports JSON et CSV sont réservés aux usages scientifiques avancés du Laboratoire.

**Interface et configuration**
- Le HTML injecté se limite à des feuilles de style statiques et à des libellés traduits ; aucun contenu saisi par l'utilisateur n'est rendu en HTML.
- La dictée utilise le navigateur, qui peut recourir à un service distant de reconnaissance ; l'application reçoit le texte transféré dans le champ. Ne pas dicter de données personnelles.
- Protection XSRF et CORS activées ; collecte de statistiques d'usage Streamlit désactivée.
- Les dépendances déclarées sont épinglées dans `requirements.txt`. Les CI de recette vérifient Python 3.12/3.14 ; les actions utilisées sont figées à des SHA, avec permissions explicites en lecture seule et checkout sans persistance d'identifiants. L'audit des dépendances est borné aux paquets et avis connus à la date du scan.

## Risques résiduels

- Les textes saisis, la voix traitée par le service de reconnaissance du navigateur et les métadonnées réseau transitent par l'hébergeur ou le fournisseur du navigateur. Ne jamais promettre une confidentialité absolue.
- Sans authentification ni quota en amont, une application publique peut subir des abus ou une saturation.
- Les dépendances épinglées doivent être mises à jour et contrôlées régulièrement contre les vulnérabilités connues.
- Des contrôles locaux bornés ont été réalisés (imports, isolation, restauration, exports, intégrité statistique, secrets et dépendances) ; aucun audit de pénétration public, revue complète d'infrastructure, test de charge ou audit d'accessibilité exhaustif n'a été réalisé.
- Les notes et indices du répertoire sont heuristiques et majoritairement estimés ; ils ne sont pas validés pour une décision pédagogique réelle (voir `docs/statut-scientifique-v0.2.0.md`).
- Un classeur restauré n'est pas authentifié : il peut avoir été modifié hors de l'application dans les limites des contrôles ci-dessus.

## Contrôles avant mise en ligne

1. Vérifier que les deux accès expérimentaux et internes sont désactivés en public, qu'aucun dossier de revue réelle n'est configuré, que seule la branche `main` approuvée est déployée et que la révision déployée correspond au commit publié.
2. Vérifier qu'aucun secret ni fichier de données réelles n'est ajouté au dépôt.
3. Activer les protections de branche, la revue de PR et les alertes Dependabot selon les droits disponibles.
4. Examiner les politiques et journaux de l'hébergeur ; limiter l'accès si des utilisateurs pilotes sont impliqués.
5. Tester FR, AR, EN, saisie vide, limites de longueur, sauvegarde et restauration Excel, exports PDF et affichage mobile.
6. Pour une version avec données personnelles : authentification, autorisations, chiffrement, rétention, sauvegardes, politique de confidentialité et revue juridique préalables (loi 09-08 au Maroc).

## Signalement

Signaler les vulnérabilités en privé aux mainteneurs du dépôt. Ne pas publier d'exploit ou de données sensibles dans les issues publiques.

Sources :
- https://docs.streamlit.io/develop/concepts/configuration/https-support
- https://docs.streamlit.io/develop/api-reference/configuration/config.toml
- https://docs.github.com/en/code-security
