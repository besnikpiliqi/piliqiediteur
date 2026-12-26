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
| Accepter | R16.4 | Accepte la demande de lien : le lien naît avec les établissements et les autorisations proposés, et le dossier naît ou se relie, sans équipe. | `invitations_cabinet`, `liens_cabinet`, `autorisations_cabinet`, `etablissements_cabinet`, `dossiers_cabinet`, `relations_dossier`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements`, `users`, `exercices`, `demandes_documents`, `questions_dossier`, `questions_pieces`, `fils_messages`, `telechargements_documents`, `honoraires_a_facturer` | CAB43, CAB55, EQC61, EQC63, CAC88, CAB77 |
| Refuser | R16.4 | Refuse la demande de lien : aucun lien ni dossier ne naît, et la société attend 7 jours avant de la renouveler. | `invitations_cabinet` | CAB43, CAB96 |
| Valider | N16.4, R16.4 | Valide la catégorie de la 2035 proposée pour une opération. | `operations_bancaires` | PRO27 |
| Choisir la catégorie | N16.4, R16.4 | Classe une opération sans proposition dans une catégorie de la 2035. | `operations_bancaires` | PRO27 |
| Importer le relevé | N16.4 | Importe, pour « Recettes et dépenses » seulement, le fichier du relevé et ses opérations. | `releves_bancaires`, `operations_bancaires`, `fichiers_en_controle_societe` | CCB35, PRO27 |

### Sans effet

- Importer un relevé

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N16.4 | `images-module-16/N16.4-importer-un-releve`, `images-module-16/N16.4-importer-un-releve-deja-importe` | EI A. K., professeur de musique ; Recettes et dépensesiLe livre-journal des recettes et des dépenses de l’article 99 est tenu par le professeur ; ce relevé e ; À classer · 4 ; Dernières opérations classées |
| R16.4 | `images-module-16/R16.4-recettes-et-depenses` | EI A. K., professeur de musique ; Recettes et dépensesiLe livre-journal des recettes et des dépenses de l’article 99 est tenu par le professeur ; ce relevé e ; À classer · 4 ; Dernières opérations classées |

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

### Production comptable du cabinet

- [PRO27] « Recettes et dépenses » d'une société au régime de la déclaration contrôlée est un outil de son comptable, cabinet lié ou expert-comptable déclaré, pour préparer la déclaration de résultats : il classe les lignes de banque, chaque classement proposé par PILIQI et validé par un rôle qui valide ; ses lignes, lignes de la société, viennent du partage de la banque ou, sans ce partage, d'un relevé que le comptable importe pour cet outil seul, rangé dans les relevés de la société, marqué pour lui, sans nourrir la banque ni le rapprochement, et qui ne compte pas dans la place de la société (voir « Place des documents déposés ») (source des lignes : décision de Claude, option recommandée) ; les libellés des crédits s'y masquent, dès l'import pour un relevé importé et à l'affichage pour le partage, seuls restant leur date, leur montant et leur mode (libellés masqués : décision de Claude, option recommandée, QW30-13) ; il n'est jamais le livre-journal de l'article 99 du CGI, que le client tient, et la page le dit : « Ce relevé ne remplace pas votre livre-journal des recettes et des dépenses : il ne dit ni l'identité de chaque client ni la forme de chaque versement. » ; PILIQI n'y reçoit jamais l'identité d'un client du professionnel ; le document des immobilisations et des amortissements se garde dans la société, avec ses pièces (CGI, art. 99) (décision de Claude). « Préparer la 2035 » range ses cases, avec sa date et son auteur, comme une liasse, sans attendre des comptes annuels arrêtés (décision de Claude).
