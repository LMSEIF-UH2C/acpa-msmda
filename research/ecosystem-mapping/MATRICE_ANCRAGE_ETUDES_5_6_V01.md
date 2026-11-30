# F2 — Matrice de correspondance études 5/6 et versions (V01 provisoire)

Orientation explicite du porteur du 29/11 : v0.2.0 relativement à E5 ; v0.3.0 relativement à E6. Manuscrit V191 final non retrouvé par recherche ; source de travail antérieure V156 (23 octobre 2026) retrouvée et lue par passages ciblés. Repères de sections (pas de pagination V191 inventée) : E5 Introduction/Méthodologie/Procédure/Analyse des données ; E6 Introduction/Méthodologie/Procédure et conclusion ; discussion générale, portée et limites. Synthèse de correspondance, sans dépôt de manuscrit, identifiant privé ni données individuelles. À réconcilier avec la V191 et les articles avant diffusion scientifique.

| Étude / besoin | Intervention de référence (V156) | Fonction logicielle / preuve | Statut de correspondance |
|---|---|---|---|
| E5 sélection ciblée | Tracking dans entraînement structuré ; Strava, Google Fit ou Samsung Health | v0.2.0 Évaluer → Explorer → Scénario ; guide enseignant et catalogue | Prolongement fonctionnel : sélection d'outil, pas preuve de disponibilité actuelle des trois apps ni reproduction de leur suivi |
| E5 équité | Accès individuel ou binôme, accompagnement des enseignants | Contexte effectif, appareils, connexion et organisation ; guide | Soutien à la planification, pas preuve d'équité empirique |
| E5 progression | 6 semaines, 12 séances de 55 min ; objectifs progressifs, retour sur données | Studio, journal, mesure et bilan | Appui pédagogique, pas exécution du protocole ni collecte native des données de tracking |
| E5 évaluation | N=397, 6 établissements, EMEP et tests physiques ; analyse 392 cas à deux temps | Lab mesures et analyses exploratoires | Ne pas assimiler analyses simples du Lab à l'ANOVA cluster-corrigée E5 ; EMEP dédié non attesté |
| E6 entraînement personnalisé | Protocoles Excel calibrés à la capacité initiale | Studio, planification et diagnostic écosystémique | Correspondance de fonction ; générateur exact de prescriptions E6 non vérifié |
| E6 tracking | Applications gratuites choisies par élèves | Catalogue historique et diagnostic de besoins | Composante commune ; compatibilité/transfert réel non qualifié |
| E6 soutien social | Groupes WhatsApp, soutien et résolution collaborative | Besoin d'une fonction sociale dans la configuration ; piste documentaire | Aucune intégration WhatsApp ou messagerie réelle attestée |
| E6 autonomie | 12 sessions communautaires optionnelles, en plus des 24 leçons d'EPS | Planification, scénarios et besoin d'autonomie | Activité humaine et organisation, pas réductible à un logiciel ; aucune preuve de couverture opérationnelle automatique |
| E6 orchestration | Quatre composantes articulées, 295 élèves, 12 semaines | Registre séparé, diagnostic documentaire, solveur fictif, abstention, interface interne optionnelle (A4/A5) | Prolongement systémique expérimental ; aucun ensemble réel admis, pas de preuve de synergies ni d'interopérabilité réelle |
| E6 mesure | ALT-PE, Luc Léger, Ruffier-Dickson, Killy | Lab tests physiques, analyses et exports JSON ; guide indique absence de saisie ALT-PE chronométrée automatisée en v0.2.0, ajout non démontré au candidat | Correspondance partielle ; pas de mesure ALT-PE automatique attestée ni reproduction de l'essai par grappes |

Sources logicielles : [guide v0.2.0 tag](https://github.com/LMSEIF-UH2C/acpa-msmda/blob/f489c91c36df070c0d70a9a52f061276174a2de9/docs/teacher-guide.md), [statut scientifique v0.2.0](https://github.com/LMSEIF-UH2C/acpa-msmda/blob/f489c91c36df070c0d70a9a52f061276174a2de9/docs/statut-scientifique-v0.2.0.md), [prototype A4](https://github.com/LMSEIF-UH2C/acpa-msmda/blob/09420373213e10951d2fca6239b480022c0a021c/docs/validation/A4_ECOSYSTEM_PROTOTYPE.md), [dossier A6](DOSSIER_ACCEPTATION_A6_V01.md).

Point essentiel : deux interventions différentes, durées, établissements, mesures et conditions de contrôle distincts. E6 n'isole pas la contribution des quatre composantes et ne compare pas directement un écosystème à la version ciblée E5. Les résultats empiriques appartiennent aux interventions étudiées, non aux applications publiées ultérieurement. La matrice est une correspondance de conception, pas une validation scientifique des versions ni une affirmation d'efficacité supérieure.

F2 partielle : vérifier la V191, les pages exactes, les références d'articles (accès DOI non abouti), et préciser les fonctions candidates réellement couvertes. Aucun changement de moteur, aucun nouveau jalon scientifique validé.

## Réconciliation V191 — 29 novembre 2026 (révision 109)

Manuscrit final V191 retrouvé dans l'espace privé du porteur et lu localement (326 pages PDF ; pagination imprimée décalée de 24 pages par rapport à l'index PDF 1-based dans ces sections). Aucun manuscrit, identifiant privé ni passage intégral transféré au dépôt.

| Correspondance | V191, pages imprimées | Précision |
|---|---|---|
| E5 tracking et comparaison | 160–161 | 397 élèves, six établissements, six semaines, 12 séances de 55 min ; Strava, Google Fit ou Samsung Health ; contrôle actif sans technologie |
| E5 équité et progression | 165 | Entraînement périodisé, objectifs et retour sur données, pairage et formation enseignants ; fonctions de conception, pas de suivi natif attesté |
| E5 évaluation | 161, 166 | EMEP et cinq indicateurs physiques ; 392 cas avec deux mesures, 98,7 % de rétention ; ANOVA corrigée pour effet de grappe, non équivalente aux analyses simples du Lab |
| E6 composantes et population | 171, 174–175 | 295 élèves, deux établissements, neuf classes ; entraînement personnalisé Excel, tracking, soutien social WhatsApp, sessions communautaires autonomes |
| E6 équité et organisation | 174–175 | Pairage, équipements familiaux, accompagnement ; 24 séances obligatoires et 12 sessions communautaires optionnelles |
| E6 mesure | 172–176 | ALT-PE et tests physiques ; 100 % de rétention mais 2,7 % de valeurs manquantes, ITT ; automatisation ALT-PE non démontrée |
| Limites communes et E6 | 194 | Dispositifs distincts, contributions propres non isolées ; E6 n'ajuste pas les interactions pour dépendance intraclasse, risque de sous-estimation des erreurs-types |
| Contributions pratiques | 197 | Protocoles et accompagnement contextualisés, choix parmi trois applications ; aucune attribution d'efficacité au logiciel ultérieur |

F2 : ancrage conceptuel vérifié sur V191 ; aucune attribution de résultats empiriques aux versions, aucune comparaison directe E5/E6, aucune validation réelle d'une configuration. Vérification des articles et annexes à poursuivre si nécessaire pour diffusion scientifique. Aucun jalon confirmatoire modifié.

## Clarification rev111
La matrice décrit la filiation scientifique ; elle ne justifie aucun retrait fonctionnel. Le rapport maître porte la logique cumulative E1–E6 et les contributions ultérieures. Références aux folios effectifs V191 plutôt qu'aux numéros divergents de la table des matières.
