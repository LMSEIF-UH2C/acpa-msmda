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
