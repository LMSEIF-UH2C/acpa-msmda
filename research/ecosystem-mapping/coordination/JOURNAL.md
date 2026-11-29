# Journal append-only des interventions
| Date UTC | Acteur | Intervention | Tâche | Action / résultat | Preuve | Suite |
|---|---|---|---|---|---|---|
| 2026-11-28 | interactive_assistant | BASELINE-0140 | P2-05 | Rapprochement global : 321 paires intersources; 263 nouvelles nominales, 6/6 tests; 0 fusion | [Run 46148006624](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46148006624) · [commit](https://github.com/LMSEIF-UH2C/acpa-msmda/commit/d4b8f20533192aad701ad178da71f89a6271bcf0) | P2-06 |
| 2026-11-28 13:14 UTC | scheduled_agent | FIRST-RUN | — | Activation terminée selon historique; aucun résultat vérifié ni changement déclaré; pas de validation technique supplémentaire | Historique de la tâche ChatGPT, état HEAD inchangé constaté lors de coordination | P2-06 |
| 2026-11-28 | interactive_assistant | COORD-0001 | coordination | Initialisation de l'état partagé, checklist et règles de réservation, sans nouvelle collecte. Verrou libre. | [ETAT.json](ETAT.json) · [README.md](README.md) | P2-06 |
| 2026-11-28 | interactive_assistant | COORD-0001 | coordination | Correction du total de jalons : 24, contrôlé sur les IDs de l'état machine; 7/7/5/5, aucune modification scientifique | [ETAT.json](ETAT.json) | P2-06 |
| 2026-11-28 | interactive_assistant | INT-P2-06-0002 | P2-06 | Réservation exclusive avant audit ciblé | HEAD 1412afe6a87103429b3bde61d1af95c252d1d357 | Diagnostic des écarts |
| 2026-11-28 | interactive_assistant | INT-P2-06-0002 | P2-06 | Programme et protocole enregistrés, exécution déclenchée | [Protocole](../RESIDUAL_IDENTITY_PROTOCOL_V01.md) | Vérifier run |
| 2026-11-28 13:43 UTC | interactive_assistant | INT-P2-06-0002 | P2-06 | Clôture : 6/6 tests, deux écarts expliqués, source_url diagnostiqué, aucune fusion; verrou libéré | [Run 46151020904](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46151020904) · [audit](../AUDIT_RESIDUAL_IDENTITY_V01.json) | P2-07 |
| 2026-11-28 | interactive_assistant | INT-P2-07-0003 | P2-07 | Réservation exclusive | HEAD 29f3ffa9bbb60c3489dcd547954b446df3d5692d | Sensibilité et identifiants de listing |
| 2026-11-28 | interactive_assistant | INT-P2-07-0003 | P2-07 | Programme et protocole enregistrés | [Protocole](../IDENTITY_SENSITIVITY_PROTOCOL_V01.md) | Vérifier exécution |
| 2026-11-28 | interactive_assistant | INT-P2-07-0003 | P2-07 | Clôture : 8/8 tests, 204 correspondances listing, union 349, groupe 63 différé; verrou libéré | [Run 46151743685](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46151743685) · [audit](../AUDIT_IDENTITY_SENSITIVITY_V01.json) | P2-08 |
| 2026-11-28 14:16 UTC | interactive_assistant | INT-P2-08-0004 | P2-08 | Réservation exclusive | HEAD 0341fdadc65e7c18e94b5abce1adb0103d380df2 | Plan indépendant et contrôle hors candidats |
| 2026-11-28 | interactive_assistant | INT-P2-08-0004 | P2-08 | Plan et métriques préparés; tests synthétiques déclenchés | [Plan](../IDENTITY_INDEPENDENT_VALIDATION_PLAN_V01.md) | Vérifier exécution |
| 2026-11-28 | interactive_assistant | INT-P2-08-0004 | P2-08 | Clôture préparatoire : plan indépendant, 10/10 tests métriques; aucune sélection ni jugement humain; verrou libéré | [Run 46153948988](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46153948988) · [plan](../IDENTITY_INDEPENDENT_VALIDATION_PLAN_V01.md) | P2-10 |
| 2026-11-28 | interactive_assistant | INT-P2-10-0005 | P2-10 | Réservation exclusive | HEAD 50b23624488871a3e830974ed0762302926cd5d1 | Essai réel et reprise inter-runners |
| 2026-11-28 | interactive_assistant | INT-P2-10-0005 | P2-10 | Pilote borné et workflow inter-jobs enregistrés | [Protocole](../LIVE_CHECKPOINT_PROTOCOL_V01.md) | Vérifier run |
| 2026-11-28 | interactive_assistant | INT-P2-10-0005 | P2-10 | Clôture : 4 requêtes réelles, reprise 2+2, 0 nouvel appel en vérification, archive relue, verrou libéré | [Run 46154207305](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46154207305) · [audit](../AUDIT_LIVE_CHECKPOINT_V01.json) | P2-11 |
| 2026-11-28 | interactive_assistant | INT-P2-11-0006 | P2-11 | Réservation exclusive | HEAD 656df3884ba0a650e6ee9cd824c0a68990b4990b | Comparateurs et saturation |
| 2026-11-28 | interactive_assistant | INT-P2-11-0006 | P2-11 | Protocole et tests enregistrés | [Protocole](../SATURATION_COMPARISON_PROTOCOL_V01.md) | Vérifier run |
| 2026-11-28 | interactive_assistant | INT-P2-11-0006 | P2-11 | Clôture préparatoire : 7/7 tests, 10 scénarios, pertes et protections documentées, aucun seuil adopté; verrou libéré | [Run 46157245970](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46157245970) · [audit](../AUDIT_SATURATION_COMPARISON_V01.json) | P1-04 |
| 2026-11-28 | interactive_assistant | INT-P1-04-0007 | P1-04 | Réservation exclusive | HEAD cdc4aaf98246bddf8713ce9b75e274bea684283b | Inventaire et droits |
| 2026-11-28 | interactive_assistant | INT-P1-04-0007 | P1-04 | Inventaire 35 artefacts, 2 kits et projection vérifiés, revue droits; clôture préparatoire et verrou libéré | [Inventaire](../EVIDENCE_INVENTORY_V02.csv) | P2-12 |
| 2026-11-28 | interactive_assistant | INT-P2-12-0008 | P2-12 | Réservation exclusive | HEAD 9f5d9e646908d480a26e85de9adf95d9719eaff4 | Couverture pédagogique |
| 2026-11-28 | interactive_assistant | INT-P2-12-0008 | P2-12 | Plan scénarios, références et audit hors ligne enregistrés | [Protocole](../COVERAGE_TARGETED_PROTOCOL_V02.md) | Vérifier run |
| 2026-11-28 | interactive_assistant | INT-P2-12-0008 | P2-12 | Audit structurel réussi, préparation clôturée; verrou libéré, plus de READY | [Run 46158365439](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46158365439) · [dossier de décision](../GATE_VALIDATION_EQUIPE_V01.md) | Équipe, cinq préconditions |
| 2026-11-28 | interactive_assistant | INT-PREP-HUM-0009 | préparation humaine | Récupération partielle 207 descriptions; dossier organisateur et huit lots, aucun verdict; commit administratif CAS, verrou libre | [Note](../PREPARATION_VALIDATION_HUMAINE_V01.md) | Équipe, préconditions humaines |
| 2026-11-28 | interactive_assistant | INT-RECOVERY-HIST-0010 | P1-02 partiel | Archive Apple du porteur relue, 2412 liste identique; union native descriptive 26319; aucun ajout | [Audit](../AUDIT_HISTORICAL_APPLE_RECOVERY_V01.json) | Archives Android et décisions |
| 2026-11-28 | interactive_assistant | INT-RECOVERY-HIST-0011 | P1-02 partiel | Registre 45676 réconcilié, κ IA-IA reproduit, 6 fichiers privés relus; aucune validation humaine | [Audit](../AUDIT_HISTORICAL_DECISIONS_V01.json) | Bruts Android et provenance Claude |
| 2026-11-28 | interactive_assistant | INT-RECOVERY-HIST-0012 | P1-02 partiel | Index F-Droid 5026/5026; copie privée vérifiée; aucune collecte | [Audit](../AUDIT_HISTORICAL_FDROID_RECOVERY_V01.json) | Aptoide et provenance |
| 2026-11-28 | interactive_assistant | INT-PREP-FINAL-0013 | clôture exploratoire | Rejeu final non conforme, 16 tests synthétiques, dossier privé relu; fin recherche répétitive, aucun nouveau jalon scientifique clos | [Audit](../AUDIT_FINALISATION_EXPLORATOIRE_V01.json) | Décision équipe et juges |
| 2026-11-28 | interactive_assistant | INT-APP-A1-0014 | A1 application | Réservation explicite du porteur, branche intégration distincte, aucun passage confirmatoire | HEAD ba09fc99c279a0678e273503aa738ce62121da48 | Adaptateur et régression |
| 2026-11-28 | interactive_assistant | INT-APP-A1-0014 | A1 application | PR82, 48/48 ciblés, régression PENDING; verrou libéré | [Audit](../AUDIT_APPLICATION_A1_V01.json) | A1 |
| 2026-11-28 | interactive_assistant | INT-APP-A2-0015 | A2 | A1 CI 7/7, réservation A2 distincte, deux entrées | PR82 | Persistance et quarantaine |
| 2026-11-28 | interactive_assistant | INT-APP-A2-0015 | A2 | 2500 enregistrements, 34 pistes, 38/38 tests, CI générale PENDING; verrou libéré | [Audit](../AUDIT_APPLICATION_A2_V01.json) | Recette double entrée |
| 2026-11-28 | interactive_assistant | INT-APP-A2-0016 | A2 recette | CI précédente 7/7; réservation navigateur et note de perspective | PR82 | Test trois modes |
| 2026-11-28 | interactive_assistant | INT-APP-A2-0016 | A2 recette | Test navigateur lancé, résultats non encore vérifiés | run 46169706644 | Reprendre au résultat terminal |
| 2026-11-28 | interactive_assistant | INT-APP-A2-0016 | A2 reprise | Premier run en échec, correction test-only, relance 46170522696 | Audit navigateur | Résultats terminaux avant A3 |
| 2026-11-28 | interactive_assistant | INT-APP-A2-0016 | A2 clôture | 18/18 navigateur, 5/5 CI, artefact relu, verrou libéré | run 46170522696 | A3 READY |
| 2026-11-28 | interactive_assistant | INT-APP-A3-0017 | A3 | Réservation, A2 accepté | PR82 | Qualification documentaire |
| 2026-11-28 | interactive_assistant | INT-APP-A3-0017 | A3 | 34 propositions documentaires, 30/30 ciblés; CI générale en cours | run 46171020031 | Liaison preuve et recette UI |
| 2026-11-28 | interactive_assistant | INT-APP-A3-0017 | demande porteur | Création registre transversal de 12 entrées, règle permanente de conservation; A3 et verrou inchangés | [Registre](../REGISTRE_ECHECS_ANOMALIES_LIMITES_V01.md) | Reprendre recette A3 |
| 2026-11-28 | interactive_assistant | INT-APP-A3-0017 | A3 renforcement | 10/10 CI précédente; liaison SHA locale, 34/34 tests, recette navigateur en cours | run 46171523523 | Vérifier recette avant A4 |
| 2026-11-28 | interactive_assistant | INT-APP-A3-0017 | Préparation A4 | Contrat et 16 cas proposés, non exécutés; A3 9/10 CI réussis | [Plan](../PLAN_APPLICATION_A4_V01.md) | Recette A3 terminale |
| 2026-11-28 | interactive_assistant | INT-APP-A3-0017 | A3 clôture | 10/10 CI, 18/18 parcours, 6/6 panneaux, archive relue | [Audit](../AUDIT_APPLICATION_A3_V01.json) | A4 READY |
| 2026-11-28 | interactive_assistant | INT-APP-A4-0018 | A4 réservation | A3 accepté, prototype de décision isolé | [Plan](../PLAN_APPLICATION_A4_V01.md) | Implémenter et tester |
| 2026-11-28 | interactive_assistant | INT-APP-A4-0018 | A4 prototype | 36/36 ciblés; 34 pistes non admises; limites et CI à contrôler | [Audit](../AUDIT_APPLICATION_A4_V01.json) | Durcissement A4 |

| 2026-11-28 | interactive_assistant | INT-APP-A4-0018 | A4 reprise | A4 reprise du 28/11/2026 : huit runs du commit applicatif 01b83f7 terminaux, 12/12 jobs réussis. Reprise par le même propriétaire logique INT-APP-A4-0018 après clôture du précédent échange et vérification des runs. RET-013, adaptateur de preuves et comparateur historique restent ouverts. Aucun gate scientifique levé. | [Audit A4](../AUDIT_APPLICATION_A4_V01.json) | RET-013 |

| 2026-11-28 | interactive_assistant | INT-APP-A4-0018 | A4 RET-013 | Correction implémentée, huit workflows non terminaux; verrou conservé | [Commit](https://github.com/LMSEIF-UH2C/acpa-msmda/commit/78771bb10eb721f014bcf0fd3a1c5cdffaa7a40f) · [retest](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46172415369) | Vérifier les résultats |

| 2026-11-28 | interactive_assistant | INT-APP-A4-0018 | A4 reprise | 6/8 workflows réussis, 2 en cours au contrôle; audit des 34 propositions et identification du moteur historique; verrou conservé | [Commit](https://github.com/LMSEIF-UH2C/acpa-msmda/commit/78771bb10eb721f014bcf0fd3a1c5cdffaa7a40f) | Recettes terminales puis adaptateur |

| 2026-11-28 | interactive_assistant | INT-APP-A4-0018 | A4 adaptateur et comparateur | RET-013 8/8 workflows réussis; adaptateur de lignée et appel natif implémentés, nouveaux tests en cours | [Commit](https://github.com/LMSEIF-UH2C/acpa-msmda/commit/5857b0f4bef45ee7c3709bae890c265aa099648f) | Vérifier les résultats terminaux |

| 2026-11-28 | interactive_assistant | INT-APP-A4-0018 | A4 préparation oracle | 8/8 workflows réussis au contrôle, plan prospectif commun | [Protocole](../PLAN_APPLICATION_A4_COMMON_POOL_V01.md) | Exécuter après CI terminale |

| 2026-11-28 | interactive_assistant | INT-APP-A4-0018 | A4 oracle | 8/8 CI précédente; tests communs 10 scénarios +100 pools implémentés, résultats à vérifier | [Commit](https://github.com/LMSEIF-UH2C/acpa-msmda/commit/b81690de34e135d5f5d23df66d9c5a7de9073706) | Lire résultats et limites |

| 2026-11-28 | interactive_assistant | INT-APP-A4-0018 | Décision porteur | Réutilisation validation E3; A6 recette interne documentée, pas de nouveau panel pour piste applicative | Rapport maître et ETAT.json | Continuer A4 puis A5 |

| 2026-11-28 | interactive_assistant | INT-APP-A4-0018 | Gouvernance | Orientations d'équipe communiquées par le porteur après consultation, selon sa déclaration; éviter les approbations redondantes | ETAT.json et rapport maître | Appliquer aux prochaines décisions |

| 2026-11-28 | interactive_assistant | INT-APP-A4-0018 | A4 clôture | 5/5 CI; 52/52 tests; I 2/10, P 7/10, E 8/10; verrou libéré | [Run](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46173324214) | A5 READY |

| 2026-11-28 | interactive_assistant | INT-APP-A5-0019 | A5 réservation | Interface expérimentale trilingue, abstention réelle et simulation fictive | ETAT.json | Implémenter et tester |

| 2026-11-28 | interactive_assistant | INT-APP-A5-0019 | A5 implémentation et ASC-01 | Interface trilingue, recette en cours; encadré permanent abstention décisionnelle à la demande du porteur | [Code](https://github.com/LMSEIF-UH2C/acpa-msmda/commit/d3bc403532a6bf775ea7b01b88db86d28246609c) | Recette et preuves |

| 2026-11-28 | interactive_assistant | INT-APP-A5-0019 | Pilote réel | 4 technologies documentées; Calc réel PASS; chaîne non testée | [PILOTE_ECOSYSTEMES_REELS_V01.md](../PILOTE_ECOSYSTEMES_REELS_V01.md) | Recette et qualification réelle |

| 2026-11-28 | interactive_assistant | INT-APP-A5-0019 | Admission réelle | 7/7 CI interface; contrat admission réelle implémenté, nouvelle CI en cours | [Code](https://github.com/LMSEIF-UH2C/acpa-msmda/commit/d00f75afb6ecc16d14cbc7558de945b51aa7f367) | Recette puis dossier réel |

| 2026-11-28 | interactive_assistant | INT-APP-A5-0019 | RET-014 et dossiers | Calc réel 25/30→30/30; quatre dossiers brouillons; aucune admission | [AUDIT_TRANSFERT_CSV_REEL_V02.json](../AUDIT_TRANSFERT_CSV_REEL_V02.json) | Recette et tests extrémités |

| 2026-11-28 | interactive_assistant | INT-APP-A5-0019 | Rejeu RET-014 et UI interne | 8/8 CI antérieure, mêmes SHA Calc, panneau conditionnel et contrôle transfert réel | [Commit](https://github.com/LMSEIF-UH2C/acpa-msmda/commit/65aab6dac578688e89ba3259e8fb48eb38c1fecc) | CI puis recette mode activé |

| 2026-11-28 | interactive_assistant | INT-APP-A5-0019 | Références BORIS | 6/6 intervalles rapprochés, écart de structure documenté, aucun runtime | [AUDIT_BORIS_REFERENCE_V01.json](../AUDIT_BORIS_REFERENCE_V01.json) | Recette et essai isolé |

| 2026-11-28 | interactive_assistant | INT-APP-A5-0019 | Recette activée et BORIS | CI précédente 8/8, deux nouveaux workflows implémentés | [Commit](https://github.com/LMSEIF-UH2C/acpa-msmda/commit/422a3e992e4897d591a4945c4eda99690bcebe60) | Lire résultats terminaux |

| 2026-11-28 | interactive_assistant | INT-APP-A5-0019 | Recette activée et RET-016 | 12/12 navigateur, BORIS installation OK/export bloqué libEGL, archive vérifiée | [BORIS](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46175483107) | Retest environnement |

| 2026-11-28 | interactive_assistant | INT-APP-A5-0019 | RET-016 retest | 5/6 succès antérieurs; correctif EGL et diagnostic CLI | [Retest](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46175844527) | Lire preuves terminales |

| 2026-11-28 | interactive_assistant | INT-APP-A5-0019 | RET-016/017 | QtWidgets OK; export arrêté par MPV, code 5; correctif libmpv2 | [Retest EGL](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46175844527) | Retest MPV |

| 2026-11-28 | interactive_assistant | INT-APP-A5-0019 | RET-018 | EGL/MPV chargés; CLI appelle une fonction absente; protocole natif distinct | [Run](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46176972870) | Retest natif puis diversification |

| 2026-11-28 | interactive_assistant | INT-APP-A5-0019 | RET-018 voie native | 4/4 régressions précédentes; test natif déclenché, aucun succès présumé | [Commit](https://github.com/LMSEIF-UH2C/acpa-msmda/commit/b13e9cbd4cf4a375a7e653b02a93637f9704b783) | Lire preuve et diversifier |

| 2026-11-28 | interactive_assistant | INT-APP-A5-0019 | BORIS natif + transfert réel Calc | 8/8 événements, 4/4 intervalles, 168/168 valeurs, 144/144 types sous politique explicite | [AUDIT_TRANSFERT_BORIS_CALC_V01.json](../AUDIT_TRANSFERT_BORIS_CALC_V01.json) | Qualification et recette positive |

| 2026-11-28 | interactive_assistant | INT-APP-A5-0019 | ASC-03 | Observation du porteur capitalisée : diagnostic reproductible des technologies tierces, rétroaction potentielle; aucune amélioration amont revendiquée | [Rapport](../RAPPORT_SCIENTIFIQUE_EVOLUTIF.md#asc-03--fonction-diagnostique-et-rétroaction-vers-les-technologies-évaluées-contribution-émergente-exploratoire) | A5 inchangée |

| 2026-11-28 | interactive_assistant | INT-APP-A5-0019 | F14 Calc + recette positive | Recalcul réel sur données de contrôle, dossier positif synthétique temporaire, 18 cas navigateur prévus | [AUDIT_CALC_F14_V01.json](../AUDIT_CALC_F14_V01.json) | CI puis qualification réelle |

| 2026-11-28 | interactive_assistant | INT-APP-A5-0019 | RET-020 + robustesse Calc | 14/18 navigateur, 11/11 classifications Calc, retest ciblé | [AUDIT_CALC_F14_ROBUSTESSE_V02.json](../AUDIT_CALC_F14_ROBUSTESSE_V02.json) | Vérifier 18 cas puis qualification |

| 2026-11-28 | interactive_assistant | INT-APP-A5-0019 | RET-020 + préparation sécurité A6 | 6/18 au retest input masqué; correction script; plan sécurité en lecture seule | [PLAN_AUDIT_SECURITE_A6_V01.md](../PLAN_AUDIT_SECURITE_A6_V01.md) | A5 prioritaire |

| 2026-11-28 | interactive_assistant | INT-APP-A5-0019 | RET-020 + qualification F14 | 6/18, sélecteur relatif corrigé, matrice neuf portes | [MATRICE_QUALIFICATION_CALC_F14_V01.md](../MATRICE_QUALIFICATION_CALC_F14_V01.md) | Retest et revue contextuelle |

| 2026-11-28 | interactive_assistant | INT-APP-A5-0019 | Clôture A5 et libération | 18/18 navigateur, 5/5 CI, abstention contextuelle Calc ; A6 READY | [Run](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46192062868) | Réserver A6 |

| 2026-11-28 | interactive_assistant | INT-APP-A6-0020 | Réservation A6 | Accord du porteur, audit lecture seule, SHA 3b00f41168b7f227f0d9aec11b0faab6dcc6df30 | [Plan](../PLAN_AUDIT_SECURITE_A6_V01.md) | Contrôles ciblés |

| 2026-11-28 | interactive_assistant | INT-APP-A6-0020 | Premier audit A6 et libération | Matrice 12 domaines, constats statiques, pas de correctif ni validation finale | [AUDIT_APPLICATION_A6_V01.md](../AUDIT_APPLICATION_A6_V01.md) | Scans et tests locaux |

| 2026-11-28 | interactive_assistant | INT-APP-A6-0021 | Réservation A6 | Poursuite autorisée, tests isolés et scans expurgés | [Audit](../AUDIT_APPLICATION_A6_V01.md) | Recette ciblée |

| 2026-11-28 | interactive_assistant | INT-APP-A6-0021 | Scans et tests isolés | Workflow et deux scripts ajoutés; aucun succès présumé | [Commit](https://github.com/LMSEIF-UH2C/acpa-msmda/commit/5750a31ae63e686dc22154ba4828181b1634ed53) | Lire résultats |

| 2026-11-28 | interactive_assistant | INT-APP-A6-0021 | Résultats scans + candidat | 0 secret détecté, 2 paquets avec avis, AppTest borné réussi, retest harnais et candidat | [AUDIT_A6_SCANS_V01.json](../AUDIT_A6_SCANS_V01.json) | Vérifier CI |

| 2026-11-28 | interactive_assistant | INT-APP-A6-0021 | Candidat sécurité et retest graphiques | scans candidats sans avis, 638/642, 49/49 ciblés baseline | [AUDIT_A6_CANDIDATE_DEPENDENCIES_V01.json](../AUDIT_A6_CANDIDATE_DEPENDENCIES_V01.json) | Recette navigateur et régressions |

| 2026-11-28 | interactive_assistant | INT-APP-A6-0021 | Retest candidat et DOM React Aria | 642/642, 36/36 dual-entry, 12/36 panneau; 50/50 audit exact, retest | [AUDIT_A6_CANDIDATE_DEPENDENCIES_V01.json](../AUDIT_A6_CANDIDATE_DEPENDENCIES_V01.json) | Vérifier CI |

| 2026-11-28 | interactive_assistant | INT-APP-A6-0021 | Retest tactile et journal | candidat 34/36 panneau, baseline panneau 18/18, mobile 15/17; corrections scripts | [AUDIT_A6_CANDIDATE_DEPENDENCIES_V01.json](../AUDIT_A6_CANDIDATE_DEPENDENCIES_V01.json) | Vérifier CI |

| 2026-11-28 | interactive_assistant | INT-APP-A6-0021 | Adoption dépendances vérifiées | 6/6 CI, 642/642, 72/72 navigateur, 17/17 modules; adoption expérimentale 50 pins | [AUDIT_A6_CANDIDATE_DEPENDENCIES_V01.json](../AUDIT_A6_CANDIDATE_DEPENDENCIES_V01.json) | Vérifier post-intégration |

| 2026-11-28 23:59 UTC | interactive_assistant | INT-APP-A6-0021 | Post-intégration et libération | 6/6 CI, 642/642 tests, 72/72 navigateur, R 29/29, 50/50 audit par environnement sans avis, 12/12 empreintes; ZIP non réinspectés; remédiation SEC-04 bornée, A6 READY | [Run](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46203804751) | Rendu réel Lab, isolation navigateur et intégrité décisionnelle |

| 2026-11-29T00:14:55.318Z | interactive_assistant | INT-APP-A6-0022 | Réservation A6 | Rendu Lab réel et isolation navigateur; aucun résultat présumé | ETAT.json | Préparer harnais local |

| 2026-11-29 | interactive_assistant | INT-APP-A6-0022 | Recette réelle Lab lancée | Six paires de contextes, valeurs de référence et exports, résultats en cours | [Run](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46205650506) | Vérifier résultats terminaux et artefacts |

| 2026-11-29 | interactive_assistant | INT-APP-A6-0022 | Recette Lab initiale et retest RET-025 | 2/6 paires réussies, quatre sessions complètes, archive SHA/CRC vérifiée; quatre échecs interaction conservés; retest lancé | [Initial](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46205650506) · [Retest](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46206114018) | Vérifier résultats et preuves |

| 2026-11-29 | interactive_assistant | INT-APP-A6-0022 | RET-025 retest et SEC-08b | 3/6 paires réussies, 6 SVG/JSON conformes, archive SHA/CRC vérifiée; 3 échecs Chromium conservés; diagnostic géométrie et confirmation liée au pin, neuf runs lancés | [Retest](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46206114018) · [Nouveau](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46238478418) | Vérifier terminal et preuves |

| 2026-11-29 | interactive_assistant | INT-APP-A6-0022 | RET-025 et SEC-08b vérifiés, nouveau bloc | 9/9 CI, 644/644 tests, 6/6 paires Lab sans secours, archive SHA/CRC OK; SEC-08b confirmé; journal et votes lancés | [Lab](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46238478418) · [Suite](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46239451156) | Vérifier terminal et preuves |

| 2026-11-29 | interactive_assistant | INT-APP-A6-0022 | Journal et oracle SEC-08 vérifiés, RET-026 retest | 16/16 XLSX, 4 contextes, rang 20→4, vote navigateur bloqué avant clic ; archive SHA/CRC vérifiée ; inventaire statique CI 15 YAML | [Run initial](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46239451156) · [Retest](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46239777620) | Vérifier terminal et durcir CI |

| 2026-11-29 | interactive_assistant | INT-APP-A6-0022 | RET-026 et durcissement CI | 5/5 CI, 16 XLSX, votes 1+1, archive SHA/CRC vérifiée ; 15 YAML durcis, 41 pins exacts, 15/15 read, 16/16 checkout sans persistance ; 15 CI lancées | [Retest](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46239777620) · [Commit CI](https://github.com/LMSEIF-UH2C/acpa-msmda/commit/0cd54040010e12b87f45d808a9cf10828cdd3ae4) | Vérifier terminal et preuves |

| 2026-11-29 | interactive_assistant | INT-APP-A6-0022 | Vérification terminale et libération | 15/15 workflows, 22/22 jobs ; SEC-04 CI vérifié, matrice 12 domaines + SEC-08b ; A6 READY, lock null | [SHA candidat](https://github.com/LMSEIF-UH2C/acpa-msmda/commit/0cd54040010e12b87f45d808a9cf10828cdd3ae4) | Bloc SEC-03/07/09 |

| 2026-11-29 | interactive_assistant | INT-APP-A6-0023 | Réservation A6 SEC-03/07/09 | HEAD 61b6c491, vérifié A5 TECH_VERIFIED | Exclusions secrets, revue et tests bornés |

| 2026-11-29 | interactive_assistant | INT-APP-A6-0023 | SEC-03/07/09 revue et durcissement | 4 fichiers modifiés, 12 méthodes de test ajoutées, 4 CI non terminales | [SHA candidat](https://github.com/LMSEIF-UH2C/acpa-msmda/commit/5ef1a0aca585119cac48638e1d49808004222b8b) | Vérifier CI |

| 2026-11-29 | interactive_assistant | INT-APP-A6-0023 | Vérification et libération | 4/4 workflows, 5/5 jobs, 334/334 par Python, 12/12 nouveaux tests par Python, R 29/29 ; A6 READY | [Tests](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46241248557) | Photos, PDF, graphiques |

| 2026-11-29 | interactive_assistant | INT-APP-A6-0024 | Réservation A6 | HEAD a1ef9255, A5 TECH_VERIFIED | Photos synthétiques, PDF, graphiques |

| 2026-11-29 | interactive_assistant | INT-APP-A6-0024 | Recette photo/PDF/graphiques lancée | 14 PDF et 8 parcours prévus, cinq CI non terminales, scripts seulement | [Recette](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46242372736) | Vérifier terminal et preuves |

| 2026-11-29 | interactive_assistant | INT-APP-A6-0024 | Recette partielle et relecture indépendante | 4/4 régressions, 8/8 graphiques selon assertions initiales, 0 PDF ; RET-027 harnais corrigé, RET-028 effet intergroupes écrasé confirmé | [Run initial](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46242372736) · [Retest](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46243801511) | Vérifier retest et corriger RET-028 |

| 2026-11-29 | interactive_assistant | INT-APP-A6-0024 | Retest partiel et correction RET-028 | WebKit 7/7 PDF, Chromium 1/2 ; 8/8 graphiques anciens critères ; archive vérifiée ; corrections synchronisation et collision, oracle indépendant | [Run](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46243801511) · [Correctif](https://github.com/LMSEIF-UH2C/acpa-msmda/commit/4e7e2760bf87909653fcdf149ff7b351c0cc09c7) | Vérifier 6 workflows |

| 2026-11-29 | interactive_assistant | INT-APP-A6-0024 | Retest PDF complet, contrôle SVG | 14/14 PDF, 5/6 workflows, RET-027 clos borné, RET-028 assertions numériques passées mais harnais SVG à retester | [Run](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46244345191) · [Correctif](https://github.com/LMSEIF-UH2C/acpa-msmda/commit/c16f0f48b5ae777085e0406144c6971615b15fcc) | Vérifier 5 workflows |

| 2026-11-29 | interactive_assistant | INT-APP-A6-0024 | Retest terminal, revue configuration et libération | 5/5 CI, 14/14 PDF, 8/8 JSON et graphiques, RET-027/028 clos bornés, A6 READY | [Run](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46245011153) | Configuration locale et acceptation |

| 2026-11-29 | interactive_assistant | INT-APP-A6-0025 | Réservation A6 configuration | HEAD 1e4b749f, A5 TECH_VERIFIED | Configuration effective locale et documentation |

| 2026-11-29 | interactive_assistant | INT-APP-A6-0025 | Recette configuration lancée | 3 documents harmonisés, 2 sondes et 12 parcours prévus, cinq CI actives | [Workflow](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46245857435) | Vérifier preuves |

| 2026-11-29 | interactive_assistant | INT-APP-A6-0025 | Configuration terminale et libération | 5/5 CI, 12/12 parcours, 2 sondes, archive contrôlée, A6 WAIT_HUMAN | [Recette](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46245857435) | Décision porteur |

| 2026-11-29 | porteur / interactive_assistant | INT-APP-A7-PREP-0001 | Acceptation explicite A6 et réservation préparation A7 | J’accepte officiellement la recette A6 du candidat expérimental ACPA/MSMDA dans le périmètre documenté, avec les limites identifiées. Préparer A7 sans publier. | A6 TECH_VERIFIED ; A7 BLOCKED | Préparer le dossier sans publier |

| 2026-11-29 | interactive_assistant | INT-APP-A7-PREP-0001 | Dossier de préparation A7 et libération | A6 TECH_VERIFIED, A7_PREP TECH_VERIFIED documentaire, A7 BLOCKED | [Dossier](../DOSSIER_PREPARATION_A7_V01.md) | Arbitrage du porteur, aucune publication |

| 2026-11-29 | interactive_assistant | INT-APP-A7-PREP-0002 | Réservation documentaire | A6 acceptée ; A7_PREP vérifiée ; demande du porteur : conserver deux versions | Plan final | Aucun déploiement |

| 2026-11-29 | interactive_assistant | INT-APP-A7-PREP-0002 | Plan final coexistence livré, verrou libéré | A7_DUAL_PLAN TECH_VERIFIED, A7 BLOCKED | [Plan](../PLAN_ACTION_FINAL_DEUX_VERSIONS_V01.md) | F1/F2 |

| 2026-11-29 | interactive_assistant | INT-APP-A7-F12-0001 | Réservation F1/F2 | Instruction explicite du porteur | Inventaire et matrice scientifique, sans publication |

| 2026-11-29 | interactive_assistant | INT-APP-A7-F12-0001 | F1/F2 partiels et libération | Références Git vérifiées, matrice V156 provisoire | Inventaire F1 et matrice F2 | Compléter archive, hébergement, V191 |

| 2026-11-29 | interactive_assistant | INT-APP-A7-F12-0002 | Réservation | F1/F2 READY | Compléter preuves et préparation F3 | Aucun déploiement |

| 2026-11-29 | interactive_assistant | INT-APP-A7-F12-0002 | Réconciliation V191 et préparation F3 | F1 partielle ; F2 vérifiée documentaire ; F3 CI à contrôler | Matrice et scripts | Aucun déploiement |

| 2026-11-29 | interactive_assistant | INT-APP-A7-F12-0002 | Déclenchement F3 | Rev110 : workflow F3 dual-version local preparation déclenché sur SHA recherche 5d45fd02a83f286c5665d9a54941bc0f8fc5d910, run 46251538375. Quatre workflows généraux de PR recherche également déclenchés (ne pas les assimiler à des tests du candidat applicatif). Statuts observés : Tests ACPA MSMDA 46251542151 in_progress; Mobile navigation REC-Y002 46251542197 in_progress; Public web demo 46251542324 in_progress; Independent R validation 46251542176 in_progress; F3 dual-version local preparation 46251538375 in_progress. F3 non validée avant contrôle des preuves ; verrou conservé et références enregistrées. F1 partielle, F2 ancrage V191 documenté. Aucune publication ni modification de main ou de la branche candidate. |

| 2026-11-29 | porteur / interactive_assistant | INT-APP-A7-F12-0002 | Arbitrage préservation intégrale ; F3 terminal et libération | 12/12 local, archive vérifiée, A6 intacte, A7 bloquée | Rapport maître | F1 résiduel puis préparation F5/F6/F7 |

| 2026-11-29 | interactive_assistant | INT-APP-A7-F67-0001 | Réservation F6/F7 | F3 TECH_VERIFIED | Inventaire, protocole comparatif et soutenance | Préserver acquis |

| 2026-11-29 | interactive_assistant | INT-APP-A7-F67-0001 | Inventaire acquis et lancement F6 | Aucun fichier supprimé dans six familles ; tests à vérifier | F6/F7 dossiers | Aucun déploiement |

| 2026-11-29 | interactive_assistant | INT-APP-A7-F67-0001 | Déclenchement F6 | Rev114 : F6 déclenchée sur branche recherche SHA 07d6dc745730fad6a360042b2ff2571badf1d4d7, run 46253226446. Quatre workflows généraux de la PR recherche aussi déclenchés, à distinguer des deux SHA applicatifs exécutés en F6. Statuts observés : Public web demo 46253230609 in_progress; Mobile navigation REC-Y002 46253230647 in_progress; Independent R validation 46253230614 in_progress; Tests ACPA MSMDA 46253230678 in_progress; F6 pinned dual-version non-regression 46253226446 in_progress. F6 en validation, pas de succès présumé. F7 fiche préparée, essai physique/hors Internet reste à faire. F1 réserve archive/hébergement conservée. A6 et F3 acquis, A7/F8 bloqués, aucune modification des plateformes. Verrou conservé. |

| 2026-11-29 | interactive_assistant | INT-APP-A7-F67-0001 | Clôture F6 et libération | Rev115 : F6 TECH_VERIFIED dans le périmètre testé, run 46253226446/job 141315950819 : Python 3.12.16, deux clones/venv indépendants, stable b4727bf9f200ee58c7b0920f9f153ef4ae05127d (265/265), candidat 09420373213e10951d2fca6239b480022c0a021c (335/335), pip check OK chacun, AppTest 17/17 chacun (34 exécutions), six contextes historiques avec JSON identiques octet à octet et diff vide, 2466 fiches dans chaque version, nombres de résultats 656/93/24/20/54/0 ; avis neutralisés, filtres hors connexion et absence de résultat contrôlés. Trois scénarios FICTIFS candidat : complémentarité F04+F06 (deux outils nécessaires), abstention hors connexion inconnue NO_COMPLETE_SET, borne INCOMPLETE_SEARCH sans sélection. Marqueur F6_NON_REGRESSION_PASS, diff Git des fichiers suivis propre lors du contrôle. Archive 15306793272 téléchargée effectivement, 103620 octets, 21 fichiers, CRC OK, SHA256 3b4574308f780fa3f7860e8795a053bf56a3da878d8e27e3b0490d44c1bc0a51 concordant au digest GitHub ; les deux JSON AppTest contiennent chacun 17 réussites et les trois résultats fictifs inspectés. Quatre workflows généraux de recherche 46253230609/647/614/678 terminaux success (IDs complets dans rev114), non attribuables aux SHA applicatifs ; aucune extrapolation à efficacité pédagogique, validation de solutions réelles, absence universelle de régression ou essai physique. Avertissements CI Node 20 déprécié et Streamlit bare mode non bloquants, à surveiller. F7 préparation documentaire acquise, essai poste physique/hors Internet WAIT_HUMAN ; F1 archive Zenodo et révision hébergée non vérifiées (nouvel accès DOI/API indisponible). A6/F3 maintenus, A7/F8 BLOCKED publication sans autorisation explicite distincte. Aucune modification applicative, admission réelle, collecte, publication ni changement scientifique. Verrou libéré. | F7_PHYSICAL / F1_F2 | Aucune publication |

| 2026-11-29 | interactive_assistant | INT-APP-F7-KIT-0001 | Réservation F7_KIT | Kit local reproductible | F7_PHYSICAL séparé | Aucune publication |

| 2026-11-29 | interactive_assistant | INT-APP-F7-KIT-0001 | Kit F7 et lancement CI | Rev117 : kit F7 créé sur branche recherche uniquement, commit 9fa74dca0e3b1366c541754ec4dec3fea58cbe4f : f7/launch_f7.py, f7/README.md, workflow research-f7-local-kit.yml. Deux clones épinglés, Python 3.12, wheelhouses binaires séparées par plateforme, installation --no-index --no-cache-dir, manifeste SHA256 local des exigences/roues/registre et pip freeze, contrôle du code suivi, ports localhost 8510/8511, avis séparés, registre candidat hors code, revue interne OFF, télémétrie Streamlit désactivée, démarrage sans téléchargement prévu, contrôle santé et arrêt des deux processus. Kit non autonome : Python/Git préinstallés, réseau lors de préparation ; compatibilité des roues et fonctionnement physique restent à éprouver. Workflow F7 46255576602 en cours sur Ubuntu/Windows/macOS ; quatre workflows généraux du même commit 46255580337,46255580406,46255580345,46255580314 en attente lors du relevé. Ne pas confondre contrôle santé CI et recette physique sans Internet. Aucun succès anticipé, aucune modification stable/candidat, aucune publication, verrou conservé jusqu'à exploitation des preuves. | Contrôle terminal | Verrou conservé |

| 2026-11-29 | interactive_assistant | INT-APP-F7-KIT-0001 | Clôture F7_KIT | Rev118 : F7_KIT TECH_VERIFIED dans le périmètre de la recette CI, run 46255576602 sur 9fa74dca0e3b1366c541754ec4dec3fea58cbe4f, trois jobs success : Windows Server 2025 AMD64 / Python 3.12.10 (141323302614), macOS arm64 / Python 3.12.10 (141323302779), Ubuntu x86_64 / Python 3.12.16 (141323302854). Compilation, récupération des deux SHA, roues binaires, installation --no-index, pip check et contrôle local des deux serveurs 8510/8511 réussis sur chaque OS, F7_PREPARED et F7_LOCAL_HEALTH_PASS observés dans chaque journal. Six instances, 43 distributions stable et 50 candidat pour chaque OS ; pip freeze identiques entre OS par version, comparés aux fichiers evidence. Trois archives réellement téléchargées, SHA256 et CRC ZIP contrôlés : macOS 15308250771 5477 octets 3df39668fd10a8968778c3e96a30a0ef3d430a04a839293d2e9b08f4a2d4c822 ; Windows 15308196447 5458 octets 420709ba2ba5b4a092a549cd748e21ac458747166b95c8e8404b9c8881c96568 ; Ubuntu 15307813140 5526 octets 8b508738b8f5c7855890b87bb870426ab44bc8fc98557aa4ef557ada2e87a5a1. 5 fichiers par archive, deux SHA et ports confirmés dans chaque manifeste. Empreintes exigences Windows différentes de POSIX (cause non indépendamment contrôlée ; conversion fins de ligne possible), empreinte registre distincte par préparation, contrôles locaux réussis ; pas d'identité binaire inter-OS revendiquée. Les quatre workflows généraux du commit kit 46255580337,46255580406,46255580345,46255580314 et du checkpoint rev117 46255651442,46255651482,46255651467,46255651459 success, non assimilables aux recettes applicatives. Avertissement dépréciation Node 20 non bloquant. Les archives contiennent manifestes/logs/listes, pas les roues ni le registre. Aucun blocage CI, pas de correction du kit requise par ces essais. Réseau non coupé pendant smoke CI ; santé serveur ne prouve pas navigation et fonctions hors Internet, ni compatibilité de tous postes. F7_PHYSICAL WAIT_HUMAN sur ordinateur du porteur, F1 archive Zenodo et référence hébergée restent non vérifiées, A7/F8 publication BLOCKED jusqu'autorisation distincte. F6/A6/F3 conservés ; aucune modification des deux branches applicatives, admission réelle, publication ou changement scientifique. Verrou libéré. | F7_PHYSICAL / F1_F2 | Aucune publication |

| 2026-11-29 | interactive_assistant | INT-APP-F1-FINAL-0001 | Réservation F1_F2 | Contrôle archive et hébergement | Lecture seule | Aucune publication |

| 2026-11-29 | interactive_assistant | INT-APP-F1-FINAL-0001 | Contrôle F1 et libération | Rev120 : F1 contrôle résiduel en lecture seule. Références GitHub vérifiées par API : tag v0.2.0 f489c91c36df070c0d70a9a52f061276174a2de9 (commit), main b4727bf9f200ee58c7b0920f9f153ef4ae05127d, candidat 09420373213e10951d2fca6239b480022c0a021c, tous inchangés. Release GitHub v0.2.0 publiée le 25/11/2026 22:08:35 UTC, aucun asset ajouté à la release (ne préjuge pas des archives automatiques GitHub). Release, README et CITATION.cff de main concordent sur DOI déclaré 10.5281/zenodo.24544420 ; README indique https://acpa-msmda.streamlit.app/. Accès DOI, fiche Zenodo, API Zenodo et API DataCite indisponibles via outil web ; recherche exacte DOI sans résultat, ne prouve pas inexistence ; recherche ciblée de messages de confirmation après 23/11 sans résultat. Endpoint GitHub deployments non autorisé par connecteur ; docs/privacy-deployment.md renvoie au tableau de bord Streamlit pour vérifier dépôt/branche/logs ; aucune lecture authentifiée de ce tableau de bord, aucun test ni redéploiement production. Concordance indépendante du contenu de l'archive et SHA effectivement servi non établie. Pas de nouvelle répétition automatique des mêmes accès sans information nouvelle ; obtenir export archive + métadonnées et checksum auprès du porteur/Zenodo, et preuve lecture seule de configuration et SHA de déploiement Streamlit. F1_F2 WAIT_HUMAN (F2 acquis), F7_PHYSICAL WAIT_HUMAN, F7_KIT/F6/F3/A6 TECH_VERIFIED maintenus. A7/F8 BLOCKED, publication expérimentale non autorisée. Dossier de synthèse des conditions de réception ajouté ; aucune modification applicative ni publication. Verrou libéré. | F1/F7 preuves du porteur | Aucune publication |

| 2026-11-29 | interactive_assistant | INT-APP-ONLINE-0001 | Réservation préparation en ligne | Deux plateformes indépendantes prioritaires | Aucune release scientifique | |

| 2026-11-29 | interactive_assistant | INT-APP-ONLINE-0001 | Entrée hébergement créée | Rev122 : recentrage explicite du porteur : deux plateformes fonctionnelles en ligne prioritaires aujourd'hui ; soutenance hors périmètre, hors ligne optionnel, Zenodo/reporting secondaires. Mise en ligne contrôlée de la v0.3.0 pour recette par le porteur distincte de publication scientifique (A7/F8 restent bloqués pour release/tag/DOI/publication générale). Branche deploy/v030-preview créée à partir du candidat A6 09420373213e10951d2fca6239b480022c0a021c ; SHA c22b68d546d6b27fdc97d06d21d6f2bbe21dc943 ; app_preview.py lance app.py inchangé, registre temporaire construit depuis snapshots versionnés, assertion 34 pistes et 0 nouvelle recommandation, activation par secret ACPA_HOSTED_PREVIEW=1 uniquement après contrôle d'accès indépendant ; panneau interne forcé OFF, flag opérateur non authentifiant. Aucun changement main ni branche candidate, aucune mise en ligne effectuée. Recette locale de l'entrée dédiée en cours, run 46262196727, deux modes et trois langues, aucune réussite présumée. Streamlit : nouveau service séparé, Python 3.12, entrypoint app_preview.py, sous-domaine proposé acpa-msmda-v3 non réservé ; accès administratif absent dans outils, nécessité action opérateur sur share.streamlit.io. Déployer OFF après recette, configurer visibilité privée, puis activer le flag ; aucun accès public expérimental sans décision dédiée. URL stable documentée mais inaccessible à l'outil web, pas de confirmation disponibilité en ligne ; URL v3 non attribuée. F1/F7 physique ne conditionnent plus préparation du test en ligne ; limites restent documentées. Après preuve CI, demander uniquement action hébergeur nécessaire, puis vérifier les deux services. Verrou conservé jusqu'à lecture des résultats. | Vérification CI | Verrou conservé |
