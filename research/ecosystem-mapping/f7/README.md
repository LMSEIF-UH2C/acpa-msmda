# Kit F7 — deux versions sur un poste local

Préparer **sur le poste de soutenance**, avec Python 3.12 et Git déjà installés. Le kit n'est pas un exécutable autonome ni une archive contenant toutes les dépendances. Les roues téléchargées sont propres au système et à son architecture ; ne pas déplacer le venv. Les deux sources sont figées par SHA, distinctes du tag historique. Candidat expérimental, revue interne OFF, registre documentaire local, données fictives uniquement.

## 1. Avec Internet
Télécharger `launch_f7.py` dans un dossier de travail. Dans un terminal :

Windows (PowerShell) :
```powershell
py -3.12 launch_f7.py prepare ACPA-Soutenance
```
macOS / Linux :
```bash
python3.12 launch_f7.py prepare ACPA-Soutenance
```
Le dossier ACPA-Soutenance doit être vide ou inexistant. Le script clone les deux SHA, récupère les roues binaires compatibles, installe séparément avec --no-index, contrôle les dépendances et enregistre empreintes et versions. En cas d'échec, conserver les journaux/erreurs et recommencer dans un nouveau dossier vide ; ne pas changer les versions épinglées.

## 2. Couper Internet et démarrer
Fermer Wi-Fi et Ethernet (et autres connexions). Ne pas couper localhost. Sur Windows :
```powershell
py -3.12 launch_f7.py start ACPA-Soutenance
```
Sur macOS/Linux :
```bash
python3.12 launch_f7.py start ACPA-Soutenance
```
Ouvrir http://127.0.0.1:8510 (stable) et http://127.0.0.1:8511 (candidat) dans deux onglets. Ctrl+C arrête les deux. Aucun téléchargement ni installation à cette étape ; pip check/freeze sont locaux. Vérifier physiquement les ressources, exports et parcours, car un serveur sain ne démontre pas à lui seul l'absence de dépendance externe. Ne pas ouvrir de sites tiers pendant la démonstration. Ne pas saisir de données réelles. Ne pas exposer les ports au réseau.

## 3. Réception à consigner
- OS, architecture, Python, date, état de la connexion ; empreinte manifeste, ports et deux SHA.
- Démarrage des deux instances ; langue FR, choix pédagogique, catalogue et classement historique, scénario et export fictif ; laboratoire et analyse fictive.
- Candidat : bibliothèque expérimentale, diagnostic, complémentarité fictive et abstention ; revue interne absente.
- Ressources locales, captures, export PDF/JSON, arrêt puis redémarrage.
- Pour chaque essai : PASS / FAIL / NON TESTÉ, captures et logs dans evidence, anomalie et action. Vérifier au moins le navigateur physique utilisé le jour J.

Secours : conserver hors ligne les [preuves F3](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46251538375) et [F6](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46253226446), les captures propres du poste et les exports fictifs ; ne pas confondre ceux-ci avec les données de thèse. Le kit est un support local, pas une publication. Validation physique à réaliser par le porteur.

## Recette technique du kit (rev118)
Trois jobs CI réussis (Windows AMD64, macOS arm64, Ubuntu x86_64), deux instances chacun ; [workflow](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46255576602). Archives de preuve contrôlées. Le réseau n'a pas été physiquement coupé lors des smoke tests ; la réception physique décrite ci-dessus reste obligatoire. Préparer sur le même poste et ne pas changer les versions épinglées.

## Profil v3 consolidé — 30/11/2026
Le profil historique `a6` reste disponible par défaut et ne change pas de SHA. Pour préparer la v3 effectivement intégrée sur la branche de déploiement, utiliser un **nouveau** dossier, et préciser le même profil à chaque commande. Le profil est enregistré dans le manifeste ; un dossier préparé pour A6 ne peut pas être démarré comme v3.

| Profil | Stable (port 8510) | Candidat (port 8511) |
|---|---|---|
| a6 (défaut) | b4727bf9f200ee58c7b0920f9f153ef4ae05127d | 09420373213e10951d2fca6239b480022c0a021c |
| v3 | b4727bf9f200ee58c7b0920f9f153ef4ae05127d | 58fa46f9b5c0d481bf836560c8df729b67c24b6d |

Windows : `py -3.12 launch_f7.py prepare ACPA-Soutenance-V3 --profile v3`, puis après coupure réelle du réseau : `py -3.12 launch_f7.py start ACPA-Soutenance-V3 --profile v3`.

macOS/Linux : remplacer `py -3.12` par `python3.12`. Vérification locale : `python3.12 launch_f7.py verify ACPA-Soutenance-V3 --profile v3` (sur Windows, même substitution). Le profil local utilise app.py et le registre préparé localement ; il n'émule pas l'authentification Streamlit Cloud et n'expose pas les ports. Le code du logiciel, les anciens manifestes A6 et les deux branches applicatives ne sont pas modifiés. Recette du nouveau profil à établir séparément ; ne pas transférer rétroactivement la validation F7 de A6 à v3. Aucun essai physique hors Internet présumé.
