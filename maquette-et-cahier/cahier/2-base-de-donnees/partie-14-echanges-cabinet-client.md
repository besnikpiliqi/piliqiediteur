# Partie 14 · Échanges entre le cabinet et le client lié (M18)

Ce que le client dépose est de sa société et lui reste à la fin du lien (RG-LI-10) ; ce que le cabinet produit est de la société du cabinet (S40). Un livrable remis au client se copie dans la société du client au moment de la remise et lui reste (S40). Questions, demandes de documents et messages sont du dossier du cabinet ; le client y répond par son compte. Un compte du cabinet ne voit que les fils des dossiers qui lui sont ouverts ; côté société, selon ses droits sur « Mon cabinet » (S163). L'expert-comptable déclaré a les mêmes échanges, dans des tables de sa déclaration, données de la société, copiées dans le dossier du cabinet au rattachement ; chaque échange se garde dix ans, un dépôt retiré restant un état, jamais un effacement ; un échange « Paie » ne se lit que par les comptes qui lisent la paie (étude de la partie 15 : Q15.1, D1, D2, Q15.5).

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| [`pieces_deposees`](pieces_deposees.md) | Lien (société cliente) | nouvelle | Un justificatif déposé par le client pour son cabinet, enregistré une fois, dans sa société. |
| [`documents_remis`](documents_remis.md) | Lien (société cliente) | nouvelle | La copie d'un livrable remis au client, figée, qui lui reste à la fin du lien. |
| [`questions_dossier`](questions_dossier.md) | Cabinet (société du cabinet) | nouvelle | Une question du cabinet sur son dossier et la réponse du client. |
| [`demandes_documents`](demandes_documents.md) | Cabinet (société du cabinet) | nouvelle | Un document demandé au client, à l'endroit qu'il concerne. |
| [`fils_messages`](fils_messages.md) | Cabinet (société du cabinet) | nouvelle | Un fil de messages du dossier, un par sujet. |
| [`messages`](messages.md) | Cabinet (société du cabinet) | nouvelle | Un message d'un fil. |
| [`pieces_jointes_cabinet`](pieces_jointes_cabinet.md) | Cabinet (société du cabinet) | nouvelle | Un fichier que le cabinet joint à un message du dossier. |
| [`lectures_fils`](lectures_fils.md) | Société | nouvelle | Le dernier message qu'un compte a lu dans un fil, pour « Non lus ». |
| [`fils_declaration`](fils_declaration.md) | Lien (société cliente) | nouvelle | Un fil de messages entre la société et son expert-comptable déclaré. |
| [`messages_declaration`](messages_declaration.md) | Lien (société cliente) | nouvelle | Un message d'un fil de la déclaration. |
| [`demandes_declaration`](demandes_declaration.md) | Lien (société cliente) | nouvelle | Un document que l'expert-comptable déclaré demande à la société. |
| [`questions_dossier_declaration`](questions_dossier_declaration.md) | Lien (société cliente) | nouvelle | Une question de l'expert-comptable déclaré et la réponse de la société. |
