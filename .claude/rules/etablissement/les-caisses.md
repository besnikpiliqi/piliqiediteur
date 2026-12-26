---
paths:
  - "app/Domain/Facturation/**/*{CaissePersonnelle,CaissesPersonnelles,FermerSaCaisse,ReleveDesEncaissements,CaissesDeLaSociete,Comptage}*"
  - "app/Filament/App/**/*{CaissePersonnelle,CaissesPersonnelles,FermerSaCaisse,ReleveDesEncaissements,CaissesDeLaSociete,Comptage}*"
  - "app/Policies/*{CaissePersonnelle,CaissesPersonnelles,FermerSaCaisse,ReleveDesEncaissements,CaissesDeLaSociete,Comptage}*"
  - "tests/**/*{CaissePersonnelle,CaissesPersonnelles,FermerSaCaisse,ReleveDesEncaissements,CaissesDeLaSociete,Comptage}*"
  - "app/Filament/Societe/**/*Caisse*"
  - "resources/views/encaissements/**"
  - "database/migrations/*_create_clotures_caisse_personnelles_table.php"
  - "database/migrations/*_create_clotures_caisse_personnelles_paiements_table.php"
---

# Les caisses et Ma caisse

Relevés des caisses personnelles (route `caisses`) : ouvrir, compter et fermer sa caisse ou celle d’un vendeur, espèces à part, « Hors des caisses » ; « Ma caisse » et « Les caisses » ouvrent les mêmes données, et la page « Les caisses » de l’espace de la société en est la vue de tous les établissements de la portée. Les gestes « Fermer ma caisse », « Fermer la caisse d’un vendeur » et « Compter » suivent `commun/journee-de-caisse` (« Calendrier » et « Clôture du jour »).

## Boutons qui l’ouvrent

- « Les caisses » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, observateur ; jamais dans un établissement d’un cabinet. Accès : qui voit les relevés de toute l’équipe, avec les caisses encore ouvertes (« Caisse et clôtures », « Menus »).
- « Ma caisse » (entrée de menu) : Menus de la maquette : vendeur. Accès : qui tient une caisse sans voir les relevés de toute l’équipe : il n’y voit que sa caisse personnelle (« Caisse et clôtures », « Menus »).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Fermer ma caisse | E26.5, E6.6, E8.9, F6.14, F6.8, N6.10 | Confirmé, ferme sa caisse et fige les montants de son relevé. | `clotures_caisse_personnelles` | CAC38, CAC40 |
| Fermer la caisse d’un vendeur | E26.5, E6.6, E8.9, N26.20, N6.10 | Confirmé, ferme la caisse d’un vendeur et fige les montants de son relevé. | `clotures_caisse_personnelles` | CAC39 |
| Enregistrer le comptage | N6.10 | Ferme la caisse avec les espèces comptées, la note et l’écart, inscrits au journal des événements. | `clotures_caisse_personnelles`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | CAC28 |
| Fermer sans compter | N6.10 | Ferme la caisse sans comptage des espèces. | `clotures_caisse_personnelles` | CAC28 |

### Sans effet

- Compter

## Tâches

- `clotures_caisse_personnelles_paiements` : écrite avec chaque vente et chaque paiement qui entre dans une caisse, par les gestes de la caisse et des paiements (`CAC119`).

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E26.5 | `images-module-1d/images-module-26-E26.5-liste-releves-telephone` | Les caisses |
| E6.13 | `images-module-1d/images-module-06-E6.13-caisses-de-la-societe-derniere-cloture`, `images-module-1d/images-module-06-E6.13-caisses-de-la-societe-ecarts-du-jour`, `images-module-1d/images-module-06-E6.13-caisses-de-la-societe-z-manquant` | Les caisses ; Paris 11e · Oberkampf (PAR) — journée du 03/12/2027 ; Montreuil · Croix-de-Chavaux (MTR) — journée du 03/12/2027 ; Vincennes · Château (VIN) — journée du 03/12/2027 |
| E6.6 | `images-module-1d/images-module-06-E6.6-ma-caisse-especes-a-part`, `images-module-1d/images-module-06-E6.6-releves-aucune-caisse`, `images-module-1d/images-module-06-E6.6-releves-compter-et-ecart`, `images-module-1d/images-module-06-E6.6-releves-especes-a-part`, `images-module-1d/images-module-06-E6.6-releves-journee-cloturee`, `images-module-1d/images-module-06-E6.6-releves-lecture-seule` | Ma caisse ; Les caisses |
| E8.9 | `images-module-1d/images-module-08-E8.9-releves-location` | Les caisses |
| F6.13 | `images-module-06/F6.13-caisses-de-la-societe-heure` | Les caisses ; Paris 11e · Oberkampf (PAR) — journée du 03/12/2027 ; Montreuil · Croix-de-Chavaux (MTR) — journée du 03/12/2027 ; Vincennes · Château (VIN) — journée du 03/12/2027 |
| F6.14 | `images-module-06/F6.14-ma-caisse-fermee-automatiquement` | Ma caisse |
| F6.8 | `images-module-06/F6.8-ma-caisse-fermer-ma-caisse` | Ma caisse |
| N26.20 | `images-module-26/N26.20-caisses-panneau-etablissement-vue-fontaine-admin` | Les caisses |
| N6.10 | `images-module-06/N6.10-caisses-etablissement-montreuil-vu-s-haddad-prop`, `images-module-06/N6.10-compter-la-caisse`, `images-module-06/N6.10-compter-la-caisse-sans-ecart` | Les caisses |

## Boutons qui ouvrent

- « Écart ↕ » (E6.6)
- « Fermer sans compter » (N6.10) : E6.6 · Les caisses

## Tables

- `clotures_caisse_personnelles` : caisse d'un compte qui vend, de son ouverture à sa fermeture ; ses montants se calculent une seule fois, à la fermeture, depuis ses pièces, et font son relevé.
- `clotures_caisse_personnelles_paiements` : pièce d'une caisse personnelle, écrite dans la transaction de cette pièce : une vente ou un paiement de toute sorte ; chaque pièce n'est que dans une caisse.

## Lot

- L24, L31, L33, L42

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/demandes-repetees`, `commun/isolation-espace-de-la-societe`, `commun/journee-de-caisse`, `commun/encaissements`, `commun/calcul-des-ventes`, `commun/a-faire`, `commun/lecture-seule-et-fermeture`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Caisse et clôtures

- Caisse et clôtures (CAC16) :
  - [CAC28] Comptage de la caisse (décision de Claude, option recommandée) : à la fermeture d'une caisse personnelle, « Fermer ma caisse » et « Fermer la caisse d'un vendeur » ouvrent, comme « Compter », la fenêtre « Compter la caisse », facultative, qui montre les espèces attendues (le fond de caisse fixe des réglages de la caisse, plus les espèces reçues, ventes, encaissements et dépôts de garantie, moins les espèces sorties pour les rachats, les règlements des déposants, les dépôts rendus, les remboursements notés en espèces et le remboursement d'une détaxe), fait saisir les espèces comptées et une note, et garde l'écart, en ajout seul, inscrit au journal des événements et montré au responsable sur le relevé ; un écart ne change jamais une vente, un paiement ni une clôture, et la fermeture automatique ne compte rien.
  - [CAC83] Menus :
    - [CAC84] Le menu des relevés de caisse s'appelle « Ma caisse » pour qui tient une caisse sans voir les relevés de toute l'équipe, « Les caisses » pour les autres, qui y voient aussi les caisses encore ouvertes ; un établissement d'un cabinet n'a ni l'un ni l'autre, son menu nommant sa caisse sécurisée « Registre sécurisé » et ses clôtures « Clôtures » (voir « Cabinets d'expertise comptable », « Ce que voit un cabinet ») (décision de Claude, option recommandée).
    - [CAC85] Dans l'espace d'administration, la page « Les caisses » réunit, pour le propriétaire et chaque administrateur, les relevés et les caisses encore ouvertes de chaque établissement de sa portée où il voit les relevés de toute l'équipe.
