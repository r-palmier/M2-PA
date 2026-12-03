---
titre: Dossier projet
sous_titre: Objectif, périmètre, état de l'art, protocole, jalons et métriques
version: 0.1.1
date: 2 décembre 2026
public: membres de l'équipe, encadrant, jury
couverture: oui
---

<p class="intro-titre">À qui s'adresse ce livret</p>

Aux membres de l'équipe, à l'encadrant et au jury qui veulent le détail du projet. Pour une vue en 5 minutes, lire d'abord la note de cadrage (livret 01).

Ce livret réunit ce qui était auparavant réparti en cinq fichiers : synthèse, périmètre, état de l'art, protocole, jalons et métriques. Les décisions vivantes (registre), le plan et l'avancement restent dans `DOCS/` au format texte, car ils changent à chaque session.

<div class="encadre" markdown="1">
**Lire les étiquettes.** [DÉCLARÉ] décidé par l'équipe · [ORIENTATION] préférence, pas encore une décision · [PROPOSITION] piste proposée, non validée · [À VALIDER] sujet ouvert · [EXCLU] exclu par l'équipe · [À VÉRIFIER] information à contrôler · [INCONNU] donnée absente. Les numéros **DEC-0xx** renvoient au registre des décisions (`DOCS/suivi/REGISTRE_DECISIONS.md`) ; **S01**, **S02**… à la bibliographie (`DOCS/suivi/BIBLIOGRAPHIE.md`).
</div>

<p class="intro-titre">Sommaire</p>

[TOC]


<p class="intro-titre">Historique des versions</p>

| Version | Date | Changements |
|---|---|---|
| 0.1.1 | 02/12/2026 | Chemins mis à jour : documents de suivi dans `DOCS/suivi/`, sources et archives dans `DOCS/_interne/`. |
| 0.1.0 | 02/12/2026 | Fusion de la synthèse, du périmètre, de l'état de l'art, du protocole et des jalons ; doublons retirés. |


# 1. Cadre et objectif

**État de consolidation :** 1er décembre 2026, mis à jour le 2 décembre 2026

## 1. Cadre
- **[DÉCLARÉ]** Projet annuel ESGI (M2).
- **[INCONNU]** Échéances, livrables attendus, critères d'évaluation du jury.

## 2. Objectif
**[DÉCLARÉ — formulation validée le 2 décembre 2026]**

> Piloter une voiture dans un jeu avec quatre commandes (gauche, droite, avancer, freiner) en n'utilisant que des signaux d'activité électrique du cerveau. Comparer plusieurs méthodes de décodage et mesurer rigoureusement jusqu'où on arrive.

Les critères du jury étant inconnus, l'objectif est découpé en trois niveaux :

| Niveau | Résultat attendu |
|---|---|
| **Minimum** | Une chaîne complète (casque → commande) qui distingue 2 commandes en temps réel mieux que le hasard, preuves statistiques à l'appui. |
| **Cible** | 4 commandes en temps réel sur une interface simple, puis dans le jeu. |
| **Ambition** | Circuit complet, sur plusieurs personnes, avec calibration courte. |

Le jeu à 4 commandes est l'objectif final. Sa faisabilité n'est pas démontrée : c'est précisément ce que le projet doit mesurer.

## 3. Contrainte centrale
**[DÉCLARÉ]** Seule l'**activité électrique du cerveau** sert d'entrée. En pratique, cela veut dire l'EEG de surface, la seule technique électrique non invasive à la portée du projet (la MEG est hors budget).

Sont exclus : capteurs optiques ou d'oxygénation (fNIRS), eye-tracker, caméra, capteurs de mouvement et gyroscope, ainsi que les signaux musculaires et oculaires (EMG, EOG) comme entrées de commande. Détails dans *Dossier projet, ch. 2*.

## 4. Équipe et moyens
- **[DÉCLARÉ]** Six personnes, avec des compétences en IA et du temps de développement.
- **[ORIENTATION]** Construire une partie de la solution soi-même plutôt qu'acheter un produit clé en main.
- **[ORIENTATION]** Maximiser les chances de réussite sans dépense excessive.
- **[INCONNU]** Budget plafond, répartition des rôles, participants aux essais, matériel informatique.

## 5. Moyens à tester
**[DÉCLARÉ]** Plusieurs paradigmes seront comparés. Aucun n'est exclusif, et l'imagerie motrice n'est qu'une piste parmi d'autres :
- imagerie motrice (main gauche, main droite, pieds, langue) ;
- SSVEP (stimuli visuels clignotants à des fréquences différentes) ;
- P300 ;
- tâches mentales (calcul mental, relaxation…) ;
- combinaisons hybrides de ces paradigmes.

Détails au chapitre 3 ; jalons et métriques au chapitre 5.

## 6. État actuel
Projet en phase de cadrage. Objectif et contrainte validés. Aucun matériel, paradigme, pipeline ou protocole final n'est choisi.


# 2. Périmètre et exclusions

**Mis à jour le 2 décembre 2026**

## Périmètre confirmé
- BCI non invasive dont la seule entrée est l'**activité électrique du cerveau**, captée par EEG de surface.
- Projet annuel ESGI, équipe de six personnes.
- Comparaison de plusieurs paradigmes de décodage (non exclusifs).
- Objectif final : jeu de voiture à quatre commandes (chapitre 1).
- Développement maison possible.

## Exclusions explicites
**[DÉCLARÉ]** On ne mesure que l'activité électrique du cerveau. Sont exclus :
- les capteurs optiques et d'oxygénation sanguine (fNIRS, oxymétrie) ;
- l'eye-tracker et le suivi du regard ;
- les capteurs de mouvement, le gyroscope et l'accéléromètre ;
- les caméras ;
- les mouvements de tête comme canal de commande ;
- les signaux musculaires (EMG) et oculaires (EOG) comme entrées de commande ;
- les techniques invasives et les techniques hors de portée (implants, MEG, IRMf).

## Conséquence méthodologique : prouver que c'est le cerveau
L'EEG capte aussi des artefacts : clignements, mouvements des yeux, contraction de la mâchoire. Exclure les capteurs auxiliaires ne supprime pas ces artefacts. Un modèle d'IA peut apprendre à s'en servir à notre insu.

Il faudra donc **démontrer** que les commandes viennent de l'activité cérébrale (voir « Preuve d'origine cérébrale », chapitre 5).

## Paradigmes à regard (SSVEP, P300)
Le SSVEP et le P300 demandent de **regarder** des cibles à l'écran. Le signal utilisé est bien cérébral, mais le choix de la commande passe par la direction du regard. Ils sont **acceptés**, comme l'imagerie motrice (DEC-023). Les mouvements des yeux eux-mêmes ne doivent jamais servir de commande.

## Non-objectifs
- Lire les pensées ou le langage intérieur.
- Décoder une intention arbitraire sans entraînement.
- Démontrer une capacité médicale ou clinique.
- Améliorer artificiellement les résultats avec des signaux non cérébraux.

## À clarifier
- Capteur EOG non prioritaire, envisagé seulement si nous plaçons les électrodes nous-mêmes (pas de casque tout fait), uniquement pour repérer les essais contaminés, jamais comme commande (DEC-025).
- Les questions encore ouvertes (calibration individuelle, une ou plusieurs personnes, seuils de réussite…) sont tenues à jour dans une seule liste : `DOCS/suivi/REGISTRE_DECISIONS.md`, §2.


# 3. Paradigmes et état de l'art

**Nature du document :** synthèse de cadrage, pas une revue systématique. Les références sont listées dans la bibliographie (`DOCS/suivi/BIBLIOGRAPHIE.md`). Les articles doivent être relus avant de reprendre une affirmation précise.

## 1. Paradigmes à tester (non exclusifs)
**[DÉCLARÉ — 2 décembre 2026]** Plusieurs paradigmes seront comparés (jalon J3). L'imagerie motrice n'est qu'une piste parmi d'autres. Seule l'activité électrique du cerveau (EEG) est captée.

| Paradigme | Principe général | 4 commandes ? | Limites à garder en tête |
|---|---|---|---|
| Imagerie motrice (MI) | L'utilisateur imagine un mouvement sans l'exécuter ; des changements de rythmes sensorimoteurs μ/β peuvent être exploités. | Oui : main gauche, main droite, pieds, langue (4 classes classiques). | Variabilité interindividuelle, apprentissage, calibration, faible séparabilité chez certains utilisateurs, artefacts et dérive temporelle. |
| SSVEP | Réponse EEG liée à l'observation d'un stimulus visuel périodiquement modulé. | Oui : 4 zones clignotant à 4 fréquences. Souvent cité comme robuste **[À VÉRIFIER]**. | Nécessite de regarder les stimuli (accepté, DEC-023). Fatigue visuelle. |
| P300 | Potentiel évoqué lié à un stimulus rare/pertinent dans une séquence. | Possible. | Débit limité : plutôt adapté aux menus qu'à la conduite continue. |
| Tâches mentales | Calcul mental, relaxation, rotation mentale, musique imaginée… | Possible. | Séparabilité et rapidité incertaines en EEG. |
| Hybride | Combinaison, par exemple l'imagerie motrice pour la direction et un autre paradigme pour avancer et freiner. | Oui. | Intégration plus complexe. |
| Mental Commands | Terme commercial/générique utilisé pour des systèmes de commandes mentales propriétaires. | — | À traiter avec prudence : peut désigner une fonctionnalité propriétaire plutôt qu'une méthode reproductible. |

Modalités exclues par l'équipe : fNIRS (optique/oxygénation), MEG, IRMf, implants. Voir le chapitre 2.

## 2. Faits scientifiques à distinguer
- **Établi au niveau général :** l'EEG mesure des différences de potentiel électrique à la surface du cuir chevelu ; il ne lit pas directement les pensées.
- **Démontré dans la littérature :** des systèmes BCI peuvent classifier certains paradigmes expérimentaux, notamment l'imagerie motrice, les SSVEP et les P300, dans des protocoles contrôlés.
- **Démontré mais limité :** certaines commandes discrètes et sélections d'interface peuvent être réalisées par EEG dans des conditions expérimentales ; cela ne signifie pas un contrôle universel, sans calibration, ni une performance stable dans toutes les situations.
- **Non établi pour ce projet :** la faisabilité d'un contrôle à quatre commandes (gauche/droite/avancer/freiner) fiable, rapide et stable sur le jeu visé.
- **À ne pas extrapoler :** une bonne accuracy sur des segments EEG aléatoirement répartis entre train et test ne prouve pas la généralisation à une nouvelle session ou à un nouvel utilisateur.

## 3. Limites fondamentales et pratiques
1. **Faible rapport signal/bruit :** EEG de scalp de faible amplitude, contaminé par mouvements, activité musculaire, clignements, réseau électrique et environnement.
2. **Résolution spatiale limitée :** volume conduction et mélange des sources ; localisation précise difficile.
3. **Variabilité interindividuelle :** les caractéristiques discriminantes diffèrent entre personnes.
4. **Variabilité intra-individuelle :** fatigue, attention, placement des électrodes, impédances, session et apprentissage modifient les données.
5. **Calibration :** un modèle entraîné sur une personne/session peut perdre ses performances sur une autre.
6. **Latence et stabilité :** fenêtres plus longues peuvent améliorer le signal mais ralentir la commande.
7. **Faux positifs :** un système interactif doit éviter d'envoyer des commandes involontaires.
8. **Nombre de classes :** augmenter le nombre de commandes peut dégrader la séparabilité et le débit utile.
9. **Artefacts :** interdire les capteurs de mouvement/yeux comme modalités de commande ne supprime pas les artefacts correspondants dans l'EEG.
10. **Boucle fermée :** classifier des essais étiquetés est plus simple que contrôler une application en continu.

## 4. Familles de méthodes citées
Pistes mentionnées dans les échanges :
- CSP (*Common Spatial Patterns*) + LDA comme baseline classique pour l'imagerie motrice ;
- méthodes de géométrie riemannienne ;
- CCA (*Canonical Correlation Analysis*) comme baseline classique pour le SSVEP **[PROPOSITION]** ;
- EEGNet ;
- TCN (*Temporal Convolutional Network*).

Ces méthodes sont des pistes à comparer, pas des choix validés. Comparer les baselines classiques aux modèles profonds sur un protocole de validation strict, avec séparation par session et participant.

## 5. Conclusions opérationnelles provisoires
- Commencer par un problème restreint et mesurable.
- Comparer les paradigmes en 2 classes avant de monter à 4 commandes (chapitre 5).
- Établir une baseline simple avant un réseau neuronal profond.
- Évaluer sur des sessions séparées et publier les matrices de confusion.
- Ne passer au contrôle continu qu'après une performance reproductible.
- Considérer le jeu de voiture comme objectif final, pas comme premier test scientifique.

## 6. Ce que ce document ne prétend pas faire
Il ne fournit pas une méta-analyse, des tailles d'effet, des chiffres de performance de référence ou une comparaison exhaustive des paradigmes. Les détails des recherches web antérieures ne sont que partiellement récupérables. Les sources listées doivent être ouvertes, vérifiées et annotées avant de transformer cette synthèse en état de l'art académique.


# 4. Protocole expérimental

**Statut :** [PROPOSITION], à valider par l'équipe. Ce chapitre décrit le pipeline et les règles de validation communs à tous les paradigmes. L'objectif est au chapitre 1, les jalons et métriques au chapitre 5.

## 1. Hypothèse de départ
Pour au moins un des paradigmes testés (imagerie motrice, SSVEP, P300, tâches mentales, hybride), des commandes peuvent être distinguées à partir de l'EEG, chez au moins certains participants, au-dessus du niveau du hasard, avec une acquisition et une validation rigoureuses.

## 2. Première tâche
Comparaison des paradigmes en 2 classes (jalon J3), précédée de baselines sur données publiques (J0). Exemple pour l'imagerie motrice : main gauche contre main droite, avec un état de repos.

Ce choix est un jalon de recherche proposé. Il ne faut pas le présenter comme une capacité déjà obtenue.

## 3. Pipeline conceptuel
1. Acquisition EEG synchronisée avec les marqueurs d'événements.
2. Contrôle qualité des canaux et des segments.
3. Prétraitement documenté (filtrage, référence, segmentation).
4. Extraction de caractéristiques ou apprentissage direct.
5. Entraînement sur données d'entraînement uniquement.
6. Validation sans fuite de données, idéalement par session.
7. Analyse des erreurs et des faux déclenchements.
8. Test en temps réel puis boucle fermée.

## 4. Baselines proposées
- CSP + LDA pour l'imagerie motrice ;
- CCA pour le SSVEP ;
- méthode riemannienne ;
- EEGNet ;
- TCN.

Ne pas comparer les modèles uniquement par leur score maximal. Utiliser les mêmes partitions et un protocole reproductible.

## 5. Validation
Éviter de mélanger des fenêtres issues du même essai ou de la même session entre train et test. Prévoir :
- séparation par essai ;
- validation inter-session ;
- si possible validation inter-sujets ;
- répétitions avec plusieurs participants ;
- analyse des performances individuelles, pas uniquement de la moyenne.

## 6. Passage à l'interface
Après une classification hors ligne suffisamment stable :
- interface visuelle simple ;
- commandes discrètes avec état neutre ;
- temporisation et seuil de confiance ;
- mécanisme anti-répétition ;
- mesure des faux déclenchements ;
- tests utilisateurs en boucle fermée.

Le contrôle de la voiture (gauche/droite/avancer/freiner) est l'objectif final. Il ne doit être tenté qu'après validation des commandes de base. La progression détaillée (J0 à J9) est au chapitre 5.

## 7. Journal expérimental
Pour chaque session, conserver (modèle de fiche : `DOCS/suivi/journal/MODELE_FICHE_SEANCE.md`) :
- identifiant pseudonymisé du participant ;
- date/version du protocole ;
- appareil, montage, canaux et fréquence ;
- paramètres d'acquisition ;
- état des électrodes/impédances si disponible ;
- événements et consignes présentés ;
- critères d'exclusion des segments ;
- versions de code et dépendances ;
- partition train/validation/test ;
- métriques, figures et erreurs ;
- incidents et déviations du protocole.

Respecter le consentement, la confidentialité et les règles applicables aux données humaines. Les exigences éthiques et réglementaires exactes restent à déterminer selon le cadre réel du projet.


# 5. Jalons et métriques

**Créé le 2 décembre 2026.** Statut : **[PROPOSITION]**. Les jalons et les métriques sont à valider par l'équipe. Les seuils chiffrés seront fixés à J3.

## 1. Jalons

| # | Jalon | Livrable / preuve | Niveau visé |
|---|---|---|---|
| J0 | **Sans casque** : pipeline et baselines sur des données publiques (par exemple BCI Competition IV 2a pour l'imagerie motrice à 4 classes, et un jeu de données SSVEP public ; à vérifier) | Scores de référence par méthode et par paradigme | — |
| J1 | Choix du matériel, analyse de sécurité électrique, cadre éthique et consentement | Note de décision argumentée | — |
| J2 | **Vérification du signal** : test yeux ouverts / yeux fermés (le rythme alpha doit apparaître), enregistrement volontaire d'artefacts | Preuve que le casque mesure l'activité cérébrale | — |
| J3 | **Comparatif des paradigmes** sur nos propres données, en 2 classes ; fixation des seuils de réussite | Choix argumenté du paradigme (ou de l'hybride) | — |
| J4 | 2 classes + repos en **temps réel** | Démo, métriques temps réel | **Minimum** |
| J5 | 4 classes + repos, hors temps réel, validées sur une autre séance | Matrice de confusion, métriques | — |
| J6 | 4 commandes en temps réel sur une interface simple (4 flèches ou curseur) | Faux déclenchements, latence | **Cible** (1ʳᵉ partie) |
| J7 | Jeu simplifié : commandes discrètes, voiture lente | Taux de manœuvres réussies | **Cible** |
| J8 | **Jeu de voiture à 4 commandes** sur circuit | Temps au tour, sorties de piste | **Cible** atteinte |
| J9 | Robustesse : autres participants, calibration réduite ; démonstration jury | Rapport final | **Ambition** |

J0 peut démarrer immédiatement, en parallèle de J1.

**Pistes pour sécuriser les 4 commandes :**
- passer par des étapes intermédiaires : la voiture avance seule, 2 classes + repos pour tourner, puis ajouter le freinage ;
- associer les commandes aux 4 classes classiques d'imagerie motrice (main gauche → gauche, main droite → droite, pieds → avancer, langue → freiner) ;
- utiliser un hybride, par exemple l'imagerie motrice pour la direction et un autre paradigme pour avancer et freiner.

## 2. Métriques

### Qualité du signal (J2)
- Pourcentage de segments rejetés.
- Rapport signal/bruit.
- Impédance des électrodes, si l'appareil la fournit.
- Test alpha réussi ou non.

### Classification hors temps réel (J0, J3, J5)
- Balanced accuracy et kappa de Cohen.
- Matrice de confusion, précision, rappel et F1 par classe.
- **Seuil du hasard statistique** par test de permutation : avec peu d'essais, un score apparemment élevé peut n'être que du hasard.
- Performance **sur une autre séance** et **par participant**, pas seulement la moyenne.

### Temps réel (J4, J6)
- Débit d'information (ITR, en bits/min) et commandes utiles par minute.
- Latence entre intention et commande (médiane et distribution).
- **Faux déclenchements par minute** quand le participant est au repos.
- Temps de calibration nécessaire.

### Jeu (J7, J8)
- Taux de manœuvres réussies, temps au tour, sorties de piste.
- Comparaison avec le clavier (référence haute) et avec des commandes aléatoires (référence basse).
- Charge mentale perçue (questionnaire NASA-TLX).

### Preuve d'origine cérébrale (tous jalons à partir de J2)
- Cartes de l'activité utilisée par le modèle (topographies, poids spatiaux).
- Séance « placebo » sans intention de commande.
- Tests d'artefacts : vérifier que clignements, mouvements des yeux et contractions de la mâchoire ne déclenchent pas de commandes.

## 3. Seuils de réussite
**[À DÉFINIR à J3]**, à partir des scores obtenus sur les données publiques et sur nos premières données.

Repère souvent cité : environ 70 % de bonnes réponses en 2 classes comme seuil d'une BCI utilisable. **[À VÉRIFIER — source à retrouver]**
