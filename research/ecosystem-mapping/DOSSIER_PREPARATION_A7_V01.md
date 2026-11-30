# A7 — Dossier de préparation de publication v0.3.0 (V01)

**BROUILLON — aucune autorisation de publication.** 29 novembre 2026. A6 acceptée par le porteur dans le périmètre du dossier V01. Candidate acceptée : `09420373213e10951d2fca6239b480022c0a021c` ; main : `b4727bf9f200ee58c7b0920f9f153ef4ae05127d`. PR82 ouverte en brouillon et non fusionnée. Aucun tag, release, dépôt Zenodo ou déploiement créé par cette intervention.

## 1. Inventaire différentiel

[Comparaison main…candidat](https://github.com/LMSEIF-UH2C/acpa-msmda/compare/b4727bf9f200ee58c7b0920f9f153ef4ae05127d...09420373213e10951d2fca6239b480022c0a021c) : 39 commits en avance, 0 en retard, 63 fichiers (données documentaires expérimentales, sources, CI, scripts de tests, documentation). PR déclarée mergeable au contrôle, ce qui ne prouve pas l'approbation des revues, droits ou protections de branche. Aucun fichier d'illustration/font, catalogue historique ou licence modifié dans ce diff. Aucun chemin de fichier candidat correspondant aux motifs ciblés .env, secrets.toml, .sqlite/.db, .pem/.key, votes.jsonl repéré dans l'arbre ; ce n'est pas un nouveau scan exhaustif de secrets. Pas de changement de moteur heuristique de référence au sens de nouvelle validation scientifique.

Deux fichiers de 34 enregistrements documentaires et 34 propositions de qualification, sans qualification indépendante ou admission réelle ; distinguer enregistrements et produits uniques. Catalogue stable 2 466 fiches inchangées. BORIS : test isolé de l'export natif amont, source clonée au SHA 01143a7bd3ba9375cda03539d76d3e56391e8084 en CI dans /tmp, aucune incorporation de son code détectée dans le diff candidat. Pas de revendication d'intégration BORIS distribuée.

## 2. Contrôles de droits et licences

| Ressource | Constat au candidat | Statut/condition |
|---|---|---|
| Code original | LICENSE MIT, NOTICE distingue droits industriels et droit d'auteur | Préserver notices et faire confirmer périmètre des droits à diffuser |
| Images Lab | 14 illustrations, six retouchées pour retirer logos, manifeste et CC BY 4.0 dans la mesure des droits détenus | Aucune nouvelle image dans diff ; outil IA non nommé dans provenance ; vérifier conditions et droits détenus avant diffusion |
| OpenMoji | CC BY-SA 4.0, attribution dans NOTICE | Conserver licence et attribution ; vérifier distribution exacte |
| Polices | IBM-Plex-OFL.txt, OFL.txt, LICENSE-DejaVu.txt présents | Conserver avec les fichiers distribués |
| Catalogue / nouvelles pistes | liens HTTPS et déclarations documentaires ; pas de transfert de droits des éditeurs | Confirmer provenance, droits de redistribution et conditions des sources ; ne pas inclure données brutes privées |
| Dépendances | 50 déclarées épinglées ; audit connu borné | Ne pas confondre audit vulnérabilités et audit licences ; vérifier licences si distribution binaire ou archive dépendances, conserver notices applicables |
| Propriété industrielle | NOTICE mentionne demande OMPIC 74877 du 23/04/2026, ne prouve pas délivrance ; MIT sans concession expresse de brevet | Faire confirmer portée par le porteur ; aucune conclusion juridique |

Sources : [LICENSE](https://github.com/LMSEIF-UH2C/acpa-msmda/blob/09420373213e10951d2fca6239b480022c0a021c/LICENSE), [NOTICE](https://github.com/LMSEIF-UH2C/acpa-msmda/blob/09420373213e10951d2fca6239b480022c0a021c/NOTICE), [licences visuelles](https://github.com/LMSEIF-UH2C/acpa-msmda/blob/09420373213e10951d2fca6239b480022c0a021c/assets/visual-bank/LICENCE-ILLUSTRATIONS.md). Revue documentaire, non certification juridique.

## 3. Notes de version proposées — NON PUBLIÉES

ACPA/MSMDA v0.3.0 — démonstrateur expérimental de recherche (FR/AR/EN). Version candidate qui maintient le parcours stable par défaut et introduit un registre séparé de pistes documentaires, un diagnostic contextuel avec abstention, un solveur de configurations fictives et un panneau interne optionnel de revue contextualisée, désactivé dans le périmètre public. Aucune nouvelle recommandation réelle validée. Les données et scores du catalogue historique restent descriptifs ; ne pas les confondre avec une preuve d'efficacité.

Améliorations techniques : renforcement des imports et de la CI, tests de sécurité bornés, isolation des sessions et photos, fidélité des PDF et JSON contrôlés, préservation des trois effets de l'ANOVA mixte et amélioration de l'unité du graphique. Vérifications : 335 tests distincts réussis sous Python 3.12 et 3.14 (670 exécutions), 29/29 comparaisons R, 14/14 PDF et 8/8 parcours graphiques du scénario ciblé, 12/12 parcours de configuration finale. Les preuves se rapportent à leurs SHA respectifs et aux fixtures synthétiques décrites dans le dossier A6. Pas de certification de sécurité, de conformité institutionnelle ou d'efficacité pédagogique. Le prototype doctoral et ses résultats empiriques ne sont pas attribués à cette implémentation.

Les résultats avancés sont disponibles en JSON ; exports Excel/PDF avancés proposés pour une évolution distincte, non annoncés comme fonctionnalités livrées.

## 4. Métadonnées et archivage — plan, pas d'édition du candidat accepté

- `src/acpa_msmda/__init__.py` = 0.2.0 ; `CITATION.cff` version 0.2.0, DOI 10.5281/zenodo.24544420 et date 2026-11-25 ; README et CHANGELOG décrivent v0.2.0. Préparer un commit de version après arbitrage (v0.3.0 cible expérimentale ; éventuelle prérelease à décider), vérifier que la version machine, le texte, les métadonnées et les fichiers concordent, puis retester le SHA final.
- Conserver le titre logiciel, ordre et graphie des auteurs et affiliations déjà enregistrés, sauf instruction contraire ; vérifier au moment de publication. Date de diffusion réelle seulement, DOI spécifique à v0.3.0 seulement après attribution. Ne pas réutiliser le DOI v0.2.0 ou v0.1.1.
- Préparer CFF et notes de version sans DOI/date de publication inventés. Ajouter un statut scientifique propre v0.3.0, conserver documents historiques intacts. L'intégration GitHub–Zenodo et le lien de version/concept restent à vérifier ; une release peut déclencher automatiquement un archivage si intégration active. Aucune activation ou dépôt externe maintenant.

## 5. Checklist de passage A7 (garde de publication)

| Condition | État |
|---|---|
| Acceptation A6, limites documentées | Acquise rev102 pour le SHA accepté |
| Dossier de préparation | Produit rev103 |
| Autorisation explicite distincte de publication | NON ACCORDÉE — blocage |
| Vérification des droits et périmètre à distribuer | À confirmer, revue documentaire différentielle seule |
| Vérification de l'existence du tag/release cible | À faire ; endpoint tags refusé par le connecteur |
| Métadonnées v0.3.0, notes, statut scientifique, manifeste SHA | À finaliser sur nouveau commit si autorisé ; DOI non attribué |
| Relecture PR, protection de branche, CI et test post-fusion sur SHA final | À vérifier après décision, aucune fusion maintenant |
| Hébergement | Configuration effective et révision déployée à vérifier après autorisation ; tests locaux ne suffisent pas |
| Données et accès | Public OFF pour les deux flags ; aucun dossier de revue réel, ni données d'élèves ; authentification indépendante si usage interne réel |
| Archivage | Vérifier déclencheurs GitHub/Zenodo, archives et empreintes ; aucune diffusion avant décision |
| Recette physique et fonctionnement réellement hors Internet | Non éprouvés pour le candidat ; arbitrage des conditions de démonstration, pas de revendication |
| Jalons de recherche confirmatoire | Inchangés, aucun passage automatique |

## 6. Ordre des opérations après autorisation explicite (non exécuté)

1. Confirmer périmètre/nom de version, droits et métadonnées, intégration d'archivage et absence de collision de tag. Préparer révision documentaire sur branche dédiée, auditer diff contre SHA accepté et exécuter contrôles applicables ; tout changement de comportement nécessite nouvelle recette.
2. Présenter le SHA final et les preuves, vérifier les revues et droits de fusion. Ne pas fusionner si une condition manque. Prévenir qu'une fusion main peut déclencher un redéploiement automatique : vérifier ce mécanisme **avant** fusion.
3. Seulement si toutes conditions et approbations sont réunies, fusionner sans réécrire l'historique, vérifier CI du commit résultant et config effective du service autorisé. Si publication prévue, tag/release/archivage du SHA exact et DOI propre.
4. Retour arrière : conserver la référence stable b4727bf9f200ee58c7b0920f9f153ef4ae05127d et l'ancienne version publiée, exports/sauvegardes nécessaires sans données personnelles ; si échec, interrompre diffusion, revenir au déploiement stable via mécanisme autorisé et revert audité plutôt que force-push ; ne pas déplacer silencieusement un tag/DOI déjà publié. Documenter incident et nouvelle recette.

A7 reste BLOCKED. Dossier produit dans la branche de recherche uniquement.

## Addendum — coexistence des deux versions (rev105)
Révision 105 : plan final de coexistence à deux versions créé (F1–F8). Orientation exprimée par le porteur le 29/11 : v0.2.0 relativement à étude 5 et v0.3.0 relativement à étude 6 ; correspondance documentaire exacte au manuscrit à vérifier, aucune transposition de résultats empiriques. Proposition d'instances séparées, stable préservée et candidat local/privé autorisé ; configuration publique OFF inchangée, aucun nouveau droit d'accès. F4 exports avancés optionnel, à arbitrer et à recetter si implémenté. A7_DUAL_PLAN TECH_VERIFIED pour livrable documentaire uniquement, A6 acceptée au SHA existant, A7 publication BLOCKED. Aucune modification applicative, publication, accès public supplémentaire ni modification des jalons scientifiques. Prochaine étape F1/F2 : vérifier références et établir matrice manuscrit/versions.
Le plan détaillé complète le dossier V01 et remplace l'hypothèse d'un simple remplacement du service stable. Aucune autorisation de publication.


## Addendum rev152 — référence de préparation actualisée, sans autorisation
A6 et PR82 restent historiques ; la référence v3 à considérer pour une préparation de publication séparée est désormais 51781611b0bb3524daba432bde63c7e544575c76, PR84 fusionnée vers deploy/v030-preview et non vers main. [Bilan final](BILAN_FINAL_APPLICATIF_V3_V01.md), recette avant/après https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46338284141 / https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46338612294. Réception générale déclarée par porteur le 30/11, réserves de visibilité et SHA servi non levées. Le plan ancien de fusion main ne doit pas être exécuté tel quel : conserver v2 et choisir un parcours de version/archivage séparé sous autorisation explicite. Métadonnées, licences, droits, existence du tag, archive historique et déclencheurs Zenodo à contrôler. Aucune édition des fichiers de version, aucun tag/DOI, aucune publication ni changement de droits.


## Rev154 — préparation A7 documentée (30/11/2026)
Base PR84 51781611b0bb3524daba432bde63c7e544575c76 vérifiée ; A6 ancêtre (20 commits, 16 fichiers, aucun changement assets/data, licences et requirements identiques). Tag/release v0.2.0 retrouvés (f489c91c, 458703284); tag/release v0.3.0 404. CFF et version interne encore 0.2.0, .zenodo.json absente. DOI historique déclaré dans GitHub mais archive/intégration Zenodo non vérifiées ; accès DOI/API Zenodo/API DataCite indisponible. Sept brouillons et manifeste enregistrés au SHA 5e2e374a1e33362a032c8e51064e3f869734e213, [dossier A7 V02](publication-v030/DOSSIER_A7_FINAL_V02.md). Contrôle textuel réussi, schéma CFF et recette nouveau SHA non exécutés. Auteur(s), ordre et affiliations repris du CFF historique, aucun DOI/date v3 inventé. Première écriture interrompue par RemoteProtocolError, ref restée rev153, reprise réussie en lot séparé. A7_FINAL_PREPARATION TECH_VERIFIED pour le dossier seulement ; A7/F8 BLOCKED, main/deploy inchangés, aucune release/tag/DOI ni autorisation de publication, verrou libéré.
