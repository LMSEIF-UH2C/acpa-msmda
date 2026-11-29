# F7 — Préparation de démonstration de soutenance (V01)

Support opérationnel, non nouvelle justification scientifique. La logique scientifique est dans RAPPORT_SCIENTIFIQUE_EVOLUTIF.md (rev111). Deux plateformes intégrales, pas de versions réduites à E5/E6.

| Parcours | Action à montrer |
|---|---|
| Stable, 8510 | Choisir langue ; contexte EPS fictif endurance, 35 élèves, connexion absente ; sélection d'outil et statut documentaire ; retenir pour scénario ; consulter les modules complémentaires, exporter le scénario ou données |
| Candidat, 8511 | Même socle commun ; ouvrir technothèque expérimentale en local ; diagnostic documentaire, besoins fonctionnels et simulation fictive ; montrer abstention si preuve manquante ; panneau de revue réelle OFF |
| Fonctions communes selon besoins | Cahier journalier, espace enseignant, outils terrain, évaluation formative, mesures et analyses ; distinguer données synthétiques et résultats de thèse |

Avant la soutenance : récupérer les deux SHA exacts et dépendances dans deux environnements Python, démarrer via F3, vérifier navigateur, ports et exports avec données fictives. Tester réellement sur le poste physique, déconnecter Internet seulement après installation et vérifier les parcours essentiels. Le script F3 installe actuellement via pip : ne pas le présenter comme installateur hors Internet. Préparer cache de roues compatible avec OS/Python/architecture, venv et registre avant la coupure ; vérifier ressources locales, pas d'ouverture de liens tiers. Conserver captures de preuve et PDF/JSON déjà générés comme secours si serveur indisponible. Ne pas stocker de données nominatives. Pas de lancement public, de modification stable ni de publication. Essai physique et preuve hors Internet non réalisés ; F7 préparation documentaire uniquement.


## Rev115 — fiche de réception physique (à renseigner)
F6 comparatif réussi ; ne vaut pas essai physique. Reporter : date, OS/architecture, Python, SHA stable/candidat, ports 8510/8511, installation avant coupure, Internet effectivement déconnecté, démarrage des deux serveurs, parcours commun stable, parcours commun candidat, diagnostic et simulation fictive/abstention, export scénario/mesures, ressources locales, secours (captures/PDF/JSON), anomalies et décision. Aucun nom d'élève. Statut F7_PHYSICAL WAIT_HUMAN.

## Révision 117 — kit reproductible
Rev117 : kit F7 créé sur branche recherche uniquement, commit 9fa74dca0e3b1366c541754ec4dec3fea58cbe4f : f7/launch_f7.py, f7/README.md, workflow research-f7-local-kit.yml. Deux clones épinglés, Python 3.12, wheelhouses binaires séparées par plateforme, installation --no-index --no-cache-dir, manifeste SHA256 local des exigences/roues/registre et pip freeze, contrôle du code suivi, ports localhost 8510/8511, avis séparés, registre candidat hors code, revue interne OFF, télémétrie Streamlit désactivée, démarrage sans téléchargement prévu, contrôle santé et arrêt des deux processus. Kit non autonome : Python/Git préinstallés, réseau lors de préparation ; compatibilité des roues et fonctionnement physique restent à éprouver. Workflow F7 46255576602 en cours sur Ubuntu/Windows/macOS ; quatre workflows généraux du même commit 46255580337,46255580406,46255580345,46255580314 en attente lors du relevé. Ne pas confondre contrôle santé CI et recette physique sans Internet. Aucun succès anticipé, aucune modification stable/candidat, aucune publication, verrou conservé jusqu'à exploitation des preuves.
[Guide](f7/README.md) · [Lanceur](f7/launch_f7.py).
