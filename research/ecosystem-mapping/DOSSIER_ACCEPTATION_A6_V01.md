# Dossier d'acceptation interne A6 — V01

29 novembre 2026 — candidat expérimental v0.3.0, SHA `09420373213e10951d2fca6239b480022c0a021c`, PR82 brouillon. **Soumis à la décision explicite du porteur ; ne vaut pas acceptation ou autorisation de publier.**

## 1. Objet et preuves

Le chantier A1–A5 est TECH_VERIFIED dans son périmètre. A6 concerne la recette interne technique et pédagogique de l'application expérimentale, pas la validation empirique confirmatoire de la méthode de recherche. L'étude 3 existante est réutilisée conformément à l'orientation du porteur ; aucun nouveau jugement indépendant n'est revendiqué.

| Domaine | Résultat documenté | Preuve |
|---|---|---|
| Régression finale | 5/5 workflows, 335/335 tests par Python 3.12/3.14, R 29/29 | [Tests](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46245862944), [R](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46245862912) |
| Configuration | 2 sondes, 12/12 parcours, 24 captures, archive vérifiée | [Configuration](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46245857435) |
| Accès et panneau | 72/72 parcours sur deux Python ; abstention et dossiers synthétiques, aucune admission réelle | [Dépendances et accès](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46244345162) |
| Laboratoire apparié | 6 paires/12 sessions, CSV/JSON, isolation et graphique | [Lab](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46240205498) |
| Graphiques complémentaires et PDF Studio | 8/8 graphiques, 8 JSON bruts, 14 PDF, 4 contextes photo, RET-027/028 clos bornés | [Recette](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46245011153) |
| Journal et avis | 16 XLSX, 96 feuilles, restauration et isolation ; avis intersession observés, influence historique bornée mais non anti-Sybil | [Journal](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46240205570) |
| Sécurité | 50/50 dépendances déclarées sans avis connu au dernier audit ; 88 refs/781 commits atteignables, zéro correspondance Gitleaks au scan antérieur ; CI durcie, protections d'import | [Scan](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46240205512), [Tests limites](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46241248557) |

Les exécutions répétées et scénarios différents ne s'additionnent pas en un taux global de validation. Les preuves de recettes antérieures sont reliées à leurs SHA ; le dernier changement porte sur documentation et harnais, pas sur logique applicative.

## 2. Limites acceptables à arbitrer

- Démonstrateur sans authentification : accès expérimental et revue interne désactivés en public ; aucune donnée réelle d'élèves, aucune admission réelle. Activation privée seulement avec accès indépendant et décision spécifique.
- Configuration vérifiée localement en CI, pas sur hébergeur ni appareil physique. Essai de soutenance hors connexion et revue d'hébergement à organiser si nécessaires.
- Pas de certification de sécurité, conformité réglementaire, audit complet d'OS/runtime, charge/concurrence, rétention, accessibilité ou anti-Sybil. Limites détaillées SEC-01 à SEC-12 conservées.
- PDF Studio FR, journal et séries testées dans périmètres définis ; toutes les méthodes/exports et actions manuelles ne sont pas vérifiés en navigateur. Exports Excel/PDF des analyses avancées proposés, non implémentés ; JSON avancé disponible.
- Qualification documentaire, identité et compatibilité réelle, validation des juges et autres jalons scientifiques restent distincts ; pas de promotion de fiche sans preuves.

## 3. Décision demandée

Le porteur peut **accepter la recette A6 du candidat expérimental dans le périmètre documenté, avec les limites ci-dessus**, demander des compléments ou refuser. En cas d'acceptation, consigner la décision et sa portée dans ETAT et le journal ; A7 reste bloquée jusqu'à autorisation distincte de publication et vérifications de droits/licences, version, configuration de déploiement et dossier de diffusion. Ne pas traiter un simple « lance » antérieur comme acceptation.

Références : [PR82](https://github.com/LMSEIF-UH2C/acpa-msmda/pull/82), [matrice de sécurité](MATRICE_SECURITE_A6_CONSOLIDEE_V01.md), [configuration](RECETTE_CONFIGURATION_A6_V01.md), [rapport maître](RAPPORT_SCIENTIFIQUE_EVOLUTIF.md), [registre des anomalies](REGISTRE_ECHECS_ANOMALIES_LIMITES_V01.md).

## Décision du porteur — révision 102
Décision explicite du porteur — 2026-11-29T09:21:29.707Z
> J’accepte officiellement la recette A6 du candidat expérimental ACPA/MSMDA dans le périmètre documenté, avec les limites identifiées. Préparer A7 sans publier.

A6 TECH_VERIFIED (recette technique interne acceptée pour le SHA 09420373213e10951d2fca6239b480022c0a021c et les limites du dossier V01). A7 publication BLOCKED ; sous-tâche A7_PREP réservée sans autorisation de publier. Pas de validation scientifique nouvelle.
