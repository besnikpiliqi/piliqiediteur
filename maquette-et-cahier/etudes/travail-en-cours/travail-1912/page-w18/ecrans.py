# Écrans du lot W18 : (clé, chemin sous EC sans suffixe, nouveau ?, titre, phrase), par groupe.
# Réponses de l'éditeur du 20/12/2026 sur W17 (QW17-4 laissée à Claude, QW17-5 et QW17-6) et remarque sur l'e-reporting (LISEZMOI-ECH-W18a).
LOTS = [
 ("li", "L’e-mail du lien et le reçu", "Votre remarque sur QW17-4 : le lien pour payer, puis le reçu envoyé de lui-même après le paiement, dans les limites de la loi.", [
  ("E6.11-email", "images-module-1d/images-module-06-E6.11-paiement-en-ligne-envoyer-par-e-mail", False,
   "Envoyer le lien par e-mail",
   "La facture est déjà partie au client le 19/11/2027 : l’e-mail ne joint que le QR code du lien. Il dit aussi que, dès que Stripe confirme le paiement, PILIQI envoie au client le reçu en PDF, à la même adresse."),
  ("E23.1-message", "images-module-1d/images-module-23-E23.1-message-envoye-payer-en-ligne", False,
   "L’e-mail du lien envoyé",
   "Plus de PDF de la facture joint, seulement le QR code ; le message dit : « Dès que votre paiement est confirmé, son reçu vous est envoyé à cette adresse. »"),
  ("E23.1-recu", "images-module-1d/images-module-23-E23.1-message-envoye-recu-paiement-en-ligne", True,
   "Le reçu envoyé de lui-même",
   "Paiement confirmé par Stripe le 02/12/2027 à 14:05 : à 14:06, PILIQI envoie « Paiement reçu : facture FAC-MTR-2027-000394 » au client, au nom de l’établissement, avec le reçu RP-MTR-2027-000002 en PDF. Il se garde dans les envois de la facture."),
 ]),
 ("er", "E-reporting : il se transmet de lui-même", "Votre remarque sur E9.8 : chaque journée close part d’elle-même à la plateforme agréée ; l’« À faire » ne montre une ligne que si quelque chose bloque, et dit quoi.", [
  ("E9.8-societe", "images-module-1d/images-module-09-E9.8-a-faire-de-la-societe", False,
   "« À faire » de la société",
   "Au lieu de « à transmettre avant le 20/12 » : « transmise le 11/12, sans réponse de la plateforme, échéance le 20/12 : PILIQI la suit, rien à faire de votre côté. »"),
  ("N9.6-retard", "images-module-09/N9.6-e-reporting-periode-en-retard", False,
   "Échéance dépassée, sans réponse de la plateforme",
   "La période n’attend plus la clôture d’une journée passée, que la clôture automatique fait d’elle-même : elle est « Déposée · sans réponse de la plateforme », et la ligne en rouge dit que PILIQI la suit."),
  ("N9.6-rejetee", "images-module-09/N9.6-e-reporting-periode-rejetee", False,
   "Période rejetée",
   "La ligne dit la cause et le geste : « rejetée par la plateforme, échéance le 30/11 : rectifiez-la. »"),
  ("N9.6-attente", "images-module-09/N9.6-e-reporting-attente-de-la-cloture", False,
   "Période qui attend la clôture du jour",
   "« À transmettre » devient « Pas encore transmise », en bleu : elle part d’elle-même dès que la journée du 30/11 est close dans un établissement."),
  ("N14.4-cabinet", "images-module-14/N14.4-ventes-dans-l-union-et-e-reporting-cabinet", False,
   "Vue du cabinet",
   "« À transmettre avant le 10/12 » devient « Pas encore transmise · échéance le 10/12 », en bleu : rien n’est à faire à la main."),
  ("N14.4-expert", "images-module-14/N14.4-ventes-dans-l-union-et-e-reporting-expert-comptable", False,
   "Vue de l’expert-comptable",
   "La même pastille, « Pas encore transmise · échéance le 10/12 », en bleu."),
 ]),
]
H1 = 'Lot W18 : vos remarques du 20/12 appliquées, 1 écran nouveau et 8 mis à jour, tous acceptés sauf refus'
INTRO = ('Vos réponses du 20/12/2026 : QW17-5 et QW17-6 sont vos décisions. QW17-4, que vous m’avez laissée : la loi veut la facture '
         'remise dès la vente, et, pour un service de 25 € ou plus à un particulier, avant le paiement ; l’e-mail du lien ne joint donc '
         'le PDF de la facture que si elle n’est pas encore partie au client, et dès que Stripe confirme le paiement, le client reçoit '
         'de lui-même son reçu à la même adresse. Votre remarque sur l’e-reporting est juste : il se transmet de lui-même, et plus aucun '
         'écran ne dit « à transmettre ». Touchez « Je refuse cet écran » seulement si l’un ne vous va pas ; touchez une image pour '
         'l’ouvrir en grand.')
QUESTIONS = [
 {
  'id': 'QW18-1',
  'titre': 'Que dit la ligne de l’e-reporting dans l’« À faire » ?',
  'contexte': ('La transmission se fait d’elle-même : chaque journée se clôt, au plus tard d’elle-même passé minuit, et part à la '
               'plateforme agréée, qui transmet la période. Une ligne ne sert que si quelque chose bloque, trois jours avant '
               'l’échéance d’une période pas encore acceptée.'),
  'opts': [
   {'l': 'a', 'texte': 'La ligne dit la cause et ce qu’il y a à faire : rejetée (« rectifiez-la »), à rattraper après une connexion '
                       'tardive (« Tout rattraper » la transmet) ou partie sans réponse (« PILIQI la suit, rien à faire de votre '
                       'côté ») ; en rouge dès le lendemain de l’échéance ; jamais « à transmettre ». Une période pas encore partie se '
                       'dit « Pas encore transmise · échéance le JJ/MM », en bleu.'},
   {'l': 'b', 'texte': 'Ne montrer dans l’« À faire » que ce qui demande un geste (rejet, rattrapage) ; une période partie sans réponse '
                       'ne se lit que sur la page « Facture électronique ».'}],
 },
]
