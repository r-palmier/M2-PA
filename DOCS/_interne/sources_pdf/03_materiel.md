---
titre: Matériel
sous_titre: Comparatif des casques EEG et fiches des trois candidats
version: 0.1.1
date: 2 décembre 2026
public: membres de l'équipe (rôle Matériel en priorité), encadrant
couverture: oui
---

<p class="intro-titre">À qui s'adresse ce livret</p>

Aux membres de l'équipe qui préparent le choix du casque (jalon J1), et à l'encadrant ou à l'école pour une demande de financement.

### Les trois candidats suivis (DEC-022)
| Candidat | Rôle proposé | Coût total estimé (hors port, douane, TVA) | Chapitre |
|---|---|---|---|
| g.tec Unicorn Hybrid Black | [PROPOSITION] Premier choix en cas d'achat (sec par défaut, saline en repli) | environ 1 189 € (tout le matériel de tête inclus) | 2 |
| OpenBCI Cyton + bonnet | [PROPOSITION] Alternative flexible et éprouvée (gel ou kit sans gel) | environ 1 520 à 2 075 USD | 3 |
| Cerelog ESP-EEG | [PROPOSITION] Option économique, sous conditions (pas d'isolation) | environ 700 à 1 200 USD selon le bonnet | 4 |

**Stratégie d'accès [DÉCLARÉ] (DEC-021) :** d'abord demander à l'Inserm d'enregistrer chez eux ou de prêter un casque, dans le cadre d'un partenariat avec l'école ; sinon, l'école peut financer un achat.

Prix relevés sur le web le 2 décembre 2026 : ce ne sont **pas des devis**, à confirmer avant toute commande. Chaque fiche suit le même plan : prix, caractéristiques, logiciel, validation, points forts et faibles, questions ouvertes, sources datées.

<div class="encadre" markdown="1">
**Lire les étiquettes.** [DÉCLARÉ] décidé par l'équipe · [ORIENTATION] préférence, pas encore une décision · [PROPOSITION] piste proposée, non validée · [À VALIDER] sujet ouvert · [EXCLU] exclu par l'équipe · [À VÉRIFIER] information à contrôler · [INCONNU] donnée absente. Les numéros **DEC-0xx** renvoient au registre des décisions (`DOCS/suivi/REGISTRE_DECISIONS.md`) ; **S01**, **S02**… à la bibliographie (`DOCS/suivi/BIBLIOGRAPHIE.md`).
</div>

<p class="intro-titre">Sommaire</p>

[TOC]


<p class="intro-titre">Historique des versions</p>

| Version | Date | Changements |
|---|---|---|
| 0.1.1 | 02/12/2026 | Chemins mis à jour : documents de suivi dans `DOCS/suivi/`, sources et archives dans `DOCS/_interne/`. |
| 0.1.0 | 02/12/2026 | Fusion du comparatif et des trois fiches ; adéquation P300 de l'Unicorn nuancée (S01). |


# 1. Comparatif du matériel EEG

**Statut :** recherche web du 2 décembre 2026. Les prix viennent surtout des sites des fabricants, souvent contradictoires selon les pages. Ce ne sont **pas des devis** : tout est **[À VÉRIFIER]** avant achat.
**Orientation de l'équipe :** préférence pour le **sans gel**, pour l'aspect pratique (DEC-024, à confirmer par un test).
**Stratégie d'accès [DÉCLARÉ] :** l'Inserm d'abord (prêt ou enregistrement sur place), sinon financement par l'école (DEC-021).
Détail des trois candidats suivis (DEC-022) : chapitres 2 à 4. Ancienne comparaison du 1er décembre : `DOCS/_interne/archives/01_OPTIONS_MATERIELLES_DISCUTEES.md` (historique).

## 1. Critères, par ordre d'importance pour le projet
1. **Position des électrodes.** Imagerie motrice : C3, Cz, C4 (cortex moteur). SSVEP : O1, Oz, O2 (cortex visuel). P300 : Cz, Pz.
2. **Accès gratuit aux données brutes**, sans abonnement.
3. **Qualité du signal** : type d'électrodes (voir §2), puce d'acquisition, nombre de canaux.
4. **Intégration logicielle** : BrainFlow, LSL, Python.
5. **Maturité et sécurité** : produit éprouvé, documentation, communauté, isolation électrique.
6. **Coût total** : carte + casque + électrodes + gel + accessoires, pas seulement la carte.

## 2. Trois façons de poser une électrode
| Type | Principe | Pratique | Qualité attendue |
|---|---|---|---|
| **Sèche** | Picots posés sur le cuir chevelu | La plus rapide, pas de lavage | La plus bruitée |
| **Saline** | Quelques gouttes d'eau salée | Rapide, pas de lavage des cheveux | Intermédiaire à proche du gel |
| **Gel** | Gel conducteur injecté | Longue à poser, lavage et nettoyage | La référence |

## 3. Panorama des appareils, classés par pertinence

| Rang | Appareil | Canaux / positions | Électrodes | Données brutes / logiciel | Prix relevé | Points forts | Points faibles |
|---|---|---|---|---|---|---|---|
| 1 | **g.tec Unicorn Hybrid Black** | 8 : Fz, C3, Cz, C4, Pz, PO7, Oz, PO8 ; 24 bits, 250 Hz | Hybrides : sec, saline ou gel | Unicorn Suite, API Python ; BrainFlow **[À VÉRIFIER par un test]** | **1 189 €** casque seul (boutique g.tec) ; tarif éducation à demander | Positions adaptées aux trois paradigmes ; conçu pour la BCI ; signal validé à sec et en saline (S01) | Positions fixes ; P300 nettement plus faible à sec (S01) |
| 2 | **OpenBCI Cyton** (+ bonnet) | 8, positions libres selon le bonnet ; puce ADS1299 | Selon le bonnet (gel, sans gel ou picots secs) | Ouvert ; BrainFlow et LSL natifs | 999 à 1 249 USD (carte seule, « sold out » sur une page) | Référence académique et communautaire ; positions au choix | Cher pour 8 canaux ; bonnet et électrodes en plus ; import depuis les États-Unis |
| 3 | **OpenBCI Cyton + Daisy** | 16, positions libres | Selon le bonnet | Idem Cyton | 1 999 à 2 499 USD | Plus de canaux, plus de marge pour 4 classes | Prix |
| 4 | **Neurosity Crown** | 8 : CP3, C3, F5, PO3, PO4, F6, C4, CP4 ; 256 Hz | Sèches | Gratuit selon la FAQ ; SDK Python/JS ; BrainFlow et LSL « expérimentaux » | environ 1 499 USD (source fabricant) | Bonne couverture motrice (C3/C4, CP3/CP4) ; prêt à porter | Ni Cz ni Oz ; aucune validation indépendante trouvée ; sources surtout commerciales |
| 5 | **Cerelog ESP-EEG** | 8, positions libres ; puce ADS1299 (la même que le Cyton) ; 250 Hz | À acheter à part | Open source ; BrainFlow et LSL selon le fabricant | Carte : 299,99 USD (12/2025) ; 349,99 USD en promotion (08/2026). **Total avec bonnet : environ 700 à 1 200 USD** (voir la fiche) | La carte 8 canaux la moins chère | Produit récent ; **pas d'isolation galvanique** (batterie obligatoire) ; avec un bonnet de qualité, le total approche le prix de l'Unicorn |
| 6 | **PiEEG-8 / PiEEG-16** | 8 ou 16, positions libres ; puce ADS1299 | À acheter à part | Bibliothèques Python ; écosystème plus petit | 350 USD (8 canaux) / 390 USD (16 canaux), hors Raspberry Pi | Pas cher ; 16 canaux possibles | Raspberry Pi, bonnet et batterie en plus ; montage plus artisanal ; sécurité **[À VÉRIFIER]** |
| 7 | **Emotiv EPOC X** | 14 : AF3, F7, F3, FC5, T7, P7, O1, O2, P8, T8, FC6, F4, F8, AF4 | Mousses salines | Export des données brutes **payant** (abonnement EmotivPRO, environ 89 USD/mois selon une source tierce) | environ 999 USD | Beaucoup de canaux ; O1/O2 pour le SSVEP | **Ni C3, ni Cz, ni C4** (mauvais pour l'imagerie motrice) ; abonnement |
| 8 | **BrainBit** | 4 : T3, T4, O1, O2 ; 250 Hz | Sèches | SDK gratuit, export CSV/EDF+ | 399 à 499 USD | Pas cher ; SSVEP envisageable | **Aucune électrode motrice** ; 4 canaux |
| 9 | **OpenBCI Ganglion** | 4, positions libres | Selon le bonnet | BrainFlow | environ 625 USD | Ouvert | 4 canaux pour un prix proche des cartes à 8 canaux |
| — | **Muse 2 / Muse S** | 4 : TP9, AF7, AF8, TP10 (connu, non revérifié) | Sèches | — | — | — | **Non pertinent** : ni cortex moteur ni cortex visuel |

## 4. Sec, saline ou gel : ce que disent les études
Références complètes (S01…) : `DOCS/suivi/BIBLIOGRAPHIE.md`.

| Réf. | Étude | Matériel | Participants | Résultat | Lecture |
|---|---|---|---|---|---|
| S01 | Pontifex et Coffman, 2023 | **Unicorn Hybrid Black** contre amplificateur de laboratoire à gel | 20 | Spectre à sec : r = 0,84 ; en saline : r = 0,90. Réponses aux événements (type P300) : nettement plus faibles à sec, bonnes en saline. À sec comme en saline, 8 fois plus d'essais que le système de laboratoire pour détecter le P300 avec la même puissance statistique | Extraits du texte intégral |
| S02 | Xing et al., 2018 | SSVEP, 12 cibles, amplificateur de laboratoire (Neuroscan) | 11 | Précision 93,2 % à sec contre 97,4 % avec gel (écart significatif) ; débit 92 contre 101 bits/min | Texte en grande partie |
| S03 | Ng et al., 2022 | Bonnets de laboratoire 64 canaux | 115 | Préparation 12 min à sec contre 32 min ; canaux fiables 72 à 89 % contre 98 à 99 % ; pas de différence significative sur les mesures du signal | Texte en grande partie |
| S04 | *Sensors*, 2021 | Imagerie motrice des membres inférieurs | 10 | Pas de différence significative sec/humide, mais scores faibles dans les deux cas | **Résumé seulement, article non lu** |
| S05 | Frey, 2016 (non relu par les pairs) | OpenBCI contre g.tec, **avec gel** | 1 (P300) | P300 : 0,918 contre 0,961 (AUROC) | Texte en grande partie |
| S06 | D'Amico et de Sa, 2026 | Cyton contre BrainAmp, **avec gel** | 5 | Signaux très proches (r² 97 à 100 %) | Texte en grande partie |

**Lu en partie :** S07, très proche de notre projet (détail ci-dessous). **Non lu, à récupérer :** S08 (P300 sec contre gel).

### S07 : imagerie motrice à sec pour piloter un jeu de voiture (Moufassih et al.)
**Lu :** résumé, introduction et extraits seulement (article payant). Rien ici ne vient du texte intégral.

**Ce qui a été fait :**
- jeu de voiture 2D en temps réel, commande **asynchrone** (le joueur agit quand il veut) ;
- 30 sujets sains, sans expérience ;
- électrodes **sèches**, 21 positions sur la zone motrice (FC5 à CP6) ; 256 Hz, filtre 0,5–100 Hz, coupe-bande 50 Hz ;
- calibration courte : 2 runs, 80 essais, environ 11 min ;
- logiciel OpenViBE ;
- questionnaire de ressenti (retour visuel classique et jeu).

**Résultats annoncés :** contrôle fort chez 40 % des sujets, moyen chez 30 %, faible chez 20 %, nul chez 10 %. 27 sur 30 dépassent le hasard (50 %) sur la métrique la plus souple (« cluster acc »).

**Limites pour nous :**
- le hasard à 50 % indique **2 classes** (déduction) ; il nous faut **4 commandes** ;
- le résumé ne mentionne aucune comparaison avec du gel : l'étude montre que le sec est faisable, pas qu'il l'égale ;
- 21 électrodes motrices, contre C3, Cz, C4 seulement sur la zone motrice de l'Unicorn : leurs scores ne sont pas transposables tels quels.

**Pistes [PROPOSITION] :**
- 4 commandes : mains (gauche, droite) + pieds et repos (avancer, freiner), ou hybride imagerie motrice (direction) + SSVEP ou P300 (avancer, freiner) ;
- chaîne OpenViBE avec filtrage spatial CSP comme référence de départ (CSP déduit de leur bibliographie, non vérifié) ;
- viser une calibration d'environ 10 min ; prévoir des participants sans contrôle ; fixer les métriques avant l'essai ; ajouter un questionnaire de ressenti.

**[À VÉRIFIER] sur le texte intégral :** modèle du casque, classifieur, lien entre classes et commandes, disponibilité des données (utiles pour tester nos chaînes sans essai humain).

## 5. Limites à garder en tête
- Aucune étude lue ne mesure les performances de **nos trois paradigmes avec l'Unicorn à sec**.
- S01 valide le **signal**, pas une commande en temps réel. Les conditions à sec et en saline n'y ont pas été enregistrées en même temps.
- Les résultats SSVEP (S02) et laboratoire (S03) viennent d'un autre matériel que nos candidats.
- Les validations OpenBCI (S05, S06) portent sur la carte **avec gel** : elles ne disent rien d'un montage sec.
- L'imagerie motrice à sec est la moins documentée (S07 la montre faisable, avec bien plus d'électrodes motrices que nos candidats à 8 canaux).

## 6. Les candidats en version sans gel

| Critère | Unicorn Hybrid Black | Cyton + bonnet sans gel OpenBCI | Cyton + picots secs | Cerelog + bonnet sec |
|---|---|---|---|---|
| Mode | Sec, saline ou gel | Saline | Sec | Sec |
| Validation du montage sans gel | Oui, 1 étude (S01, signal) | Aucune trouvée | Un test ancien OpenBCI, résumé seulement | Aucune trouvée |
| Canaux | 8 fixes (C3, Cz, C4, Pz, Oz…) | 16 (kit prévu pour Cyton + Daisy) | 8 libres | 8 |
| Prix indicatif | 1 189 € | Kit 999,99 USD + carte (999 à 1 249 USD) + adaptateurs ; plus la Daisy pour 16 canaux | 999 à 1 249 USD + 49,99 USD (30 picots) + support **non chiffré** | 300 à 350 USD + 370 USD (bonnet Elecrow) |
| Prêt à l'emploi | Oui | À assembler | À assembler | À assembler, compatibilité non vérifiée |
| Sécurité | Fabricant de dispositifs médicaux (statut du produit à vérifier) | À vérifier | À vérifier | Pas d'isolation galvanique |

**Écartés malgré le sans gel :** Muse et BrainBit (pas d'électrodes motrices), Emotiv EPOC X (saline, mais ni C3/Cz/C4 et données brutes payantes). Neurosity Crown (sec) reste possible, mais aucune validation indépendante trouvée, ni Cz ni Oz.

## 7. Recommandation **[PROPOSITION]**
1. **D'abord, l'accès sans achat** : demande à l'Inserm (DEC-021). Coût nul, à traiter en priorité.
2. **Premier choix en cas d'achat : g.tec Unicorn Hybrid Black**, utilisé **à sec par défaut, en saline en repli**. C'est le seul candidat qui couvre d'emblée les trois paradigmes, qui permet de changer de mode sur le même casque et qui a une validation sans gel publiée (S01). **Conditions :** devis avec tarif éducation, test réel de BrainFlow ou LSL, et prévoir **plus d'essais à sec**, surtout pour le P300.
3. **Alternative éprouvée : OpenBCI Cyton**, avec bonnet à gel ou kit sans gel. Pour choisir les positions des électrodes, au prix le plus élevé.
4. **Option économique, sous conditions : Cerelog ESP-EEG.** Carte la moins chère, mais l'avantage disparaît avec un bonnet de qualité. Pas d'isolation : analyse de sécurité obligatoire avant tout essai sur un humain.
5. **À éviter :** Muse, BrainBit, Emotiv EPOC X (électrodes motrices absentes et/ou données brutes payantes).

**À tester aux jalons J2/J3 :** même participant, même protocole, à sec puis en saline (puis éventuellement gel). On ne garde le sec que si les scores le permettent.

## 8. Avant tout achat ou emprunt
**Sécurité électrique (critique).** Ne pas connecter un montage non certifié à une personne sans analyse de sécurité. Vérifier l'isolation galvanique réelle de l'ensemble (chargeur, USB, alimentation, électrodes), pas seulement de la carte. Le fonctionnement sur batterie ne suffit pas à lui seul à garantir la sécurité. Consignes opérationnelles : *Éthique, sécurité et données, ch. 2*.

**Vérifications :**
- fiche technique exacte et révision matérielle ; schéma électrique et isolation ; conformité et limites d'utilisation ;
- bruit d'entrée, CMRR, résolution effective, plage d'entrée ; fréquence d'échantillonnage réelle et synchronisation ;
- type d'électrodes, montage et confort ; nombre de canaux réellement simultanés ;
- accès aux données brutes sans abonnement ; API/SDK, compatibilité OS, pilotes, exemples et communauté ;
- disponibilité, garantie, retours, livraison, taxes et accessoires ; coût total complet.

## 9. Sources commerciales (consultées le 2 décembre 2026)
Les études sont dans la bibliographie (`DOCS/suivi/BIBLIOGRAPHIE.md`). Les pages des trois candidats suivis sont aussi listées dans leur fiche.
- g.tec, Unicorn Hybrid Black : https://www.gtec.at/product/unicorn-hybrid-black/ ; kit éducation : https://www.gtec.at/product/unicorn-education-kit/
- MathWorks, positions Unicorn : https://in.mathworks.com/products/connections/product_detail/unicorn-bi.html
- OpenBCI Cyton : https://shop.openbci.com/products/cyton-biosensing-board-8-channel ; Cyton + Daisy : https://shop.openbci.com/products/cyton-daisy-biosensing-boards-16-channel ; Ganglion : https://shop.openbci.com/products/ganglion-board ; kit sans gel : https://shop.openbci.com/products/gelfree-bci-cap-kit
- Neurosity, FAQ : https://neurosity.co/faq ; guide 8 canaux : https://neurosity.co/guides/single-electrode-vs-8-channel-eeg ; BrainFlow : https://dev.to/neurosity/using-brainflow-with-the-neurosity-headset-2kof
- Cerelog, dépôt GitHub : https://github.com/Cerelog-ESP-EEG/ESP-EEG ; CNX Software : https://www.cnx-software.com/2025/12/26/cerelog-esp-eeg-a-low-cost-esp32-based-eeg-acquisition-board-for-brain-computer-interface-bci-experiments/ ; bonnet Elecrow : https://www.elecrow.com/cap-eeg-kit.html
- PiEEG : https://pieeg.com/shop ; https://pieeg.com/pieeg-16/
- Emotiv EPOC X : https://www.emotiv.com/products/epoc ; comparatif Neurosity : https://neurosity.co/guides/neurosity-crown-vs-emotiv-epoc-x
- BrainBit : https://store.brainbit.com/products/brainbit-sdk


# 2. Fiche : g.tec Unicorn Hybrid Black

**Fabricant :** g.tec medical engineering (Autriche). **Dernière mise à jour :** 2 décembre 2026.

## 1. Prix

| Élément | Prix relevé | Source / date | Fiabilité |
|---|---|---|---|
| Casque seul | **1 189 €** | Boutique g.tec, relevée le 02/12/2026 | Bonne (site du fabricant) ; port et TVA à confirmer |
| Casque seul (ancien prix) | 1 089 € + port | unicorn-bi.com, réponse d'un relecteur en 09/2024 | Probablement obsolète |
| Prix historique | 990 € + port | Vers 09/2020 | Obsolète |
| Pack avec « Blondy Check » | 1 803 € | Page du kit éducation g.tec | À clarifier : contenu exact du pack |
| Kit éducation (4 ou 8 casques) | 15 818 € | Page du kit éducation g.tec | Hors budget probable ; « -40 % par rapport au prix normal » |

**Ce que le prix inclut :** le casque avec ses 8 électrodes hybrides, et visiblement la suite logicielle Unicorn Suite. **[À VÉRIFIER]**
**Coût total estimé :** environ 1 189 € + port + TVA. Le gel est optionnel.
**À demander dans le devis :** tarif éducation ou recherche pour une école, TVA, port, et le contenu exact du logiciel inclus.

## 2. Caractéristiques
- **8 canaux EEG** aux positions **Fz, C3, Cz, C4, Pz, PO7, Oz, PO8**, plus une référence et une masse sur les mastoïdes (derrière les oreilles).
- 24 bits, **250 Hz** par canal, couplage DC.
- **Électrodes hybrides** : fonctionnent à sec ou avec gel conducteur.
- Sans fil (Bluetooth). **[À VÉRIFIER]**
- Positions **fixes** : on ne peut pas les déplacer.

**Adéquation aux paradigmes :**
| Paradigme | Électrodes utiles | Adéquation |
|---|---|---|
| Imagerie motrice | C3, Cz, C4 | Bonne |
| SSVEP | Oz, PO7, PO8 | Bonne |
| P300 | Fz, Cz, Pz | Bonne en saline ou gel ; nettement plus faible à sec (S01) |

## 3. Logiciel
- Unicorn Suite : enregistreur, **UnicornLSL** (application de diffusion vers LSL, Windows uniquement).
- **API Python** officielle (g.tec) ; SDK Python « gpype ».
- **BrainFlow** : appareil listé comme pris en charge, via la bibliothèque propriétaire (DLL), sous Windows et Linux (selon la documentation FieldTrip).
- Script communautaire Python vers LSL (R. Oostenveld, 2022), pour macOS, Linux et Windows.
- Interface MATLAB/Simulink (produit séparé).

## 4. Validation scientifique
- Pontifex et Coffman (2023) : comparé à un système de laboratoire filaire, l'Unicorn donne des **mesures valides du spectre de fréquences, même sans gel** (S01).
- Limite de la même étude : à sec, les réponses de type P300 sont nettement plus faibles ; à sec comme en saline, il faut environ 8 fois plus d'essais qu'un système de laboratoire pour détecter le P300. Détail : le chapitre 1 §4.

## 5. Points forts et faibles
**Forts :**
- Couvre d'emblée les 3 paradigmes à tester.
- Conçu pour la BCI.
- Signal validé dans une publication indépendante (S01).
- Prêt à l'emploi, tout le matériel de tête est inclus.
- Fabricant de dispositifs médicaux (g.tec).

**Faibles :**
- Positions fixes.
- Seulement 8 canaux.
- Une partie du logiciel est propriétaire ou Windows uniquement.

## 6. Questions ouvertes
- Prix TTC livré en France et éventuel tarif éducation.
- Le logiciel est-il inclus dans les 1 189 € ?
- Statut réglementaire et consignes de sécurité électrique.
- Latence et stabilité réelles de BrainFlow ou LSL. Piste : l'article arXiv 2609.10047 (S10) compare 5 plateformes EEG, non lu.
- Délai de livraison.

## 7. Sources (consultées le 02/12/2026)
- https://www.gtec.at/product/unicorn-hybrid-black/
- https://www.unicorn-bi.com/product/unicorn-hybrid-black/
- https://www.gtec.at/product/unicorn-education-kit/
- https://historyofinformation.com/detail.php?id=2525
- https://robertoostenveld.nl/unicorn-hybrid-black/
- https://in.mathworks.com/products/connections/product_detail/unicorn-bi.html
- https://hbcl.msu.edu/_files/Pontifex_2023_ValidationOfTheGtec.pdf
- https://www.fieldtriptoolbox.org/development/realtime/unicorn/
- https://www.gtec.at/unicorn-hybrid-black-resources/
- https://gist.github.com/myd7349/ed7c6f8e4fa2fa37a5c06c63772fa738
- https://www.gtec.at/product/gpype-sdk-for-python/


# 3. Fiche : OpenBCI Cyton + bonnet

**Fabricant :** OpenBCI (États-Unis). **Dernière mise à jour :** 2 décembre 2026.

## 1. Prix

| Élément | Prix relevé | Source / date | Fiabilité |
|---|---|---|---|
| Carte Cyton 8 canaux | **999 à 1 249 USD** | Boutique OpenBCI (selon les pages), 02/12/2026 | Contradictoire ; marquée « sold out » sur au moins une page |
| Bonnet EEG à électrodes (kit, 19 positions, Ag/AgCl) | **499,99 à 799,99 USD** (prix barré 999,99) | Boutique OpenBCI | Contradictoire selon les pages |
| Gel pour électrodes | 19,99 à 24,99 USD | Boutique OpenBCI | Bonne |
| Adaptateurs broches → connecteurs touch-proof | **[INCONNU]** | — | À chiffrer ; nécessaires pour relier le bonnet à la carte |
| Option 16 canaux (Cyton + Daisy) | 1 999 à 2 499 USD | Boutique OpenBCI | Contradictoire |
| Pack tout-en-un (Cyton + Daisy + bonnet + adaptateurs + gel) | environ 2 579 USD | Revendeur | À confirmer chez OpenBCI |

**Coût total estimé en 8 canaux :** environ **1 520 à 2 075 USD**, hors adaptateurs, port, droits de douane et TVA à l'import (envoi depuis les États-Unis).

## 2. Caractéristiques
- **8 canaux** (16 avec la Daisy), puce **Texas Instruments ADS1299**, 24 bits, **250 Hz** par canal (indiqué sur la page chinoise de la boutique).
- Liaison radio par clé USB (module RFduino), pas en Bluetooth standard.
- Le bonnet propose 19 positions : on choisit **librement** les 8 positions utilisées (C3, Cz, C4, Oz…).
- Électrodes à **gel** : meilleur contact, mais installation plus longue et nettoyage nécessaire.

**Variante sans gel (DEC-024) :** kit sans gel OpenBCI (saline, prévu pour Cyton + Daisy, environ 999,99 USD) ou picots secs. Aucune validation trouvée (voir le chapitre 1 §6). Le titre de la fiche indique la configuration de référence (gel), pas un choix.

**Adéquation aux paradigmes :** bonne pour tous. On place les 8 électrodes selon le paradigme testé. Avec 8 canaux, il faut choisir entre une couverture motrice et une couverture visuelle, ou faire un compromis.

## 3. Logiciel
- Matériel et logiciel **ouverts**.
- **BrainFlow et LSL natifs**, interface graphique OpenBCI.
- Très grande communauté, beaucoup d'exemples Python.

## 4. Validation scientifique
- D'Amico et de Sa, 2026, *Sensors* (S06) : **avec gel**, signaux du Cyton très proches de ceux d'un amplificateur de laboratoire BrainAmp (r² 97 à 100 %, 5 participants). Ne dit rien d'un montage sans gel.

## 5. Points forts et faibles
**Forts :**
- Référence académique et communautaire.
- Positions libres.
- Entièrement ouvert.
- Extensible à 16 canaux.

**Faibles :**
- Le plus cher des trois.
- Import depuis les États-Unis (douane, délais).
- Disponibilité incertaine (« sold out »).
- Bonnet et gel : temps de préparation à chaque séance.

## 6. Questions ouvertes
- Stock et prix réels, distributeur européen éventuel.
- Prix et références des adaptateurs touch-proof.
- Taille de bonnet à prévoir (selon les tours de tête des participants).
- Consignes de sécurité électrique (fonctionnement sur batterie ; isolation de la clé USB).

## 7. Sources (consultées le 02/12/2026)
- https://shop.openbci.com/products/cyton-biosensing-board-8-channel
- https://shop.openbci.com/zh-cn/products/cyton-biosensing-board-8-channel
- https://shop.openbci.com/products/cyton-daisy-biosensing-boards-16-channel
- https://shop.openbci.com/products/openbci-eeg-electrocap
- https://shop.openbci.com/collections/headwear
- https://shop.openbci.com/products/electrodegel
- https://shop.openbci.com/products/all-in-one-eeg-electrode-cap-bundle
- https://docs.openbci.com/AddOns/Headwear/ElectrodeCap/
- https://docs.openbci.com/Cyton/CytonSpecs/
- https://docs.openbci.com/Cyton/CytonDataFormat/
- https://www.mdpi.com/1424-8220/26/4/1153


# 4. Fiche : Cerelog ESP-EEG

**Fabricant :** Cerelog (projet open source). **Dernière mise à jour :** 2 décembre 2026.

## 1. Prix

| Élément | Prix relevé | Source / date | Fiabilité |
|---|---|---|---|
| Carte ESP-EEG 8 canaux | **299,99 USD** (prix de lancement ; prix catalogue 499,99) | CNX Software, 12/2025 | Ancien |
| Carte ESP-EEG 8 canaux | **349,99 USD** en promotion (prix catalogue 649,99) | Page produit Cerelog citée par CloudsPress, 08/2026 | Le plus récent trouvé ; port en plus |
| Bonnet | Non fourni par Cerelog | — | À acheter ailleurs |
| ↳ option : bonnet à gel OpenBCI | 499,99 à 799,99 USD | Boutique OpenBCI | Compatibilité à vérifier |
| ↳ option : bonnet Elecrow 8 canaux (électrodes **sèches**) | 370 USD | Elecrow | Compatibilité des connecteurs **[À VÉRIFIER]** |
| Gel, adaptateurs touch-proof, batterie LiPo 3,7 V | quelques dizaines de USD **[estimation, non vérifiée]** | — | À chiffrer |

**Coût total estimé :** environ **700 à 1 200 USD**, selon le bonnet, hors port, douane et TVA.

**Point clé :** avec un bonnet à gel de qualité, le total s'approche du prix de l'Unicorn (1 189 €, tout inclus). L'avantage prix du Cerelog n'existe que si on trouve un bonnet compatible bon marché.

## 2. Caractéristiques
- **8 canaux**, puce **ADS1299** (la même que l'OpenBCI Cyton), 24 bits, 250 Hz.
- Microcontrôleur ESP32 (Wi-Fi ; la variante exacte diffère selon les sources).
- Connecteurs **touch-proof** standards (broches 1 à 8 pour le signal, SRB1 pour la référence).
- **Circuit de polarisation actif** (bias) pour réduire le bruit commun.
- Positions **libres** : elles dépendent du bonnet choisi.
- Batterie LiPo 3,7 V, connecteur JST-PH 2,0 mm.

## 3. Logiciel
- Open source (GitHub).
- Compatible **BrainFlow et LSL** selon le fabricant et la presse. **[À VÉRIFIER par un test]**

## 4. Sécurité électrique (critique)
- **Pas d'isolation galvanique**, de l'aveu même du fabricant.
- Ne fonctionner **que sur batterie** : portable débranché du secteur, ou Raspberry Pi sur batterie externe.
- Il faut une analyse de sécurité par une personne compétente avant tout branchement sur une personne. Cette exigence pèse sur la recevabilité du projet par l'école et par un partenaire comme l'Inserm.

## 5. Validation scientifique
Aucune publication de validation indépendante trouvée. **[INCONNU]**

## 6. Points forts et faibles
**Forts :**
- Carte la moins chère pour 8 canaux de qualité (puce ADS1299).
- Open source.
- Positions libres.

**Faibles :**
- Produit récent, petite communauté.
- Aucune validation publiée.
- Pas d'isolation électrique.
- Bonnet, gel et adaptateurs à acheter et assembler soi-même.

## 7. Questions ouvertes
- Prix actuel sur la boutique officielle et frais de port vers la France.
- Bonnet compatible le moins cher et de qualité suffisante.
- Test réel de BrainFlow et LSL.
- Position de l'école (et d'un éventuel partenaire) sur un appareil non isolé.

## 8. Sources (consultées le 02/12/2026)
- https://github.com/Cerelog-ESP-EEG/ESP-EEG
- https://www.cnx-software.com/2025/12/26/cerelog-esp-eeg-a-low-cost-esp32-based-eeg-acquisition-board-for-brain-computer-interface-bci-experiments/
- https://www.cloudspress.com/?p=637878
- https://www.hackster.io/news/this-open-source-eeg-board-brings-real-brain-computer-interfaces-home-019e8c40e628
- https://www.autodidacts.io/cerelog-esp-eeg-affordable-openbci-like-board
- https://www.elecrow.com/cap-eeg-kit.html
- https://shop.openbci.com/products/openbci-eeg-electrocap
