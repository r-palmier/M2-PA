---
titre: Éthique, sécurité et données
sous_titre: Plan de gestion des données, consignes de sécurité des essais, modèle de consentement
version: 0.1.1
date: 2 décembre 2026
public: membres de l'équipe, encadrant, école ; annexe pour les volontaires
couverture: oui
---

<p class="intro-titre">À qui s'adresse ce livret</p>

À toute l'équipe avant le premier essai sur une personne, à l'encadrant et à l'école qui doivent valider ce cadre. L'annexe (consentement) se remet aux volontaires.

**Règle du projet [DÉCLARÉ] (DEC-019) :** aucun essai sur un humain avant validation du consentement, du plan de gestion des données et de la checklist de sécurité.

<div class="encadre" markdown="1">
**Lire les étiquettes.** [DÉCLARÉ] décidé par l'équipe · [ORIENTATION] préférence, pas encore une décision · [PROPOSITION] piste proposée, non validée · [À VALIDER] sujet ouvert · [EXCLU] exclu par l'équipe · [À VÉRIFIER] information à contrôler · [INCONNU] donnée absente. Les numéros **DEC-0xx** renvoient au registre des décisions (`DOCS/suivi/REGISTRE_DECISIONS.md`) ; **S01**, **S02**… à la bibliographie (`DOCS/suivi/BIBLIOGRAPHIE.md`).
</div>

<p class="intro-titre">Sommaire</p>

[TOC]


<p class="intro-titre">Historique des versions</p>

| Version | Date | Changements |
|---|---|---|
| 0.1.1 | 02/12/2026 | Chemins mis à jour : documents de suivi dans `DOCS/suivi/`, sources et archives dans `DOCS/_interne/`. |
| 0.1.0 | 02/12/2026 | Fusion du plan de gestion des données, des consignes de sécurité et du modèle de consentement ; retrait d'un renvoi à un « registre des incidents » inexistant. |


# 1. Plan de gestion des données

**Statut : [PROPOSITION] du 2 décembre 2026, à valider par l'équipe et l'école.**
**Public :** équipe, encadrant, jury. Responsable : rôle « Protocole, éthique et données » (voir le Guide de l'équipe, ch. 3).

## 1. Pourquoi c'est sensible
Un EEG peut révéler des informations de santé (anomalies, fatigue, effets de médicaments). Il est donc **prudent de traiter ces données comme des données de santé au sens du RGPD (art. 9)**, la catégorie la plus protégée. Qualification exacte et base légale : **[À VÉRIFIER] avec l'école et son délégué à la protection des données**.

## 2. Données concernées
| Type | Exemple | Sensibilité | Où |
|---|---|---|---|
| Identité | Nom, e-mail, formulaire signé | Forte | Hors ligne ou dossier chiffré, responsable seul |
| Table de correspondance | `P03` ↔ nom | Forte | Séparée des données EEG, accès restreint |
| EEG brut et événements | Fichiers `.xdf`, `.fif`, `.csv` | Forte (pseudonymisée) | Stockage de l'équipe, **jamais dans git** |
| Métadonnées de séance | Âge, latéralité, montage, notes | Moyenne | Avec l'EEG, pseudonymisées |
| Données publiques (J0) | BCI Competition IV, etc. | Faible (licence à respecter) | Téléchargées localement, pas dans git |
| Résultats agrégés | Scores, figures | Faible | Dépôt git |

## 3. Règles
1. **Minimisation** : ne recueillir que ce qui sert l'analyse (pas de date de naissance, l'âge suffit).
2. **Pseudonymisation dès la séance** : les fichiers sont nommés avec le code participant, jamais avec le nom.
3. **Aucune donnée de participant dans git**, sur un drive personnel, par messagerie, ni dans un outil en ligne externe. Le `.gitignore` exclut `data/`.
4. **Stockage** : [à choisir : espace de l'école, disque chiffré partagé…]. Accès limité aux membres de l'équipe. **Jamais dans un dossier synchronisé sur un cloud personnel (OneDrive, Google Drive…)** : c'est le cas du dossier actuel du projet, donc `data/` doit être placé ailleurs (registre, Q10).
5. **Sauvegarde** : [à définir] ; au moins une copie à un autre endroit, chiffrée.
6. **Fin de projet** : suppression des données identifiantes et des données EEG à la date prévue dans le consentement. Seules les données **anonymisées** peuvent être conservées, avec l'accord des participants.
7. **Retrait** : si un participant le demande, supprimer ses fichiers et le noter dans le journal d'expériences (sans son nom).

## 4. Organisation des fichiers (proposition)
```
data/                      ← ignoré par git
  public/                  ← jeux de données publics (J0)
  raw/P03/S01/             ← brut, jamais modifié
  processed/               ← régénérable par le code
consentements/             ← HORS du dépôt, accès responsable seul
```
Nommage : `P03_S01_ssvep_2027-01-15.xdf` (participant, séance, paradigme, date).

## 5. Données publiques
Pour chaque jeu de données utilisé : noter la source, la licence, la date de téléchargement et la citation demandée, dans `DOCS/suivi/BIBLIOGRAPHIE.md`.

## 6. À décider
- [ ] Lieu de stockage et chiffrement.
- [ ] Durée de conservation.
- [ ] Validation par l'école / son délégué à la protection des données.
- [ ] Publication éventuelle d'un jeu de données anonymisé.


# 2. Consignes de sécurité des essais

**Statut : [PROPOSITION] du 2 décembre 2026.** À compléter avec la notice du matériel une fois choisi (J1). Les points marqués [À VÉRIFIER] doivent être confirmés dans la documentation du fabricant.

## 1. Avant la séance : critères d'exclusion
Ne pas faire participer, ou exclure des essais concernés :
- antécédent d'**épilepsie** ou de crise déclenchée par la lumière → **aucun essai à stimulation clignotante** (SSVEP, et P300 si flashs) ;
- plaie, irritation ou affection du cuir chevelu ;
- dispositif médical électronique implanté (stimulateur cardiaque, etc.) → par prudence, demander un avis avant [À VÉRIFIER] ;
- personne qui ne se sent pas bien le jour même ;
- consentement non signé = pas de séance.

## 2. Sécurité électrique
- L'amplificateur EEG et l'ordinateur d'acquisition fonctionnent **sur batterie**, **débranchés du secteur** pendant l'enregistrement. Raison : aucun chemin entre le réseau électrique et une personne reliée à des électrodes. C'est aussi bénéfique pour le signal (moins de bruit à 50 Hz). [À VÉRIFIER avec la notice du matériel choisi]
- Pas de chargeur branché, ni sur le casque ni sur l'ordinateur relié par câble.
- Matériel en bon état : pas de câble dénudé, pas de carte électronique à nu au contact de la peau.
- Matériel en kit ou fait maison : ne l'utiliser sur une personne **qu'après validation** de l'analyse de sécurité J1.

## 3. Stimulations visuelles (SSVEP, P300)
- Écran à distance confortable, pièce éclairée normalement.
- Fréquences de clignotement et contraste choisis et justifiés dans le protocole ; éviter les zones de fréquence connues comme les plus à risque pour les personnes photosensibles [À VÉRIFIER : plage exacte à sourcer].
- Durée limitée et pauses régulières.

## 4. Hygiène
- Électrodes et bonnet nettoyés après chaque participant, selon la notice.
- Gel : vérifier l'absence d'allergie connue ; prévoir de quoi se laver ou se rincer les cheveux.

## 5. Pendant la séance
- Le participant peut arrêter à tout moment ; le lui rappeler au début.
- Pause au moins toutes les [15–20] minutes ; séance totale ≤ [90] minutes.
- Si malaise, maux de tête, gêne visuelle ou trouble inhabituel : **arrêt immédiat**, retrait du casque, noter l'incident.
- Au moins **deux membres** de l'équipe présents.

## 6. Checklist avant chaque séance
- [ ] Consentement signé et critères d'exclusion vérifiés
- [ ] Code participant attribué (`P__`)
- [ ] Matériel sur batterie, chargeurs débranchés
- [ ] Matériel propre et en bon état
- [ ] Protocole et version de code notés dans la fiche de séance
- [ ] Deux membres présents

## 7. Incidents
Tout incident, même mineur, est noté dans la fiche de séance (`DOCS/suivi/journal/`) et signalé à la coordination. Un incident sérieux suspend les essais jusqu'à analyse en équipe.


# Annexe — Fiche d'information et formulaire de consentement (modèle)

**Statut : [PROPOSITION] du 2 décembre 2026. Ne pas utiliser avant validation par l'encadrant / l'école.**
Les parties entre `[crochets]` sont à compléter.

> ⚠️ **À vérifier avec l'école avant tout essai [À VÉRIFIER] :**
> - Si l'étude relevait de la **recherche impliquant la personne humaine** (loi Jardé), elle demanderait l'avis d'un comité (CPP). Un projet étudiant sans finalité médicale n'en relève probablement pas, mais cela doit être confirmé par l'école (non vérifié).
> - Données EEG et RGPD : voir le chapitre 1 de ce livret.

**Pour les volontaires, imprimer uniquement cette annexe** (fiche d'information à leur remettre, formulaire à faire signer).

## Partie 1 — Fiche d'information (remise au participant, il la garde)

**Titre :** Commander un jeu vidéo par l'activité électrique du cerveau
**Organisateurs :** équipe étudiante ESGI M2, [noms]. Encadrant : [nom, contact].
**Contact pour toute question ou pour retirer son consentement :** [adresse e-mail de l'équipe]

**But.** Nous testons si des signaux EEG (l'activité électrique du cerveau, mesurée à la surface du crâne) permettent de donner quelques commandes simples à un ordinateur. Il ne s'agit **ni d'un examen médical, ni d'un diagnostic**, et nous ne lisons pas les pensées.

**Déroulement.** Une séance dure environ [durée, par ex. 60 à 90 min], installation comprise. Nous posons un casque à électrodes sur votre tête, parfois avec un gel ou de l'eau salée. Vous suivez des consignes à l'écran : imaginer un mouvement, regarder une zone qui clignote, faire un calcul mental, vous détendre… Des pauses sont prévues. Nombre de séances prévues : [nombre].

**Risques et inconvénients.**
- Gêne liée au casque, cheveux mouillés ou avec du gel, rare irritation de la peau.
- Fatigue ou baisse d'attention.
- Certains essais utilisent des **lumières clignotantes**. Les personnes ayant des antécédents d'**épilepsie** ou de crise déclenchée par la lumière, ou une sensibilité aux lumières clignotantes, ne doivent **pas** participer à ces essais.
- Le casque mesure l'activité électrique du cerveau ; il ne le stimule pas. Il fonctionne sur batterie, à très basse tension. Certains amplificateurs font passer un courant extrêmement faible par une électrode pour réduire le bruit : [à compléter avec la notice du matériel choisi : courant et conformité].

**Bénéfices.** Aucun bénéfice direct. Vous contribuez à un projet pédagogique.

**Volontariat.** La participation est libre et non rémunérée. Vous pouvez arrêter **à tout moment, sans justification ni conséquence**, y compris pour les étudiants de l'ESGI vis-à-vis de leurs notes.

**Vos données.**
- Données recueillies : signaux EEG, événements de la séance, âge, latéralité (droitier/gaucher), [autres].
- Elles sont **pseudonymisées** : un code (ex. `P03`) remplace votre nom. La correspondance nom ↔ code est conservée séparément par [responsable], sous accès restreint.
- Usage : uniquement ce projet. Aucune transmission à des tiers ni à des services en ligne externes.
- Conservation : jusqu'au [date, par ex. fin du projet + X mois], puis suppression. [Option : publication de données anonymisées seulement si vous cochez la case ci-dessous.]
- Vos droits (accès, rectification, effacement, retrait) : écrire à [contact]. Réclamation possible auprès de la CNIL.
- Base légale et délégué à la protection des données de l'école : [à compléter avec l'école].

<div class="saut-page"></div>

## Partie 2 — Formulaire de consentement (signé, conservé par l'équipe)

Je soussigné(e) [nom, prénom] déclare :

- ☐ avoir lu la fiche d'information et pu poser mes questions ;
- ☐ participer volontairement et savoir que je peux arrêter à tout moment ;
- ☐ ne pas avoir d'antécédent d'épilepsie ni de crise déclenchée par la lumière (sinon, je ne participe pas aux essais à stimulation clignotante) ;
- ☐ accepter l'enregistrement et l'usage de mes données pseudonymisées pour ce projet ;
- ☐ _(facultatif)_ accepter qu'une version **anonymisée** de mes données soit partagée publiquement à des fins de recherche ou d'enseignement.

Date : ___ / ___ / ______  Signature du participant :

Nom et signature du membre de l'équipe : 

_Deux exemplaires : un pour le participant, un pour l'équipe, rangé hors du dépôt git._
