import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/consolidation/D-travail')
from lib import *

f = Fichier('emails-audit-fichiers.md')

# l. 14 : plafonds par compte (S145, G3-110)
t = f.l(14)
t = sub(t, "au plus 60 e-mails par heure et par membre et 200", "au plus 60 e-mails par heure et par compte et 200")
t = addm(t, S('S145'))
f.rep(14, t, ['S145'], "« par membre », qui laissait sans plafond le propriétaire et les administrateurs", debut="- E-mails : au plus 60 e-mails par heure")

# après l. 14 : ce qui compte, refus au plafond, plafond de la société (S145)
f.ins(14, [
    "  - Comptent dans les plafonds les e-mails qu'un compte fait partir vers un client ou un tiers : documents, relances, rappels, copies cachées ; les e-mails de PILIQI aux comptes ne comptent jamais, hors l'avis d'un échange de l'expert-comptable déclaré (ci-dessous, « L'e-mail d'un échange entre le comptable et la société ») " + S('S145') + ".",
    "  - Au plafond, l'envoi est refusé sans rien envoyer : « Plafond de 60 e-mails par heure atteint : le prochain part à partir de HH:MM. », « Plafond de 200 e-mails par heure pour l'établissement atteint : le prochain part à partir de HH:MM. » ou, depuis l'espace de la société, « Plafond de 200 e-mails par heure pour la société atteint : le prochain part à partir de HH:MM. » ; une relance automatique qui l'atteindrait part l'heure suivante " + S('S145') + ".",
    "  - Un e-mail fait depuis l'espace de la société compte dans le plafond du compte et dans un plafond de 200 par heure pour la société " + S('S145') + ".",
], ['S145'])

# l. 41 : journal de la société pour une invitation à un SIREN libre (S239)
t = f.l(41)
t = sub(t, "s'inscrit au journal de la société et à celui du cabinet.",
        "s'inscrit au journal du cabinet et, dès qu'elle existe, à celui de la société, l'acceptation d'une invitation y reprenant son envoi.")
t = addm(t, S('S239'))
f.rep(41, t, ['S239'], "", debut="  - Le journal d'audit du cabinet entier")

# l. 43 : API (S250)
f.dele(43, ['S250'], "journaux propres aux appels de l'API et aux envois de ses webhooks (API refusée par l'éditeur le 15/12/2026)", debut="    - Si l'API est acceptée")

# l. 44 : notification de Stripe (S251)
f.rep(44, "    - Une notification de Stripe s'y garde réduite (type, références, montant, état, dates), jamais son corps, qui peut nommer le payeur ou montrer une partie de sa carte (voir « Intégrations et paiement en ligne ») (décision de Claude du 13/12/2026) " + S('S251') + ".",
      ['S251'], "la condition « Si le paiement en ligne est accepté »", debut="    - Si le paiement en ligne est accepté")

# l. 47 : gestes de l'abonnement au journal d'audit (S131)
t = f.l(47)
t = sub(t, "(moyen de paiement ajouté, changé ou retiré, facture due réglée, résiliation,",
        "(moyen de paiement ajouté, changé ou retiré, facture due réglée, formule, options, nombre de factures ou paiement changés, avec l'avant et l'après, baisse à venir annulée, résiliation,")
t = addm(t, S('S131'))
f.rep(47, t, ['S131'], "", debut="  - S'inscrivent aussi au journal d'audit de la société chaque geste de l'abonnement")

# l. 60 : plus de fiche de transfert (S003)
t = f.l(60)
t = sub(t, "chaque fiche de comptage, de casse et de transfert validée de la période", "chaque fiche de comptage et de casse validée de la période")
t = addm(t, S('S003'))
f.rep(60, t, ['S003'], "la fiche de transfert, le transfert de marchandises entre établissements étant retiré", debut="    - Pour un tel établissement, le téléchargement")

# l. 61 : livre des recettes et registre des achats du micro-entrepreneur (S161)
t = f.l(61)
t = sub(t, "les ventes de moins de 76 € regroupées par jour", "les ventes au détail et services à des particuliers de moins de 76 € regroupés par jour")
t = sub(t, "s'il vend des marchandises ou de l'hébergement, son registre des achats", "s'il vend des marchandises ou de l'hébergement ou s'il est en franchise en base, son registre des achats")
t = addm(t, S('S161'))
f.rep(61, t, ['S161'], "le regroupement par jour des ventes de moins de 76 € à des professionnels", debut="  - Pour un micro-entrepreneur, PILIQI produit")

# l. 81 : plus de pièce reçue par l'API (S250)
t = f.l(81)
t = sub(t, "pièce du fournisseur, à l'écran ou par l'API, pièce de la vérification", "pièce du fournisseur, pièce de la vérification")
t = addm(t, S('S250'))
f.rep(81, t, ['S250'], "la pièce reçue par l'API (API refusée par l'éditeur le 15/12/2026)", debut="- Fichiers reçus : toute pièce reçue")

# l. 93 : pièces d'une récupération, hors des dix ans (S099, cible ajoutée pour garder la règle cohérente)
t = f.l(93)
t = sub(t, "au plus tard 30 jours après leur dépôt (`inscription-et-verification.md`), et hors le fichier d'un import,",
        "au plus tard 30 jours après leur dépôt (`inscription-et-verification.md`), hors les pièces d'une demande de récupération ou de transfert forcé, chiffrées et effacées à leur terme (ci-dessous, « Pièces d'une demande de récupération »), et hors le fichier d'un import,")
t = addm(t, S('S099'))
f.rep(93, t, ['S099'], "", debut="  - Le fichier reçu se garde tel quel")

# après l. 98 (fin du bloc de l. 97) : taille des autres fichiers reçus (S146)
f.check(97, "  - Pièces jointes d'un échange entre le comptable et la société")
f.check(98, "    - Un fichier refusé dit sa raison")
f.ins(98, "  - Tout fichier reçu qu'aucune règle ne borne autrement pèse au plus 10 Mo, dix fichiers au plus par envoi, contrôlés par le navigateur puis par le serveur, avec les messages des pièces jointes (ci-dessus, « Pièces jointes d'un échange entre le comptable et la société ») " + S('S146') + ".", ['S146'])

# l. 110 : pièces de la vérification (S099)
f.rep(110, "  - Pièces déposées pour la vérification de la société : jusqu'à la décision de l'éditeur, 30 jours au plus après le dépôt " + S('S099') + ".",
      ['S099'], "", debut="  - Pièces déposées pour l'éditeur")
# après l. 110 : pièces d'une récupération ou d'un transfert forcé (S099)
f.ins(110, "  - Pièces d'une demande de récupération ou de transfert forcé (extrait, pièce d'identité, mandat) : chiffrées, effacées 30 jours après la décision des deux opérateurs, l'abandon ou la clôture de la procédure " + S('S099') + ".", ['S099'])

f.build()
