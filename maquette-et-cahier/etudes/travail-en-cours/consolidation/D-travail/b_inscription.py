import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/consolidation/D-travail')
from lib import *

f = Fichier('inscription-et-verification.md')

# l. 18 : SIREN unique parmi les sociétés ni effacées ni révoquées (S094, question à l'éditeur ; ligne que la synthèse n'avait pas visée)
t = f.l(18)
t = sub(t, "- Vérification de la société : un SIREN n'appartient qu'à une seule société dans tout PILIQI.",
        "- Vérification de la société : un SIREN n'appartient qu'à une seule société dans tout PILIQI, parmi les sociétés qui ne sont ni effacées ni révoquées (index unique partiel).")
t = addm(t, S('S094', editeur=True))
f.rep(18, t, ['S094'], "l'unicité du SIREN parmi les sociétés effacées ou révoquées", debut="- Vérification de la société : un SIREN")

# l. 25 : le courrier part à la création de la société (S180)
t = f.l(25)
t = sub(t, "    - Une fois l'adresse confirmée par le lien d'inscription, PILIQI contrôle par API",
        "    - À la création de la société, au bouton du récapitulatif, l'adresse étant confirmée par le lien d'inscription, PILIQI contrôle par API")
t = sub(t, "entrepreneur individuel compris (décision de l'éditeur du 10/12/2026).",
        "entrepreneur individuel compris (décision de l'éditeur du 10/12/2026) ; un lien suivi sans création de la société n'envoie rien.")
t = addm(t, S('S180'))
f.rep(25, t, ['S180'], "", debut="    - Une fois l'adresse confirmée par le lien d'inscription")

# après l. 33 : pièces sans décision au 30e jour (S152)
f.check(33, "    - Un seul nouveau courrier peut être demandé")
f.ins(33, "      - La file « À traiter » de l'éditeur rappelle chaque dépôt au 20ᵉ jour ; au 30ᵉ jour sans décision, les pièces s'effacent, le propriétaire est invité à les déposer de nouveau, et le SIREN reste gardé 30 jours de plus pour ce nouveau dépôt ; ensuite, l'inscription se clôt comme sans code " + S('S152') + ".", ['S152'])

# après l. 38 : deux demandes du même SIREN (S150)
f.check(38, "    - Une inscription qui attend son code garde le SIREN")
f.ins(38, "    - Tant qu'aucune société n'est créée, plusieurs demandes du même SIREN peuvent attendre leur lien ; la première qui crée la société prend le SIREN, sous un verrou et l'index unique du SIREN ; une autre reçoit, au bouton du récapitulatif, le seul refus du SIREN déjà pris (voir `isolation-et-lectures.md`, « Le refus d'inscrire un SIREN déjà pris »), sans rien créer " + S('S150') + ".", ['S150'])

# après l. 47 : ce que voit le compte d'une inscription close (S151 ; la synthèse le mettait par erreur dans emails-audit-fichiers.md)
f.check(47, "    - L'adresse de son propriétaire cesse alors d'être une adresse de connexion")
f.ins(47, "    - Connecté, un compte d'une inscription close ne voit qu'une page « Inscription close le JJ/MM/AAAA », avec « Télécharger mes données », « Votre profil » et « Déconnexion » " + S('S151') + ".", ['S151'])

# après l. 56 : société effacée ou révoquée et nouvelle inscription du même SIREN (S094, question à l'éditeur)
f.check(56, "  - La même procédure postale sert à récupérer le compte du propriétaire")
f.ins(56, "  - Une société effacée ou révoquée garde sa ligne, son SIREN, ses SIRET et ses codes d'établissement ; une nouvelle inscription du même SIREN crée une autre société, qui peut reprendre ces SIRET, mais jamais un code d'établissement déjà porté sous ce SIREN, pour qu'aucun numéro de document ne soit redonné " + S('S094', editeur=True) + ".", ['S094'])

f.build()
