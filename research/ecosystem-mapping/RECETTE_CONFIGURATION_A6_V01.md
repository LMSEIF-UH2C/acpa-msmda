# Recette de configuration finale A6 — fiche de pré-acceptation V01

Candidat testé : `c16f0f48b5ae777085e0406144c6971615b15fcc`, PR82 brouillon ; main inchangé. Date : 29/11/2026. Cette fiche ne constitue ni approbation du porteur, ni déploiement, ni audit réglementaire.

## Configuration lue au candidat

| Contrôle | Constat source | Condition de passage |
|---|---|---|
| CORS/XSRF | true/true dans .streamlit/config.toml | Confirmer valeurs effectives au lancement local final, puis hébergeur seulement si autorisé. |
| Taille upload | 10 Mo global, gardes spécifiques 4 MB CSV/XLSX longitudinal et 5 MiB photo | Tests bornés réussis, pas de garantie disponibilité concurrente. |
| Télémétrie Streamlit | gatherUsageStats=false dans le fichier | Ne pas assimiler à absence de logs hébergeur. |
| Route expérimentale | Présente uniquement lorsque ACPA_EXPERIMENTAL_ECOSYSTEM=1 | Démonstration publique par défaut 0 ou absent. Parcours documentaire en opt-in seulement dans environnement explicitement autorisé. |
| Revue interne | ACPA_EXPERIMENTAL_INTERNAL_REVIEW=1 nécessaire, configuration et empreinte externes | 0 ou absent en public, aucun fichier/pin de revue réelle en public. Pour usage interne réel, authentification et autorisations nécessaires ; flag/pin ne les remplacent pas. |
| Stockage | Sessions serveur, avis JSONL distincts, téléchargements locaux | Pas de données d'élèves, photos sans personnes identifiables, pas de promesse de rétention/effacement absolu. |
| Publication | PR82 draft, main inchangé | Aucun merge, tag ou déploiement sans décision explicite du porteur. |

## Dernières preuves fonctionnelles

5/5 workflows au candidat, 14 PDF/8 JSON vérifiés localement (archive 15303234756, SHA/CRC), 8/8 graphiques. RET-027 et RET-028 clos au périmètre testé. Voir audit A6 et registre. Les contrôles antérieurs (335 tests par Python, R 29/29, 72 parcours accès/panneau, audit 50/50) ne sont pas des mesures indépendantes à additionner aux répétitions.

## Avant acceptation A6

- Revue du lancement local avec variables publiques explicitement désactivées, vérification des valeurs effectives Streamlit et de l'absence de route/panneau interne ; essai hors ligne de l'ordinateur si requis (serveur local nécessaire).
- Harmoniser documentation de confidentialité et sécurité : stockage d'avis distinct des sessions, absence d'authentification, limites de rétention, dictée potentiellement distante, périmètre des tests et du registre expérimental. Ne pas promettre d'anonymat absolu.
- Définir le périmètre de recette acceptable : laboratoire avancé JSON disponible, PDF Studio FR vérifié, autres familles graphiques et formats non tous vérifiés en navigateur, appareils physiques non testés, conformité et hébergement non certifiés. Exports statistiques avancés XLSX/PDF proposés au plan, non implémentés.
- Soumettre au porteur les limites, le périmètre public de démonstration sans données réelles et le dossier de recette. A6 exige une acceptation explicite. A7 exige en outre approbation de publication, vérification des droits et licences, paramètres de déploiement effectifs et dossier versionné. Aucun passage automatique aux jalons scientifiques confirmatoires.

Sources : [candidat](https://github.com/LMSEIF-UH2C/acpa-msmda/commit/c16f0f48b5ae777085e0406144c6971615b15fcc), [PR82](https://github.com/LMSEIF-UH2C/acpa-msmda/pull/82), [recette](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46245011153), [configuration Streamlit](https://docs.streamlit.io/develop/api-reference/configuration/config.toml), [OWASP ASVS](https://owasp.org/projects/ASVS).

## Mise à jour révision 100
A6 — révision 100, intervention INT-APP-A6-0025, réservation rev99 977b2fa0f9059893f7e15c98a04de5119baa00cb. Commit expérimental 09420373213e10951d2fca6239b480022c0a021c : trois documents DEPLOYMENT.md, SECURITY.md, docs/privacy-deployment.md harmonisés pour candidat v0.3.0 non publié : flags public désactivés, contrôle d'accès indépendant en interne, distinction session et avis JSONL, limites de confidentialité et dictée distante, CI bornées et approbation explicite avant publication. Aucun changement de logique applicative, moteur, catalogue, dépendances déclarées, main ni paramètres hébergement. Nouveau script scripts/check_a6_final_config.py et workflow .github/workflows/experimental-final-config.yml : lecture via API config Streamlit dans processus de sonde distinct avec même environnement local (CORS true, XSRF true, maxUploadSize 10, gatherUsageStats false), flags absents puis 0 et absence de config interne ; deux serveurs localhost sur ports 8501/8502, Chromium/WebKit × FR/EN/AR × deux modes, 12 parcours, navigation racine et requête directe de route expérimentale, absence bouton/titre/panneau, 24 captures attendues ; aucun secret collecté (options allowlistées), aucune requête volontaire à service public, aucune donnée personnelle. Options de liaison/ports passées explicitement au lancement, la sonde séparée ne prouve pas configuration effective de l'hébergeur. Playwright installé uniquement en environnement CI, pas dans requirements. 5 workflows non terminaux au dernier contrôle : 46245862912, 46245862942, 46245862929, 46245862944, 46245857435. Aucun résultat présumé ; A6 IN_PROGRESS, A7 BLOCKED, verrou conservé. Prochain jalon : vérification des 5 workflows terminaux et archive de preuves, revue des limites restantes, dossier d'acceptation explicite du porteur. Pas de publication automatique, pas de test physique ni preuve hors Internet complet.
