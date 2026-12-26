import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/consolidation/D-travail')
from lib import *

f = Fichier('connexion-et-securite.md')

# l. 26 : essais de connexion manqués (S177)
t = f.l(26)
t = sub(t, ", jamais bloquer pour de bon, jamais sur un poste où le compte s'est déjà connecté, et reçoivent",
        ", jamais bloquer pour de bon, et reçoivent")
t = t + " Un appareil où le compte s'est déjà connecté (témoin `postes_connus`) n'attend pas pour les échecs venus d'ailleurs ; ses propres échecs suivent le même régime, comptés pour ce témoin, au plus 25 par 24 heures " + S('S177') + "."
f.rep(26, t, ['S177'], "l'exemption sans limite d'un poste où le compte s'est déjà connecté : ses propres échecs comptent désormais", debut="  - Les essais de connexion manqués")

# l. 28 : compte suspendu ou retiré (S102)
f.rep(28, "    - Un compte suspendu qui donne son mot de passe juste lit « Ce compte ne peut pas se connecter. » ; avec un mot de passe faux, il reçoit la réponse unique (décision de Claude du 09/12/2026). Un compte retiré, dont l'empreinte est effacée, reçoit toujours la réponse unique, au même délai : PILIQI vérifie une empreinte factice, comme pour un identifiant inconnu " + S('S102') + ".",
      ['S102'], "« Ce compte ne peut pas se connecter. » pour un compte retiré", debut="    - « Ce compte ne peut pas se connecter. »")

# l. 43 : API (S250)
f.dele(43, ['S250'], "double authentification pour créer un jeton de l'API ou une adresse de webhook et changer son secret (API refusée par l'éditeur le 15/12/2026)", debut="    - Si l'API est acceptée")

# l. 44 : compte Stripe (S251, S252)
f.rep(44, "    - Elle est aussi exigée, code redemandé même sur un appareil de confiance, pour brancher, reconnecter ou couper le compte Stripe de la société et celui d'un établissement et pour changer le secret de leurs notifications, jamais depuis un poste reconnu (voir « Intégrations et paiement en ligne ») (décision de Claude du 13/12/2026) " + S('S251', 'S252') + ".",
      ['S251', 'S252'], "la condition « Si le paiement en ligne est accepté » ; le compte de paiement en ligne propre à chaque établissement", debut="    - Si le paiement en ligne est accepté")

# l. 45 : gestes de l'abonnement (S131)
t = f.l(45)
t = sub(t, "régler une facture de PILIQI due, résilier l'abonnement,",
        "régler une facture de PILIQI due, changer la formule, les options, le nombre de factures ou le paiement (chaque mois ou à l'année), annuler une baisse à venir, résilier l'abonnement,")
t = addm(t, S('S131'))
f.rep(45, t, ['S131'], "", debut="    - Elle est aussi exigée, code redemandé même sur un appareil de confiance, pour ajouter, changer ou retirer le moyen de paiement")

# après l. 45 : compte sans double authentification (S142)
f.ins(45, "    - Un compte sans double authentification qui fait un geste qui l'exige voit « Ce geste demande la double authentification : activez-la. », qui mène à sa mise en service puis revient au geste, sans rien enregistrer avant " + S('S142') + ".", ['S142'])

# après l. 49 : entrée « Connexion » du journal d'audit (S143)
f.check(49, "    - Le propriétaire est prévenu, dans sa cloche et par e-mail")
f.ins(49, "    - L'entrée « Connexion » du journal d'audit s'écrit, réussie ou non, par une tâche en file, jamais dans la requête de connexion ; la requête fait le même travail, au même délai, que l'identifiant existe ou non, y compris la vérification d'une empreinte factice " + S('S143') + ".", ['S143'])

# l. 50 : API (S250)
f.dele(50, ['S250'], "alerte à la création d'un jeton de l'API (API refusée par l'éditeur le 15/12/2026)", debut="    - Si l'API est acceptée")

# l. 51 : alerte du compte Stripe (S251, S252)
f.rep(51, "    - L'alerte part aussi au propriétaire quand le compte Stripe de la société ou celui d'un établissement est branché ou coupé, avec le titulaire lu chez Stripe (voir « Intégrations et paiement en ligne ») (décision de Claude du 13/12/2026) " + S('S251', 'S252') + ".",
      ['S251', 'S252'], "la condition « Si le paiement en ligne est accepté » ; le compte de paiement en ligne propre à chaque établissement", debut="    - Si le paiement en ligne est accepté")

# l. 59 et l. 62 : API (S250)
f.dele(59, ['S250'], "jetons de l'API dans le profil et leur révocation (API refusée par l'éditeur le 15/12/2026)", debut="    - Si l'API est acceptée")
f.dele(62, ['S250'], "jetons et adresses de webhook dans « Télécharger mes données » (API refusée par l'éditeur le 15/12/2026)", debut="    - Si l'API est acceptée")

# l. 63 : liens d'un compte (S178)
t = f.l(63)
t = sub(t, "- Liens envoyés par e-mail : chacun ne sert qu'une fois ;",
        "- Liens d'un compte envoyés par e-mail (inscription, confirmation d'une nouvelle adresse, transmission de la propriété, premier mot de passe, mot de passe oublié) : chacun ne sert qu'une fois ;")
t = t + " L'attestation de départ se télécharge par son lien autant de fois qu'il le faut pendant 30 jours (voir « Données personnelles », « Départ ») " + S('S178') + "."
f.rep(63, t, ['S178'], "", debut="- Liens envoyés par e-mail")

# l. 64 : caractères spéciaux (S164)
t = f.l(64)
t = t + " Les caractères spéciaux qui comptent comme une sorte forment une liste fixe de 33 caractères, l'espace et `` !\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~ `` ; tout autre caractère est accepté sans compter comme une sorte " + S('S164') + "."
f.rep(64, t, ['S164'], "", debut="- Mot de passe choisi par la personne")

# après l. 65 : hachage et longueur maximale (S144)
f.check(65, "  - Au moins 64 caractères sont acceptés")
f.ins(65, "  - Les mots de passe se hachent avec argon2id, jamais bcrypt ; un mot de passe compte au plus 256 caractères, refusé au-delà, avant tout hachage, par « 256 caractères au plus. » " + S('S144') + ".", ['S144'])

f.build()
