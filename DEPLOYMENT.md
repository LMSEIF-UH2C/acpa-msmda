# Déployer l'application web ACPA/MSMDA

Application Streamlit destinée aux enseignants d'EPS : recherche de technologies
dans le catalogue réel, conception de séance, organisation des ateliers et
Performance Lab. Le moteur heuristique publié (`run_engine.py`) reste exécutable
séparément sur les profils fictifs de `data/synthetic_tools.json`.

## Lancement local

Pré-requis : **Python 3.12** (version de référence de l'intégration continue ;
la suite est aussi exécutée sous Python 3.14).
`requirements.txt` fixe la version exacte de chaque dépendance, y compris les
dépendances indirectes (Altair, narwhals, pandas…), pour que l'environnement
local, la CI et l'hébergement soient identiques.

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
streamlit run app.py
```

## Candidat expérimental v0.3.0 — périmètre de recette

La PR82 reste un brouillon et la version stable n'est pas modifiée. Pour la démonstration publique, conserver `ACPA_EXPERIMENTAL_ECOSYSTEM=0` et `ACPA_EXPERIMENTAL_INTERNAL_REVIEW=0` (ou variables absentes), sans registre ni dossier de revue réelle configuré. Un parcours documentaire expérimental peut être activé séparément dans un environnement autorisé ; il ne constitue pas une recommandation validée. Le panneau de revue interne nécessite un environnement réellement privé et un contrôle d'accès indépendant : le drapeau et les empreintes SHA ne sont pas une authentification.

Exemple local (shell POSIX) : `ACPA_EXPERIMENTAL_ECOSYSTEM=0 ACPA_EXPERIMENTAL_INTERNAL_REVIEW=0 streamlit run app.py --server.address=127.0.0.1 --server.headless=true`.

La connexion à un serveur local ne démontre pas à elle seule le fonctionnement complet sans Internet. Tester le poste utilisé et les ressources nécessaires avant une séance hors connexion.

## Mise en ligne avec Streamlit Community Cloud

1. Examiner cette branche et fusionner la pull request uniquement après acceptation explicite de la recette et autorisation de publication.
2. Aller sur https://share.streamlit.io et se connecter avec GitHub.
3. Vérifier le périmètre approuvé, les variables de configuration effectives et les droits ; ne pas activer de revue interne sur le service public. Choisir **Create app → Yup, I have an app**.
4. Renseigner le dépôt `LMSEIF-UH2C/acpa-msmda`, la branche `main`
   et le fichier principal `app.py`.
5. Dans **Advanced settings**, choisir **Python 3.12** (version de référence de la CI).
   Pour une application déjà déployée, vérifier la version utilisée dans ses
   réglages ; la changer peut demander de supprimer puis redéployer l'application.
6. Choisir une adresse d'application et cliquer sur **Deploy**.
7. Tester dans le navigateur de l'ordinateur et du téléphone avec des
   contextes **entièrement fictifs**.

Ne jamais sélectionner le dépôt privé `acpa-msmda-dev` pour cette publication :
son serveur HTTP et son récepteur de synchronisation sont conçus uniquement
pour la machine locale, sans mécanisme d'authentification distant.

## Contraintes et points de vigilance

- Le dépôt et cette démonstration sont publics ; aucune donnée sensible ne doit
  être saisie ni envoyée à l'hébergeur.
- Le contexte et les mesures ne sont pas volontairement persistés par l'application ; les avis communautaires font exception (fichier JSONL). Cependant,
  l'opérateur d'hébergement peut traiter des données techniques de session.
- Les suggestions de technologies reposent sur une correspondance de mots-clés
  avec les fiches documentées ; les indices historiques sont descriptifs/heuristiques et ne constituent pas une qualification scientifique validée.
- L'application ne propose ni comptes utilisateurs, ni véritable catalogue
  d'outils évalués, ni droits d'accès, ni synchronisation serveur.
- Avant tout usage réel, prévoir catalogue autorisé et vérifié, validation
  scientifique, politique de confidentialité, gestion des accès, tests de
  sécurité et évaluation juridique de la diffusion.

Documentation officielle :
https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy

## Avis des enseignants sur les fiches

Chaque fiche du catalogue propose « Utile en séance » et « Pas utile ». Les avis sont anonymes
(fiche, avis, date) et ajoutés au fichier `data/feedback/votes.jsonl`, ou au chemin indiqué par la
variable d'environnement `ACPA_FEEDBACK_PATH`. Les fiches jugées utiles remontent dans le catalogue.

- Installation sur un poste ou un serveur d'établissement : les avis sont conservés tant que le fichier l'est.
- Streamlit Community Cloud : le disque n'est pas permanent, les avis peuvent être perdus au redémarrage
  de l'application. Pour les conserver, il faudra brancher un stockage externe (base de données).
