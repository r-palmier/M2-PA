> **Archivé le 2 décembre 2026 — document historique, non maintenu.** Les chemins et informations ci-dessous peuvent être périmés. Version à jour : `README.md` et `DOCS/`.

# Matériel EEG — options discutées

**Date des valeurs rapportées :** 1 décembre 2026  
**Statut :** comparaison historique extraite d'une réponse antérieure ; tarifs et caractéristiques non revérifiés.

## 1. Critères de sélection exprimés
- Maximiser les chances d'obtenir des données EEG exploitables sans dépenser inutilement.
- Ne pas être limité à un produit clé en main.
- Accepter du développement et de l'intégration maison.
- Préserver l'accès aux données EEG brutes.
- Disposer d'une intégration logicielle exploitable (BrainFlow et/ou Lab Streaming Layer/LSL ont été cités).
- Évaluer le nombre de canaux, la fréquence d'échantillonnage, la qualité du front-end analogique, les électrodes, la mécanique du casque et la sécurité électrique.

## 2. Options évoquées
| Option | Informations rapportées dans l'échange | Prix rapporté | Statut |
|---|---|---:|---|
| Cerelog ESP-EEG | 8 canaux ; ADS1299 ; 24 bits ; 250 Hz ; EEG brut ; compatibilité BrainFlow/LSL ; open source selon la réponse précédente. | environ 389,99 USD, hors cap/électrodes selon configuration | **Proposition** |
| OpenBCI Cyton | 8 canaux ; solution présentée comme plus éprouvée. | environ 1 249 USD | **Alternative proposée** |
| BrainBit | 4 canaux. | environ 419 à 449,65 USD | **Alternative proposée**, nombre de canaux jugé limitant dans l'échange |
| Emotiv EPOC X | 14 canaux. | environ 1 098 EUR | **Alternative proposée**, jugée coûteuse dans l'échange |

**Attention :** les prix peuvent dépendre de la version, des accessoires, du vendeur, de la TVA, des frais de port et du taux de change. Les caractéristiques doivent être confirmées sur les fiches techniques officielles.

## 3. Piste privilégiée dans la réponse antérieure
Une première proposition recommandait d'étudier le **Cerelog ESP-EEG 8 canaux** comme compromis coût/fonctionnalités, avec cap et électrodes adaptés. Il s'agit d'une proposition, pas d'un choix explicitement approuvé ou acheté par l'équipe.

L'**OpenBCI Cyton 8 canaux** était présenté comme plus éprouvé, mais nettement plus cher dans les valeurs citées.

## 4. Sécurité électrique — point critique
Une réponse antérieure indiquait que l'ESP-EEG devait être utilisé avec un ordinateur portable sur batterie, le système n'étant pas isolé galvaniquement. Cette consigne est à vérifier dans la documentation du fabricant et auprès d'une personne compétente en sécurité électrique avant tout branchement sur un humain.

Règles minimales :
- ne pas connecter un montage non certifié à une personne sans analyse de sécurité ;
- vérifier l'isolation galvanique réelle de l'ensemble, pas uniquement de la carte ;
- examiner chargeur, USB, alimentation, électrodes et chemins de courant possibles ;
- ne jamais supposer qu'un fonctionnement sur batterie suffit à garantir la sécurité ;
- ne pas bricoler un circuit appliqué au corps sans revue technique appropriée.

Ce document n'est pas une procédure de sécurité ni une autorisation d'expérimentation humaine.

## 5. Vérifications avant achat
- fiche technique exacte et révision matérielle ;
- schéma électrique et isolation ;
- conformité et limites d'utilisation ;
- bruit d'entrée, CMRR, résolution effective, plage d'entrée ;
- fréquence d'échantillonnage réelle et synchronisation ;
- types d'électrodes, gel/sec, montage et confort ;
- accès aux données brutes sans abonnement ;
- API/SDK, compatibilité OS, pilotes, exemples et communauté ;
- nombre de canaux réellement simultanés ;
- disponibilité, garantie, retours, livraison, taxes et accessoires ;
- coût total complet, pas seulement la carte.
