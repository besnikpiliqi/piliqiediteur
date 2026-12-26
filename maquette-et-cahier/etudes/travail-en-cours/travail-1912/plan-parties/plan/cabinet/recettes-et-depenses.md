---
paths:
  - "app/Filament/Cabinet/**/Dossier/RecettesEtDepenses*"
  - "app/Domain/Production/**/RecetteDepense*"
  - "tests/Feature/Production/RecettesEtDepenses*"
  - "tests/Browser/Cabinet/RecettesEtDepenses*"
---

# Recettes et dépenses

Livre des recettes et dépenses d'un dossier BNC au régime de la déclaration contrôlée, outil du cabinet.

## Boutons qui l’ouvrent

- « Recettes et dépenses » (onglet du dossier) : Équipe d’un dossier au régime de la déclaration contrôlée ; chez l’expert-comptable déclaré, le comptable et ses membres, chacun selon son rôle

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Accepter | R16.4 | Accepte la demande de lien : le lien naît avec les établissements et les autorisations proposés, et le dossier naît ou se relie, sans équipe. | `invitations_cabinet`, `liens_cabinet`, `autorisations_cabinet`, `etablissements_cabinet`, `dossiers_cabinet`, `relations_dossier`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements`, `users`, `exercices`, `demandes_documents`, `questions_dossier`, `questions_pieces`, `fils_messages`, `telechargements_documents`, `honoraires_a_facturer` | cabinets.md:43, cabinets.md:55, equipe-du-cabinet.md:61, equipe-du-cabinet.md:63, caisse-et-clotures.md:88, cabinets.md:77 |
| Refuser | R16.4 | Refuse la demande de lien : aucun lien ni dossier ne naît, et la société attend 7 jours avant de la renouveler. | `invitations_cabinet` | cabinets.md:43, cabinets.md:96 |
| Valider | N16.4, R16.4 | Valide la catégorie de la 2035 proposée pour une opération. | `operations_bancaires` | production-comptable-du-cabinet.md:27 |
| Choisir la catégorie | N16.4, R16.4 | Classe une opération sans proposition dans une catégorie de la 2035. | `operations_bancaires` | production-comptable-du-cabinet.md:27 |
| Importer le relevé | N16.4 | Importe, pour « Recettes et dépenses » seulement, le fichier du relevé et ses opérations. | `releves_bancaires`, `operations_bancaires`, `fichiers_en_controle_societe` | comptabilite-cloture-banque-et-tresorerie.md:35, production-comptable-du-cabinet.md:27 |

### Sans effet

- Importer un relevé

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N16.4 | `images-module-16/N16.4-importer-un-releve`, `images-module-16/N16.4-importer-un-releve-deja-importe` | Dr A. K., médecin ; Recettes et dépensesiLe livre-journal des recettes et des dépenses de l’article 99 est tenu par le médecin ; ce relevé e ; À classer · 4 ; Dernières opérations classées |
| R16.4 | `images-module-16/R16.4-recettes-et-depenses` | Dr A. K., médecin ; Recettes et dépensesiLe livre-journal des recettes et des dépenses de l’article 99 est tenu par le médecin ; ce relevé e ; À classer · 4 ; Dernières opérations classées |

## Boutons qui ouvrent

- « Recettes et dépenses » (N16.4)
- « i » (N16.4)
- « Toutes les opérations de 2027 » (N16.4)
- « Fiche » (R16.4)

## Mène à

- `cabinet/banque` : « Annuler », « Fermer », « Importer le relevé »
- `cabinet/conseil-et-is` : « Déclaration 2035 »
- `cabinet/controles` : « Contrôles »
- `cabinet/declaration` : « Déclaration 2035 »
- `cabinet/dossiers` : « Dossiers »
- `cabinet/echanges` : « Échanges »
- `cabinet/fiche` : « Fiche »
- `cabinet/mission` : « Mission »
- `cabinet/synthese` : « Synthèse »

## Tables

- Aucune à elle.

## Lot

- L76

## Fichiers communs

- `commun/banque-et-rapprochement`, `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/calcul-des-ventes`, `commun/comptabilite-du-dossier`, `commun/conservation`, `commun/developpement-et-securite`, `commun/dossiers-du-cabinet`, `commun/ecrans-et-gestes`, `commun/ecritures-comptables`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/isolation`, `commun/isolation-cabinets`, `commun/organisation`, `commun/outillage`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
production-comptable-du-cabinet.md:27
