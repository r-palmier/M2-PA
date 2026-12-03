# PLAN — Projet BCI / EEG

**Mis à jour le 2 décembre 2026.** Les jalons J0 à J9 sont une **[PROPOSITION]** à valider par l'équipe. Détail des livrables et métriques : `DOCS/02_DOSSIER_PROJET.pdf` (ch. 5)`.
Règle : une étape = une session de travail. L'avancement est suivi dans `DOCS/suivi/PROGRESS.md`.

## Phase 0 — Mise en place (avant J0)
Ordre conseillé : 0.6 → 0.2 → 0.3 → 0.4 et 0.5.
- [x] 0.1 Ranger l'archive et créer les documents de cadrage (note jury, charte, plan).
- [ ] 0.2 Réunion d'équipe : valider la charte, attribuer les rôles, valider les jalons.
- [x] 0.3 Créer le dépôt git commun et y importer ce dossier (dépôt public `M2-PA`). Reste à faire : le dossier actuel est sur OneDrive, placer le dépôt, et surtout `data/`, hors de tout dossier synchronisé (plan de gestion des données).
- [ ] 0.4 Obtenir de l'école : échéances, critères du jury, budget, règles pour les essais sur des volontaires.
- [x] 0.5 Questions SSVEP et EOG réglées en interne (DEC-023, DEC-025). À faire confirmer par le jury avec 0.4 : DEC-023, et l'EOG seulement si ce capteur est utilisé.
- [ ] 0.6 Demande à l'Inserm (prêt ou enregistrement sur place) et demandes de devis matériel (DEC-021, DEC-022).

## Phase 1 — Sans casque
- [ ] **J0** Pipeline et baselines sur données publiques (imagerie motrice 4 classes, SSVEP, P300). Installation : `DOCS/05_GUIDE_EQUIPE.pdf` (ch. 1)`.
- [ ] **J1** Choix du matériel (note de décision), sécurité électrique, consentement et plan de gestion des données validés.

## Phase 2 — Premier signal
- [ ] **J2** Test yeux ouverts / yeux fermés (rythme alpha), enregistrement volontaire d'artefacts.
- [ ] **J3** Comparatif des paradigmes en 2 classes sur nos données ; fixer les seuils de réussite.

## Phase 3 — Temps réel
- [ ] **J4** 2 classes + repos en temps réel → **niveau Minimum**.
- [ ] **J5** 4 classes + repos hors ligne, validées sur une autre séance.
- [ ] **J6** 4 commandes en temps réel sur une interface simple.

## Phase 4 — Jeu
- [ ] **J7** Jeu simplifié (commandes discrètes, voiture lente).
- [ ] **J8** Jeu de voiture à 4 commandes sur circuit → **niveau Cible**.
- [ ] **J9** Plusieurs participants, calibration réduite, démonstration au jury → **niveau Ambition**.

## Dépendances
- J0 et J1 peuvent avancer en parallèle.
- **Aucun essai sur un humain (J2 et suivants) avant** : consentement validé, plan de gestion des données validé, checklist de sécurité prête.
- Les dates sont à fixer dès que les échéances ESGI sont connues.
