# A6 — Recette interne et sécurité, premier passage V01

Statut : audit statique partiel, A6 non clôturée. SHA applicatif 3b00f41168b7f227f0d9aec11b0faab6dcc6df30. Autorisation du porteur de lancer A6 ; aucun accord de publication ni d'admission réelle déduit. Aucun test actif en production, aucune modification applicative, aucun secret extrait, aucun scan historique ou CVE exécuté. Inventaire Git récursif non tronqué et lecture ciblée des fichiers ci-dessous. Les résultats de la recette A5 sont repris comme preuves antérieures, pas comme nouveaux essais A6.

## Constats à traiter
| ID | Priorité proposée | Constat et preuve | Suite |
|---|---|---|---|
| SEC-01 | Haute si panneau exposé | experimental_entry.py:23–41 et experimental_decision_ui.py:112–143 : flag serveur et confirmation contextuelle; experimental_real_admission.py:146–165 : pin SHA, pas authentification. Aucun accès public non autorisé démontré. | Garder désactivé en public, éprouver isolation/authentification effective avant tout usage réel. |
| SEC-03 | Moyenne préventive | .gitignore:1–10 : pas d'exclusion explicite .env/secrets.toml. Aucun fichier correspondant aux motifs .env*, secrets.toml, id_rsa/id_ed25519, *.pem/*.p12/*.key trouvé dans l'arbre à ce SHA. Ce n'est pas un scan des contenus ou de l'historique. | Scan redacted de l'ensemble des références accessibles puis règles d'exclusion ciblées. |
| SEC-08 | Moyenne, intégrité du classement | feedback.py:25–45 : déduplication par dictionnaire de session; pages/4_Technologies_Reelles.py:32–47,166–168 : agrégation utilisée dans recommandation historique; real_catalog.py:144–145 : bonus borné à ±6 points avant saturation, match_pending_tools:69–70 tri par votes. Risque de contributions répétées entre sessions, non établi comme attaque réelle. Aucune altération du cadre scientifique ni de l'admission expérimentale établie. | Vérifier sur deux sessions isolées avec stockage temporaire; proposer séparation avis communautaires et rang scientifique, sans changer la version stable. |
| SEC-08b | À vérifier | experimental_decision_ui.py:143 : clé checkbox constante; si le dossier change pendant une session, vérifier réinitialisation de la confirmation. Aucun contournement démontré. | Tester changement de contexte/pin, consentement explicite lié au dossier. |

## Matrice initiale des douze domaines
| Domaine | État | Éléments examinés et preuve manquante |
|---|---|---|
| SEC-01 | FINDING_CONDITIONAL | Séparation par défaut et pin testés A5; contrôle d'accès effectif non établi. |
| SEC-02 | NEEDS_CHECK | Session déclarée dans pages et session_context.py; isolement intersession et caches à éprouver. |
| SEC-03 | FINDING_PREVENTIVE | Arbre courant sans candidats nommés selon motifs ciblés; historique/contenu non scannés. |
| SEC-04 | NEEDS_CHECK | Versions épinglées; public-web-demo.yml:12–25 installe et teste; audit dépendances et permissions CI non exécutés. |
| SEC-05 | CONTROL_PRESENT | teacher_workbooks.py:76–119 limites 10 MiB/150 MiB/100 entrées, macros/liens/formules rejetés; teaching_photos.py:5–24 JPEG/PNG, 5 MiB/20 Mpx et réencodage; formative_backup.py:46–67 taille/schéma. Autres entrées et essais spécifiques à couvrir. |
| SEC-06 | CONTROL_PRESENT | teacher_workbooks.py:38–46 force chaînes XLSX en texte; report_xlsx:213–234 convertit colonnes numériques explicites. longitudinal.py:13–40 codes alphanumériques, date, valeur finie, unité du registre; export_long_csv:56–61 écrit directement les lignes. Vérifier provenance de toutes les valeurs et autres exports, pas de vulnérabilité CSV confirmée. |
| SEC-07 | NEEDS_CHECK | Requêtes paramétrées du registre déjà relevées; audit des identifiants, HTML et chemins non exhaustif. |
| SEC-08 | FINDING_RISK | A5 18/18 et 5 empreintes OK; risques d'intégrité des avis historiques et changement de contexte ci-dessus. |
| SEC-09 | NEEDS_CHECK | Certaines bornes fichiers et lignes présentes; budgets de calcul, entrées pathologiques et concurrence non éprouvés. |
| SEC-10 | NEEDS_CHECK | Documentation confidentialité existante; traitement effectif photos, dictée, logs, hébergement à vérifier. |
| SEC-11 | CONTROL_PRESENT | tests/test_teacher_workbooks.py:24–69 comprend roundtrip, formule rejetée, format; recette A6 de restauration à exécuter. |
| SEC-12 | BLOCKED | A6 non achevée, pas de publication autorisée. |

Aucune notation globale de sécurité. CONTROL_PRESENT signifie contrôle observé dans le code, pas preuve d'efficacité globale. Priorités provisoires à confirmer par tests locaux et scénario de déploiement. Aucune vulnérabilité critique confirmée, aucune absence de vulnérabilités revendiquée. Les vérifications utilisent des données construites, sans noms ni secrets. Prochain bloc : audit historique et dépendances à date, vérification isolée de deux sessions, tests d'import/export et d'intégrité; corrections ciblées seulement après présentation des constats et accord selon gouvernance.

Références : [plan A6](PLAN_AUDIT_SECURITE_A6_V01.md), [OWASP ASVS](https://owasp.org/projects/ASVS/), [OWASP File Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html), [pip-audit](https://github.com/pypa/pip-audit), [recette A5](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46192062868).

## Vérifications isolées déclenchées
A6 : commit 5750a31ae63e686dc22154ba4828181b1634ed53 ajoute exclusivement workflow experimental-security-a6.yml et deux scripts de test (aucun code métier). Gitleaks 8.30.1 officiel, archive Linux SHA256 épinglé d'après métadonnées release ; checkout profondeur complète et git --all, compte refs/commits, redaction 100%, seuls comptes par règle publiés (pas secret, chemin ou ligne). Périmètre refs récupérées, pas toutes références supprimées, faux négatifs possibles. pip-audit 2.10.1, service PyPI, liste épinglée requirements.txt sans résolution, couverture des paquets déclarés et inconnus contrôlée; pas audit OS ni dépendances non déclarées. Jobs isolés : deux instances Streamlit AppTest, contexte activité/effectif, pas deux clients WebSocket réels ; votes via deux dictionnaires de session et stockage temporaire, preuve de périmètre de déduplication seulement ; relance tests Excel, photo, données longitudinales, sauvegardes journal et admission expérimentale. Aucun test public, aucun secret publié, aucun correctif métier ni admission réelle. Résultats à vérifier avant conclusion; scans non nuls ou incomplets bloquent succès de job. A7 demeure bloquée.

- [Tests ACPA MSMDA](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46195718342) — in_progress/pending
- [Mobile navigation REC-Y002](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46195718403) — in_progress/pending
- [Independent R validation](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46195718321) — in_progress/pending
- [Public web demo](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46195718331) — in_progress/pending
- [A6 isolated security verification](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46195713403) — in_progress/pending

## Résultats du premier audit exécutable
A6 résultats 46195713403 : 4/4 régressions générales réussies, job scans FAIL (avis réels), job tests FAIL (harnais). Gitleaks 8.30.1 : 88 refs, 757 commits accessibles, non shallow, 0 correspondance, pas preuve absence de secret. pip-audit 2.10.1 PyPI : 43/43 paquets, 80 lignes avis, 61 identifiants paquet-avis distincts (59 Pillow 11.3.0, 2 Streamlit 1.52.0), alias inter-ID et exploitabilité non établis. Dossiers de preuve AUDIT_A6_SCANS_V01.json ; archives référencées, empreintes déclarées non recalculées. AppTest activité/effectif isolés PASS borné ; vote même session rejeté, deux dictionnaires distincts agrégat 2 confirmé ; pas test deux navigateurs, pas attaque réelle. Excel 9/9, photo 2/2 ; longitudinal erreur import acpa_msmda, deux suites suivantes non lancées. RET-021 : harnais PYTHONPATH et arrêt prématuré corrigés, cinq suites poursuivies avec échec final si une suite échoue ou zéro test. SEC-04 : versions correctives minimales incompatibles entre elles (Streamlit 1.54.0 Pillow<13) ; candidat Pillow13.0.0/Streamlit1.67.0 compatible selon métadonnées, non testé jusqu'ici, nouveau workflow isolé Python3.12/3.14, pip check, freeze, scan complet résolu, suite générale. Commit 523c00c3ba2aa8f9a2850ceef6c7c6a83dc70c7b uniquement deux workflows; requirements et code métier inchangés. Nouvelle architecture ASGI et dépendances supplémentaires à vérifier; recette navigateur nécessaire avant adoption. Aucun patch métier, aucune publication ni admission réelle. A6 reste ouverte.

- [Independent R validation](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46196842215) — completed/success
- [Mobile navigation REC-Y002](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46196842191) — in_progress/pending
- [Tests ACPA MSMDA](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46196842184) — in_progress/pending
- [Public web demo](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46196842194) — in_progress/pending
- [A6 candidate dependency upgrade](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46196838316) — in_progress/pending
- [A6 isolated security verification](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46196838220) — completed/failure

## Candidat de mise à niveau : deuxième passage
A6 : run 46196838316, candidat Pillow13.0.0/Streamlit1.67.0 installé avec pip check réussi et requirements originaux intacts sous Python3.12/3.14. pip-audit annonce No known vulnerabilities found sur les deux freezes résolus (logs relus; artefacts et couverture exacte non revérifiés ici). Régressions 319/321 chacune, 638/642 exécutions; deux échecs identiques sur comptage de graphiques Lab. Source officielle Streamlit confirme changement de type enqueue arrow_vega_lite_chart (1.52) vers vega_lite_chart (1.67); hypothèse du harnais à confirmer par retest, pas preuve de rendu réel. RET-022 : tests acceptent les deux types, seuils graphiques inchangés; commit fe765d1d6b63184bb939b0e8e58d33d40f743877 modifie seulement deux fichiers de tests et workflow candidat, ajoute parcours navigateur A2/A5 dans chaque environnement (Chromium/WebKit, FR/AR/EN, preuve d'intégrité), versions non adoptées. RET-021 : job isolé du run 46196838220 réussi, 49/49 tests ciblés (9 Excel,2 photo,6 longitudinal,4 journal,28 moteur expérimental), deux AppTest contexte borné et déduplication votes par session observée; scan baseline reste en échec. Quatre régressions générales réussies au SHA précédent. Voir AUDIT_A6_CANDIDATE_DEPENDENCIES_V01.json. Aucun changement moteur ni requirements ni main; A6 ouverte, aucune admission réelle ni publication.

- [Tests ACPA MSMDA](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46198569253) — in_progress/pending
- [Mobile navigation REC-Y002](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46198569223) — in_progress/pending
- [Public web demo](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46198569224) — in_progress/pending
- [Independent R validation](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46198569220) — completed/success
- [A6 candidate dependency upgrade](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46198564440) — in_progress/pending

## Troisième passage candidat
A6 : run 46198564440 terminal ; 4/4 régressions baseline success. Candidat Python3.12/3.14 : 642/642 tests, 36/36 dual-entry, 12/12 contrôles décisionnels inclus, 2/2 empreintes registre dual-entry, scan 2/2 sans avis. Panneau interne 12/36 PASS (invalid_pin), 24/36 FAIL avant confirmation, empreintes finales non atteintes. Archives 15284727739 et 15284484333 téléchargées, SHA256 recalculés conformes b9461d36a5196888cea5e6c952d78777984ca83d768965812cef7de06fb50c9e et 0eac91b52cfc70c9408241f0384bfb301bb1e0829f77a019334f1dc4d2d701cd, CRC OK, 12 HTML échec chacune. Freeze identique 50 paquets, SHA 7a9f9f743eca3eea825f90398b405393e53538448518e64638c147e0c460a939, égalité exacte des 50 noms normalisés et versions dans chaque rapport pip-audit, 0 ignoré et 0 avis. RET-022 résolu au périmètre test AppTest, pas preuve de rendu réel des graphiques Lab. RET-023 : DOM archivé confirme React Aria label[data-react-aria-pressable=true] avec div indicateur visible au lieu de BaseWeb label[data-baseweb=checkbox] > span. Commit a8c39d66981daca01080bb70ac898f5eb9f3a84e : adaptation harnais aux deux DOM, tap/état/activation et critères inchangés ; sept dépendances supplémentaires épinglées dans candidat (anyio4.16.0, h11 0.16.0, itsdangerous2.2.0, python-multipart0.0.34, starlette1.10.0, uvicorn0.55.0, websockets17.4), empreinte freeze et couverture audit 50/50 exactes exigées. Aucun changement requirements ou moteur; A6 ouverte, SEC-04 non clos, pas de publication/admission. Retest à vérifier.

- [Mobile navigation REC-Y002](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46199779049) — in_progress/pending
- [Tests ACPA MSMDA](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46199779033) — in_progress/pending
- [Public web demo](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46199778995) — in_progress/pending
- [Independent R validation](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46199778990) — completed/success
- [A6 candidate dependency upgrade](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46199775208) — in_progress/pending
- [A5 internal review panel acceptance](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46199775178) — in_progress/pending

## Quatrième passage candidat
A6 run 46199775208 terminal failure : candidats Python3.12/3.14 642/642 tests, couverture audit exacte 50/50 par environnement sans avis, dual-entry réussi dans les deux. Panneau 18/18 (3.12) et 16/18 (3.14) ; échecs Chromium AR empty/positive : indicateur trouvé et tap exécuté, mais checkbox reste unchecked. Empreintes finales 5/5 sous 3.12, non atteintes sous 3.14. Archive 15285202099 téléchargée, CRC OK, SHA256 local f82907f45d690283e33a03e8bac45f0e4db909f380e924aa4d23e8c4f629f2b2, concordance avec log true ; deux HTML inspectés, input non coché, label React Aria et texte visibles dans DOM. Cause exacte non établie, RET-023 ouvert. Baseline panneau 18/18 et 5 empreintes OK (46199775178). Baseline mobile 46199779049 échec AppTest 15/17, créneau invalide puis 0 séance; code page time_input sans valeur explicite et test ne fixe pas l'heure, validation interdit dépassement minuit. Hypothèse dépendance horloge runner tardive à confirmer, RET-024 ouvert. Commit aa5104ad50ea581fcc6e367b382395bd2fd8c529 modifie exclusivement scripts de recette : React Aria tap du label visible plutôt que carré décoratif étroit, capture géométrie hit-test, anciennes assertions et scénario BaseWeb maintenus; horaire scolaire fixe 08:00 dans test journal. Pas de contournement ni fallback, aucun changement métier/requirements/main. Retests à vérifier, adoption non réalisée, A6 ouverte.

- [Public web demo](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46200393969) — in_progress/pending
- [Tests ACPA MSMDA](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46200393968) — in_progress/pending
- [Mobile navigation REC-Y002](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46200393972) — in_progress/pending
- [Independent R validation](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46200393994) — in_progress/pending
- [A5 internal review panel acceptance](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46200389470) — in_progress/pending
- [A6 candidate dependency upgrade](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46200389487) — in_progress/pending
