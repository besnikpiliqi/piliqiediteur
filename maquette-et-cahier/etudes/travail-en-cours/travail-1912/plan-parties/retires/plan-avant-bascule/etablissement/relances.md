---
paths:
  - "app/Domain/Facturation/**/*{Relance,Envoi,Envoy,DocumentMail,FacturesPasseesEnRetard}*"
  - "app/Filament/App/**/*{Relance,Envoi,Envoy,DocumentMail,FacturesPasseesEnRetard}*"
  - "app/Policies/*{Relance,Envoi,Envoy,DocumentMail,FacturesPasseesEnRetard}*"
  - "tests/**/*{Relance,Envoi,Envoy,DocumentMail,FacturesPasseesEnRetard}*"
  - "database/migrations/*_create_envois_documents_table.php"
---

# Réglages · Relances

Relances des factures impayées (route `reglages/relances`) : réglage des relances et envois, lien de paiement joint à la relance.

## Boutons qui l’ouvrent

- « Relances » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, observateur, propriétaire d’un cabinet (établissement du cabinet). Accès : selon les autorisations d’établissement cochées (`comptes-et-equipe.md`).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Enregistrer | E23.2, E7.5, N6.10, N7.3 | Enregistre les relances automatiques, leurs délais, leurs textes et la relance des particuliers. | `etablissements` | `emails-audit-fichiers.md:18`, `emails-audit-fichiers.md:19` |
| Renvoyer | N7.2, N7.3 | Renvoie le document de l’envoi en échec ou refusé. | `envois_documents` | `emails-audit-fichiers.md:22`, `emails-audit-fichiers.md:26` |

### Sans effet

- Retirer le palier
- Ajouter
- Payer 129,00 € en ligne

## Tâches

- `envois_documents` : chaque envoi d’un document par les parties `etablissement/devis`, `etablissement/factures`, `etablissement/avoirs` et `etablissement/paiements`, et la tâche des relances automatiques (`emails-audit-fichiers.md:18`, `emails-audit-fichiers.md:26`).

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E23.2 | `images-module-1d/images-module-23-E23.2-modele-relance-payer-en-ligne` | Relances |
| E7.5 | `images-module-1d/images-module-07-E7.5-relances-apres-cheque-impaye`, `images-module-1d/images-module-07-E7.5-relances-entite-publique`, `images-module-1d/images-module-07-E7.5-relances-texte-des-paliers` | Relances ; Texte de chaque relance ; Relances parties |
| N6.10 | `images-module-06/N6.10-relances-etablissement-montreuil-vu-s-haddad-pro` | Relances ; Texte de chaque relance ; Relances parties |
| N7.2 | `images-module-07/N7.2-apercu-pdf-avoir`, `images-module-07/N7.2-envois`, `images-module-07/N7.2-envois-en-echec`, `images-module-07/N7.2-envois-lecture-seule`, `images-module-07/N7.2-envois-plafond-atteint`, `images-module-07/N7.2-envois-vide` | Envois |
| N7.3 | `images-module-07/N7.3-modele-confirmation-d-acceptation`, `images-module-07/N7.3-modele-envoi-d-un-avoir`, `images-module-07/N7.3-modele-relance-cheque-rejete`, `images-module-07/N7.3-modele-relance-particulier` | Envois ; Relances |
| N7.5 | `images-module-07/N7.5-relances-vu-observateur-etablissement-c-morel-le` | Relances ; Texte de chaque relance ; Relances parties |

## Boutons qui ouvrent

- « Aperçu » (E7.5) : N7.3 · Aperçu de l’e-mail
- « Voir les relances parties » (N6.10) : N7.2 · Envois
- « Voir le message envoyé » (N7.2) : N7.3 · Envois
- « Voir le PDF envoyé » (N7.2) : N7.2 · Aperçu du PDF d’un avoir · PILIQI

## Mène à

- `etablissement/devis` : « Voir le message envoyé »
- `etablissement/factures` : « Fermer », « Voir le PDF envoyé »
- `etablissement/lien-de-paiement` : « Payer 129,00 € en ligne »

## Tables

- `envois_documents` : envoi par e-mail d'un document de l'établissement, d'une relance ou d'un rappel, avec son PDF joint et son état de remise.

## Lot

- L27, L22

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/documents-de-vente`, `commun/lien-de-paiement`, `commun/lecture-seule-et-fermeture`, `commun/encaissements`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
catalogue.md:66
catalogue.md:67
catalogue.md:68
emails-audit-fichiers.md:18
emails-audit-fichiers.md:19
paiements-et-avoirs.md:73
paiements-et-avoirs.md:74
paiements-et-avoirs.md:75
paiements-et-avoirs.md:76
