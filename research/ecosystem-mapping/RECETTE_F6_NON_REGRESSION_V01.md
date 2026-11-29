# F6 — Recette de conservation des acquis (V01)

Références stables b4727bf9f200ee58c7b0920f9f153ef4ae05127d et candidat accepté 09420373213e10951d2fca6239b480022c0a021c. Règle du porteur rev111 : aucun retrait de fonctionnalité ; interprétation scientifique exclusivement dans le rapport maître.

## Inventaire Git vérifié
| Préfixe | Stable | Candidat | Suppressions |
|---|---:|---:|---:|
| pages/ | 9 | 9 | 0 |
| src/acpa_msmda/ | 41 | 48 | 0 |
| tests/ | 47 | 53 | 0 |
| data/ | 10 | 12 | 0 |
| assets/ | 43 | 43 | 0 |
| scripts/ | 7 | 20 | 0 |

Une page commune modifiée (laboratoire), quatre fichiers source communs modifiés (lab_results, longitudinal, real_catalog, ui), deux fichiers de tests communs modifiés, un script commun modifié. Tous les fichiers de données et assets historiques sont identiques au niveau des SHA blob. Présence des fichiers ≠ équivalence comportementale. Comparaison [GitHub](https://github.com/LMSEIF-UH2C/acpa-msmda/compare/b4727bf9f200ee58c7b0920f9f153ef4ae05127d...09420373213e10951d2fca6239b480022c0a021c).

## Nouveau contrôle
Deux clones détachés, venv Python 3.12 distincts, suites unitaires propres à chaque version ; même harnais AppTest candidat (17 scénarios, avec heure scolaire explicite) appliqué aux deux copies sans modifier le code ; six contextes historiques, comparaison exacte des ID ordonnés et indices affichés, avis neutralisés, absence d'outil Internet en contexte hors connexion, requête sans résultat ; trois cas fictifs candidat (complémentarité, abstention, borne). Conserver résultats et écarts, pas de validation anticipée. La différence éventuelle est à expliquer, non à effacer. Les deux versions sont comparées sur les parcours communs et leurs fonctions propres, pas sur une efficacité pédagogique. Les preuves antérieures A1–A6 et F3 sont conservées sans recompter leurs exécutions. Aucun changement applicatif.

## Recette CI déclenchée
Rev114 : F6 déclenchée sur branche recherche SHA 07d6dc745730fad6a360042b2ff2571badf1d4d7, run 46253226446. Quatre workflows généraux de la PR recherche aussi déclenchés, à distinguer des deux SHA applicatifs exécutés en F6. Statuts observés : Public web demo 46253230609 in_progress; Mobile navigation REC-Y002 46253230647 in_progress; Independent R validation 46253230614 in_progress; Tests ACPA MSMDA 46253230678 in_progress; F6 pinned dual-version non-regression 46253226446 in_progress. F6 en validation, pas de succès présumé. F7 fiche préparée, essai physique/hors Internet reste à faire. F1 réserve archive/hébergement conservée. A6 et F3 acquis, A7/F8 bloqués, aucune modification des plateformes. Verrou conservé.
