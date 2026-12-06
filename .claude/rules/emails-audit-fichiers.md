---
paths:
  - "app/Mail/**"
  - "app/Notifications/**"
  - "**/*{Mail,Email,Notification,Relance,Audit,Telechargement,Piece,Fichier,Antivirus,Upload}*"
  - "**/*{Mail,Email,Notification,Relance,Audit,Telechargement,Piece,Fichier,Antivirus,Upload}*/**"
---
# E-mails, journal d'audit, téléchargements, fichiers reçus

Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée.

## Décisions de l'éditeur

- E-mails : au plus 60 e-mails par heure et par membre et 200 par heure et par magasin, une relance par jour et par facture.
  - Les relances partent dans l'ordre, chacune pas avant son délai, en respectant l'écart entre deux relances.
  - Les relances automatiques ne partent qu'aux clients professionnels, sauf si le magasin coche « Relancer aussi les particuliers » ; une relance à un particulier ne parle jamais de pénalités de retard ni de l'indemnité forfaitaire de 40 €.
  - Les alertes de stock bas ou négatif vont au propriétaire de la société, aux responsables du magasin et à toute autre personne qui a accès au magasin et y est autorisée à gérer le stock (administrateurs, vendeurs et observateurs), jamais à un compte d'un cabinet.
  - Un envoi d'e-mail raté repart aussitôt, puis 30 secondes et 2 minutes plus tard ; sa cause se dit en clair et l'expéditeur est prévenu.
  - Aucun e-mail ne part du site de démonstration. Seul le site réel envoie le lien de la démonstration, à l'adresse de connexion confirmée du propriétaire.

- Journal d'audit : les opérations importantes (factures, paiements, autorisations, liens avec un cabinet, procédures, réglages de la société et paramètres des magasins) s'inscrivent au journal d'audit de la société.
  - Il est en ajout seul, chaîné par magasin et par société et protégé contre toute modification, consultable par le propriétaire seul.
  - Chaque catégorie se conserve selon l'obligation légale qui la concerne, sans donnée personnelle inutile.
  - L'adresse IP et le navigateur, du journal d'audit comme du journal des événements de la caisse, sont rangés à part, jamais dans un contenu signé, et effacés après 1 an.

- Téléchargement des documents par période : dans chaque magasin, dans l'espace de la société (magasins de sa portée) et dans l'espace du cabinet (clients liés), un calendrier et des cases par type listent les documents, qu'on coche un à un ou tous d'un bouton, puis qu'on télécharge en PDF dans un ZIP ou en récapitulatif CSV.
  - Les types sont : ventes, avoirs des clients, factures d'achat et avoirs fournisseurs (avec le choix de leur origine), clôtures du jour, relevé des encaissements, charges et leurs pièces.
  - Les charges se choisissent par leur mois de TVA, validées seulement par défaut ou toutes :
    - celles d'un magasin pour qui y voit les charges ;
    - celles de « Toute la société » pour qui les voit dans l'espace de la société, du cabinet ou, dans le panneau d'un magasin, pour l'expert-comptable déclaré.
  - Les pièces des charges vont, telles qu'enregistrées, dans le dossier « Charges » du ZIP ; une charge sans pièce est dite « Manquante » dans le récapitulatif.
  - La liste de ses téléchargements se relit d'elle-même tant que l'un d'eux est en préparation, et dit, au bout de deux minutes, que le service des tâches en arrière-plan doit tourner.
  - L'autorisation « télécharger les documents par période » n'appartient d'office qu'au propriétaire, qui la coche compte par compte (jamais précochée, même pour un responsable), et pour le cabinet lié par le propriétaire du client.
  - Chacun ne reçoit que les documents qu'il peut voir ; chaque téléchargement s'inscrit au journal d'audit.

- Fichiers reçus : toute pièce déposée (pièce du fournisseur, à l'écran ou par l'API, pièce de la vérification de la société) est contrôlée avant d'être enregistrée.
  - Type lu dans son contenu (PDF, JPEG ou PNG), nom réécrit avec l'extension de ce type, sans caractère invisible.
  - Un PDF qui contient du JavaScript, un lancement de programme, une action automatique autre qu'un affichage, un formulaire qui s'envoie, un contenu multimédia ou un fichier joint autre que le XML d'une Factur-X, ou qui ne se lit pas en entier, est refusé, avec un message qui dit comment obtenir une copie propre.
  - Une photo est décodée et réenregistrée sans ses métadonnées (position GPS comprise), l'empreinte du fichier reçu restant au journal d'audit.
  - Chaque fichier passe un antivirus (ClamAV sur le serveur, une implémentation factice pour les tests et le développement), au dépôt et de nouveau au téléchargement ; un antivirus injoignable en production refuse le dépôt.
  - Une pièce reçue se télécharge toujours en pièce jointe, jamais affichée dans une page de PILIQI.
  - Chaque refus s'inscrit au journal d'audit.
