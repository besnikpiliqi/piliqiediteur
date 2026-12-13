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

- E-mails : au plus 60 e-mails par heure et par membre et 200 par heure et par établissement, une relance par jour et par facture.
  - Les relances partent dans l'ordre, chacune pas avant son délai, en respectant l'écart entre deux relances.
  - Les relances automatiques ne partent qu'aux clients professionnels, sauf si l'établissement coche « Relancer aussi les particuliers » ; une relance à un particulier ne parle jamais de pénalités de retard ni de l'indemnité forfaitaire de 40 €.
  - Les alertes de stock bas ou négatif vont au propriétaire de la société, aux responsables de l'établissement et à toute autre personne qui a accès à l'établissement et y a l'autorisation « Produits : ajuster le stock (comptage, casse) et recevoir les alertes de stock » (administrateurs, vendeurs et observateurs), jamais à un compte d'un cabinet ; la même autorisation donne les ajustements du stock (voir « Achats et stock ») (décision de Claude du 10/12/2026).
    - Le « stock à surveiller » se met à jour aussitôt dans PILIQI ; l'e-mail part une fois par jour, à l'heure de l'établissement, un récapitulatif par destinataire des produits passés ce jour-là sous leur seuil ou en négatif, jamais un e-mail par franchissement (décision de Claude, option recommandée, 13/12/2026).
  - Un envoi d'e-mail raté repart aussitôt, puis 30 secondes et 2 minutes plus tard ; sa cause se dit en clair et l'expéditeur est prévenu.
  - Le PDF d'une facture d'un établissement de Saint-Martin envoyé par e-mail porte « Copie » : l'original est la facture papier (voir « Documents de vente »).
  - Un ticket ne part par e-mail qu'à la demande du client, à l'adresse qu'il donne ; pour le client comptoir, cette adresse ne sert qu'à cet envoi : elle se garde avec l'envoi, comme preuve, jamais sur une fiche ni pour aucune autre communication (code de l'environnement, L. 541-15-10 ; voir « Caisse et clôtures », « Remise du ticket ») (décision de Claude du 10/12/2026).
  - Envoi d'une facture ou d'un avoir au client : son accord est tacite (CGI, art. 289, VI ; BOI-TVA-DECLA-30-20-30-10, § 190) ; le premier e-mail d'une facture à un client dit « Vous recevez vos factures par e-mail. Si vous préférez les recevoir sur papier, dites-le à [établissement]. » ; la case « Préfère recevoir ses factures sur papier » de sa fiche (voir « Clients, produits, fournisseurs ») retire cet accord : cochée, « Envoyer par e-mail » d'une facture ou d'un avoir est refusé (« Ce client a demandé ses factures sur papier. Imprimez-la et remettez-la-lui. ») et la relance part sans PDF ; un devis et un reçu partent toujours (décision de Claude du 10/12/2026).
  - Chaque envoi d'un document garde le destinataire, l'objet, le message, l'instant, le membre, le PDF joint, gardé dix ans comme le document, et son empreinte SHA-256, l'identifiant du message chez le fournisseur d'e-mails et l'état de remise : « Envoyé », « Remis au serveur du destinataire », « Refusé : adresse inconnue » ou « En échec » avec sa cause (CGI, art. 289, V et VII) (décision de Claude du 10/12/2026).
  - Aucun pixel, aucun lien de pistage, aucune mesure d'ouverture : l'état d'un envoi ne vient que des avis du fournisseur d'e-mails (décision de Claude du 10/12/2026).
  - « Rappeler au client », à la main, sur un devis envoyé sans réponse, à partir du troisième jour qui suit l'envoi et jusqu'à la fin de sa validité, une fois par jour au plus : même lien, qui reste valable ; message modifiable ; nature d'envoi `rappel_devis`, comptée dans les plafonds ; aucun rappel de devis ne part de lui-même (décision de l'éditeur du 10/12/2026).
  - « M'envoyer une copie », case de chaque fenêtre « Envoyer par e-mail », met en copie cachée l'adresse e-mail du compte du membre qui envoie, jamais le cabinet ni une autre adresse ; la copie compte dans les plafonds (décision de l'éditeur du 10/12/2026).
  - Aucun envoi groupé : chaque document s'envoie de sa fiche (décision de l'éditeur du 10/12/2026).
  - Un envoi par e-mail ne remplace jamais la transmission par la plateforme agréée quand elle est due (voir « Facture électronique (SUPER PDP) ») (décision de Claude du 10/12/2026).
  - Les e-mails du cabinet suivent les mêmes plafonds : au plus 60 e-mails par heure et par compte du cabinet, 200 par heure et par cabinet, une relance par jour et par question.
  - L'adresse de collecte d'un dossier et la réception des e-mails viennent dans un lot à part, leur service soumis à l'éditeur (`outillage.md`).
  - Les e-mails se vérifient aussi sur une vraie boîte de test (Mailtrap, décision du 01/11/2026), qui prouve qu'ils partent vraiment, sans aucun identifiant dans le dépôt, les notes ni la conversation.
  - Ces envois réels se font de temps en temps, pas à chaque fois, pour ne pas perdre de temps.

- Journal d'audit : les opérations importantes (factures, paiements, autorisations, liens avec un cabinet, procédures, réglages de la société et paramètres des établissements, leurs activités et la case « Je vends moi-même ici » du propriétaire compris) s'inscrivent au journal d'audit de la société.
  - Il est en ajout seul, chaîné par établissement et par société et protégé contre toute modification, consultable par le propriétaire seul.
  - Le journal d'audit inscrit aussi les écritures comptables, le livre de police, les consultations des données des salariés et des foyers fiscaux, et la valeur avant et après d'un paramètre.
    - Les consultations du livre de police ont leur propre journal, gardé un an ; la présentation du livre s'inscrit aux deux (voir « Livre de police et objets d'occasion ») (décision de Claude du 12/12/2026).
  - Le journal d'audit du cabinet entier se consulte par le propriétaire du cabinet. Chaque événement de liaison (invitation, acceptation, changement de partage, fin) s'inscrit au journal de la société et à celui du cabinet.
  - Les échanges de chaque interface extérieure (date, contenu envoyé, réponse) vont dans un journal à part, et une interface se rejoue sans doublon en cas d'échec.
  - S'inscrivent aussi au journal d'audit de la société la connexion à la plateforme agréée, l'accord formel reçu et sa reprise, la déconnexion, la taille de l'entreprise et la date où elle anticipe l'émission, chaque attribution, refus et contestation d'une facture reçue, chaque retransmission et chaque rectification d'une période d'e-reporting ; les fichiers, rapports de validation, statuts et accusés de la plateforme se gardent dix ans, comme leur document, même après la déconnexion (décision de Claude du 10/12/2026).
  - Chaque catégorie se conserve selon l'obligation légale qui la concerne, sans donnée personnelle inutile.
  - L'adresse IP et le navigateur, du journal d'audit comme du journal des événements de la caisse, sont rangés à part, jamais dans un contenu signé, et effacés après 1 an ; le journal des accès garde ses lignes, sans adresse IP ni navigateur, aussi longtemps que le journal d'audit (décision de Claude du 09/12/2026).
  - L'adresse IP des actions sensibles du cabinet (validation, clôture, télétransmission, export du FEC, changement de droits, liaison) se note de même à part, sans autre donnée, et s'efface au bout d'un an.

- Téléchargement des documents par période : dans chaque établissement, dans l'espace de la société (établissements de sa portée) et dans l'espace du cabinet (clients liés), un calendrier et des cases par type listent les documents, qu'on coche un à un ou tous d'un bouton, puis qu'on télécharge en PDF dans un ZIP ou en récapitulatif CSV.
  - Le calendrier propose aussi le raccourci « Exercice en cours », borné par la date de fin de l'exercice en cours que garde la société (voir « Caisse et clôtures », « Exercice »), jamais par le seul mois (décision de Claude du 12/12/2026).
  - Les types sont : ventes, avoirs des clients, factures d'achat et avoirs fournisseurs (avec le choix de leur origine), clôtures du jour, relevé des encaissements, charges et leurs pièces, et, dans un établissement « Hébergement », états de la taxe de séjour.
    - L'état de la taxe de séjour se télécharge en PDF et en tableur et se garde dix ans (voir « Hébergement, chantiers et location », « État de la taxe de séjour et reversement ») (décision de Claude du 10/12/2026).
    - Le relevé des encaissements et son récapitulatif CSV portent une ligne par remboursement noté (date, établissement, avoir, reçu « RR » s'il y en a un, client tel qu'il est écrit sur l'avoir, mode, référence, montant en négatif, « À rapprocher » ou « Rapproché ») ; le reçu de remboursement se télécharge avec son avoir, parmi les avoirs des clients (décision de Claude du 12/12/2026).
    - Ni le FEC ni les écritures de la société ne passent par ce téléchargement : ils se produisent dans sa comptabilité (voir « Comptabilité de la société ») (décision de Claude du 12/12/2026).
    - Dans un établissement qui a coché « Revente d'articles », la page ouvre aussi l'état du stock à une date (voir « Achats et stock ») ; comme l'état des charges, il ne contient aucun document et ne demande que « Produits : voir la valeur totale du stock », sans l'autorisation « télécharger les documents par période » (décision de Claude du 10/12/2026).
  - Pour un micro-entrepreneur, PILIQI produit de lui-même, depuis ses ventes et ses achats, son livre des recettes (chronologique, les ventes de moins de 76 € regroupées par jour) et, s'il vend des marchandises ou de l'hébergement, son registre des achats, par période, en PDF et en tableur (décision du 08/12/2026).
    - Le livre des recettes distingue les règlements en espèces des autres règlements et donne la référence de chaque pièce ; le registre des achats reprend, dans l'ordre chronologique et récapitulé par année, les factures d'achat validées et leurs avoirs fournisseur, avec la date, le fournisseur, la référence de la pièce (numéro du fournisseur) et le montant (Code de commerce, L. 123-28 et D. 123-205-1) (décision de Claude du 10/12/2026).
    - Le livre des recettes porte chaque remboursement noté en négatif, à sa date, avec son mode, les espèces distinguées ; le registre des achats reprend aussi les charges validées dont le type est un achat de marchandises, de denrées ou de fournitures (types de charge marqués « achat »), avec les mêmes colonnes et le mode de règlement quand PILIQI le connaît (Code de commerce, L. 123-28) (décision de Claude du 12/12/2026).
  - Les charges se choisissent par leur mois de TVA, validées seulement par défaut ou toutes :
    - celles d'un établissement pour qui y voit les charges ;
    - celles de « Toute la société » pour qui les voit dans l'espace de la société, l'expert-comptable déclaré compris, ou dans l'espace du cabinet ; jamais dans le panneau d'un établissement (décision de Claude, option recommandée, 13/12/2026).
  - Les pièces des charges vont, telles qu'enregistrées, dans le dossier « Charges » du ZIP ; une charge sans pièce est dite « Manquante » dans le récapitulatif.
  - La liste de ses téléchargements se relit d'elle-même tant que l'un d'eux est en préparation, et dit, au bout de deux minutes, que le service des tâches en arrière-plan doit tourner.
  - Le bouton du ZIP du mois de l'écran « Ventes et achats » passe par la même préparation : en arrière-plan, lien valable 7 jours, même récapitulatif.
  - L'autorisation « télécharger les documents par période » n'appartient d'office qu'au propriétaire, qui la coche compte par compte (jamais précochée, même pour un responsable), et, pour le cabinet lié et l'expert-comptable déclaré, par le propriétaire du client (pour l'expert-comptable déclaré, décision de l'éditeur du 12/12/2026).
  - Chacun ne reçoit que les documents qu'il peut voir ; chaque téléchargement s'inscrit au journal d'audit.
  - Les originaux des pièces reçues entrent dans le téléchargement, pour que la société puisse les présenter lors d'un contrôle.

- Exports : les éditions et les listes s'exportent en CSV et en XLSX, avec le même outil que l'état des charges.
  - Tout CSV et tout tableur fait précéder d'une apostrophe un texte qui commence comme une formule (la cellule `=SOMME(A1:A9)` s'écrit `'=SOMME(A1:A9)`).
  - Chaque export s'inscrit au journal d'audit de la société dont il sort les données, au nom du compte qui l'a fait (pour un cabinet, au journal d'audit du client, au nom du compte du cabinet).
  - Le téléchargement de l'état de la TGCA (PDF ou Excel, « document de travail », nommé selon la règle de la collectivité de Saint-Martin, NIF_TGCA_AAAA_MM) et celui d'un état de la taxe de séjour s'inscrivent au journal d'audit de la société, comme l'état des charges : période, établissement, format, jamais leur contenu (décision du 08/12/2026).

- Fichiers reçus : toute pièce reçue, d'où qu'elle vienne, est contrôlée avant d'être enregistrée : pièce du fournisseur, à l'écran ou par l'API, pièce de la vérification de la société, pièces du livre de police (photos, bon signé, récépissé), copie de la mention de certification d'un client d'un établissement « Chantiers », pièces du cabinet et de la société, pièces jointes des messages, e-mails reçus.
  - Sont aussi des fichiers reçus, contrôlés de même, l'attestation d'assurance de la société, le procès-verbal de réception et la lettre d'opposition d'un chantier (décision de Claude du 10/12/2026).
  - Sont aussi des pièces du livre de police, contrôlées de même, le récépissé d'une déclaration de déménagement, le contrat de dépôt et le document de restitution signés (décision de Claude du 12/12/2026).
  - Type lu dans son contenu (PDF, JPEG ou PNG), nom réécrit avec l'extension de ce type, sans caractère invisible.
  - Un HEIC (photo d'iPhone) s'accepte et se convertit en JPEG à la réception, par une bibliothèque libre ajoutée selon la règle des paquets (`outillage.md`), qui marche sur le serveur comme sur le poste Windows.
  - Un PDF qui contient du JavaScript, un lancement de programme, une action automatique autre qu'un affichage, un formulaire qui s'envoie, un contenu multimédia ou un fichier joint autre que le XML d'une Factur-X, ou qui ne se lit pas en entier, est refusé, avec un message qui dit comment obtenir une copie propre.
  - Le fichier reçu se garde tel quel, octet pour octet, avec son empreinte SHA-256 et l'instant de sa réception (UTC), pendant 10 ans, hors les pièces de la vérification de la société, chiffrées et effacées dès la décision de l'éditeur, au plus tard 30 jours après leur dépôt (`inscription-et-verification.md`) ; il ne change jamais, et ses métadonnées se gardent avec lui sans s'afficher.
    - Le propriétaire peut le télécharger.
    - Une photo est décodée et réenregistrée sans ses métadonnées (position GPS comprise) dans une copie nettoyée, qui sert à l'affichage et au téléchargement de tous les jours.
    - Une photo de facture papier est aussi rangée dans un PDF, sans aucun traitement de l'image, avec une compression sans perte seulement si elle est nécessaire, son empreinte et son horodatage ; l'aide rappelle à la société les conditions qui dépendent d'elle (copie complète, lisible, aux couleurs fidèles) avant de jeter le papier.
  - Chaque fichier passe un antivirus (ClamAV sur le serveur, une implémentation factice pour les tests et le développement), au dépôt et de nouveau au téléchargement ; un antivirus injoignable en production refuse le dépôt.
  - Une pièce reçue se télécharge toujours en pièce jointe, jamais affichée dans une page de PILIQI, sauf la copie nettoyée d'une photo, qui peut s'afficher dans l'écran de lecture des pièces, servie par PILIQI avec un type fixe et l'en-tête `nosniff`.
  - La lecture des pièces par reconnaissance de texte (OCR) n'existe qu'une fois son service accepté par l'éditeur (`outillage.md`).
  - Chaque refus s'inscrit au journal d'audit.

- Durées de conservation de l'inscription, de la vérification et de la connexion (décision de Claude du 09/12/2026 ; RGPD, art. 5, § 1, e) : au bout de sa durée, chaque donnée s'efface, ou s'anonymise quand un document gardé par la loi la cite.
  - Demande d'inscription non suivie (adresse, données saisies, empreinte du mot de passe, adresse IP) : 30 jours après la fin de validité de son lien ; suivie : 30 jours après la création de la société.
  - Inscription close sans validation (compte, adresse, empreinte du mot de passe, acceptation des conditions, courriers, avis de réception, réponses retenues des registres) : 5 ans après la clôture, l'identifiant restant réservé.
  - Société validée : preuves de la vérification (courrier, avis de réception, code saisi, par qui et quand) et acceptations des conditions, toute la relation puis 5 ans après sa fin.
  - Empreinte d'un code du courrier, lien envoyé par e-mail : jusqu'à son usage, son remplacement ou son expiration, puis 30 jours ; le journal d'audit garde l'événement.
  - Pièces déposées pour l'éditeur : jusqu'à sa décision, 30 jours au plus après le dépôt.
  - Réponses brutes de l'INSEE, de l'INPI et de La Poste : 1 an ; les données retenues restent avec la vérification.
  - Adresse IP et navigateur, du journal des connexions de chaque compte compris (décision de l'éditeur du 10/12/2026) : 1 an.
  - Secret de la double authentification : tant qu'elle est en service ; codes de secours : jusqu'au lot suivant ou à la désactivation ; appareil de confiance : jusqu'à son expiration (30 jours) ou son retrait ; session : jusqu'à sa fin ou son expiration.
  - Poste reconnu : son témoin, 13 mois après la dernière connexion sur ce poste, renouvelé à chaque connexion ; la ligne d'un poste retiré, d'office après 13 mois sans connexion ou à la main, 1 an après son retrait.
  - Appareil déjà vu d'un compte (témoin `postes_connus`) : 1 an (décision de l'éditeur du 10/12/2026).
  - Preuve de la vérification d'un cabinet au tableau de l'Ordre (copie de la page de l'annuaire ou attestation, date, voie, décision) : toute la relation, puis 5 ans après sa fin.
  - Preuve de la vérification de la qualité d'un membre d'un cabinet (copie de la page de l'annuaire ou attestation, date, voie, décision) : tant qu'il est membre, puis 5 ans après son retrait ; la qualité, le n° d'inscription et le conseil régional restent dans l'historique des documents qu'il a signés (décision de Claude du 13/12/2026).
  - Compte retiré : adresse de contact et empreinte du mot de passe, 5 ans après le retrait ; le nom reste dans l'historique tant que les documents qui le portent sont gardés.
  - Une tâche planifiée quotidienne efface ou anonymise ce qui a atteint sa durée ; elle filtre chaque requête par société, sauf pour les demandes d'avant toute société, et chaque passage s'inscrit au journal des tâches. La politique de confidentialité reprend ces durées.
