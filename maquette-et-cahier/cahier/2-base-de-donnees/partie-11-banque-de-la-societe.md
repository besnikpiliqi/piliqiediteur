# Partie 11 · Banque et comptabilité de la société

Les relevés bancaires viennent d'une seule connexion bancaire, celle de la société (section 4.2 du cahier) ; le cabinet lié les lit quand la société partage sa banque, en lecture seule (S73). Le service d'agrégation se soumet à l'éditeur avant son lot (S116).

La comptabilité générale de la société s'y ajoute (décision de l'éditeur du 09/12/2026, « Toute la comptabilité » ; plan, module 11, seconde partie ; `cahier/4`, CS1) : ses exercices et leur tenue, ses écritures enregistrées (saisies, d'inventaire, à-nouveaux), l'affectation des opérations bancaires, d'où naît le journal de banque, le lettrage, les immobilisations, les travaux d'inventaire (factures non parvenues et à établir, charges et produits constatés d'avance, charges à payer et produits à recevoir, provisions, dépréciations, stocks de clôture, impôt), ses FEC et ses états annuels. Les écritures générées depuis les documents ne s'enregistrent pas : elles se calculent depuis les montants enregistrés (D20). Seuls le propriétaire et l'expert-comptable déclaré écrivent dans ces tables (proposition de QE15, plan, partie 5, en attente de la réponse de l'éditeur).

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| [`connexions_bancaires`](connexions_bancaires.md) | Société | nouvelle | La connexion de la société à un agrégateur bancaire agréé. |
| [`comptes_bancaires_societe`](comptes_bancaires_societe.md) | Société | nouvelle | Un compte bancaire de la société. |
| [`operations_bancaires`](operations_bancaires.md) | Société | nouvelle | Une opération d'un relevé de la société, en ajout seul. |
| [`exercices_comptables`](exercices_comptables.md) | Société | nouvelle | Un exercice comptable de la société, avec sa tenue (qui tient sa comptabilité) et l'étape de sa clôture. |
| [`ecritures_societe`](ecritures_societe.md) | Société | nouvelle | Une écriture enregistrée de la comptabilité de la société : saisie, d'inventaire ou à-nouveaux ; les écritures générées depuis les documents ne s'enregistrent pas (D20). |
| [`lignes_ecriture_societe`](lignes_ecriture_societe.md) | Société | nouvelle | Une ligne d'une écriture enregistrée de la société : un compte, un côté, un montant. |
| [`affectations_operations_bancaires`](affectations_operations_bancaires.md) | Société | nouvelle | Une part d'une opération bancaire de la société, affectée à un document ou à un compte : le rapprochement bancaire, d'où naît le journal de banque (L57). |
| [`lettrages_societe`](lettrages_societe.md) | Société | nouvelle | Un lettrage manuel de la société : des lignes d'un même compte et d'un même auxiliaire, à somme nulle. |
| [`lignes_lettrage_societe`](lignes_lettrage_societe.md) | Société | nouvelle | Une ligne d'un lettrage de la société : une ligne d'écriture enregistrée, ou la ligne d'une écriture générée, désignée par son document. |
| [`immobilisations_societe`](immobilisations_societe.md) | Société | nouvelle | Une immobilisation de la société, avec son plan d'amortissement calculé et sa sortie. |
| [`travaux_inventaire_societe`](travaux_inventaire_societe.md) | Société | nouvelle | Un travail d'inventaire d'un exercice de la société tenu dans PILIQI ; sa validation écrit son écriture d'inventaire au journal `IN`. |
| [`fec_societe`](fec_societe.md) | Société | nouvelle | Un export comptable produit pour la société : le FEC de l'exercice quand PILIQI tient sa comptabilité, ou les écritures de gestion au format du FEC ; son fichier, son descriptif et son empreinte. |
| [`etats_annuels_societe`](etats_annuels_societe.md) | Société | nouvelle | Les comptes annuels ou la liasse fiscale d'un exercice clos de la société, figés avec leurs valeurs. |
