---
paths:
  - "app/Domain/Facturation/**/*{EReporting,Ereporting,EncaissementsDesPrestations}*"
  - "app/Filament/App/**/*{EReporting,Ereporting,EncaissementsDesPrestations}*"
  - "app/Policies/*{EReporting,Ereporting,EncaissementsDesPrestations}*"
  - "tests/**/*{EReporting,Ereporting,EncaissementsDesPrestations}*"
  - "app/Integrations/Pdp/**"
---

# E-reporting

E-reporting de l’établissement (route `e-reporting`) : journées transmises, fiche d’une journée, catégories et encaissements de services par taux.

## Boutons qui l’ouvrent

- « E-reporting » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, observateur, propriétaire d’un cabinet (établissement du cabinet). Accès : selon les autorisations d’établissement cochées (« Comptes et équipe »).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E26.5 | `images-module-1d/images-module-26-E26.5-liste-ereporting-telephone` | E-reporting |
| E9.1 | `images-module-1d/images-module-09-E9.1-e-reporting-lyon`, `images-module-1d/images-module-09-E9.1-e-reporting-montreuil`, `images-module-1d/images-module-09-E9.1-e-reporting-montreuil-journees-transmises`, `images-module-1d/images-module-09-E9.1-e-reporting-paiements` | E-reporting |
| E9.2 | `images-module-1d/images-module-09-E9.2-fiche-d-une-journee`, `images-module-1d/images-module-09-E9.2-fiche-d-une-journee-marge-et-non-soumis` | E-reporting du 02/12/2027 ; Journée ; Aperçu de l’e-reporting (non transmis) ; Totaux journaliers |
| F9.2 | `images-module-09/F9.2-encaissements-de-services-par-taux` | E-reporting du 02/12/2027 ; Journée ; Aperçu de l’e-reporting (non transmis) ; Totaux journaliers |
| F9.3 | `images-module-09/F9.3-categories-de-l-e-reporting` | E-reporting du 02/12/2027 ; Journée ; Aperçu de l’e-reporting (non transmis) ; Totaux journaliers |
| N26.20 | `images-module-26/N26.20-e-reporting-panneau-etablissement-vue-fontaine-a`, `images-module-26/N26.20-e-reporting-panneau-etablissement-vue-s-haddad-p` | E-reporting |

## Boutons qui ouvrent

- « Journées préparées 51 Aperçus, pas encore transmis » (E26.5)
- « Ce mois-ci 4 696,35 € de base HT · 939,28 € de TVA » (E26.5)
- « Journée ↓ » (E26.5)
- « Numéro ↕ » (E26.5)
- « Base HT déclarée ↕ » (E26.5)
- « TVA déclarée ↕ » (E26.5)
- « Voir l’aperçu du 02/12/2027 » (E26.5) : E9.2 · E-reporting du 02/12/2027
- « 1 » (E26.5)
- « Suivant » (E26.5)
- « Journées préparées 54 Déposées ou transmises » (E9.1)
- « Ce mois-ci 4 004,09 € de base HT · 603,23 € de TVA » (E9.1)
- « E-reporting » (E9.2) : E9.1 · E-reporting

## Tables

- Aucune à elle.

## Lot

- L41

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/versions-des-regles-fiscales`, `commun/calcul-des-ventes`, `commun/ventes-hors-de-france`, `commun/facture-electronique`, `commun/lecture-seule-et-fermeture`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

Cette partie n’a aucune règle à elle seule : elle suit celles de ses fichiers communs et celles que citent ses boutons.
