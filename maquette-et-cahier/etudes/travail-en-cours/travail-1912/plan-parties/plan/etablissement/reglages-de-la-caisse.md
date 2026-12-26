---
paths:
  - "app/Domain/Facturation/**/*{ReglagesCaisse,FondDeCaisse}*"
  - "app/Domain/CaisseSecurisee/**/*{ReglagesCaisse,FondDeCaisse}*"
  - "app/Filament/App/**/*{ReglagesCaisse,FondDeCaisse}*"
  - "app/Policies/*{ReglagesCaisse,FondDeCaisse}*"
  - "tests/**/*{ReglagesCaisse,FondDeCaisse}*"
  - "database/migrations/*_create_reglages_dates_table.php"
---

# Réglages de la caisse

Réglages de la caisse de l’établissement : moyens de paiement acceptés (les espèces toujours), fond de caisse.

## Boutons qui l’ouvrent

- « Réglages de la caisse » (entrée de menu) : Menus de la maquette : propriétaire, responsable ; jamais dans un établissement d’un cabinet. Accès : les modifie qui a l’autorisation de modifier les réglages de la caisse ; vue en lecture seule pour les autres (`caisse-et-clotures.md`, « Réglages de la caisse »).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Enregistrer | N6.4 | Enregistre les moyens de paiement refusés, le format du ticket, la proposition du comptage et le fond de caisse daté. | `etablissements`, `reglages_dates` | caisse-et-clotures.md:24, caisse-et-clotures.md:26, caisse-et-clotures.md:28, caisse-et-clotures.md:104 |

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N6.4 | `images-module-06/N6.4-reglages-de-la-caisse`, `images-module-06/N6.4-reglages-de-la-caisse-especes`, `images-module-06/N6.4-reglages-de-la-caisse-lecture-seule` | Réglages de la caisse ; Moyens de paiement acceptés ; Titres-restaurant ; Ticket imprimé ; Fond de caisse |

## Boutons qui ouvrent

- « i » (N6.4)

## Mène à


## Tables

- `reglages_dates` : valeur datée d'un réglage de l'établissement (fond de caisse, remise de fidélité, barème du prix de vente, ses paliers et leurs mots-clés) ; la valeur en vigueur un jour est la dernière ajoutée parmi celles dont la date d'effet ne dépasse pas ce jour, un barème valant avec ses seuls paliers, enregistrés dans l'ordre de la liste, que donne leur id.

## Lot

- L24

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/demandes-repetees`, `commun/encaissements`, `commun/lecture-seule-et-fermeture`, `commun/journee-de-caisse`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
caisse-et-clotures.md:23
caisse-et-clotures.md:24
caisse-et-clotures.md:25
caisse-et-clotures.md:26
lois-a-relire.md:80
