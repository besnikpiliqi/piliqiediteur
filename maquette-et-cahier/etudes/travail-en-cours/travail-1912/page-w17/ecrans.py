# Écrans du lot W17 : (clé, chemin sous EC sans suffixe, nouveau ?, titre, phrase), par groupe.
# Le paiement en ligne choisi dans la fenêtre du paiement (décision de l'éditeur du 20/12/2026, LISEZMOI-ECH-W17a).
LOTS = [
 ("fp", "Fenêtre du paiement", "Dans « Nouveau paiement » d'une facture, le mode « Paiement en ligne » montre le lien et son QR code, puis suit le paiement.", [
  ("E6.11-choisi", "images-module-1d/images-module-06-E6.11-paiement-en-ligne-choisi", True,
   "« Paiement en ligne » choisi",
   "Rien ne se saisit : ni montant, ni référence, ni date. On choisit la facture à payer, puis « Montrer le lien et le QR code »."),
  ("E6.11-lien-qr", "images-module-1d/images-module-06-E6.11-paiement-en-ligne-lien-et-qr-code", True,
   "Le lien et son QR code",
   "Le client scanne le QR code avec l'appareil photo de son téléphone et arrive sur la page de paiement Stripe ; « Copier le lien » et « Envoyer par e-mail » sont à côté. La fenêtre attend le paiement."),
  ("E6.11-paye", "images-module-1d/images-module-06-E6.11-paiement-en-ligne-paye", True,
   "Payé",
   "Dès que Stripe confirme, la fenêtre dit « Payé le 03/12 à 14:12 » : PILIQI a enregistré le paiement de 177,06 € et la facture est soldée."),
  ("E6.11-email", "images-module-1d/images-module-06-E6.11-paiement-en-ligne-envoyer-par-e-mail", True,
   "Envoyer le lien par e-mail",
   "L'adresse du client, modifiable ; l'objet « Payer la facture FAC-MTR-2027-000394 en ligne » ; en pièces jointes, le PDF de la facture et le QR code."),
  ("E6.11-sans-stripe", "images-module-1d/images-module-06-E6.11-paiement-en-ligne-sans-compte-stripe", True,
   "Sans compte Stripe connecté",
   "Dans la formule Complète, le mode se montre grisé et dit pourquoi : le propriétaire connecte le compte dans « Intégrations »."),
 ]),
 ("ff", "Fiche de la facture", "La fenêtre du lien est la même partout, et l'e-mail envoyé se retrouve dans les envois de la facture.", [
  ("E23.1-fenetre", "images-module-1d/images-module-23-E23.1-fiche-facture-fenetre-lien-cree", False,
   "« Lien de paiement » de la facture",
   "La fenêtre reçoit le QR code, « Envoyer par e-mail » et l'attente du paiement ; « Copiez-le maintenant… ne pourra plus le montrer » est retiré, car le lien se montre de nouveau."),
  ("E23.1-message", "images-module-1d/images-module-23-E23.1-message-envoye-payer-en-ligne", True,
   "L'e-mail envoyé",
   "Dans les envois de la facture : « Lien de paiement en ligne » du 03/12/2027 à 14:09, avec son texte, le lien, le PDF et le QR code joints."),
 ]),
 ("sp", "Site public", "La page d'aide disait à tort que le paiement en ligne ne se saisit jamais.", [
  ("SP16-aide", "site-public/SP16-aide-enregistrer-un-paiement-recu", False,
   "Aide · Enregistrer un paiement reçu",
   "Elle dit maintenant que, sur une facture, « Paiement en ligne » montre le lien et son QR code, ou les envoie par e-mail, et que PILIQI enregistre le paiement dès que Stripe le confirme."),
 ]),
]
H1 = 'Lot W17 : le paiement en ligne dans la fenêtre du paiement, @@NNOUV@@ écrans nouveaux, tous acceptés sauf refus'
INTRO = ('Votre demande du 20/12/2026 : quand on crée un paiement, on peut choisir « Paiement en ligne ». PILIQI montre aussitôt le lien '
         'de la page de paiement Stripe et son QR code, que le client scanne avec l’appareil photo de son téléphone, ou les lui envoie '
         'par e-mail pour qu’il clique sur le lien. Touchez « Je refuse cet écran » seulement si l’un ne vous va pas ; touchez une '
         'image pour l’ouvrir en grand.')
QUESTIONS = [
 {
  'id': 'QW17-1',
  'titre': 'Le paiement en ligne à la caisse aussi ?',
  'contexte': ('Le lien de paiement existe pour une facture. À la caisse, le client paie sur place, et la carte passe au terminal '
               'de l’établissement.'),
  'opts': [
   {'l': 'a', 'texte': 'Pas à la caisse : le mode se choisit dans la fenêtre du paiement d’une facture ; à la caisse, la carte se paie au '
                       'terminal de l’établissement.'},
   {'l': 'b', 'texte': 'Aussi à la caisse, avec un QR code pour le ticket : il faudrait un lien pour un ticket, que les règles ne '
                       'prévoient pas, et un ticket qui attend le paiement de Stripe avant de s’enregistrer.'}],
 },
 {
  'id': 'QW17-2',
  'titre': 'Montrer de nouveau le lien et son QR code ?',
  'contexte': ('Jusqu’ici, PILIQI ne gardait que l’empreinte du secret du lien : il ne pouvait montrer le lien qu’une fois, à sa '
               'création (« Copiez-le maintenant »). Pour montrer le QR code chaque fois qu’on ouvre la fenêtre du paiement, il '
               'faut pouvoir relire le lien.'),
  'opts': [
   {'l': 'a', 'texte': 'Garder le secret chiffré par la clé de la configuration, jamais en clair : le lien ouvert et son QR code se '
                       'montrent de nouveau et se renvoient, sans en créer un autre.'},
   {'l': 'b', 'texte': 'Ne garder que l’empreinte : chaque ouverture crée un nouveau lien, qui retire le précédent ; un QR code déjà '
                       'envoyé au client cesse alors de marcher.'}],
 },
 {
  'id': 'QW17-3',
  'titre': 'Quel montant paie le lien ?',
  'contexte': 'Dans l’exemple, la facture de 295,10 € a déjà reçu un virement de 118,04 € : il reste 177,06 €.',
  'opts': [
   {'l': 'a', 'texte': 'Toujours tout le restant dû, sans montant saisi ; « Paiement en ligne » se choisit seul, et une part d’un autre '
                       'mode s’enregistre avant ou après, le lien proposant ce qui reste.'},
   {'l': 'b', 'texte': 'Un montant saisi, plus petit que le restant dû : un lien pour une part, puis un autre pour la suite.'}],
 },
 {
  'id': 'QW17-4',
  'titre': 'Que contient l’e-mail du lien ?',
  'contexte': '« Envoyer par e-mail » envoie au client le lien et son QR code.',
  'opts': [
   {'l': 'a', 'texte': '« Payer la facture [numéro] en ligne », à l’adresse du client, modifiable, avec le lien, le QR code en image '
                       'jointe et le PDF de la facture ; il compte comme l’envoi d’un document et se retrouve dans les envois de la '
                       'facture.'},
   {'l': 'b', 'texte': 'Le lien seul, sans le PDF ni le QR code joints.'}],
 },
 {
  'id': 'QW17-5',
  'titre': 'La fenêtre suit-elle le paiement ?',
  'contexte': 'Quand le client scanne le QR code devant vous, vous voulez savoir s’il a payé.',
  'opts': [
   {'l': 'a', 'texte': 'Oui : « En attente du paiement », puis « Payé le JJ/MM à HH:MM » dès que Stripe le confirme ; la fenêtre '
                       'relit l’état du lien toutes les cinq secondes, au plus quinze minutes.'},
   {'l': 'b', 'texte': 'Non : la fenêtre montre le lien et le QR code ; le paiement apparaît sur la facture quand Stripe le confirme, '
                       'en la rouvrant.'}],
 },
 {
  'id': 'QW17-6',
  'titre': 'Et sans compte Stripe connecté ?',
  'contexte': 'Le paiement en ligne est une fonction de la formule Complète et demande le compte Stripe de la société.',
  'opts': [
   {'l': 'a', 'texte': 'Hors de la Complète, le mode ne se montre pas ; dans la Complète sans compte connecté, il se montre grisé : '
                       '« Le paiement en ligne demande un compte Stripe connecté : le propriétaire le connecte dans « Intégrations ». »'},
   {'l': 'b', 'texte': 'Le cacher aussi dans la Complète sans compte connecté.'}],
 },
]
