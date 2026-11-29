# Plan d'action final — coexistence ACPA/MSMDA v0.2.0 et v0.3.0

29 novembre 2026 — orientation du porteur : « Mon idée rest de pouvoir utiliser les deux version la première relativement à mon étude 5 de la thèse et la deuxième pour l’étude e6 ! » Plan proposé en réponse. A6 acceptée rev102 ; A7 préparation documentaire rev103 ; publication non autorisée. Ce document ne modifie aucun jalon scientifique ni condition de publication.

## Objectif

Conserver v0.2.0 (approche ciblée, prolongement opérationnel de l'étude 5) et v0.3.0 (approche écosystémique, prolongement opérationnel de l'étude 6) comme deux modalités accessibles et reproductibles. Vérifier cette correspondance précisément au manuscrit et aux protocoles avant toute affirmation publique. Les versions logicielles actuelles ne sont pas assimilées aux interventions évaluées antérieurement. Aucun résultat empirique n'est transféré à une version sans preuve.

## Architecture recommandée, à vérifier et arbitrer

- Maintien du service stable existant sur référence v0.2.0, DOI historique 10.5281/zenodo.24544420 et main stable b4727bf9f200ee58c7b0920f9f153ef4ae05127d ; vérifier référence effective, ne pas toucher à ce service.
- Deuxième instance isolée et épinglée à une référence dédiée pour v0.3.0, candidat A6 09420373213e10951d2fca6239b480022c0a021c ; conserver le parcours stable interne et le parcours écosystémique optionnel. Pour la soutenance, lancer localement ou dans un environnement privé autorisé. La configuration publique OFF du dossier A6 demeure ; ne pas exposer l'option expérimentale en public sans recette et approbation spécifiques. Panneau interne de revue réel OFF ; aucune admission réelle, aucune donnée personnelle.
- Démonstration écosystémique avec fixtures, registre et diagnostic séparés, abstention et simulation fictive ; pas de combinaison réelle validée revendiquée. Un point d'entrée commun ou des liens vers deux instances peuvent être proposés après contrôle ; une seule interface à choix ne remplace pas la conservation des deux versions.
- Pas de partage des données de sessions, stockage d'avis ou exports entre instances sans conception/test ; versions, paramètres et fichiers de reproductibilité identifiés. Solution locale de secours : serveur local, dépendances préinstallées et données fictives, test réel sans Internet à faire.

## Étapes et critères de passage

| ID | Action | Livrable et preuve | État |
|---|---|---|---|
| F1 | Préserver v0.2.0 | SHA/tag/DOI, manifeste, vérification non mutante du service et de sa référence, archive reproductible | Référence et DOI connus ; service effectif non vérifié |
| F2 | Correspondance études 5/6 | Matrice manuscrit/protocole/intervention/composante/version/limites ; renvois exacts aux pages et preuves | À faire, orientation proposée |
| F3 | Préparer coexistence | Plan de deux instances indépendantes (stable et candidate privée/locale), démarrage isolé, contrôle versions, données et options | À faire ; aucune publication |
| F4 | Exports avancés | XLSX des tableaux, PDF des résultats et graphiques, JSON conservé ; tester fidélité, unités et langues | Proposition optionnelle ; arbitrer avant ou après release. Si implémenté avant, nouveau candidat et recette ciblée puis non-régression ; conserver A6 déjà acceptée sur son SHA |
| F5 | Dossier v0.3.0 final | Métadonnées cohérentes, CFF/version/README/changelog, statut scientifique distinct, droits et licences, empreintes, notes de version, nom/tag disponible, DOI propre seulement après attribution | Dossier V01 préparé ; compléments à faire |
| F6 | Recette comparative | Mêmes contextes fictifs ; vérification sélection ciblée vs configuration fictive et abstention, reproduction des résultats, absence d'interférence, tests post-changement | À faire ; aucune réévaluation empirique revendiquée |
| F7 | Soutenance | Deux parcours démontrables, fiches de scénario, preuves, sauvegarde locale, essai physique/hors Internet sur poste de soutenance | À faire ; aucun essai réel présumé |
| F8 | Autorisation, diffusion et archivage | Décision explicite et conditions A7 remplies ; v0.2.0 préservée ; v0.3.0 tag/release et DOI spécifique, service séparé autorisé et vérifié, manifeste, documentation et retour arrière | BLOCKED, non autorisé |

F1–F7 préparatoires dans les limites des autorisations ; tout changement de code à valider avant exécution, pas de déploiement public ni fusion main. F4 est indépendant du cœur de A7 : le porteur peut choisir de livrer ces exports dans un jalon ultérieur, sans retarder l'accès aux deux versions. F6 cible les scénarios logiciels et la reproductibilité, pas une comparaison d'efficacité pédagogique. Ne pas rouvrir automatiquement les jalons A1–A6 validés au SHA accepté.

## Priorité immédiate

F1 puis F2 : inventaire des deux références et matrice d'ancrage aux études 5 et 6 à partir du manuscrit final, sans modifier le logiciel ; ensuite F3, F5 et F6/F7. Décider séparément F4. Les autorisations de droits et de publication sont des conditions distinctes. Toute publication peut déclencher un archivage automatique : vérifier intégrations avant action.

Sources : [v0.2.0](https://doi.org/10.5281/zenodo.24544420), [PR82](https://github.com/LMSEIF-UH2C/acpa-msmda/pull/82), [acceptation A6](DOSSIER_ACCEPTATION_A6_V01.md), [préparation A7](DOSSIER_PREPARATION_A7_V01.md), [configuration](RECETTE_CONFIGURATION_A6_V01.md).

## Avancement rev107
Rev107 F1/F2 partiels : trois SHA résolus par GitHub, tag v0.2.0 f489c91c distinct de main b4727bf9 (7 commits, cinq fichiers), candidat A6 09420373 inchangé. DOI v0.2.0 indiqué CFF main, accès direct DOI et release non abouti ; archive et service effectif non vérifiés. V191 finale introuvable dans recherches ; V156 du 23/10 retrouvée et passages E5/E6 lus, matrice provisoire de 10 correspondances, limites explicites (ALT-PE automatisé non attesté, pas de reproduction des essais par grappes, aucune configuration réelle admise). Les deux essais sont distincts, aucune comparaison directe E5/E6 ni effet propre des composantes. F1_F2 READY pour compléter preuves manquantes ; dossier préservé, A6 TECH_VERIFIED et A7 BLOCKED inchangés. Pas de modification application, publication ou transfert manuscrit. Verrou libéré.
[Inventaire F1](INVENTAIRE_PRESERVATION_VERSIONS_F1_V01.md) · [Matrice F2](MATRICE_ANCRAGE_ETUDES_5_6_V01.md).

## Révision 109
Rev109 : V191 finale retrouvée et passages E5/E6 lus, pagination imprimée 160–166,171–176,194,197 ; matrice F2 réconciliée (limite E6 non-ajustement intraclasse). F1 DOI/Zenodo inaccessible à nouveau ; référence hébergée et concordance archive non attestées, conserver trois SHA, F1 partielle. F3 scripts et workflow sur branche recherche seulement, deux clones détachés et venv distincts, ports loopback, stable OFF, candidat ON local uniquement, revue interne OFF, registre/avis isolés, 12 parcours prévus. Aucun résultat anticipé ni publication. Verrou conservé.

## Clarification contraignante rev111
Les deux plateformes conservent tous leurs acquis respectifs ; les correspondances E5/E6 sont des orientations dominantes, non des spécifications de réduction. Voir RAPPORT_SCIENTIFIQUE_EVOLUTIF.md, arbitrage rev111. F3 TECH_VERIFIED borné, F1 partielle, F2 ancrage documentaire vérifié. F4 reste proposition, pas acquis. F6 contrôle les acquis propres à chaque version, pas une mise à niveau forcée. A7/F8 BLOCKED.

## Rev113
Rev113 : contrôle structurel sur arbres Git non tronqués, 9/9 pages,41→48 sources,47→53 fichiers tests,10→12 data,43→43 assets,7→20 scripts, zéro suppression dans ces six familles ; assets/data communs SHA blob identiques. F6 nouveau harnais six contextes historiques et trois scénarios fictifs, suites unitaires des deux SHA et mêmes 17 parcours AppTest, workflow sur branche recherche uniquement. F7 fiche de démonstration et secours créée, essai physique/hors Internet non réalisé. Nouvelle tentative DOI et API Zenodo échouée, concordance archive/hébergeur toujours non attestée. A6 et F3 acquis, aucune modification applicative ni publication. Aucun succès F6 présumé ; verrou conservé.

## Révision 122 — recentrage du porteur
Rev122 : recentrage explicite du porteur : deux plateformes fonctionnelles en ligne prioritaires aujourd'hui ; soutenance hors périmètre, hors ligne optionnel, Zenodo/reporting secondaires. Mise en ligne contrôlée de la v0.3.0 pour recette par le porteur distincte de publication scientifique (A7/F8 restent bloqués pour release/tag/DOI/publication générale). Branche deploy/v030-preview créée à partir du candidat A6 09420373213e10951d2fca6239b480022c0a021c ; SHA c22b68d546d6b27fdc97d06d21d6f2bbe21dc943 ; app_preview.py lance app.py inchangé, registre temporaire construit depuis snapshots versionnés, assertion 34 pistes et 0 nouvelle recommandation, activation par secret ACPA_HOSTED_PREVIEW=1 uniquement après contrôle d'accès indépendant ; panneau interne forcé OFF, flag opérateur non authentifiant. Aucun changement main ni branche candidate, aucune mise en ligne effectuée. Recette locale de l'entrée dédiée en cours, run 46262196727, deux modes et trois langues, aucune réussite présumée. Streamlit : nouveau service séparé, Python 3.12, entrypoint app_preview.py, sous-domaine proposé acpa-msmda-v3 non réservé ; accès administratif absent dans outils, nécessité action opérateur sur share.streamlit.io. Déployer OFF après recette, configurer visibilité privée, puis activer le flag ; aucun accès public expérimental sans décision dédiée. URL stable documentée mais inaccessible à l'outil web, pas de confirmation disponibilité en ligne ; URL v3 non attribuée. F1/F7 physique ne conditionnent plus préparation du test en ligne ; limites restent documentées. Après preuve CI, demander uniquement action hébergeur nécessaire, puis vérifier les deux services. Verrou conservé jusqu'à lecture des résultats.
