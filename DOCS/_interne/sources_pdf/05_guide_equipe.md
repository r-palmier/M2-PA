---
titre: Guide de l'équipe
sous_titre: Arrivée, bases de l'EEG, charte d'équipe et glossaire
version: 0.1.1
date: 2 décembre 2026
public: les 6 membres de l'équipe
couverture: oui
---

<p class="intro-titre">À qui s'adresse ce livret</p>

Aux membres de l'équipe, en particulier ceux qui découvrent l'EEG. À lire en premier en arrivant sur le projet.

Ce livret réunit le guide d'arrivée, l'introduction à l'EEG, la charte d'équipe (rôles, décisions, règles de travail) et le glossaire.

<div class="encadre" markdown="1">
**Lire les étiquettes.** [DÉCLARÉ] décidé par l'équipe · [ORIENTATION] préférence, pas encore une décision · [PROPOSITION] piste proposée, non validée · [À VALIDER] sujet ouvert · [EXCLU] exclu par l'équipe · [À VÉRIFIER] information à contrôler · [INCONNU] donnée absente. Les numéros **DEC-0xx** renvoient au registre des décisions (`DOCS/suivi/REGISTRE_DECISIONS.md`) ; **S01**, **S02**… à la bibliographie (`DOCS/suivi/BIBLIOGRAPHIE.md`).
</div>

<p class="intro-titre">Sommaire</p>

[TOC]


<p class="intro-titre">Historique des versions</p>

| Version | Date | Changements |
|---|---|---|
| 0.1.1 | 02/12/2026 | Chemins mis à jour : documents de suivi dans `DOCS/suivi/`, sources et archives dans `DOCS/_interne/`. |
| 0.1.0 | 02/12/2026 | Fusion du guide d'arrivée, des bases EEG, de la charte et du glossaire ; charte à jour (dépôt M2-PA, règle de modification des PDF). |


# 1. Guide d'arrivée

**Statut : [PROPOSITION] du 2 décembre 2026, provisoire.** La stack logicielle n'est pas choisie (DEC-012). Ce guide sert à démarrer **J0** (données publiques) et sera complété après J1.

## 1. Lire, dans cet ordre (≈ 45 min)
1. `README.md` à la racine du dépôt.
2. La note de cadrage (`DOCS/01_NOTE_DE_CADRAGE.pdf`).
3. Dans ce livret : la charte (chapitre 3), puis les bases EEG (chapitre 2). Garder le glossaire (chapitre 4) ouvert.
4. Le Dossier projet (`DOCS/02_DOSSIER_PROJET.pdf`), au moins le chapitre 5 (jalons et métriques).
5. `DOCS/suivi/PROGRESS.md` : où on en est.

## 2. Installer l'environnement (proposition pour J0)
Python est proposé parce que les bibliothèques EEG de référence y sont. Les noms des bibliothèques ci-dessous existent ; les **versions compatibles ne sont pas encore vérifiées**.

```powershell
# Dans le dossier du dépôt
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install mne moabb pyriemann scikit-learn brainflow pylsl matplotlib jupyter
pip freeze > requirements.txt   # à faire une seule fois, par la personne qui fige les versions
```
Une fois `requirements.txt` commité, les autres font : `pip install -r requirements.txt`.

| Bibliothèque | Rôle |
|---|---|
| `mne` | Lire, filtrer, découper et visualiser l'EEG |
| `moabb` | Télécharger des jeux de données BCI publics et les comparer avec un protocole standard |
| `pyriemann` | Méthodes riemanniennes |
| `scikit-learn` | CSP+LDA, validation croisée, métriques |
| `brainflow`, `pylsl` | Acquisition temps réel (à partir de J2) |

## 3. Premier exercice (J0)
1. Avec MOABB, charger le jeu de données BCI Competition IV 2a (imagerie motrice 4 classes) [nom exact du jeu dans MOABB à vérifier].
2. Reproduire une baseline **CSP + LDA** en 2 classes (main gauche / main droite), puis en 4 classes.
3. Calculer balanced accuracy et kappa, plus le seuil du hasard par test de permutation.
4. Remplir une fiche dans `DOCS/suivi/journal/`.

## 4. Règles de travail
- Une tâche = une branche git = une pull request relue par quelqu'un d'autre.
- Les données vont dans `data/`, ignoré par git. Jamais de données de participants ailleurs.
- Configuration (chemins, paramètres) dans un fichier de config, pas en dur dans le code.
- Graine aléatoire fixée pour tout résultat présenté.

## 5. À compléter après J1
- [ ] Matériel choisi et notice
- [ ] Procédure de pose du casque
- [ ] Lancement de l'acquisition temps réel
- [ ] Structure définitive du code (`src/`, `notebooks/`, `configs/`)
- [ ] Commandes de test


# 2. Les bases : EEG, électrodes et paradigmes

**Public :** les membres de l'équipe qui découvrent l'EEG. À lire en 5 minutes, avec le glossaire (chapitre 4) à côté.
**Statut :** document d'introduction, rédigé le 2 décembre 2026 à partir de connaissances générales. Les références précises restent **[À VÉRIFIER]** avant toute reprise dans un rendu. Il ne prend aucune décision.

## 1. L'EEG, c'est quoi ?
On pose des **électrodes** (petits capteurs conducteurs) sur le cuir chevelu. Elles mesurent l'activité électrique de grands groupes de neurones, surtout ceux situés près de la surface. Le signal est très faible (quelques microvolts) et bruité : le placement des électrodes compte beaucoup.

Attention : l'EEG capte aussi les clignements, les mouvements des yeux et la mâchoire (les **artefacts**). Ils ne doivent jamais servir de commande.

## 2. Lire les noms C3, Oz, Pz
C'est le **système international 10-20**, une carte commune pour placer les électrodes aux mêmes endroits.

| Élément | Signification |
|---|---|
| Lettre | Région : **F** frontal (avant), **C** central (sommet), **P** pariétal (haut-arrière), **O** occipital (arrière), **T** temporal (côtés). Des combinaisons (PO) désignent un point intermédiaire. |
| Chiffre | Côté : **impair = gauche**, **pair = droite** |
| z | Ligne du milieu, du nez à la nuque |

Exemples : **C3** = sommet côté gauche ; **Oz** = arrière, au milieu.

## 3. Trois paradigmes
Un **paradigme** est une façon de produire un signal cérébral que l'ordinateur sait reconnaître. Le projet en envisage d'autres (tâches mentales, hybrides), non détaillés ici.

| Paradigme | Ce que fait la personne | Électrodes clés | Ce qu'on détecte |
|---|---|---|---|
| **Imagerie motrice** | Elle imagine un mouvement (main gauche, main droite…) sans bouger | C3, Cz, C4 (cortex moteur) | Une baisse de certains rythmes (environ 8 à 30 Hz) au-dessus de la zone concernée |
| **SSVEP** | Elle regarde une cible qui clignote à fréquence fixe | O1, Oz, O2 (cortex visuel) | Une oscillation à la même fréquence (et à ses multiples) |
| **P300** | Elle surveille sa cible pendant que plusieurs options s'allument dans le désordre | Cz, Pz (souvent complétées à l'arrière) | Un pic positif environ 300 ms après l'allumage de sa cible |

- **Imagerie motrice :** la commande est croisée. Imaginer la main droite agit surtout du côté gauche (C3), et inversement. Pas de stimulus à regarder, mais un entraînement est nécessaire et les résultats varient beaucoup d'une personne à l'autre.
- **SSVEP :** quatre cibles à quatre fréquences peuvent donner quatre commandes. Il faut un écran à stimuli.
- **P300 :** il faut généralement répéter les allumages plusieurs fois pour être fiable, ce qui ralentit la commande.

## 4. Conséquence pour le matériel
Le casque doit avoir des électrodes aux bons endroits pour chaque paradigme testé. Un casque avec seulement quelques électrodes sur le front ne conviendrait à aucun des trois. Comparatif : livret Matériel (`DOCS/03_MATERIEL.pdf`).

## 5. Essais, artefacts et EOG
Un **essai** est une tentative enregistrée : par exemple, « imagine ta main gauche » pendant 4 secondes. Une séance en contient des dizaines.

Un essai est **contaminé** quand un parasite (**artefact**) s'est mélangé au signal cérébral : clignement, mouvement des yeux, mâchoire serrée, mouvement de la tête. Les signaux des yeux sont bien plus forts que ceux du cerveau.

**Le piège :** si une personne regarde un peu à gauche chaque fois qu'elle pense « gauche », le modèle peut apprendre à lire les yeux et non le cerveau. Les scores seraient excellents, mais la voiture ne serait pas pilotée par le cerveau.

L'**EOG** (électro-oculogramme) mesure l'activité électrique liée aux yeux, avec des électrodes placées autour d'eux.

| Usage de l'EOG | Position du projet |
|---|---|
| Commander la voiture | **Interdit** (DEC-006) |
| Repérer les essais contaminés | **Non prioritaire** : envisagé seulement si nous plaçons nous-mêmes les électrodes, sans casque tout fait (DEC-025). Accord du jury à demander dans ce cas. |

Sans capteur EOG, pistes à essayer **[PROPOSITION]** :
- repérer les clignements sur les électrodes EEG à l'avant, si le casque en a ;
- séparer les parasites par traitement du signal (ICA, *analyse en composantes indépendantes*), dont l'efficacité avec peu de canaux est **[À VÉRIFIER]** ;
- demander au participant de fixer un point et de limiter les clignements pendant l'essai ;
- faire des tests de contrôle montrant que le modèle n'utilise pas les yeux.

La détection sera peut-être moins précise qu'avec un capteur dédié.

## 6. Deux points à ne pas oublier
- **Regarder les cibles est accepté :** en SSVEP et P300, le signal est cérébral même si le choix passe par le regard. Les trois paradigmes sont autorisés (DEC-023). Les mouvements des yeux ne doivent jamais servir de commande.
- **Sécurité :** les stimuli clignotants (SSVEP, P300 à flashs) sont exclus pour toute personne ayant un antécédent d'épilepsie ou de crise déclenchée par la lumière. Aucun essai humain avant validation (voir le livret Éthique, sécurité et données, ch. 2).


# 3. Charte d'équipe

**Statut : [PROPOSITION] du 2 décembre 2026, à valider et compléter en réunion d'équipe.**
**Public :** les 6 membres de l'équipe.

Pourquoi ce document : à six, sans règles explicites, les décisions se prennent deux fois, le travail se chevauche et personne ne se sent responsable de la partie difficile.

## 1. Rôles
Chaque rôle a un **responsable** (il décide et rend compte), pas forcément un exécutant unique. Tout le monde code.

| Rôle | Responsabilités | Jalons clés | Responsable |
|---|---|---|---|
| Coordination | Planning, réunions, lien avec l'encadrant et le jury, `DOCS/suivi/PROGRESS.md` | Tous | _à compléter_ |
| Matériel et acquisition | Choix et achat du casque, montage, BrainFlow/LSL, qualité du signal | J1, J2 | _à compléter_ |
| Traitement du signal | Prétraitement, rejet d'artefacts, preuve d'origine cérébrale | J2, J3 | _à compléter_ |
| Modèles et évaluation | Baselines (CSP+LDA, CCA, riemannien, EEGNet…), protocole de validation, statistiques | J0, J3, J5 | _à compléter_ |
| Temps réel et jeu | Boucle temps réel, interface, jeu de voiture, latence | J4, J6–J8 | _à compléter_ |
| Protocole, éthique et données | Consentement, plan de gestion des données, sécurité, journal d'expériences, documentation | J1, puis à chaque essai | _à compléter_ |

**Binômes conseillés :** J0 en entier (tout le monde apprend sur les données publiques), puis par paire de rôles proches.

## 2. Comment on décide
- Une décision technique = une ligne dans `DOCS/suivi/REGISTRE_DECISIONS.md` (ID, date, statut, justification).
- **Petite décision** (dans son rôle) : le responsable décide et l'inscrit.
- **Décision structurante** (matériel, paradigme retenu, dépense, protocole sur des humains) : en réunion, majorité de l'équipe, encadrant informé.
- Une décision n'est pas rediscutée sans fait nouveau.

## 3. Rituels
| Quand | Quoi | Durée |
|---|---|---|
| Chaque semaine | Point d'équipe : fait / prévu / bloquants, mise à jour de `DOCS/suivi/PROGRESS.md` | 30 min |
| Fin de jalon | Démo interne + rétro (ce qui a marché, ce qu'on change) | 1 h |
| Avant chaque essai sur un humain | Vérification de la checklist de sécurité et du consentement | 10 min |

_Jour et heure du point hebdomadaire : à compléter._

## 4. Outils
- **Code et documentation :** le dépôt git public `M2-PA` sur GitHub (créé le 2 décembre 2026). Une branche par tâche, fusion par pull request relue par une autre personne.
- **Tâches :** tickets du dépôt (issues) ou tableau Kanban, _à choisir_.
- **Discussion :** _à compléter_ (Discord, Teams…). Les décisions prises en discussion sont **recopiées dans le registre**, sinon elles n'existent pas.
- **Données EEG :** jamais dans git ni sur un drive personnel. Voir *Éthique, sécurité et données, ch. 1*.

## 5. Sources, données et documentation
- Une source, un chiffre ou un prix reste **[À VÉRIFIER]** tant que personne n'a lu la source.
- Une proposition n'est pas une décision d'équipe (statut [PROPOSITION]).
- Ne jamais envoyer de données de participants à un service externe.
- **Modifier la doc humaine :** on modifie la source dans `DOCS/_interne/sources_pdf/`, jamais le PDF. Puis on relance `python tools/build_pdf.py`, on augmente la version dans l'en-tête et on ajoute une ligne à « Historique des versions ».
- Le plan, l'avancement, le registre et le journal existent en un seul exemplaire.

## 6. Engagements
- Prévenir tôt quand on est bloqué ou en retard (plus de 2 jours).
- Toute expérience est notée dans le journal, y compris les échecs.
- On critique le travail, pas les personnes.
- Conflit non résolu entre membres : coordination, puis encadrant.

## Validation
| Membre | Rôle | Date d'accord |
|---|---|---|
| | | |
| | | |
| | | |
| | | |
| | | |
| | | |


# 4. Glossaire

**Public :** toute l'équipe, surtout les membres qui découvrent l'EEG. Ordre alphabétique. Ajoutez les termes qui vous ont posé problème.

| Terme | Explication simple |
|---|---|
| **Alpha (rythme)** | Oscillation vers 8–12 Hz, plus forte à l'arrière du crâne quand on ferme les yeux. Sert au test J2 : si on la voit, le casque capte bien le cerveau. |
| **Artefact** | Signal enregistré qui ne vient pas du cerveau : clignement, mouvement des yeux, mâchoire, câble qui bouge, secteur à 50 Hz. Le piège n°1 : un modèle peut apprendre à utiliser les artefacts. |
| **Balanced accuracy** | Moyenne des taux de réussite par classe. Plus honnête que l'accuracy quand les classes n'ont pas le même nombre d'essais. |
| **BCI** | *Brain-Computer Interface*, interface cerveau-ordinateur : système qui transforme l'activité cérébrale en commandes. |
| **BrainFlow** | Bibliothèque libre qui lit les données de nombreux casques EEG avec le même code. |
| **Boucle fermée** | Le participant voit le résultat de sa commande en direct et peut s'adapter. S'oppose à « hors ligne ». |
| **Calibration** | Séance d'enregistrement qui sert à entraîner le modèle pour une personne donnée, avant de l'utiliser. |
| **Canal** | Un signal enregistré par une électrode (par rapport à une référence). « 8 canaux » = 8 électrodes utiles. |
| **CCA** | *Canonical Correlation Analysis*. Méthode classique pour le SSVEP : cherche quelle fréquence de clignotement est la plus présente dans l'EEG. |
| **CSP** | *Common Spatial Patterns*. Filtre qui combine les électrodes pour mieux séparer deux classes (ex. main gauche / main droite). Souvent suivi d'un LDA. |
| **Époque (epoch)** | Morceau de signal découpé autour d'un événement (ex. de 0 à 4 s après la consigne). C'est l'unité qu'on classe. |
| **EEG** | Électroencéphalographie : mesure, à la surface du crâne, de l'activité électrique du cerveau. Signal très faible (microvolts) et bruité. |
| **EEGNet** | Petit réseau de neurones convolutif conçu pour l'EEG. |
| **EMG / EOG** | Signaux électriques des muscles / des yeux. **Interdits comme commande** dans ce projet. |
| **ERD / ERS** | Baisse / hausse de puissance d'un rythme (mu, bêta) pendant un mouvement réel ou imaginé. C'est ce que détecte l'imagerie motrice. |
| **Essai** | Une tentative enregistrée (une consigne et la réponse de la personne). Il est **contaminé** si un artefact s'y est mélangé. |
| **Faux déclenchement** | Commande envoyée alors que la personne ne voulait rien faire. Métrique clé du temps réel. |
| **Fuite de données** | Quand des informations du test se retrouvent dans l'entraînement (ex. deux fenêtres du même essai réparties entre train et test). Gonfle artificiellement les scores. |
| **Hors ligne** | Analyse faite après coup sur des données enregistrées, sans contrôle en direct. |
| **Impédance** | Qualité du contact électrode-peau. Plus elle est basse, meilleur est le signal. |
| **Imagerie motrice (MI)** | Imaginer un mouvement (main gauche, main droite, pieds, langue) sans le faire. Modifie les rythmes de la zone motrice correspondante. |
| **ICA** | *Independent Component Analysis* : sépare les sources mélangées dans le signal, utilisée pour isoler des artefacts comme les clignements. |
| **ITR** | *Information Transfer Rate*, en bits/min : combine précision, nombre de commandes et vitesse. Permet de comparer des BCI différentes. |
| **Kappa de Cohen** | Score qui corrige la part de bonnes réponses due au hasard. 0 = hasard, 1 = parfait. |
| **LDA** | *Linear Discriminant Analysis*, classifieur linéaire simple et robuste, classique en BCI. |
| **LSL** | *Lab Streaming Layer* : outil qui synchronise plusieurs flux (EEG, marqueurs d'événements) en temps réel. |
| **Marqueur** | Horodatage d'un événement (début de consigne, flash) enregistré avec l'EEG. Indispensable pour découper les époques. |
| **Mu / bêta (rythmes)** | Oscillations de la zone motrice (environ 8–13 Hz et 13–30 Hz) qui diminuent quand on bouge ou qu'on imagine bouger. |
| **P300** | Onde positive environ 300 ms après un stimulus rare et attendu (ex. la lettre qu'on cherche qui clignote). |
| **Paradigme** | Façon de produire un signal reconnaissable : imagerie motrice, SSVEP, P300, tâche mentale… |
| **Pseudonymisation** | Remplacer le nom par un code (`P03`). Les données restent personnelles tant que la table de correspondance existe. |
| **Riemannien (méthode)** | Approche qui classe les matrices de covariance de l'EEG avec une géométrie adaptée. Souvent citée comme performante avec peu de données **[À VÉRIFIER]**. |
| **SSVEP** | *Steady-State Visual Evoked Potential* : quand on regarde une zone qui clignote à 12 Hz, le cortex visuel oscille à 12 Hz. Chaque commande = une fréquence. |
| **Test de permutation** | On mélange les étiquettes au hasard des centaines de fois pour voir quel score le hasard obtient. Notre score doit le dépasser nettement. |
| **TCN** | *Temporal Convolutional Network*, réseau de neurones pour séries temporelles. |
| **Validation inter-séance / inter-sujet** | Entraîner sur une séance (ou une personne) et tester sur une autre. Bien plus exigeant, et plus réaliste, qu'un test sur la même séance. |
