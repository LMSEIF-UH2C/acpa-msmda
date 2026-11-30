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


## Résultats finaux — révision 115
Rev115 : F6 TECH_VERIFIED dans le périmètre testé, run 46253226446/job 141315950819 : Python 3.12.16, deux clones/venv indépendants, stable b4727bf9f200ee58c7b0920f9f153ef4ae05127d (265/265), candidat 09420373213e10951d2fca6239b480022c0a021c (335/335), pip check OK chacun, AppTest 17/17 chacun (34 exécutions), six contextes historiques avec JSON identiques octet à octet et diff vide, 2466 fiches dans chaque version, nombres de résultats 656/93/24/20/54/0 ; avis neutralisés, filtres hors connexion et absence de résultat contrôlés. Trois scénarios FICTIFS candidat : complémentarité F04+F06 (deux outils nécessaires), abstention hors connexion inconnue NO_COMPLETE_SET, borne INCOMPLETE_SEARCH sans sélection. Marqueur F6_NON_REGRESSION_PASS, diff Git des fichiers suivis propre lors du contrôle. Archive 15306793272 téléchargée effectivement, 103620 octets, 21 fichiers, CRC OK, SHA256 3b4574308f780fa3f7860e8795a053bf56a3da878d8e27e3b0490d44c1bc0a51 concordant au digest GitHub ; les deux JSON AppTest contiennent chacun 17 réussites et les trois résultats fictifs inspectés. Quatre workflows généraux de recherche 46253230609/647/614/678 terminaux success (IDs complets dans rev114), non attribuables aux SHA applicatifs ; aucune extrapolation à efficacité pédagogique, validation de solutions réelles, absence universelle de régression ou essai physique. Avertissements CI Node 20 déprécié et Streamlit bare mode non bloquants, à surveiller. F7 préparation documentaire acquise, essai poste physique/hors Internet WAIT_HUMAN ; F1 archive Zenodo et révision hébergée non vérifiées (nouvel accès DOI/API indisponible). A6/F3 maintenus, A7/F8 BLOCKED publication sans autorisation explicite distincte. Aucune modification applicative, admission réelle, collecte, publication ni changement scientifique. Verrou libéré.

[Run F6](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46253226446) · [Archive](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46253226446/artifacts/15306793272).
