# Bilan final applicatif — ACPA/MSMDA
**30 novembre 2026 — Révision 152 — Synthèse de clôture logicielle.**  
Le rapport scientifique évolutif demeure le document maître. Ce bilan ne constitue ni une release ni une validation empirique.

## 1. Objectif et périmètre
Je retiens la coexistence de deux plateformes, avec une orientation dominante vers les études 5 et 6 respectivement, sans réduire leurs fonctionnalités ni attribuer rétroactivement à ces versions les effets des interventions évaluées dans le manuscrit. La version stable maintenue est distincte du tag et de l'archive historique. La version v3 est une prévisualisation consolidée, et non une nouvelle publication officielle.

| Référence | SHA | État |
|---|---|---|
| V2 stable main | b4727bf9f200ee58c7b0920f9f153ef4ae05127d | Préservée |
| A6 historique | 09420373213e10951d2fca6239b480022c0a021c | Acceptation bornée, référence conservée |
| V3 consolidée PR84 | 51781611b0bb3524daba432bde63c7e544575c76 | Fusionnée, recette technique vérifiée, gel fonctionnel |
| Retour arrière immédiat | 58fa46f9b5c0d481bf836560c8df729b67c24b6d | Référence conservée ; réversion testée et autorisée si nécessaire |

## 2. Contributions de l'évolution applicative
- Continuité des acquis : moteur Sélectionner, catalogue, espace enseignant, studio pédagogique et laboratoire conservés dans leur périmètre respectif.
- Combiner : expression libre et dictée, confirmation des besoins obligatoires et facultatifs, contexte partagé volontaire, recherche contextualisée par rôle, regroupement par famille de plateforme et restitution des limites.
- Qualification documentaire : distinction du coût de téléchargement, du coût d'une fonction et du coût de la séance ; indices diagnostiques distincts du simple enregistrement de résultats ; pistes faibles conservées à part, exclusions C13/C6 respectées.
- Admission scientifique : mécanisme indépendant, aucun nouvel outil réel admis par la recette de Combiner.

### Figure — évolution de la logique algorithmique
```mermaid
flowchart TD
 A["Besoins et contraintes de l'enseignant"] --> B["Moteur Sélectionner et recherche diagnostique ciblée"]
 B --> C["Filtrage APS, éligibilité et qualification coût/fonction"]
 C --> D["Recherche combinatoire bornée par famille de plateforme"]
 C --> I["Pistes indirectes séparées"]
 D --> E["Composition principale et alternatives"]
 D --> F["Besoins sans piste et contraintes non établies"]
 G["Admission scientifique indépendante"]
```
La figure décrit le fonctionnement exploratoire au SHA PR84 ; la mise en forme conserve le principe visuel retenu par le porteur. Aucune flèche ne relie les pistes à une admission automatique.

## 3. Résultats et preuves

| Vérification | Résultat |
|---|---|
| [Recette avant fusion](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46338284141) | 357 tests ON et 357 OFF |
| [Recette post-fusion](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46338612294) | 357 tests ON et 357 OFF |
| [Validation R](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46338289552) et [Web](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46338289606) | Success |
| Navigateurs pré/post | 12 exécutions PASS, 6 cas distincts répétés |
| [Kit local v3-final](https://github.com/LMSEIF-UH2C/acpa-msmda/actions/runs/46338778498) | 3 OS, 6 démarrages de santé localhost |
| Archives | 7 ZIP contrôlés SHA-256 et CRC |

Les 1 428 exécutions représentent 357 tests distincts répétés dans quatre configurations/recettes, non 1 428 tests distincts. Aucun résultat de charge ou nouvel audit exhaustif de sécurité n'est revendiqué. Les tests R vérifient le calcul sur les cas de référence, non l'efficacité pédagogique.

## 4. Enseignements des itérations
Les sorties intermédiaires non pertinentes (kitesurf dans une demande générale, assimilation de carnet de notes au diagnostic, diagnostic GPS) ont motivé des règles généralisables plutôt que l'acceptation d'une couverture artificielle. Le cas final en ligne à 0 DH et 30 appareils présente trois indices fonctionnels distincts : Beep Test, Just Another Workout Timer, Teachers Desktop grade book, et une alternative iOS. Aucun des quatre besoins facultatifs n'est couvert dans cette composition principale. Sans Internet le diagnostic reste manquant. La pertinence par APS, la gratuité effective de la séance, la capacité collective, la confidentialité et l'accessibilité restent à établir. Les deux pointeurs Aptoide ne sont pas des recommandations d'installation. Les preuves éditeur sont distinctes de l'admission scientifique.

## 5. Réception et réserves
Le porteur a confirmé le 30/11/2026 « C’est vérifié » après invitation à tester les deux plateformes sur iPhone. Aucun défaut n'est signalé dans ce message. Le statut est réception générale déclarée ; aucun PASS individuel, résultat de dictée, SHA servi ni visibilité privée ne sont déduits. L'essai physique hors Internet et la concordance de l'archive historique restent non documentés. Ne pas répéter la demande de recette générale ; ne demander que les preuves résiduelles indispensables si un passage en publication les requiert.

## 6. Décision et suite
Le périmètre fonctionnel est gelé. Une réouverture est réservée aux anomalies reproductibles bloquantes ou à une nouvelle orientation explicite. La publication demeure une décision distincte : identité/version, droits, licences, métadonnées, archive et visibilité doivent être vérifiés avant autorisation et toute release/tag/DOI. Le dossier A7 préexistant est conservé et actualisé. Aucun changement des jalons de recherche confirmatoire.

Références : [rapport maître](RAPPORT_SCIENTIFIQUE_EVOLUTIF.md), [fiche de réception](FICHE_RECEPTION_V3_LIVREE_V01.md), [dossier A7](DOSSIER_PREPARATION_A7_V01.md), [matrice d'ancrage](MATRICE_ANCRAGE_ETUDES_5_6_V01.md), [PR84](https://github.com/LMSEIF-UH2C/acpa-msmda/pull/84).



## Rev163 — publication GitHub officielle vérifiée (30/11/2026)
Le porteur déclare avoir publié et choisi Latest. API GitHub : [release v0.3.0](https://github.com/LMSEIF-UH2C/acpa-msmda/releases/tag/v0.3.0), id 463214714, publiée 2026-11-30T10:31:38Z, draft=false, prerelease=false, latest=v0.3.0, target release/v0.3.0. Le tag pointe exactement sur 0bd7b05453bef68c9d46cb7667d9d8746973c479, SHA recetté rev158, branche release identique. La V2 garde son tag f489c91c36df070c0d70a9a52f061276174a2de9 ; main b4727bf9, A6 09420373 et deploy 51781611 inchangés. Description officielle et auteurs concordants, mention DOI à attribuer. Le choix Latest du porteur est conservé, il ne remplace ni la V2 ni son service. Aucun tag ou release créé par assistant. L'intégration Zenodo ON a été constatée sur capture et Sync now déclaré ; aucun DOI v0.3.0 confirmé à cette étape (recherche publique sans résultat, API Zenodo inaccessible, aucune notification correspondante retrouvée). Selon https://help.zenodo.org/docs/github/archive-software/github-upload/, contrôler le traitement depuis le dépôt connecté, puis la notice et l'archive. Ne pas créer un deuxième dépôt, modifier le tag ou republier pour forcer le DOI. La preuve historique V2 et la configuration effective d'hébergement restent non établies ; aucune validation scientifique nouvelle ou ouverture d'accès. A7 : publication GitHub TECH_VERIFIED dans une sous-tâche ; clôture globale A7/F8 en attente de preuve Zenodo. Aucune modification du code, du tag, des branches opérationnelles ni de droits. Verrou libre.


## Rev164 — publication Zenodo confirmée sur captures du porteur (30/11/2026)
Deux captures du compte Zenodo du porteur montrent la version v0.3.0 publiée le 30 novembre 2026, type Software, accès Open, DOI de version [10.5281/zenodo.24680570](https://doi.org/10.5281/zenodo.24680570), DOI conceptuel [10.5281/zenodo.23244628](https://doi.org/10.5281/zenodo.23244628), lien externe LMSEIF-UH2C/acpa-msmda release v0.3.0, indication Indexed in OpenAIRE, et trois auteurs dans l'ordre confirmé (Moudettir, Youness ; Ouhrir, Siham ; Lotfi, Said), icônes ORCID visibles. Les quatre versions affichées appartiennent au même ensemble : v0.1.1 10.5281/zenodo.23244629 (08/10), v0.2.0-rc.1 10.5281/zenodo.24496151 (24/11), v0.2.0 10.5281/zenodo.24544420 (25/11), v0.3.0 10.5281/zenodo.24680570 (30/11). Publication et attribution DOI établies par preuve visuelle fournie par le porteur. Le tag GitHub v0.3.0 reste vérifié sur SHA exact 0bd7b05453bef68c9d46cb7667d9d8746973c479 ; aucun changement de main, deploy ou tag historique. Accès direct DOI, API Zenodo et DataCite échoué depuis outil ; valeurs ORCID complètes, licence de la notice et octets de l'archive Zenodo non contrôlés indépendamment. L'archive candidate GitHub a été vérifiée intégralement rev158 ; ne pas assimiler cette preuve à un contrôle de l'archive Zenodo. Aucun dépôt concurrent, tag, release, DOI, code ou droits modifiés par assistant. La publication publique du logiciel est acquise ; A7/F8 conservent une réserve de contrôle de concordance de l'archive et des métadonnées, distincte de la publication. Les jalons de validation scientifique et les réserves de recette physique/hébergement demeurent inchangés. Ne pas déplacer le tag pour y ajouter le DOI. Les captures privées ne sont pas transférées au dépôt. Verrou libre.
