# Synthèse de réception finale — V01 (rev120)

Périmètre : deux plateformes locales distinctes, préparation de soutenance, non autorisation de diffusion expérimentale. Ce document ne remplace pas le rapport scientifique maître ni les preuves détaillées.

| Jalon | Statut | Preuve |
|---|---|---|
| A1–A6 | TECH_VERIFIED, A6 acceptée dans périmètre expérimental | [Dossier A6](DOSSIER_ACCEPTATION_A6_V01.md) |
| F1 références Git | Vérifiées | [Inventaire](INVENTAIRE_PRESERVATION_VERSIONS_F1_V01.md) |
| F1 Zenodo/hébergement | WAIT_HUMAN | Archive et SHA servi non établis |
| F2 | Ancrage documentaire acquis | [Matrice](MATRICE_ANCRAGE_ETUDES_5_6_V01.md) |
| F3 | TECH_VERIFIED (12/12 parcours ciblés) | [Run](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46251538375) |
| F6 | TECH_VERIFIED (265+335 tests, 34/34 AppTest, 6 contextes identiques, 3 scénarios fictifs) | [Run](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46253226446) |
| F7 kit | TECH_VERIFIED (3 OS, 6 démarrages) | [Run](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46255576602) et [guide](f7/README.md) |
| F7 poste physique | WAIT_HUMAN | [Fiche](PREPARATION_F7_SOUTENANCE_V01.md) |
| A7/F8 | BLOCKED | Autorisation distincte, conditions applicables et preuves requises |

## Réception pratique à réaliser
1. Préparer sur ordinateur cible via le guide F7 ; déconnecter réellement Internet ; lancer les deux instances, tester navigation, ressources, scénario, laboratoire et exports fictifs, abstention candidat, redémarrage. Consigner PASS/FAIL/NON TESTÉ et preuves. Secours local avec captures et exports fictifs.
2. Pour F1, récupérer la fiche Zenodo 24544420 et le fichier archivé avec taille/empreinte déclarée ; vérifier empreinte de l'archive, comparer l'arbre extrait au tag GitHub historique, documenter tout écart. Pour Streamlit, obtenir la configuration dépôt/branche/entrée et une preuve du commit effectivement servi ; la branche seule n'atteste pas le SHA. Ne transmettre aucun secret, identifiant ou donnée d'élève.
3. Conserver distincts tag historique, main maintenue et candidat. Aucune mise en production, fusion, tag, publication ou promotion du candidat sans autorisation explicite distincte et conditions applicables. Les validations techniques n'établissent pas l'efficacité pédagogique ou une qualification confirmatoire des technologies.

Les résultats négatifs, limites et décisions sont conservés dans le rapport maître et le journal. Pas de relance répétitive de F1 sans nouvel élément accessible.


## Réception complémentaire du 29/11/2026
La recette ON/OFF du run 46271252145 a réussi. Le SHA 34fa55704e3da3a232e2a38833c925da1ed4baa1 est promu vers deploy/v030-preview. Je conserve la v2 et retiens une clôture sans nouvelles fonctionnalités. Les essais physiques, la synchronisation distante et les preuves F1 restent ouverts.


## Consolidation v3 — rev137, 29/11/2026
Le candidat précédent f47cd1239f27353b5ab71d81adb0d46b058b19c8 a obtenu 345 tests par mode ON/OFF et recette navigateur terminale success ([run 46307351965](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46307351965)). Le run push était absent de la consultation limitée aux PR. Le candidat corrigé 47d5999c599988c7502066433c123d17114b0b10 introduit une recherche documentaire bornée, une qualification par rôle, des alternatives et un contrôle prudent des contraintes connues ; aucune couverture pédagogique validée, aucune tarification de séance ni compatibilité non documentée ne sont affirmées. [Recette spécifique](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46319128935) en cours, pas de succès anticipé. Déploiement maintenu au SHA 34fa55704e3da3a232e2a38833c925da1ed4baa1 jusqu'à validation. La v2 et le candidat accepté A6 restent distincts. Les résultats E5/E6 ne sont pas transférés au nouveau logiciel. A7/F8 et conditions confirmatoires inchangés.


## Rev139 — clôture technique bornée et promotion v3 (29/11/2026)
PR83 fusionnée par fast-forward CAS non forcé, de 34fa55704e3da3a232e2a38833c925da1ed4baa1 vers 58fa46f9b5c0d481bf836560c8df729b67c24b6d, compare identical après transfert. PR82 déjà ancêtre de deploy, reste brouillon vers main ; PR81 recherche séparée. Main b4727bf9f200ee58c7b0920f9f153ef4ae05127d et candidat A6 09420373213e10951d2fca6239b480022c0a021c vérifiés inchangés. Aucun tag/release/Zenodo, visibilité ou publication scientifique modifiés.

Recette exacte du SHA : [ON/OFF](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46319493072) success, 350 tests par mode (700 exécutions, 350 distincts), parcours navigateur locaux FR/AR/EN par mode, jobs 141524059680 ON et 141524059424 OFF ; [Web](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46319499323) et [R](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46319499327) success. Artefacts ON 15333117705 sha256:a8328844b3b6c836970e34fc051a371780fee89e87a34ac00b3e1f61a9a976de ; OFF 15333442499 sha256:a09b77cea54afc3e7d052eb03c68370564019c1399630e44a4358c4e4f0a3dab ; métadonnées vérifiées, ZIP non relus indépendamment. Contrôle redondant sur branche deploy [46319759456](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46319759456) : in_progress au relevé, même SHA ; il ne constitue pas une attestation Streamlit distante.

Sorties réelles de COMPOSITION_REAL FR/EN, 0 DH, 30 appareils, Internet autorisé, aucun APS ni plateforme imposés : iOS Alpha Progression Musculation (F03/F10, indices lexicaux), Interval Timer X Workout Timer (F05/F06, indices lexicaux), CoachNow (F04, usage associé documentaire). F01/F02 sans piste dans la composition principale ; alternative Android Teachers Desktop grade book + Just Another Workout Timer + Football Tactic Board, F01/F06 manquants. AR : Android Teachers Desktop grade book + wger Workout Manager + Football Tactic Board, F01/F06 manquants, alternatives iOS. Les trois besoins obligatoires ont des indices, non une couverture validée. Tests à un appareil iOS et Android, en ligne et sans Internet : groupes par famille, usage hors connexion annoncé pour toutes pistes retenues en mode hors ligne ; aucune garantie de coût, de fonctionnement hors ligne réel, de capacité simultanée, de conformité ou de pertinence EPS. Budget 50 DH : pistes, coût réel inconnu ; zéro appareil : aucune piste, les trois besoins obligatoires sans solution. Le classement lexical de fitness/gradebook et l'ancien catalogue restent des limites de pertinence ; aucun téléchargement ou collecte nouvelle, les anciennes fiches Aptoide sont des pointeurs historiques, non une nouvelle autorisation de source. La recette de saisie libre FR complète, propositions EN/AR et affichages trilingues ne valent pas preuve de dictée physique ou d'un parcours EN/AR distant de bout en bout.

Retour arrière : conserver référence 34fa55704e3da3a232e2a38833c925da1ed4baa1, ne pas écraser historique ni main ; si anomalie, préparer réversion/restauration autorisée, tester et appliquer contrôle CAS. L'instance v3 doit encore être actualisée et vérifiée par l'opérateur; les tentatives d'accès direct aux deux URL ont échoué dans l'environnement (DisabledError), pas de conclusion sur disponibilité réelle. F1 et F7_PHYSICAL WAIT_HUMAN, ONLINE_V3_HOST WAIT_HUMAN ; A7/F8 BLOCKED, validation scientifique confirmatoire inchangée. Audit rédactionnel ciblé des six documents prioritaires, pas exhaustif de tout le dépôt. Verrou INT-APP-V3-CLOSURE-0003 libéré par même acteur logique ChatGPT après recette candidate terminale et promotion vérifiée ; le rerun applicatif redondant ne constitue pas un travail scientifique concurrent. Aucune tâche de recherche laissée active par cette intervention.



## Rev142 — preuve post-fusion et réception pratique
Recette post-promotion terminale success (350/350 ON et OFF, même SHA 58fa46f9b5c0d481bf836560c8df729b67c24b6d, total pré/post 1400 exécutions). Traces d'exceptions du laboratoire injectées dans tests/test_lab_results.py et tests/test_lab_runtime.py ; aucune panne inattendue déduite. Deux artefacts post-fusion 15333337415, 15333531833 : digests déclarés, ZIP non relus. [Fiche de réception](FICHE_RECEPTION_V3_LIVREE_V01.md) ajoutée (R01–R09 non testés physiquement) ; contrôle documentaire des trois pistes FR : Alpha Progression suivi manuel gratuit annoncé mais graphiques/évaluation avancés Pro, Interval Timer X fonctions de base et premium, CoachNow abonnements et essai 7 jours ; gratuité durable non démontrée et aucune admission. Accès Streamlit direct DisabledError, SHA servi/visibilité inconnus ; ne pas attribuer à une panne des instances. Kit F7 profil v3 : [run 46327170959](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46327170959) en cours. Aucune modification main/deploy/catalogue.