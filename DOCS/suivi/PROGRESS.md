# PROGRESS — Journal d'avancement

Format : la plus récente en haut. Une entrée par session. Garder court.

---

## 2026-12-03 (18) — Dépôt public
**Fait**
- Dépôt `M2-PA` passé en public. Personne d'invité pour l'instant.

**Attention**
- Tout ce qui est poussé est visible de tous : ni donnée de participant, ni coordonnée personnelle, ni secret.

**Prochaine étape**
- Relire et envoyer la demande à l'Inserm, puis devis matériel.

---

## 2026-12-02 (17) — Brouillon de demande à l'Inserm
**Fait**
- `DOCS/suivi/DEMANDE_INSERM.md` rédigé (demandé par Robin). Non envoyé.

**Décisions**
- Aucune.

**Prochaine étape**
- Robin relit, choisit le destinataire, complète la signature et envoie ; devis matériel (suite de 0.6).

---

## 2026-12-02 (16) — Documentation réunie sur `main`
**Fait**
- Livrets régénérés ; toute la documentation est sur la branche `main`.

**Prochaine étape**
- Relire les PDF 02 et 05, puis 0.6 demande à l'Inserm et devis.

---

## 2026-12-02 (15) — `DOCS/` rangé
**Fait**
- `DOCS/` ne contient plus que les 5 PDF, `suivi/` (plan, avancement, registre, bibliographie, journal) et `_interne/` (sources des PDF, archives). Chemins mis à jour partout ; livrets régénérés en v0.1.1.
- Les entrées précédentes de ce journal citent les anciens chemins (`DOCS/PLAN.md`, `DOCS/_sources_pdf/`…) : c'est normal, c'est l'historique.

**Décisions**
- DEC-029 [DÉCLARÉ] : rangement de `DOCS/`.

**Prochaine étape**
- Robin relit les PDF 02 et 05, puis accord pour pousser la branche `docs/livrets-pdf` et ouvrir la pull request.
- Ensuite : 0.6 demande à l'Inserm et devis.

---

## 2026-12-02 (14) — Vérification complète et doc humaine en 5 livrets PDF
**Fait**
- Relecture complète de la doc humaine. Corrigé : charte (dépôt `M2-PA` existant), renvoi à un « registre des incidents » inexistant, adéquation P300 de l'Unicorn (S01), affirmation non sourcée du glossaire (méthode riemannienne), renvoi à un « dossier Sources » disparu.
- Doc humaine fusionnée en 5 livrets PDF v0.1.0 dans `DOCS/` : note de cadrage, dossier projet, matériel, éthique-sécurité-données, guide de l'équipe. Sources dans `DOCS/_sources_pdf/`, outil `tools/build_pdf.py` (Chrome sans interface + bibliothèque `markdown`, voir `tools/requirements-docs.txt`).
- Documents vivants regroupés à la racine de `DOCS/` : `REGISTRE_DECISIONS.md`, `BIBLIOGRAPHIE.md`, `journal/`. Anciens dossiers `01_` à `08_` supprimés (récupérables dans git).
- `README.md` mis à jour (on modifie la source, jamais le PDF).
- Branche `docs/livrets-pdf`, un commit, pas de push.

**Décisions**
- DEC-028 [DÉCLARÉ] : doc humaine en 5 livrets PDF versionnés ; documents vivants en `.md`.

**Prochaine étape**
- Robin relit les PDF, puis pousse la branche et ouvre la pull request.
- Ensuite, inchangée : 0.6 demande à l'Inserm et devis, puis 0.2 réunion d'équipe (valider les livrets en 1.0).

---

## 2026-12-02 (13) — Dépôt git
**Fait**
- Dépôt privé `M2-PA` créé sur GitHub, branche `main`, documentation importée ; `.gitignore` ajouté (`data/`, secrets locaux).

**À faire**
- Inviter les autres membres sur le dépôt.
- Cloner le dépôt hors OneDrive pour travailler ; `data/` ne doit jamais être dans un dossier synchronisé.

**Prochaine étape**
- Inchangée.

---

## 2026-12-02 (12) — Explications EOG et artefacts documentées
**Fait**
- Fiche `DOCS/08_EQUIPE/03_BASES_EEG_ET_PARADIGMES.md` : section « Essais, artefacts et EOG » ; glossaire : « Essai », « ICA ».

**Décisions**
- Aucune nouvelle (rappel : DEC-023, DEC-025).

**Prochaine étape**
- Inchangée (entrées 10 et 11).

---

## 2026-12-02 (11) — Article imagerie motrice à sec (S07)
**Fait**
- Synthèse de S07 ajoutée au comparatif matériel (§4) ; référence complétée en bibliographie. Lu en partie seulement.

**À retenir**
- Sec faisable en imagerie motrice, mais 2 classes (déduit) et 21 électrodes motrices : ne répond ni à nos 4 commandes ni au cas 8 canaux.

**Prochaine étape**
- Inchangée (entrée 10 « Audit »). En plus : obtenir le texte intégral (bibliothèque ou auteur correspondant).

---

## 2026-12-02 (10) — Audit et nettoyage de la documentation
**Fait**
- Registre : doublon DEC-024 corrigé DEC-025 (EOG) conservée, colonnes date et justification, statut REMPLACÉE, **liste unique des questions ouvertes** (Q1–Q10).
- Architecture : `00_LIRE_EN_PREMIER/` supprimé (l'index est maintenant dans `README.md`, la portée de l'export est archivée) ; les trois documents matériel fusionnés en `DOCS/03_MATERIEL/01_COMPARATIF_MATERIEL.md` (ancienne liste du 01/12 archivée).
- `DOCS/06_SOURCES_ET_TRACABILITE/` devient la bibliographie unique (identifiants S01–S10, H01–H05).
- Chemins : tous écrits depuis la racine (`DOCS/...`), fin des `docs/` en minuscules.
- Contradictions corrigées : prix de l'Unicorn, limite P300 à sec (S01) dans la fiche, étude S06 marquée « à lire » alors qu'elle était lue, recommandations matériel sans statut, phrase « aucun courant » de la fiche de consentement, données EEG et OneDrive (PGD, PLAN 0.3).

**Décisions**
- DEC-019 passe en DÉCLARÉ (validé par Robin).
- DEC-027 [DÉCLARÉ] : organisation documentaire v2 (index unique, comparatif unique, bibliographie unique, chemins depuis la racine).

**Prochaine étape**
- Inchangée : 0.6 demande à l'Inserm et devis, puis 0.2 réunion d'équipe.

---

## 2026-12-02 (9) — Pas de capteur EOG
**Décisions**
- DEC-025 [ORIENTATION, corrigée le même jour] : capteur EOG non prioritaire, envisagé seulement si nous plaçons les électrodes nous-mêmes (pas de casque tout fait), uniquement pour repérer les essais contaminés, jamais comme commande.

**À corriger**
- Le numéro DEC-024 est utilisé deux fois dans le registre.

**Prochaine étape**
- Inchangée (entrée 8). EOG : à demander au jury seulement si ce capteur est utilisé.

---

## 2026-12-02 (8)
**État**
- Racine : `README.md`, `DOCS/`.
- Toujours pas de dépôt git : aucun historique, dossier synchronisé par OneDrive.

**Prochaines étapes (reprend aussi les entrées 3 à 5)**
1. Demande à l'Inserm et demandes de devis matériel (DEC-021, DEC-022).
2. 0.2 Réunion d'équipe : charte, rôles, jalons.
3. 0.3 Dépôt git.
4. 0.4 et 0.5 Questions à l'école (échéances, critères, EOG ; faire confirmer DEC-023 par le jury, validée par Robin seul).

---

## 2026-12-02 (7) — Comparatif sans gel
**Fait**
- Création de `DOCS/03_MATERIEL/03_COMPARATIF_SANS_GEL.md` (études, critères, candidats).

**Décisions**
- DEC-024 [ORIENTATION] : préférence pour le sans gel.

**Prochaine étape**
- Inchangée : demande à l'Inserm et demandes de devis. Récupérer l'article ScienceDirect (imagerie motrice à sec, jeu de voiture).

---

## 2026-12-02 (6) — Racine du projet nettoyée
**Fait**
- `docs/` → `DOCS/` (humains), `archives/` → `DOCS/archives/` ; chemins mis à jour partout.
- Dossier `EXPORT_PROJET_BCI_EEG_2026-12-01` vide (recréé par la synchro) supprimé.
- Racine : `README.md`, `DOCS/`.

**Prochaine étape**
- Inchangée : 0.2 réunion d'équipe.

---

## 2026-12-02 (5) — Paradigmes acceptés
**Fait**
- Registre, périmètre, note de cadrage, état de l'art, fiche d'introduction et plan mis à jour.

**Décisions**
- DEC-023 [DÉCLARÉ] : imagerie motrice, SSVEP et P300 acceptés (validé par Robin, pas encore par le jury). Annule la proposition de l'entrée (4).

**Prochaine étape**
- Inchangée : demande à l'Inserm et demandes de devis.

---

## 2026-12-02 (4) — Fiche d'introduction EEG
**Fait**
- Création de `DOCS/08_EQUIPE/03_BASES_EEG_ET_PARADIGMES.md` (EEG, système 10-20, trois paradigmes) et ajout à l'index.

**Décisions**
- Aucune. [PROPOSITION] : demander aussi au jury si le P300 à cibles regardées est accepté (comme le SSVEP).

**Prochaine étape**
- Inchangée : demande à l'Inserm et demandes de devis.

---

## 2026-12-02 (3) — Fiches matériel
**Fait**
- Recherche web des prix et caractéristiques. Création de `DOCS/03_MATERIEL/fiches/` : index, Unicorn Hybrid Black, OpenBCI Cyton + bonnet à gel, Cerelog ESP-EEG.

**Décisions**
- DEC-021 [DÉCLARÉ] : Inserm d'abord (prêt ou enregistrement sur place), sinon financement par l'école.
- DEC-022 [DÉCLARÉ] : trois candidats matériel suivis.

**Prochaine étape**
- Préparer la demande à l'Inserm et les demandes de devis (g.tec, OpenBCI, Cerelog).

---

## 2026-12-02 — Rangement et documents de cadrage
**Fait**
- Archive d'origine sauvegardée : `DOCS/archives/EXPORT_PROJET_BCI_EEG_2026-12-01_original.zip`.
- Documents déplacés dans `DOCS/` (même numérotation ; dossier `06_SOURCES_ET_TRACABILITE` renommé sans accent).
- Créés : `README.md`, `DOCS/PLAN.md`, `DOCS/PROGRESS.md`, note de cadrage jury, charte d'équipe, fiche de consentement, plan de gestion des données, consignes de sécurité, modèle de journal d'expériences, glossaire, guide d'arrivée.

**Décisions**
- DEC-018 [PROPOSITION] : première organisation documentaire (voir registre).

**Prochaine étape**
- 0.2 Réunion d'équipe : valider la charte, attribuer les rôles, valider les jalons.
- En parallèle : 0.3 dépôt git, 0.4 questions à l'école.
