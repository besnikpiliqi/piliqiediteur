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

- « Relances » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, observateur, propriétaire d’un cabinet (établissement du cabinet). Accès : selon les autorisations d’établissement cochées (« Comptes et équipe »).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Enregistrer | E23.2, E7.5, N6.10, N7.3 | Enregistre les relances automatiques, leurs délais, leurs textes et la relance des particuliers. | `etablissements` | `EAF18`, `EAF19` |
| Renvoyer | N7.2, N7.3 | Renvoie le document de l’envoi en échec ou refusé. | `envois_documents` | `EAF22`, `EAF26` |

### Sans effet

- Retirer le palier
- Ajouter
- Payer 129,00 € en ligne

## Tâches

- `envois_documents` : chaque envoi d’un document par les parties `etablissement/devis`, `etablissement/factures`, `etablissement/avoirs` et `etablissement/paiements`, et la tâche des relances automatiques (`EAF18`, `EAF26`).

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

### Paiements et avoirs, demandes répétées

- Paiements et avoirs (PAI14) :
  - [PAI73] Facture en retard :
    - [PAI74] Une facture en retard le reste tant qu'un montant reste dû après l'échéance, et seulement jusque-là ; la retenue de garantie d'une facture de situation a sa propre échéance et ne la met en retard qu'après elle.
    - [PAI75] Réglée ou soldée par un avoir, même après son échéance, elle n'est plus dite en retard nulle part (liste, filtre, « À faire », totaux).
    - [PAI76] Une facture n'a qu'une échéance, sans échéancier : un paiement en plusieurs fois s'écrit dans ses conditions de paiement, chaque paiement partiel s'enregistre, et la relance part à l'échéance unique (décision de Claude, option recommandée).

### Clients, produits, fournisseurs

- Clients, produits, fournisseurs (CAT18) :
  - [CAT66] Les relances automatiques ne partent qu'aux clients professionnels, sauf si l'établissement coche « Relancer aussi les particuliers » (Paramètres de l'établissement, avec les relances, chaque changement inscrit au journal d'audit).
    - [CAT67] « Relancer », à la main, reste possible pour un client particulier qui a une adresse e-mail.
    - [CAT68] Une relance à un particulier, à la main ou automatique, ne parle jamais de pénalités de retard ni de l'indemnité forfaitaire de 40 €.

### E-mails, journal d'audit, téléchargements, fichiers reçus

- E-mails (EAF14) :
  - [EAF18] Les relances partent dans l'ordre, chacune pas avant son délai, en respectant l'écart entre deux relances ; chaque relance a son texte, que PILIQI propose et que l'établissement change dans « Relances » (1 000 caractères au plus) (décision de Claude). Une facture dont le chèque est revenu impayé et une facture à une entité publique ont chacune leur texte, à la place de celui du délai.
  - [EAF19] Les relances automatiques ne partent qu'aux clients professionnels, sauf si l'établissement coche « Relancer aussi les particuliers » ; une relance à un particulier ne parle jamais de pénalités de retard ni de l'indemnité forfaitaire de 40 €.
