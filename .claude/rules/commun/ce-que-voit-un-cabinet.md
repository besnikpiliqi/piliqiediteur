---
paths:
  - "app/Domain/Cabinets/**/CeQueVoitUnCabinet*"
  - "**/*{EtablissementDuCabinet,SocieteDuCabinet}*"
  - "tests/**/*{EtablissementDuCabinet,SocieteDuCabinet}*"
---

# Ce que voit un cabinet dans sa société et ses établissements

Fichier commun de ce que voit un cabinet d’expertise comptable dans l’espace de sa société et le panneau de ses établissements (CAB99-102) : ni activité, ni caisse, ni « Ma caisse », « Les caisses », « Réglages de la caisse », « Moyens de paiement » ; ce qu’il garde (clients, factures d’honoraires, provisions, avoirs, paiements, relances, débours, services, factures reçues, notes de frais et indemnités kilométriques) ; ce que n’a pas l’espace de sa société. Toute partie de l’établissement et de la société le lit, pour savoir si ses écrans se montrent à un cabinet. Sans bouton.

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |

## Tables

- Aucune à elle.

## Lot

- aucun

## Fichiers communs

- `commun/isolation`, `commun/cabinets-et-liens`, `commun/ecrans-et-gestes`, `commun/organisation`

## Règles

### Cabinets d'expertise comptable

- [CAB99] Ce que voit un cabinet (décision de l'éditeur, précisée par Claude, option recommandée) : dans l'espace du cabinet, l'espace de sa société et le panneau de ses établissements, aucun menu, aucune palette, aucun tableau de bord, aucun « À faire », aucune cloche, aucun réglage et aucune étape de l'inscription ou de la création d'un établissement ne montre une fonction qui ne sert pas à un cabinet, celles des lignes qui suivent ; sa route rend « Page introuvable. », comme celle d'une activité non cochée, son geste est refusé sans rien écrire, et la base refuse ses données dans une société de ce type.
  - [CAB100] Un établissement d'un cabinet n'a ni activité, ni caisse, caisse personnelle, ticket de vente, « Ma caisse », « Les caisses » ou « Réglages de la caisse », ni « Moyens de paiement », ses moyens étant fixes (espèces, carte, chèque, virement, prélèvement et paiement en ligne, avec sa commission (voir « Commission du paiement en ligne ») ; jamais titres-restaurant ni chèques-vacances), ni produit, article fabriqué, stock, achat de marchandises ou fiche de fournisseur, ni devis, facture répétée, remise de fidélité, variante ou bon de livraison, ni vendeur ou tableau « Vendeurs », ni poste reconnu ; son catalogue n'a que ses services, et ses autorisations ne sont que celles des fonctions qu'il garde, jamais précochées.
  - [CAB101] Il garde : clients liés, factures d'honoraires et provisions sur honoraires, avoirs, paiements (espèces notées depuis la facture, sous leurs plafonds, dans « Hors des caisses »), relances, débours, services, « Factures d'achat » réduite aux factures reçues, notes de frais et indemnités kilométriques, caisse sécurisée (« Registre sécurisé ») et « Clôtures » faites d'elles-mêmes, e-reporting, facture électronique, paiement en ligne, « Équipe de l'établissement », « Réglages des factures » (les paramètres « Factures et devis » de tout établissement, sans ce qui touche aux devis), « Télécharger les documents » (factures, avoirs, paiements, clôtures, factures reçues) et « Données personnelles » ; la loi lui garde le registre et les clôtures dès qu'il note le paiement d'un particulier (CGI, art. 286, I, 3° bis) et les espèces, qu'il ne peut refuser (code pénal, R. 642-3).
  - [CAB102] L'espace de sa société n'a ni « Les caisses », ni « Fournisseurs », ni « Achats et dépenses » ; rien ne lui montre jamais les devis, le stock et la fidélité, ni le lien avec un cabinet ou un expert-comptable déclaré pour lui-même ; le tableau de bord et les graphiques de ses établissements ne comptent que ses factures, ses avoirs et ses paiements (voir « Vendeurs et tableau de bord »).
