# F3 — Préparation de deux instances indépendantes (V01)

Préparation autorisée, aucune publication. Stable main b4727bf9f200ee58c7b0920f9f153ef4ae05127d (tag historique distinct f489c91c36df070c0d70a9a52f061276174a2de9) ; candidat accepté 09420373213e10951d2fca6239b480022c0a021c.

Deux clones détachés, environnements Python 3.12 séparés, exigences propres à chaque SHA, avis distincts, registre candidat dans espace extérieur au code. Écoute localhost 8510/8511, stable expérimental OFF, candidat expérimental ON pour démonstration locale autorisée, revue interne OFF sur les deux. Aucun accès public, aucune admission réelle, aucune donnée réelle. Version machine encore 0.2.0 dans les sources ; identifier candidat par SHA.

Scripts f3/launch_f3_local.sh (POSIX, workspace vide, Python 3.12, git et curl) et f3/check_f3_dual.py (Playwright, Chromium/WebKit). CI isolée, 12 parcours (2 versions × 2 navigateurs × 3 langues), ouverture expérimentale candidat et absence sur stable, panneau interne absent sur candidat, empreinte registre et fichiers suivis. Installation réseau : ne prouve pas le démarrage hors Internet, test physique ou isolation complète des sessions. F6 reste séparée.

Commande après récupération du script et checkout contenant les deux SHA : bash launch_f3_local.sh /chemin/checkout /chemin/nouveau-dossier-vide. Ne pas exécuter sur hébergement public. Arrêt des deux serveurs à la sortie. Aucune modification applicative ; anciennes dépendances stable testées localement sur données fictives, pas de nouvel audit de sécurité.

## Recette CI déclenchée
Rev110 : workflow F3 dual-version local preparation déclenché sur SHA recherche 5d45fd02a83f286c5665d9a54941bc0f8fc5d910, run 46251538375. Quatre workflows généraux de PR recherche également déclenchés (ne pas les assimiler à des tests du candidat applicatif). Statuts observés : Tests ACPA MSMDA 46251542151 in_progress; Mobile navigation REC-Y002 46251542197 in_progress; Public web demo 46251542324 in_progress; Independent R validation 46251542176 in_progress; F3 dual-version local preparation 46251538375 in_progress. F3 non validée avant contrôle des preuves ; verrou conservé et références enregistrées. F1 partielle, F2 ancrage V191 documenté. Aucune publication ni modification de main ou de la branche candidate.
