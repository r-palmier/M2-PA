# Bibliographie, provenance et limites de traçabilité

**Mis à jour le 2 décembre 2026.** Ce fichier est la **liste unique des références scientifiques** du projet. Les autres documents les citent par leur identifiant (`S01`…). Les pages commerciales (prix, caractéristiques) restent dans le livret Matériel (`DOCS/03_MATERIEL.pdf`, source `DOCS/_interne/sources_pdf/03_materiel.md`), datées.

## 1. Références scientifiques
Colonne « Lu » : **oui** = texte lu en entier ou en grande partie ; **résumé** = résumé seulement ; **non** = pas encore lu. Une référence non lue ne doit pas être citée pour un chiffre.

| ID | Référence | Sujet | Lu | Cité dans |
|---|---|---|---|---|
| S01 | Pontifex M. B., Coffman C. A., 2023, *Psychophysiology*, DOI 10.1111/psyp.14320. PDF : https://hbcl.msu.edu/_files/Pontifex_2023_ValidationOfTheGtec.pdf | Validation de l'Unicorn Hybrid Black (sec, saline) contre un système de laboratoire, 20 participants | oui (extraits du texte intégral) | Comparatif matériel, fiche Unicorn |
| S02 | Xing et al., 2018, *Scientific Reports*. URL probable : https://pmc.ncbi.nlm.nih.gov/articles/PMC6168577/ **[correspondance URL ↔ article À VÉRIFIER]** | SSVEP 12 cibles, électrodes sèches contre gel | oui (en grande partie) | Comparatif matériel |
| S03 | Ng et al., 2022, *Sensors*. URL probable : https://pmc.ncbi.nlm.nih.gov/articles/PMC9612204/ **[À VÉRIFIER]** | Bonnets 64 canaux sec contre gel, 115 participants | oui (en grande partie) | Comparatif matériel |
| S04 | *Sensors*, 2021, DOI 10.3390/s21196672. URL probable : https://pmc.ncbi.nlm.nih.gov/articles/PMC8513081/ **[À VÉRIFIER]** | Imagerie motrice des membres inférieurs, sec contre humide | résumé | Comparatif matériel |
| S05 | Frey J., 2016, arXiv 1606.02438 (non relu par les pairs) : https://arxiv.org/html/1606.02438 | OpenBCI contre g.tec avec gel, P300 | oui (en grande partie) | Comparatif matériel |
| S06 | D'Amico, de Sa, 2026, *Sensors*, DOI 10.3390/s26041153 : https://www.mdpi.com/1424-8220/26/4/1153 | Cyton contre BrainAmp avec gel | oui (en grande partie) | Comparatif matériel, fiche OpenBCI |
| S07 | Moufassih M. et al., *Biomedical Signal Processing and Control*, vol. 129, partie B, 111485 (daté 2027), DOI 10.1016/j.bspc.2026.111485 : https://www.sciencedirect.com/science/article/abs/pii/S1746809426020434 | Imagerie motrice à sec pour piloter un jeu de voiture 2D (très proche du projet) | résumé, introduction et extraits (texte intégral payant) | Comparatif matériel |
| S08 | ResearchGate : https://www.researchgate.net/publication/224958984 | P300, électrodes sèches contre gel | non (accès refusé) | Comparatif matériel |
| S09 | ResearchGate : https://www.researchgate.net/publication/307879427 | Listée parmi les sources du comparatif sans gel ; objet exact **[À VÉRIFIER]** | non précisé | — |
| S10 | arXiv 2609.10047 | Comparaison de 5 plateformes EEG (latence, stabilité) | non | Fiche Unicorn |

### Références héritées de l'export du 1er décembre (non vérifiées)
Retrouvées dans les notes du 1er décembre. Titres, auteurs et conclusions **[À VÉRIFIER]** avant toute citation.

| ID | URL | Citée en lien avec |
|---|---|---|
| H01 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6471241/ | Imagerie motrice |
| H02 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7288588/ | Rythmes μ/β, latéralisation gauche/droite |
| H03 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8656949/ | Classification multiclasse |
| H04 | https://www.ncbi.nlm.nih.gov/books/NBK3890/ | Contrôle de curseur et/ou artefacts EEG |
| H05 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12550537/ | Variabilité entre utilisateurs, calibration |

Des sources de Frontiers et du Centre Bio avaient aussi été mentionnées, sans URL conservée.

### À retrouver
- Source du repère « environ 70 % en 2 classes = BCI utilisable » (`DOCS/02_DOSSIER_PROJET.pdf` (ch. 5)` §3).
- Plage de fréquences de clignotement à risque pour les personnes photosensibles (`DOCS/04_ETHIQUE_SECURITE_DONNEES.pdf` (ch. 2)` §3).
- Documentation officielle de BrainFlow et de Lab Streaming Layer (LSL).
- Jeux de données publics pour J0 : nom exact, licence, citation demandée (BCI Competition IV 2a, un jeu SSVEP).

## 2. Provenance des informations
- **1er décembre 2026 (export d'origine, archivé dans `DOCS/_interne/archives/`) :** contraintes de périmètre, équipe de six, compétences IA, développement maison et exemple du jeu de voiture viennent des déclarations de l'équipe. La première liste de matériel et la recommandation Cerelog étaient des propositions non validées ; elles sont remplacées par le comparatif du 2 décembre.
- **2 décembre 2026 :** objectif à 4 commandes, paradigmes acceptés, stratégie d'accès au matériel et orientation sans gel déclarés par l'équipe (voir le registre). Prix, caractéristiques et études : recherches web, sources datées dans le livret Matériel et ci-dessus.
- Les synthèses (état de l'art, bases EEG, glossaire) sont des textes de cadrage rédigés à partir de connaissances générales, pas des extractions mot à mot des articles.

## 3. Informations manquantes
L'export d'origine ne contient pas : la transcription intégrale des échanges, la liste complète des requêtes web, les titres/auteurs/DOI de toutes les références, ni le détail des arguments qui avaient conduit aux premières recommandations.

## 4. Procédure pour ajouter une référence
1. Lui donner le prochain identifiant libre (`S11`…) et l'ajouter au tableau du §1.
2. Relever titre, auteurs, année, revue, DOI ou URL stable, date de consultation.
3. Identifier le type d'étude et le nombre de participants.
4. Distinguer validation intra-session, inter-session et inter-sujets.
5. Relever le paradigme, le matériel, les canaux, le prétraitement et les métriques.
6. Relever les limites déclarées par les auteurs.
7. Vérifier que la conclusion citée correspond réellement au résultat, puis remplir « Lu » et « Cité dans ».

Données publiques utilisées : noter aussi la licence, la date de téléchargement et la citation demandée.
