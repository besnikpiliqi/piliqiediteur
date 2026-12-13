# Partie 10 · Charges et TVA

Les charges sont des pièces de la société, établissement facultatif (S154). Le cabinet lié et l'expert-comptable déclaré ont par défaut « Charges : voir, ajouter, saisir et valider » (S131) : ils écrivent donc dans les charges de la société, jamais dans un établissement. Corriger une charge validée crée une extourne et une charge nouvelle liées à elle (S94). Un crédit de TVA remboursé sort de la chaîne du report (S100).

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| [`types_de_charge_de_la_societe`](types_de_charge_de_la_societe.md) | Société | existe | TypeDeChargeDeLaSociete · BelongsToSociete |
| [`charges`](charges.md) | Société | à changer | une correction d'une charge validée garde la charge et sa pièce, et crée une extourne et une charge nouvelle liées à elle, avec le motif (S94) |
| [`lignes_de_charge`](lignes_de_charge.md) | Société | existe | LigneDeCharge · BelongsToSociete |
| [`pieces_de_charge`](pieces_de_charge.md) | Société | à changer | étude de la partie 20 : une pièce en plusieurs fichiers dans leur ordre (l'unicité (charge_id) devient (charge_id, empreinte)), original et copie d'affichage, instant de réception non nul, fichier retiré ou remplacé avant la validation gardé et marqué (D2 ; C20.1, C20.9, M20.47) |
| [`credits_de_tva`](credits_de_tva.md) | Société | existe | CreditDeTva · BelongsToSociete |
| [`remboursements_credit_tva`](remboursements_credit_tva.md) | Société | nouvelle | Une demande de remboursement d'un crédit de TVA (ligne 26), qui sort son montant de la chaîne du report. |
| [`ca3_societe`](ca3_societe.md) | Société | nouvelle | Une CA3 de la société, notée par elle ou copiée à l'accusé de celle que le cabinet lié a télétransmise ; chaque version gardée, la dernière en vigueur valant. |
