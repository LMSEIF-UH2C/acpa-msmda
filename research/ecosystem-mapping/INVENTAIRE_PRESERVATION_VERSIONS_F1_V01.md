# F1 — Inventaire de préservation des versions (V01)

Contrôle du 29 novembre 2026, en lecture seule. Aucun changement de main, tag, déploiement, archive ou publication.

| Référence | SHA résolu par GitHub | Statut |
|---|---|---|
| tag v0.2.0 | f489c91c36df070c0d70a9a52f061276174a2de9 | Référence historique, ne pas déplacer |
| main stable | b4727bf9f200ee58c7b0920f9f153ef4ae05127d | Référence stable maintenue ; révision hébergée non vérifiée |
| integration/ecosystem-v030 / PR82 | 09420373213e10951d2fca6239b480022c0a021c | Candidat A6 accepté, non publié |

[Comparaison tag…main](https://github.com/LMSEIF-UH2C/acpa-msmda/compare/f489c91c36df070c0d70a9a52f061276174a2de9...b4727bf9f200ee58c7b0920f9f153ef4ae05127d) : 7 commits en avance, 0 en retard, 5 fichiers modifiés (CITATION.cff, README.md, data/translations.json, src/acpa_msmda/visual_bank.py, tests/test_lab_illustrations.py). Le tag contient version 0.2.0 et date 25 novembre 2026, sans DOI ; main contient DOI 10.5281/zenodo.24544420 dans CFF. Le candidat reste 39 commits en avance sur main, 0 en retard, 63 fichiers au compare API ; le versionnement machine reste 0.2.0 à ce SHA.

Le DOI indiqué dans CFF est [10.5281/zenodo.24544420](https://doi.org/10.5281/zenodo.24544420). Accès web direct DOI et release GitHub échoué (outil inaccessible/cache miss). Ne pas déduire la concordance exacte du ZIP Zenodo avec le tag, ni l'identité du service Streamlit avec main, du seul CFF. Vérifier archive et empreinte, métadonnées Zenodo, et référence effective de l'hébergeur par accès autorisé en lecture seule ; ne pas tester production ni déployer. Préparer ensuite une archive locale reproductible des références exactes, environnements et notices. Aucun ZIP source téléchargé ni reconstitué dans cette intervention.

Conclusion : inventaire Git vérifié, préservation des références documentée ; F1 partielle, archive et hébergement restent à vérifier.

## Révision 109
Nouvelle tentative DOI et Zenodo non accessible ; aucune concordance archive/service confirmée.

## Rev113
Nouvelle tentative DOI et API Zenodo non accessible ; aucune concordance archive/hébergement confirmée.


## Rev115
Nouvel accès direct au DOI et à l'API Zenodo indisponible ; aucune vérification indépendante de l'archive ni de la révision hébergée. F1 reste partielle.

## Révision 120 — contrôle résiduel
Rev120 : F1 contrôle résiduel en lecture seule. Références GitHub vérifiées par API : tag v0.2.0 f489c91c36df070c0d70a9a52f061276174a2de9 (commit), main b4727bf9f200ee58c7b0920f9f153ef4ae05127d, candidat 09420373213e10951d2fca6239b480022c0a021c, tous inchangés. Release GitHub v0.2.0 publiée le 25/11/2026 22:08:35 UTC, aucun asset ajouté à la release (ne préjuge pas des archives automatiques GitHub). Release, README et CITATION.cff de main concordent sur DOI déclaré 10.5281/zenodo.24544420 ; README indique https://acpa-msmda.streamlit.app/. Accès DOI, fiche Zenodo, API Zenodo et API DataCite indisponibles via outil web ; recherche exacte DOI sans résultat, ne prouve pas inexistence ; recherche ciblée de messages de confirmation après 23/11 sans résultat. Endpoint GitHub deployments non autorisé par connecteur ; docs/privacy-deployment.md renvoie au tableau de bord Streamlit pour vérifier dépôt/branche/logs ; aucune lecture authentifiée de ce tableau de bord, aucun test ni redéploiement production. Concordance indépendante du contenu de l'archive et SHA effectivement servi non établie. Pas de nouvelle répétition automatique des mêmes accès sans information nouvelle ; obtenir export archive + métadonnées et checksum auprès du porteur/Zenodo, et preuve lecture seule de configuration et SHA de déploiement Streamlit. F1_F2 WAIT_HUMAN (F2 acquis), F7_PHYSICAL WAIT_HUMAN, F7_KIT/F6/F3/A6 TECH_VERIFIED maintenus. A7/F8 BLOCKED, publication expérimentale non autorisée. Dossier de synthèse des conditions de réception ajouté ; aucune modification applicative ni publication. Verrou libéré.



## Rev142 — preuve post-fusion et réception pratique
Recette post-promotion terminale success (350/350 ON et OFF, même SHA 58fa46f9b5c0d481bf836560c8df729b67c24b6d, total pré/post 1400 exécutions). Traces d'exceptions du laboratoire injectées dans tests/test_lab_results.py et tests/test_lab_runtime.py ; aucune panne inattendue déduite. Deux artefacts post-fusion 15333337415, 15333531833 : digests déclarés, ZIP non relus. [Fiche de réception](FICHE_RECEPTION_V3_LIVREE_V01.md) ajoutée (R01–R09 non testés physiquement) ; contrôle documentaire des trois pistes FR : Alpha Progression suivi manuel gratuit annoncé mais graphiques/évaluation avancés Pro, Interval Timer X fonctions de base et premium, CoachNow abonnements et essai 7 jours ; gratuité durable non démontrée et aucune admission. Accès Streamlit direct DisabledError, SHA servi/visibilité inconnus ; ne pas attribuer à une panne des instances. Kit F7 profil v3 : [run 46327170959](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46327170959) en cours. Aucune modification main/deploy/catalogue.

## Rev143 — clôture de réception technique complémentaire (30/11/2026)
Le profil local v3, ajouté au SHA de coordination d4aabfac844ecbefc50dd857aa73c833f81992b8, a réussi le [workflow F7 46327170959](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46327170959) : 3/3 jobs terminaux success (macOS 141548542224, Ubuntu 141548542480, Windows 141548542492). Journaux relus : checkout b4727bf et 58fa46f sur les trois OS, pip check sans dépendance cassée, F7_PREPARED et F7_LOCAL_HEALTH_PASS, ports 8510 et 8511 chacun (6 démarrages). Installation depuis wheelhouse avec --no-index, mais réseau non coupé physiquement lors du smoke CI ; santé serveur ne prouve pas le rendu des pages ou les exports hors réseau. Le profil historique A6 et ses preuves restent distincts. Artefacts F7 : [macOS 15335728494](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46327170959/artifacts/15335728494) sha256:87c18efb38a035caa5e138d3aecd393335ae421fc00fc937824c1286d15140bd ; [Ubuntu 15336277602](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46327170959/artifacts/15336277602) sha256:a6d4bb286a2dc4c28cbe93f3c7a6b75eee99d0539a2a350d939c9d797bff0188 ; [Windows 15336547627](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46327170959/artifacts/15336547627) sha256:b3e80b404122d82e000cfd1e183e0333ffb0e9bdd3d0340ba3522630ab743811. Métadonnées vérifiées, ZIP non relus indépendamment. [Fiche de réception](FICHE_RECEPTION_V3_LIVREE_V01.md) R01–R09 : NON TESTÉ physiquement. Post-promotion 46319759456 success, main, intégration A6 et deploy inchangés. La limite documentaire de coût par fonction (CoachNow notamment) reste ouverte ; aucune modification des recommandations ou admission scientifique. F7_PHYSICAL et ONLINE_V3_HOST WAIT_HUMAN, F1_F2 WAIT_HUMAN, A7/F8 BLOCKED. Aucun nouveau workflow scientifique lancé, verrou libéré.
