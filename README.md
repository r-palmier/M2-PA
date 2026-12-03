# Projet BCI / EEG — piloter une voiture par l'activité cérébrale

Projet annuel ESGI M2 · 6 personnes · Phase actuelle : **cadrage** (voir `DOCS/suivi/PROGRESS.md`).

> Piloter une voiture dans un jeu avec quatre commandes (gauche, droite, avancer, freiner) en n'utilisant que des signaux d'activité électrique du cerveau. Comparer plusieurs méthodes de décodage et mesurer rigoureusement jusqu'où on arrive.

## Par où commencer ?

| Vous êtes… | Lisez d'abord |
|---|---|
| **Jury, encadrant, personne extérieure** | `DOCS/01_NOTE_DE_CADRAGE.pdf` (2 pages) |
| **Volontaire pour les essais** | `DOCS/04_ETHIQUE_SECURITE_DONNEES.pdf`, annexe (fiche d'information et consentement) |
| **Membre de l'équipe** | `DOCS/05_GUIDE_EQUIPE.pdf`, puis `DOCS/suivi/PLAN.md` et `DOCS/suivi/PROGRESS.md` |

## La documentation humaine : 5 livrets PDF

| Livret | Contenu |
|---|---|
| `DOCS/01_NOTE_DE_CADRAGE.pdf` | Le projet en 2 pages, pour le jury |
| `DOCS/02_DOSSIER_PROJET.pdf` | Objectif et niveaux, périmètre et exclusions, état de l'art, protocole, jalons J0 à J9 et métriques |
| `DOCS/03_MATERIEL.pdf` | Comparatif des casques (sec, saline, gel) et fiches des trois candidats |
| `DOCS/04_ETHIQUE_SECURITE_DONNEES.pdf` | Plan de gestion des données, consignes de sécurité, modèle de consentement (annexe à imprimer) |
| `DOCS/05_GUIDE_EQUIPE.pdf` | Guide d'arrivée, bases de l'EEG, charte d'équipe, glossaire |

Chaque livret porte un **numéro de version** sur sa couverture et en pied de page : `0.x` = brouillon non validé par l'équipe, `1.0` = validé en réunion. Le nom du fichier ne change pas ; les anciennes versions restent dans l'historique git.

## Les documents vivants (texte, mis à jour à chaque session)

| Fichier | Rôle |
|---|---|
| `DOCS/suivi/PLAN.md` | Plan par jalons |
| `DOCS/suivi/PROGRESS.md` | Avancement, session par session |
| `DOCS/suivi/REGISTRE_DECISIONS.md` | Décisions (DEC-0xx) et **liste unique** des questions ouvertes |
| `DOCS/suivi/DEMANDE_INSERM.md` | Brouillon de demande d'accès à un équipement EEG |
| `DOCS/suivi/BIBLIOGRAPHIE.md` | **Bibliographie unique** (S01…) et provenance des informations |
| `DOCS/suivi/journal/` | Journal d'expériences et modèle de fiche de séance |
| `DOCS/_interne/archives/` | Documents historiques. Ne pas modifier |

Chacun existe en un seul exemplaire.

## Modifier un livret
On ne modifie **jamais un PDF à la main**.
1. Modifier la source dans `DOCS/_interne/sources_pdf/` (un fichier `.md` par livret ; mise en page dans `style.css`).
2. Augmenter la version dans l'en-tête de la source et ajouter une ligne à « Historique des versions ».
3. Régénérer le PDF :
   ```powershell
   python -m venv .venv                              # une seule fois
   .\.venv\Scripts\Activate.ps1
   pip install -r tools/requirements-docs.txt        # une seule fois
   python tools/build_pdf.py                         # tous les livrets ; ou : python tools/build_pdf.py 03
   ```
   Il faut Google Chrome ou Microsoft Edge installé : le script s'en sert pour imprimer en PDF.
4. Commiter la source **et** le PDF dans la même pull request.

## Conventions

**Statuts (utilisés partout) :**
- **[DÉCLARÉ]** : explicitement indiqué par l'équipe.
- **[ORIENTATION]** : préférence exprimée, pas une décision définitive.
- **[PROPOSITION]** : piste proposée, non validée.
- **[À VALIDER]** : sujet ouvert, en attente d'un choix de l'équipe.
- **[EXCLU]** : exclusion déclarée par l'équipe.
- **[REMPLACÉE]** : décision remplacée par une autre (registre uniquement).
- **[À VÉRIFIER]** : information technique, commerciale ou scientifique à contrôler.
- **[INCONNU]** : donnée absente.

Une décision n'existe que si elle est écrite dans `DOCS/suivi/REGISTRE_DECISIONS.md`.

**Chemins :** toujours écrits depuis la racine du projet (`DOCS/...`). Les sources scientifiques sont citées par leur identifiant (`S01`…).
