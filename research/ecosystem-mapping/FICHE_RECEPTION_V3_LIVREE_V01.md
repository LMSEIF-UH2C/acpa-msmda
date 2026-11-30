# Fiche de réception — ACPA/MSMDA v3 livrée

30 novembre 2026 — document de contrôle technique et pratique, non validation scientifique ni autorisation de publication. Données fictives exclusivement.

## 1. Références de livraison

| Référence | SHA / résultat |
|---|---|
| v2 stable maintenue | b4727bf9f200ee58c7b0920f9f153ef4ae05127d |
| A6 accepté (historique) | 09420373213e10951d2fca6239b480022c0a021c |
| v3 livrée (deploy/v030-preview) | 58fa46f9b5c0d481bf836560c8df729b67c24b6d |
| Retour arrière à préparer si nécessaire | 34fa55704e3da3a232e2a38833c925da1ed4baa1 |
| PR83 | fusionnée ; fast-forward CAS |
| Recette avant fusion | [46319493072](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46319493072), ON/OFF success, 350 tests distincts dans chaque mode |
| Recette après fusion | [46319759456](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46319759456), ON/OFF success, 350 tests dans chaque mode |
| Profil F7 v3 | [46327170959](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46327170959), 3/3 jobs success, six démarrages localhost ; réception physique non réalisée |

Les deux recettes du même SHA représentent 1 400 exécutions de 350 tests distincts. Ne pas les présenter comme 1 400 méthodes distinctes, ni comme une validation de l'efficacité pédagogique. Les tests navigateur couvrent navigation FR/AR/EN, largeur 390 px et 320 px en mode ON, saisie FR de bout en bout, visibilité du composant de dictée, contrôle de route OFF et simulation fictive. Le parcours arabe/anglais intégral avec soumission et le microphone physique ne sont pas attestés par ce script. Les erreurs simulées TypeError dans les tests du laboratoire servent à vérifier la conservation des tableaux/exports après panne graphique (tests/test_lab_results.py et tests/test_lab_runtime.py).

Artefacts après fusion, métadonnées GitHub vérifiées (ZIP non téléchargés indépendamment) :
- [ON 15333337415](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46319759456/artifacts/15333337415) — sha256:15bd9c645eec0a53ba4101db962b9926103d52ad3c54fc87a02918156d5c42da
- [OFF 15333531833](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46319759456/artifacts/15333531833) — sha256:a18f765f67cae9efc2613ddcfe1ff61116f6bc083fa6b369251a11a69b6efa68

## 2. Réception sur les appareils réels

Date et heure : à renseigner. OS / navigateur / appareil : à renseigner. SHA effectivement servi : à renseigner depuis le tableau de bord ou logs authentifiés (la seule couleur de l'interface ne constitue pas une preuve de SHA). Vérifier dépôt, branche deploy/v030-preview, entrée app_preview.py, Python 3.12, et restriction d'accès avant ON. Ne pas partager de secrets. L'accès aux deux URL depuis l'outil d'intervention retourne DisabledError : disponibilité réelle et visibilité non vérifiées.

| ID | Action | Attendu | État physique |
|---|---|---|---|
| R01 | Ouvrir [v2](https://acpa-msmda.streamlit.app/) et [v3](https://acpa-msmda-v3.streamlit.app/) séparément | Deux instances distinctes, v2 préservée, v3 synchronisée au SHA ci-dessus | NON TESTÉ |
| R02 | Sur iPhone, ouvrir Explorer / Sélectionner puis Combiner et revenir | Cinq onglets, vert/bleu distincts, pas de défilement horizontal ou compteur interne | NON TESTÉ |
| R03 | Soumettre F03/F05/F10 obligatoires ; F06/F04/F02/F01 facultatifs ; 0 DH, 30 appareils, Internet autorisé | Pistes et alternatives réelles, sources, limites explicites ; aucun coût, conformité ni couverture validés par simple correspondance | NON TESTÉ |
| R04 | Même cas, famille iPhone/iPad, puis Android si disponible | Composition d'une seule famille, pistes partielles autorisées | NON TESTÉ |
| R05 | Un appareil, 0 DH, sans Internet ; puis aucun appareil | Pistes hors ligne annoncées, aucune piste si zéro appareil | NON TESTÉ |
| R06 | Écrire en FR, AR et EN puis dicter une demande fictive ; confirmer le formulaire | Saisie modifiable, aucune mutation automatique du contexte partagé ; aucune donnée d'élève | NON TESTÉ |
| R07 | Mesures fictives, analyse, graphique et export ; studio et cahier journalier | Modules conservés et export utilisable | NON TESTÉ |
| R08 | Tableau de bord de l'hébergeur : vérifier restriction d'accès et SHA servi | Accès contrôlé confirmé ; panneau de revue interne désactivé ; aucune modification v2 | NON TESTÉ |
| R09 | Préparer le profil F7 v3 sur le poste, couper réellement Wi-Fi/Ethernet et démarrer sur 8510/8511 | Deux serveurs localhost et parcours essentiels/exports disponibles sans réseau, liens tiers non ouverts | NON TESTÉ |

Consigner date, captures sans données personnelles, PASS/FAIL/NON TESTÉ, anomalie et correction. Les statuts d'acceptation humaine ne changent pas sans preuve. Ne pas ouvrir de données réelles ou filmer des élèves pour tester les outils.

## 3. Contrôle documentaire ciblé du résultat FR (30/11/2026)

Les trois pistes ci-dessous sont celles de la recette du moteur et non des outils nouvellement admis. Consultation des pages officielles ; aucune installation, test de licence marocaine ou validation de terrain.

| Piste | Ce que la documentation permet de dire | Limite pour le scénario 0 DH |
|---|---|---|
| Alpha Progression | Suivi manuel de musculation, mesures, vidéos et export CSV gratuits annoncés ; graphiques et évaluations avancées Pro | F03/F10 restent contextuels ; diagnostic EPS et suivi collectif non établis. Ne pas assimiler un suivi individuel à une évaluation scolaire. |
| Interval Timer X | Minuteur d'intervalles, compteur et routines ; export/import, combinaisons illimitées et options avancées premium | F05/F06 plausibles pour organiser le temps de pratique ; la mesure de performance individuelle, l'accessibilité, le coût exact et la capacité collective restent inconnus. |
| CoachNow | Analyse vidéo, communication et stockage avec abonnements et essai de 7 jours annoncés | Gratuité durable pour F04 non démontrée ; piste conditionnelle, à écarter d'une composition déclarée compatible 0 DH tant que coût nul et contraintes ne sont pas établis. |

Sources : [guide éditeur Alpha Progression](https://alphaprogression.com/en/blog/alpha-progression-guide), [fiche App Store Interval Timer X](https://apps.apple.com/us/app/interval-timer-x-workout-timer/id1448144846?platform=ipad), [tarifs CoachNow](https://coachnow.com/pricing). Les déclarations d'éditeurs ne constituent pas une validation indépendante.

Décision de réception : conserver les pistes exploratoires comme telles. Le budget par fonction, l'évaluation diagnostique spécifique à l'EPS et la capacité simultanée ne sont pas validés ; ne pas présenter la composition comme immédiatement opérationnelle à 0 DH. Aucune modification du moteur, de la fiche catalogue ni du registre d'admission dans cette passe ; une correction algorithmique ultérieure nécessiterait une règle généralisable, des données de coût par fonction et une nouvelle recette du SHA.

## 4. Démarrage local — référence récente

Consulter [f7/README.md](f7/README.md) et utiliser le nouveau profil explicite `v3` dans un dossier distinct. Le profil A6 reste disponible. Le kit démarre app.py sur localhost avec registre préparé avant la coupure. La recette hébergée ON/OFF et les contrôles de santé locaux ne prouvent pas la coupure réelle du réseau.

Les jalons A7/F8 et la validation confirmatoire de recherche restent inchangés.


## Rev143 — clôture de réception technique complémentaire (30/11/2026)
Le profil local v3, ajouté au SHA de coordination d4aabfac844ecbefc50dd857aa73c833f81992b8, a réussi le [workflow F7 46327170959](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46327170959) : 3/3 jobs terminaux success (macOS 141548542224, Ubuntu 141548542480, Windows 141548542492). Journaux relus : checkout b4727bf et 58fa46f sur les trois OS, pip check sans dépendance cassée, F7_PREPARED et F7_LOCAL_HEALTH_PASS, ports 8510 et 8511 chacun (6 démarrages). Installation depuis wheelhouse avec --no-index, mais réseau non coupé physiquement lors du smoke CI ; santé serveur ne prouve pas le rendu des pages ou les exports hors réseau. Le profil historique A6 et ses preuves restent distincts. Artefacts F7 : [macOS 15335728494](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46327170959/artifacts/15335728494) sha256:87c18efb38a035caa5e138d3aecd393335ae421fc00fc937824c1286d15140bd ; [Ubuntu 15336277602](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46327170959/artifacts/15336277602) sha256:a6d4bb286a2dc4c28cbe93f3c7a6b75eee99d0539a2a350d939c9d797bff0188 ; [Windows 15336547627](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46327170959/artifacts/15336547627) sha256:b3e80b404122d82e000cfd1e183e0333ffb0e9bdd3d0340ba3522630ab743811. Métadonnées vérifiées, ZIP non relus indépendamment. [Fiche de réception](FICHE_RECEPTION_V3_LIVREE_V01.md) R01–R09 : NON TESTÉ physiquement. Post-promotion 46319759456 success, main, intégration A6 et deploy inchangés. La limite documentaire de coût par fonction (CoachNow notamment) reste ouverte ; aucune modification des recommandations ou admission scientifique. F7_PHYSICAL et ONLINE_V3_HOST WAIT_HUMAN, F1_F2 WAIT_HUMAN, A7/F8 BLOCKED. Aucun nouveau workflow scientifique lancé, verrou libéré.


## Rev149 — promotion de la dernière correction Combiner (30/11/2026)
PR84 fusionnée par fast-forward CAS non forcé de 58fa46f9b5c0d481bf836560c8df729b67c24b6d à 51781611b0bb3524daba432bde63c7e544575c76. La branche deploy/v030-preview est identique au SHA testé. Main b4727bf9 et A6 09420373 inchangés. Recette exacte [ON/OFF](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46338284141) terminal success : 357 tests distincts exécutés dans chaque mode (714 exécutions), jobs 141583612244 ON et 141583612803 OFF ; [R](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46338289552) et [Web](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46338289606) success. Artefacts ON 15341022320 sha256:d746f0631caa39f5d7ac25f3df0f6009ddea0601376d830016f7739e76c81ada ; OFF 15340602888 sha256:05ee64a84f099dd20427fdfcae4f02705b9252768857ea1b3faff5c7204b12ab ; métadonnées vérifiées, ZIP non relus. Run redondant post-promotion 46338612294 in_progress/non terminal.

Évolution observée et conservée : fc915d3c (352 tests par mode) a fait remonter kitesurf et Onform ; 49ec85e8 (355 tests par mode) a retiré ces deux pistes à 0 DH, mais a encore assimilé notation et diagnostic ; 9ebb3edd (356 tests par mode) a fait remonter GPS Diagnostic: Satellite Test par ambiguïté du mot isolé « diagnostic ». Le candidat final retire ce terme isolé, exige des indices explicites de test/diagnostic pour F03, maintient les associations faibles à part, reprend les exclusions C13 et C6, et filtre les titres spécialisés sans APS compatible. Les tests synthétiques couvrent ces cas et l'abstention ; aucune modification du catalogue ni admission scientifique. Coût par fonction documenté pour quatre identités App Store (Alpha Progression, Interval Timer X, CoachNow, Onform), coût par séance toujours non vérifié. Le socle de dépendances est strictement identique à A6 (blob requirements.txt 9acbb6e29ae98bdcd9dcc34dd06b8c0a8b7e749b). Aucun audit exhaustif de sécurité indépendant supplémentaire ni test de charge effectué sur ce SHA ; la recette locale vérifie notamment le mode OFF et la revue interne désactivée.

Cas réel en ligne 0 DH, 30 appareils, sans APS ou plateforme imposés : FR/AR/EN, trois indices fonctionnels distincts (F03 Beep Test, F05 Just Another Workout Timer, F10 Teachers Desktop grade book), famille Android ; F01/F02/F04/F06 non couverts dans la composition principale. Alternative iOS : Beep Test Leger, ChronoSport (ou Timer for Workouts - Repeat en AR), 5/3/1 Workout logger. Sources officielles identifiées en lecture : https://play.google.com/store/apps/details?id=rudy.android.beep (test navette chronométré, pas un diagnostic de toute APS), https://f-droid.org/packages/com.blockbasti.justanotherworkouttimer/ (minuteur libre), https://play.google.com/store/apps/details?id=com.app.teachersdesktop (carnet de notes, gratuité Android annoncée), https://apps.apple.com/us/app/beep-test-leger/id1591739721, https://apps.apple.com/us/app/chronosport-workout-timer/id808810930, https://apps.apple.com/us/app/5-3-1-workout-logger-531/id1114435690 (ce dernier lien catalogue, non relu indépendamment). Les deux anciens pointeurs Aptoide demeurent dans le catalogue, aucune installation ni recommandation d'installation depuis Aptoide. La concordance par package a été retrouvée sur Google Play pour ces deux outils. Les déclarations éditeur ne prouvent ni coût total à 0 DH, ni compatibilité effective des 30 appareils, confidentialité, accessibilité ou usage scolaire. Hors ligne annoncé et un appareil : F03 explicitement manquant ; zéro appareil : aucune composition. Le cas sans APS n'établit pas une recommandation du test navette pour toute APS. Résultats lexicaux et documentaires, pas validation de l'efficacité ni couverture opérationnelle. Les essais navigateur locaux sont FR complet, AR/EN navigation, 320/390 px, micro présent mais non éprouvé physiquement. Gel du périmètre fonctionnel retenu pour réception, sans prétendre résoudre tous les défauts de documentation du catalogue. A7/F8 restent bloqués, aucune release/tag/Zenodo ou modification visibilité.

Référence de réception actualisée : le SHA de livraison est désormais 51781611b0bb3524daba432bde63c7e544575c76, remplace uniquement la référence active de rev143 ; R01–R09 demeurent NON TESTÉ physiquement. Utiliser le profil local v3-final, pas le profil historique v3.
