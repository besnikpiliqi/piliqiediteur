---
paths:
  - "app/Domain/Tva/**/GuichetUnique*"
  - "app/Domain/Tva/**/VentesADistance*"
  - "app/Domain/Tva/**/DeclarationOss*"
  - "app/Filament/Societe/**/GuichetUnique*"
  - "app/Filament/Societe/**/VentesADistance*"
  - "tests/**/GuichetUnique*"
  - "database/migrations/*_create_inscriptions_oss_table.php"
  - "database/migrations/*_create_paiements_oss_table.php"
---

# Guichet unique (OSS)

Ventes à distance dans l'Union et leur seuil, inscription au guichet unique notée et sa fin, déclaration trimestrielle préparée, dépôt et paiement notés, retard, registre.

## Boutons qui l’ouvrent

- « Guichet unique (OSS) et Ventes à distance dans l’Union (depuis « TVA ») » (page hors menu) : Propriétaire et qui voit la TVA de la société

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Noter le paiement | N7.15 | La fenêtre, avec la double authentification, note un paiement de la déclaration. | `paiements_oss` | guichet-unique-oss.md:67, guichet-unique-oss.md:68, guichet-unique-oss.md:69 |
| Noter le dépôt | N7.15 | La fenêtre, avec la double authentification, note le dépôt avec sa date, sa référence, son attestation et son total, et fige la déclaration. | `declarations_fiscales`, `valeurs_declaration`, `fichiers_en_controle_societe`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | guichet-unique-oss.md:67, guichet-unique-oss.md:68, guichet-unique-oss.md:69, comptabilite.md:39 |
| Noter l’inscription | N7.8 | La fenêtre, avec la double authentification, note l’inscription au guichet unique et sa date d’effet. | `inscriptions_oss`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | guichet-unique-oss.md:19, guichet-unique-oss.md:20, guichet-unique-oss.md:28 |
| Noter la fin | N7.8 | Note la fin de l’inscription, avec son dernier jour et sa nature, avec la double authentification. | `inscriptions_oss`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | guichet-unique-oss.md:27, guichet-unique-oss.md:20, guichet-unique-oss.md:28 |
| Cocher la case | N7.8 | Note que le seuil de 10 000 € HT des ventes à distance est dépassé hors de PILIQI. | `regimes_tva_societe` | territoires-et-ventes-hors-de-france.md:71 |

### Sans effet

- Modifier
- Télécharger (CSV)
- Télécharger (XLSX)
- Télécharger le registre (CSV)
- Télécharger le registre (XLSX)
- Noter la fin de l’inscription
- Annuler cette note

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E7.9 | `images-module-1d/images-module-07-E7.9-tva-de-la-societe-guichet-unique` | TVA ; TVA de novembre 2027 · CA3 ; Déclaration CA3 · calculée en direct depuis la comptabilité ; Comment ce montant est calculé ; Règles appliquées ; Ventes dans l’Union ; Votre crédit de TVA ; Décla… |
| N7.15 | `images-module-07/N7.15-declaration-guichet-unique-paiement-note`, `images-module-07/N7.15-declaration-oss-deposee`, `images-module-07/N7.15-declaration-oss-en-retard`, `images-module-07/N7.15-declaration-oss-noter-le-depot`, `images-module-07/N7.15-declaration-oss-noter-le-paiement`, `images-module-07/N7.15-declaration-oss-prete`, `images-module-07/N7.15-guichet-unique-oss` | Guichet unique (OSS) ; Ventes du trimestre ; Corrections des trimestres précédents ; À payer par pays ; Déclarations |
| N7.8 | `images-module-1d/images-module-07-N7.8-fenetre-annuler-cette-note`, `images-module-07/N7.8-ventes-a-distance`, `images-module-07/N7.8-ventes-a-distance-approche-du-seuil`, `images-module-07/N7.8-ventes-a-distance-inscrite-au-guichet-unique`, `images-module-07/N7.8-ventes-a-distance-lecture`, `images-module-07/N7.8-ventes-a-distance-noter-l-inscription`, `images-module-07/N7.8-ventes-a-distance-noter-la-fin-de-l-inscription`, `images-module-07/N7.8-ventes-a-distance-seuil-depasse`, `images-module-07/N7.8-ventes-distance-fin-inscription-notee` | Ventes à distance dans l’Union ; Année 2026 ; Année 2027 ; Seuil dépassé hors de PILIQI ; Guichet unique (OSS) |

## Boutons qui ouvrent

- « Ventes à distance dans l’Union » (E7.9) : N7.8 · Guichet unique · Annuler cette note
- « Guichet unique (OSS) » (E7.9) : N7.15 · Guichet unique (OSS)
- « attestation-depot-OSS-T4-2027.pdf » (N7.15)
- « Déclarations du guichet unique » (N7.8) : N7.15 · Guichet unique (OSS)
- « Cocher la case » (N7.8) : N7.8 · Ventes à distance dans l’Union

## Mène à

- `societe/charges` : « Modifier »
- `societe/tva` : « Ventes dans l’Union »

## Tables

- `inscriptions_oss` : les inscriptions de la société au guichet unique (OSS) qu'elle a notées, avec leur date d'effet et leur fin.
- `paiements_oss` : chaque paiement noté d'une déclaration du guichet unique (OSS) ; une correction est une nouvelle note, qui remplace celle qu'elle désigne.

## Lot

- L45

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/ecritures-comptables`, `commun/versions-des-regles-fiscales`, `commun/ventes-hors-de-france`, `commun/organisation`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
guichet-unique-oss.md:14
guichet-unique-oss.md:15
guichet-unique-oss.md:16
guichet-unique-oss.md:17
guichet-unique-oss.md:19
guichet-unique-oss.md:20
guichet-unique-oss.md:21
guichet-unique-oss.md:22
guichet-unique-oss.md:23
guichet-unique-oss.md:24
guichet-unique-oss.md:25
guichet-unique-oss.md:27
guichet-unique-oss.md:28
guichet-unique-oss.md:29
guichet-unique-oss.md:30
guichet-unique-oss.md:31
guichet-unique-oss.md:33
guichet-unique-oss.md:34
guichet-unique-oss.md:35
guichet-unique-oss.md:36
guichet-unique-oss.md:38
guichet-unique-oss.md:39
guichet-unique-oss.md:40
guichet-unique-oss.md:41
guichet-unique-oss.md:43
guichet-unique-oss.md:44
guichet-unique-oss.md:45
guichet-unique-oss.md:46
guichet-unique-oss.md:48
guichet-unique-oss.md:49
guichet-unique-oss.md:50
guichet-unique-oss.md:52
guichet-unique-oss.md:53
guichet-unique-oss.md:54
guichet-unique-oss.md:55
guichet-unique-oss.md:57
guichet-unique-oss.md:58
guichet-unique-oss.md:59
guichet-unique-oss.md:60
guichet-unique-oss.md:61
guichet-unique-oss.md:62
guichet-unique-oss.md:63
guichet-unique-oss.md:64
guichet-unique-oss.md:65
guichet-unique-oss.md:67
guichet-unique-oss.md:68
guichet-unique-oss.md:69
guichet-unique-oss.md:70
guichet-unique-oss.md:71
guichet-unique-oss.md:73
guichet-unique-oss.md:74
guichet-unique-oss.md:75
guichet-unique-oss.md:77
guichet-unique-oss.md:78
guichet-unique-oss.md:79
guichet-unique-oss.md:81
guichet-unique-oss.md:82
guichet-unique-oss.md:83
guichet-unique-oss.md:85
guichet-unique-oss.md:86
guichet-unique-oss.md:87
guichet-unique-oss.md:88
guichet-unique-oss.md:90
guichet-unique-oss.md:92
guichet-unique-oss.md:94
guichet-unique-oss.md:95
guichet-unique-oss.md:96
guichet-unique-oss.md:98
guichet-unique-oss.md:100
guichet-unique-oss.md:101
guichet-unique-oss.md:102
guichet-unique-oss.md:103
guichet-unique-oss.md:104
guichet-unique-oss.md:105
guichet-unique-oss.md:106
guichet-unique-oss.md:107
guichet-unique-oss.md:108
guichet-unique-oss.md:109
guichet-unique-oss.md:110
guichet-unique-oss.md:111
lois-a-relire.md:136
lois-a-relire.md:138
