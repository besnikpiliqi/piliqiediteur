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

- « Réglages de la caisse » (entrée de menu) : Menus de la maquette : propriétaire, responsable ; jamais dans un établissement d’un cabinet. Accès : les modifie qui a l’autorisation de modifier les réglages de la caisse ; vue en lecture seule pour les autres (« Caisse et clôtures », « Réglages de la caisse »).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Enregistrer | N6.4 | Enregistre les moyens de paiement refusés, le format du ticket, la proposition du comptage et le fond de caisse daté. | `etablissements`, `reglages_dates` | CAC24, CAC26, CAC28, CAC104 |

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N6.4 | `images-module-06/N6.4-reglages-de-la-caisse`, `images-module-06/N6.4-reglages-de-la-caisse-especes`, `images-module-06/N6.4-reglages-de-la-caisse-lecture-seule` | Réglages de la caisse ; Moyens de paiement acceptés ; Titres-restaurant ; Ticket imprimé ; Fond de caisse |

## Boutons qui ouvrent

- « i » (N6.4)

## Tables

- `reglages_dates` : valeur datée d'un réglage de l'établissement (fond de caisse, remise de fidélité, barème du prix de vente, ses paliers et leurs mots-clés) ; la valeur en vigueur un jour est la dernière ajoutée parmi celles dont la date d'effet ne dépasse pas ce jour, un barème valant avec ses seuls paliers, enregistrés dans l'ordre de la liste, que donne leur id.

## Lot

- L24

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/demandes-repetees`, `commun/encaissements`, `commun/lecture-seule-et-fermeture`, `commun/journee-de-caisse`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Caisse et clôtures

- Caisse et clôtures (CAC16) :
  - [CAC23] Réglages de la caisse (décision de Claude) :
    - [CAC24] Ils disent les moyens de paiement que la caisse de l'établissement accepte : les espèces toujours, sans case pour les retirer ; la carte bancaire, le chèque, le virement, les titres-restaurant et les chèques-vacances se retirent, avec l'aide « Affichez dans votre établissement les moyens de paiement que vous n'acceptez pas. » (décision de Claude) ; un établissement d'un cabinet d'expertise comptable n'a pas ces réglages, ses moyens étant fixes (voir « Cabinets d'expertise comptable », « Ce que voit un cabinet ») (décision de Claude, option recommandée).
    - [CAC25] La bulle des espèces dit : « Les espèces ont cours légal : elles ne se refusent pas, sauf billets abîmés, plus de cinquante pièces ou faux suspecté. » (code pénal, R. 642-3 ; voir « Paiements et avoirs, demandes répétées », « Espèces ») (décision de Claude).
    - [CAC26] Le fond de caisse est un réglage de la caisse de l'établissement, en centimes, 0 € au départ, le même pour chaque caisse personnelle qui s'y ouvre, réglé par qui modifie les réglages de la caisse, daté, en ajout seul, inscrit au journal d'audit ; il n'est ni un encaissement ni une écriture, et ne sert qu'aux espèces attendues du comptage (décision de Claude, option recommandée).

### Lois à relire avant leur lot · L24 · Caisse au comptoir

- [LOI80] **S075** · Règlement (CE) n° 974/98, art. 11 (EUR-Lex), et code pénal, R. 642-3 : la limite de cinquante pièces viendrait du règlement, que la règle ne cite pas. Règles : « Caisse et clôtures », « La bulle des espèces dit » ; « Paiements et avoirs, demandes répétées », « Les espèces restent toujours un moyen ».
