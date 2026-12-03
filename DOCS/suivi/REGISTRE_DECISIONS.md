# Registre des décisions, orientations et inconnues

**Mis à jour le 2 décembre 2026.** Une décision n'existe que si elle est écrite ici. C'est aussi la **liste unique des questions ouvertes** (§2) : les autres documents y renvoient.

Statuts : voir la convention dans `README.md`. Une ligne remplacée n'est pas effacée : son statut devient REMPLACÉE, avec le numéro de la nouvelle ligne.

## 1. Décisions

| ID | Sujet | Statut | Date | Élément consolidé | Source / justification |
|---|---|---|---|---|---|
| DEC-001 | Équipe | DÉCLARÉ | 01/12 | Six personnes. | Équipe (export d'origine) |
| DEC-002 | Compétences | DÉCLARÉ | 01/12 | Compétences IA disponibles et temps de développement mobilisable. | Équipe (export d'origine) |
| DEC-003 | Coût | ORIENTATION | 01/12 | Chercher les meilleures chances de réussite sans se ruiner. | Équipe (export d'origine) |
| DEC-004 | Construction maison | ORIENTATION | 01/12 | Ne pas imposer un produit clé en main ; développer/intégrer soi-même si pertinent. | Équipe (export d'origine) |
| DEC-005 | Source de commande | DÉCLARÉ | 01/12, corrigé le 02/12 | Activité électrique du cerveau uniquement, donc EEG en pratique. | Équipe |
| DEC-006 | Capteurs oculaires | EXCLU | 01/12 | Pas d'eye-tracker, pas d'EOG comme commande. | Équipe (export d'origine) |
| DEC-007 | Capteurs de mouvement | EXCLU | 01/12 | Pas de capteur de mouvement, gyroscope ou caméra. | Équipe (export d'origine) |
| DEC-008 | Application finale | DÉCLARÉ | 02/12 | Jeu de voiture à 4 commandes (gauche/droite/avancer/freiner) = objectif final. | Équipe |
| DEC-009 | Première tâche | PROPOSITION | 02/12 | Baselines sur données publiques (J0), puis comparatif des paradigmes en 2 classes (J3). | Proposition : avancer sans casque, comparer avant de monter à 4 classes |
| DEC-010 | Paradigme | DÉCLARÉ | 02/12 | Plusieurs paradigmes testés, non exclusifs ; imagerie motrice = une piste parmi d'autres. | Équipe |
| DEC-011 | Matériel | À VALIDER | 02/12 | Trois candidats suivis (DEC-022). Aucun choix. | Choix prévu au jalon J1 |
| DEC-012 | Logiciel | À VALIDER | 02/12 | BrainFlow et LSL cités ; aucun pipeline choisi. | Choix après J1 |
| DEC-013 | Modèles | À VALIDER | 02/12 | CSP+LDA, CCA, riemannien, EEGNet, TCN évoqués. | Comparaison prévue à J0 et J3 |
| DEC-014 | Cadre | DÉCLARÉ | 02/12 | Projet annuel ESGI ; échéances et critères du jury inconnus. | Équipe |
| DEC-015 | Objectif | DÉCLARÉ | 02/12 | Formulation + 3 niveaux (Minimum / Cible / Ambition), voir `DOCS/02_DOSSIER_PROJET.pdf` (ch. 1)`. | Équipe ; niveaux car critères du jury inconnus |
| DEC-016 | Optique / oxygénation | EXCLU | 02/12 | Pas de fNIRS ni d'autre capteur optique. | Équipe |
| DEC-017 | Jalons et métriques | PROPOSITION | 02/12 | J0 à J9 et métriques par niveau, voir `DOCS/02_DOSSIER_PROJET.pdf` (ch. 5)`. | Proposition ; à valider en réunion (PLAN 0.2) |
| DEC-018 | Organisation documentaire | REMPLACÉE par DEC-027 | 02/12 | Première organisation : archive rangée dans `DOCS/`, trois portes d'entrée. | — |
| DEC-019 | Essais sur des humains | DÉCLARÉ | 02/12 | Aucun essai avant validation du consentement, du plan de gestion des données et de la checklist de sécurité. | Validé par Robin le 02/12 ; sécurité des volontaires et RGPD |
| DEC-021 | Accès au matériel | DÉCLARÉ | 02/12 | 1) Demander à l'Inserm : enregistrer chez eux ou emprunter un casque, en partenariat avec l'école. 2) Sinon, l'école peut financer un achat. | Équipe |
| DEC-022 | Candidats matériel | DÉCLARÉ | 02/12 | Fiches suivies : Unicorn Hybrid Black, OpenBCI Cyton, Cerelog ESP-EEG (`DOCS/03_MATERIEL.pdf` (ch. 2 à 4)`). Deux critères : meilleure solution, meilleur rapport qualité/prix. | Équipe, après le comparatif matériel |
| DEC-023 | Paradigmes autorisés | DÉCLARÉ | 02/12 | Imagerie motrice, SSVEP et P300 sont acceptés (y compris les deux qui demandent de regarder des cibles). | Validé par Robin ; **pas encore confirmé par le jury** |
| DEC-024 | Type d'électrodes | ORIENTATION | 02/12 | Préférence pour le sans gel (praticité), à confirmer par un test à J2/J3. Voir `DOCS/03_MATERIEL.pdf` (ch. 1)`. | Équipe |
| DEC-025 | Capteur près des yeux | ORIENTATION | 02/12 | Capteur EOG non prioritaire, envisagé seulement si nous plaçons les électrodes nous-mêmes (pas de casque tout fait), uniquement pour repérer les essais contaminés, jamais comme commande. | Robin |
| DEC-027 | Organisation documentaire v2 | DÉCLARÉ | 02/12 | `README.md` = index unique ; un seul comparatif matériel ; `DOCS/suivi/BIBLIOGRAPHIE.md` = bibliographie unique ; ce registre = liste unique des questions ouvertes ; chemins toujours écrits depuis la racine (`DOCS/...`) ; manifeste YAML supprimé. Complétée par DEC-028. | Validé par Robin après l'audit du 02/12 ; supprimer les doublons qui divergeaient |
| DEC-028 | Format de la doc humaine | DÉCLARÉ | 02/12 | Doc humaine = 5 livrets PDF versionnés (note de cadrage, dossier projet, matériel, éthique-sécurité-données, guide de l'équipe), générés par `tools/build_pdf.py` depuis `DOCS/_interne/sources_pdf/*.md`. Nom de fichier stable, version sur la couverture (0.x brouillon, 1.0 validé en réunion). Documents vivants (plan, avancement, registre, bibliographie, journal) en `.md`. | Robin ; lisibilité (tableaux, parties distinctes), moins de petits fichiers |
| DEC-029 | Rangement de `DOCS/` | DÉCLARÉ | 02/12 | `DOCS/` ne montre que les 5 PDF et deux dossiers : `suivi/` (plan, avancement, registre, bibliographie, journal) et `_interne/` (sources des PDF, archives). | Robin ; un lecteur ne doit voir que les documents à lire |

## 2. Questions ouvertes
| # | Question | À qui | Lié à |
|---|---|---|---|
| Q1 | Échéances, livrables et critères du jury ESGI | École | PLAN 0.4 |
| Q2 | Réponse de l'Inserm (prêt, enregistrement sur place, conditions éthiques) ; à défaut, budget que l'école peut financer | Inserm, école | DEC-021, PLAN 0.6 |
| Q3 | Le jury confirme-t-il l'acceptation du SSVEP et du P300 (cibles regardées) ? | Jury | DEC-023 |
| Q4 | Règles de l'école pour les essais sur des volontaires (consentement, données, avis éthique éventuel) | École | DEC-019 |
| Q5 | Les six personnes participeront-elles aux essais, ou certaines seront-elles uniquement développeurs ? | Équipe | PLAN 0.2 |
| Q6 | Une calibration individuelle est-elle acceptable ? | Équipe, jury | Niveau Ambition |
| Q7 | Démonstration pour une personne, ou généralisation à plusieurs ? | Équipe, jury | Niveau Ambition |
| Q8 | Seuils chiffrés de réussite (précision, latence, faux déclenchements) | Équipe | À fixer à J3 |
| Q9 | Environnement logiciel et matériel informatique | Équipe | DEC-012 |
| Q10 | Lieu de stockage des données EEG (hors OneDrive et drives personnels) | Équipe, école | Plan de gestion des données |

## 3. Plan de travail
Voir `DOCS/suivi/PLAN.md` et les jalons J0 à J9 dans `DOCS/02_DOSSIER_PROJET.pdf` (ch. 5)`.
