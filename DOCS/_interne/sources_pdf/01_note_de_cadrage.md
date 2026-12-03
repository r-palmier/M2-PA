---
titre: Note de cadrage
sous_titre: Piloter une voiture par l'activité cérébrale (BCI / EEG)
version: 0.1.1
date: 2 décembre 2026
public: jury, encadrant, toute personne extérieure
couverture: non
---

**Projet annuel ESGI M2 · équipe de 6 personnes.** Lecture : 5 minutes. Documents détaillés : les autres livrets de `DOCS/` (index dans `README.md`).

## 1. Le problème
Une interface cerveau-ordinateur (BCI) transforme l'activité électrique du cerveau en commandes. Les démonstrations grand public laissent souvent croire que c'est simple. En réalité, avec un casque EEG accessible, distinguer de façon fiable **plus de deux commandes en temps réel** reste difficile. Les résultats varient aussi beaucoup d'une personne à l'autre.

## 2. L'objectif
> Piloter une voiture dans un jeu avec **quatre commandes** (gauche, droite, avancer, freiner) en n'utilisant **que des signaux d'activité électrique du cerveau**. Comparer plusieurs méthodes de décodage et **mesurer rigoureusement** jusqu'où on arrive.

| Niveau | Résultat attendu |
|---|---|
| **Minimum** | Chaîne complète casque → commande qui distingue 2 commandes en temps réel mieux que le hasard, preuves statistiques à l'appui. |
| **Cible** | 4 commandes en temps réel sur une interface simple, puis dans le jeu. |
| **Ambition** | Circuit complet, sur plusieurs personnes, avec calibration courte. |

La faisabilité du niveau Cible n'est pas acquise : **la mesurer fait partie du projet**.

## 3. Contraintes
- **Entrée unique : l'EEG de surface** (électrodes posées sur le cuir chevelu, aucun implant).
- **Exclus comme commande :** regard (eye-tracker), muscles (EMG), yeux (EOG), mouvements, caméra, capteurs optiques (fNIRS).
- **Budget limité** ; développement maison privilégié face aux solutions clés en main.
- Tests sur des **volontaires** : consentement, protection des données et sécurité obligatoires.

## 4. Démarche
1. **Données publiques d'abord (J0)** : construire le pipeline et des scores de référence avant tout achat.
2. **Matériel et cadre éthique (J1)**, puis **vérification que le casque capte bien le cerveau (J2)**.
3. **Comparaison de plusieurs paradigmes** sur nos données (J3) : imagerie motrice, SSVEP, P300, tâches mentales, hybride.
4. Montée progressive : 2 commandes en temps réel (J4) → 4 commandes (J5-J6) → jeu (J7-J8) → plusieurs personnes (J9).
5. À chaque étape, **prouver que le signal vient du cerveau** et non d'artefacts (clignements, mâchoire).

## 5. Livrables prévus
- Pipeline logiciel documenté et reproductible (acquisition, traitement, décodage, temps réel).
- Comparatif chiffré des paradigmes et des modèles (balanced accuracy, kappa, test du hasard, débit d'information, faux déclenchements).
- Démonstration en direct au niveau atteint.
- Rapport final : résultats, limites et analyse honnête des échecs.

## 6. Principaux risques
| Risque | Parade |
|---|---|
| 4 commandes impossibles à atteindre de façon fiable | Niveaux Minimum / Cible / Ambition ; étapes intermédiaires (la voiture avance seule, etc.) |
| Le modèle apprend des artefacts au lieu du cerveau | Tests d'artefacts, séance placebo, cartes d'activité |
| Matériel inadapté ou en retard | Travail sur données publiques en attendant (J0) |
| Forte variabilité entre personnes | Résultats par participant, calibration individuelle |
| Cadre éthique et RGPD mal anticipé | Consentement et plan de gestion des données **avant** le premier essai |

## 7. Questions posées au jury / à l'école
1. Échéances, livrables et critères d'évaluation ?
2. Quelles règles de l'école pour des essais sur des volontaires (consentement, données) ?
3. Un budget matériel est-il prévu ?
4. Les paradigmes où l'on regarde des cibles à l'écran (SSVEP, P300) sont-ils acceptés ? Le signal utilisé reste cérébral ; l'équipe les a acceptés.

Liste complète des questions ouvertes : `DOCS/suivi/REGISTRE_DECISIONS.md`, §2.


<p class="intro-titre">Historique des versions</p>

| Version | Date | Changements |
|---|---|---|
| 0.1.1 | 02/12/2026 | Chemins mis à jour : documents de suivi dans `DOCS/suivi/`, sources et archives dans `DOCS/_interne/`. |
| 0.1.0 | 02/12/2026 | Première version PDF, reprise de la note du 2 décembre. |
