---
paths:
  - "app/Filament/Cabinet/Pages/Dossiers*"
  - "app/Filament/Cabinet/Pages/Portefeuille*"
  - "app/Filament/Cabinet/Resources/Dossier*"
  - "app/Domain/Cabinets/**/RetirerUneInvitation*"
  - "app/Domain/Cabinets/**/LienCabinet*"
  - "app/Domain/Cabinets/**/DemandeDeLien*"
  - "app/Domain/Cabinets/Models/DossierCabinet.php"
  - "app/Domain/Production/**/Portefeuille*"
  - "app/Policies/DossierCabinetPolicy.php"
  - "tests/Feature/Cabinets/Dossiers*"
  - "tests/Feature/Cabinets/Portefeuille*"
  - "tests/Browser/Cabinet/Dossiers*"
  - "tests/Browser/Cabinet/Portefeuille*"
  - "database/migrations/*_create_dossiers_cabinet_table.php"
---

# Dossiers

Liste des dossiers du compte, « liés » ou « au lien terminé », et, à part, les invitations et demandes de lien en attente, leur expiration, leur retrait et l'acceptation d'une demande par le propriétaire. « Portefeuille » ouvre la même liste, bornée aux dossiers où le compte tient lui-même un rôle, chacun avec ce rôle, sans autre chiffre.

## Boutons qui l’ouvrent

- « Dossiers » (entrée de menu) : Tout compte du cabinet : le propriétaire voit tous les dossiers ; un membre, les dossiers qu'il ouvre par ses rôles
- « Portefeuille » (entrée de menu) : Tout compte du cabinet, propriétaire compris : les seuls dossiers où il tient lui-même un rôle, avec ce rôle

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Accepter | N24.14, N26.22, R24.1 | Accepte la demande de lien : le lien naît avec les établissements et les autorisations proposés, et le dossier naît ou se relie, sans équipe. | `invitations_cabinet`, `liens_cabinet`, `autorisations_cabinet`, `etablissements_cabinet`, `dossiers_cabinet`, `relations_dossier`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements`, `users`, `exercices`, `demandes_documents`, `questions_dossier`, `questions_pieces`, `fils_messages`, `telechargements_documents`, `honoraires_a_facturer` | cabinets.md:43, cabinets.md:55, equipe-du-cabinet.md:61, equipe-du-cabinet.md:63, caisse-et-clotures.md:88, cabinets.md:77 |
| Refuser | N24.14, N26.22, R24.1 | Refuse la demande de lien : aucun lien ni dossier ne naît, et la société attend 7 jours avant de la renouveler. | `invitations_cabinet` | cabinets.md:43, cabinets.md:96 |
| Retirer | N24.14, N26.22, R24.1 | Retire une invitation ou une demande restée sans lien. | `invitations_cabinet` | cabinets.md:43, cabinets.md:45 |
| Retirer l’invitation | N26.22 | Retire l’invitation d’un client restée sans lien. | `invitations_cabinet` | cabinets.md:45 |

### Sans effet

- Inviter un client

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N13.2 | `images-module-13/N13.2-page-dossiers-vue-lg-garnier`, `images-module-13/N13.2-page-dossiers-vue-sv-sarah-v` | Dossiers ; Mes dossiers |
| N13.6 | `images-module-13/N13.6-portefeuille-proprietaire` | Portefeuille |
| N16.1 | `images-module-16/N16.1-portefeuille-cabinet-entree-menu` | Portefeuille |
| N24.14 | `images-module-24/N24.14-dossiers-invitation-en-attente` | Invitations et demandes ; Demandes reçues ; Invitations envoyées ; Demandes de rattachement envoyées |
| N26.22 | `images-module-26b/N26.22-retrait-invitation-ou-demande-rattachement-envoy`, `images-module-26b/N26.22-retrait-invitation-ou-demande-rattachement-envoy-apres` | Invitations et demandes ; Demandes reçues ; Invitations envoyées ; Demandes de rattachement envoyées |
| R13.3 | `images-module-26b/F26.22-R13.3-dossiers-membre`, `images-module-26b/F26.22-R13.3-dossiers-proprietaire`, `images-module-13/R13.3-dossiers-vide` | Dossiers |
| R24.1 | `images-module-24/R24.1-dossiers-invitations-envoyees-qui-paie` | Invitations et demandes ; Demandes reçues ; Invitations envoyées ; Demandes de rattachement envoyées |

## Boutons qui ouvrent

- « Tous 4 » (N13.2)
- « Liés 4 » (N13.2)
- « Tous 7 » (N13.6)
- « Liés 6 » (N13.6)
- « Liens terminés 1 » (N13.6)
- « Tous 8 » (N16.1)
- « Liés 7 » (N16.1)

## Mène à

- `cabinet/echanges` : « Ouvrir », « Refuser »
- `cabinet/ecritures` : « Ouvrir »
- `cabinet/fiche` : « Accepter », « Ouvrir »
- `cabinet/inviter-le-client` : « Inviter un client »
- `cabinet/paie-et-dsn` : « Ouvrir »
- `cabinet/synthese` : « Ouvrir »
- `cabinet/ventes-et-achats` : « Ouvrir »

## Tables

- `dossiers_cabinet` : le dossier d'un client dans son cabinet, un par SIREN, né dans la transaction du lien et gardé après sa fin.

## Lot

- L48, L53, L69, L70

## Fichiers communs

- `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/conservation`, `commun/demandes-repetees`, `commun/developpement-et-securite`, `commun/dossiers-du-cabinet`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/isolation`, `commun/isolation-cabinets`, `commun/organisation`, `commun/outillage`, `commun/vitesse-et-tables-de-totaux`, `commun/lecture-seule-et-fermeture`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
