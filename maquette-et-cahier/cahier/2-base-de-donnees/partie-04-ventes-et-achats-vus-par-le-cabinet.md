# Partie 4 · Ventes et achats vus par le cabinet

L'onglet « Ventes et achats » ne copie aucune pièce : il lit les tables de l'établissement (factures, avoirs, paiements, clôtures de caisse, factures d'achat, avoirs fournisseur) par le lien, les établissements ouverts et les cases. Il n'ajoute que deux tables de lien, pour ce que le cabinet écrit lui-même ; elles sont de la société cliente (S41). Un rachat au livre de police y est une pièce du journal des achats, « Rachat à un particulier », sous la case « Factures d'achat » (S130). L'export CSV d'un journal n'a pas de table : il s'écrit au journal d'audit du client. Aucune table ne garde le nom d'un client ou d'un fournisseur de l'établissement : le nom affiché est celui écrit sur la pièce.

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| [`suivis_pieces_cabinet`](suivis_pieces_cabinet.md) | Lien et établissement (société cliente) | nouvelle | Le suivi d'une pièce par le cabinet lié : à traiter, question au client, traitée. |
| [`questions_pieces`](questions_pieces.md) | Lien (société cliente) | nouvelle | Une question du cabinet sur une pièce suivie, et la réponse du client. |
