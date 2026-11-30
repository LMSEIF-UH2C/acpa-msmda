# A7 — dossier opérationnel final de préparation v0.3.0 (V02)
**NON PUBLIÉ — révision 154, 30/11/2026.** Préparation demandée après le bilan rev152 ; aucune diffusion autorisée par cette seule demande.

## Contrôles réalisés
- PR84 fusionnée, base fonctionnelle 51781611b0bb3524daba432bde63c7e544575c76, arbre e3f17530967f7337d83b936c997e1a697ca5a5e5 (336 blobs, non tronqué). A6 : 20 commits en avance, 16 fichiers modifiés/ajoutés, zéro retard ; aucun changement assets/data, licences et dépendances identiques. Aucun chemin correspondant aux motifs ciblés secrets.toml, .env, clés, bases locales ou votes.jsonl. Pas de scan exhaustif du contenu.
- V2 main b4727bf9f200ee58c7b0920f9f153ef4ae05127d préservée. Tag historique v0.2.0 f489c91c36df070c0d70a9a52f061276174a2de9, release GitHub 458703284 publiée le 25/11/2026, DOI 10.5281/zenodo.24544420 indiqué. Tag et release v0.3.0 : API 404, à revérifier juste avant création.
- DOI, API Zenodo et API DataCite historiques indisponibles via outil : archive, empreinte et état de l'intégration non vérifiés.
- Métadonnées actives encore 0.2.0, aucun .zenodo.json à la racine. CFF seul proposé, puisque Zenodo donne priorité à .zenodo.json si les deux existent. Titre, ordre des auteurs, affiliations, ORCID repris du CFF existant, à confirmer par équipe avant diffusion.

## Dossier à intégrer
Sept brouillons et [manifeste](MANIFESTE_PREPARATION.json), enregistrés au commit 5e2e374a1e33362a032c8e51064e3f869734e213. Cohérence textuelle contrôlée ; CFF sans DOI ni date V3 fictive. La validation de schéma CFF 1.2.0 et la recette du SHA de publication ne sont pas exécutées. Aucun fichier racine de l'application n'est modifié.

## Séquence de passage
1. Confirmer périmètre de redistribution (code, catalogue, images, polices), auteurs, conditions d'accès et intégration GitHub–Zenodo. Code MIT et licences distinctes documentées ; provenance de l'outil IA non nommée et droits de catalogue tiers non audités exhaustivement. La mention OMPIC ne constitue ni délivrance de brevet ni licence de brevet.
2. Intégrer seulement les sept fichiers du manifeste sur branche dédiée issue du SHA PR84 (proposition release/v0.3.0), pas sur main ni deploy. Conserver historiques, contrôler le diff, valider CFF, scanner le contenu, recetter le nouveau SHA ON/OFF, Web/R et documenter une archive source vérifiée par SHA-256. Exclure secrets, données privées, états locaux ; ne pas déduire les droits d'une empreinte.
3. Avant publication, revérifier absence de collision du tag, portée des droits et autorisation explicite. Choisir le SHA exact recetté ; ne pas fusionner main ni déplacer deploy ou tag historique. Version de recherche clairement identifiée, prérelease si retenue ; préserver V2 comme release stable si souhaité. Un label GitHub ne garantit ni confidentialité ni absence d'archivage.
4. Si intégration active, une seule release autorisée puis vérifier la notice générée. Sinon créer la nouvelle version reliée au bon enregistrement par voie manuelle, sans doublon. Relever date réelle, DOI de version/concept, archive et empreinte. Si DOI attribué après publication, mettre à jour les métadonnées selon les règles applicables, sans réécrire un tag publié.
5. Vérifier coexistence, liens et preuve d'accès contrôlé ; aucun élargissement d'accès, résultat scientifique ou usage réel de données d'élèves présumé.

| Condition | État |
|---|---|
| Base technique et réception générale déclarée | Acquis bornés |
| Brouillons de version | Produits |
| Validation CFF et recette SHA final | À faire après intégration |
| Droits et provenance | À confirmer |
| SHA servi et visibilité privée | Non établis indépendamment |
| Archive V2 et intégration Zenodo | Non vérifiées |
| Publication officielle | BLOCKED |

Sources : [CFF GitHub](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-citation-files), [releases](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository), [intégration Zenodo](https://help.zenodo.org/docs/github/enable-repository/), [métadonnées](https://help.zenodo.org/docs/github/describe-software/), [archivage](https://help.zenodo.org/docs/github/archive-software/github-upload/), [versions](https://help.zenodo.org/docs/deposit/manage-versions/).
