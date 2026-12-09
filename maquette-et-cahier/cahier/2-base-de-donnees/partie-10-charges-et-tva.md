# Partie 10 · Charges et TVA

Les charges sont des pièces de la société, établissement facultatif (S154). Le cabinet lié et l'expert-comptable déclaré ont par défaut « Charges : voir, ajouter, saisir et valider » (S131) : ils écrivent donc dans les charges de la société, jamais dans un établissement. Corriger une charge validée crée une extourne et une charge nouvelle liées à elle (S94). Un crédit de TVA remboursé sort de la chaîne du report (S100).

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| [`types_de_charge_de_la_societe`](types_de_charge_de_la_societe.md) | Société | existe | TypeDeChargeDeLaSociete · BelongsToSociete |
| [`charges`](charges.md) | Société | à changer | une correction d'une charge validée garde la charge et sa pièce, et crée une extourne et une charge nouvelle liées à elle, avec le motif (S94) |
| [`lignes_de_charge`](lignes_de_charge.md) | Société | existe | LigneDeCharge · BelongsToSociete |
| [`pieces_de_charge`](pieces_de_charge.md) | Société | existe | PieceDeCharge · BelongsToSociete |
| [`credits_de_tva`](credits_de_tva.md) | Société | existe | CreditDeTva · BelongsToSociete |
| [`remboursements_credit_tva`](remboursements_credit_tva.md) | Société | nouvelle | Une demande de remboursement d'un crédit de TVA (ligne 26), qui sort son montant de la chaîne du report. |
| [`ca3_societe`](ca3_societe.md) | Société | nouvelle | Une déclaration de TVA (CA3, CA12A, dernière CA12 ou dernière CA12E) déposée hors de PILIQI et notée par la société, ou télétransmise par le cabinet lié et copiée par PILIQI à l'accusé de la DGFiP, en ajout seul, la dernière ligne de la période valant ; elle ancre la chaîne du crédit (ligne 27) et génère l'écriture de liquidation. |
