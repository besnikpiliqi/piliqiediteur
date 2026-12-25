---
paths:
  - "app/Domain/Comptabilite/**/Fec*"
  - "app/Domain/Production/**/Fec*"
  - "app/Filament/Societe/**/FichierDesEcritures*"
  - "app/Filament/Cabinet/**/Dossier/Ecritures*"
  - "tests/**/Fec*"
  - "tests/**/FichierDesEcritures*"
---

# Fichier des écritures (FEC)

FEC de la société et extraction « Écritures de l'exercice » : qui le produit et le télécharge, dix-huit champs, numéros, contrôles avant remise, description jointe. Lu par « Fichier des écritures » de la société et par l'onglet « Écritures » du dossier.

## Règles

### Comptabilité de la société

- [CPT14] Avec « Comptabilité », le FEC de la société se produit et se télécharge par le propriétaire ou par l'expert-comptable de la société, déclaré ou cabinet lié, le cabinet lié depuis le dossier de ce client (« Cabinets d'expertise comptable ») ; chaque export s'inscrit au journal d'audit de la société.
- [CPT71] FEC de la société (décision de Claude) :
  - [CPT72] Un FEC par exercice clos tenu dans PILIQI, aux dix-huit champs de l'article A. 47 A-1 du LPF, dans leur ordre (`JournalCode`, `JournalLib`, `EcritureNum`, `EcritureDate`, `CompteNum`, `CompteLib`, `CompAuxNum`, `CompAuxLib`, `PieceRef`, `PieceDate`, `EcritureLib`, `Debit`, `Credit`, `EcritureLet`, `DateLet`, `ValidDate`, `Montantdevise`, `Idevise`), séparés par une tabulation, la première ligne portant leurs noms, les dates en AAAAMMJJ, nommé selon le BOFiP (`SIRENFECAAAAMMJJ`, la date de clôture) ; l'établissement se lit dans `JournalCode` et `JournalLib` (`VT-MTR`).
  - [CPT73] Les à-nouveaux en premiers numéros, puis toutes les écritures validées, générées, saisies et d'inventaire, dans l'ordre de validation ; ni centralisation, ni solde des comptes de gestion, ni brouillard ; `PieceRef` toujours rempli, d'une valeur convenue pour les à-nouveaux (« Bilan d'ouverture » ou « À-nouveaux ») (BOFiP, BOI-CF-IOR-60-40-20, § 50, 60, 100, 180 et 250).
  - [CPT74] Pour un exercice ouvert, la même extraction s'appelle « Écritures de l'exercice en cours », sans le nom d'un FEC.
  - [CPT75] Avant sa remise, PILIQI contrôle chaque écriture équilibrée, les numéros continus par journal, les dates dans l'exercice, `PieceRef` rempli, aucune ligne sans compte et les totaux égaux à la balance de clôture ; un contrôle qui échoue arrête la production et dit quoi (« Le journal VT-MTR saute du numéro 812 au 814 : la production s'arrête. »).
  - [CPT76] Sa description (champs, journaux, codes, valeurs convenues) se joint en PDF ; chaque FEC produit se garde avec son empreinte, sa date, son auteur et son contrôle ; « Télécharger » rend toujours le FEC déjà produit, à l'identique ; « Produire de nouveau » donne un nouveau fichier, gardé à côté du précédent avec sa date, son empreinte et son auteur, dont seuls `EcritureLet` et `DateLet` peuvent différer, le lettrage étant celui en vigueur ce jour-là ; la page liste chaque FEC produit de l'exercice (décision de Claude, option recommandée).
