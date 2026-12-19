import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/consolidation/D-travail')
from lib import *

f = Fichier('administration-de-l-editeur.md')

# l. 26 : définition du geste grave (S176)
t = f.l(26)
t = sub(t, "double authentification redemandée pour chaque geste grave et chaque approbation.",
        "double authentification redemandée pour chaque geste grave et chaque approbation ; un geste grave est chaque geste de la liste des gestes à deux (ci-dessous, « Gestes à deux personnes »), sa préparation comme son approbation, et la prise d'une ouverture.")
t = addm(t, S('S176'))
f.rep(26, t, ['S176'], "", debut="  - Session fermée après 15 minutes sans geste")

# l. 30 : liste des gestes à deux complétée (S133, S134)
t = f.l(30)
t = sub(t, "invitation, changement de rôle et désactivation d'un opérateur.",
        "invitation, changement de rôle et désactivation d'un opérateur, résolution du contrat pour impayé, remboursement d'un crédit, écriture, changement et retrait d'une formule propre à une société (voir « Abonnements · formules »), correction du territoire d'un établissement, clôture d'une inscription pour refus ou pour un type d'activité choisi par erreur, refus d'une inscription après l'examen des pièces.")
t = addm(t, S('S133', 'S134'))
f.rep(30, t, ['S133', 'S134'], "", debut="- Gestes à deux personnes (décision de Claude du 13/12/2026)")
# après l. 30 : gestes d'un seul opérateur (S134)
f.ins(30, "  - Un seul opérateur suffit pour noter un virement reçu et pour faire partir un courrier après l'examen des pièces " + S('S134') + ".", ['S134'])

# l. 44 : exception des factures de PILIQI, dite à sa place (S101, cible ajoutée pour garder la règle cohérente)
t = f.l(44)
t = sub(t, "  - Hors d'une ouverture, rien de l'activité d'une société ne se lit : la fiche",
        "  - Hors d'une ouverture, rien de l'activité d'une société ne se lit, hors ses factures et avoirs de PILIQI (ci-dessous, « De l'abonnement d'une société ») : la fiche")
t = addm(t, S('S101'))
f.rep(44, t, ['S101'], "", debut="  - Hors d'une ouverture, rien de l'activité d'une société ne se lit")

# après l. 49 : compte nouveau du transfert forcé (S147)
f.check(49, "  - Après sept jours, deux opérateurs décident.")
f.ins(49, "    - L'invitation de ce compte nouveau part à l'adresse e-mail que donne le représentant légal et vaut 7 jours ; la personne choisit son mot de passe par ce lien (jamais l'identifiant), met en service sa double authentification, puis accepte la propriété ; le compte naît administrateur de tous les établissements, sans autorisation de vente, et compte dans le forfait ; dans un cabinet, il naît membre du cabinet, sans rôle ; sans acceptation, il est retiré à l'expiration " + S('S147') + ".", ['S147'])

# l. 55 : suspension par l'éditeur, faute et remboursement (S103, question à l'éditeur)
t = f.l(55)
t = sub(t, " Un jour où elle court ne compte pas dans l'abonnement de la société ou de l'établissement suspendu (voir « Abonnements »).",
        " Le motif « Fraude ou usage contraire aux conditions » est une faute de la société, les autres motifs de la liste non : chaque mois, un jour de suspension par l'éditeur pour faute compte dans l'abonnement de la société ou de l'établissement suspendu, un jour pour un autre motif n'y compte pas ; à l'année, l'éditeur rembourse par un avoir, à la levée, les jours entiers payés et non servis d'une suspension sans faute, pour la société ou pour le seul établissement suspendu (ligne de cet établissement en plus, ou part de la formule s'il est l'établissement compris) (voir « Abonnements » et « Abonnements · formules » ; remboursement à l'année d'une suspension sans faute : décision de l'éditeur du 17/12/2026) " + S('S103', editeur=True) + ".")
f.rep(55, t, ['S103'], "un jour de suspension pour fraude ou usage contraire aux conditions, qui ne comptait pas", debut="  - Seul l'éditeur la lève, par deux opérateurs")

# l. 69 : renvoi à la définition du geste grave (S176)
t = f.l(69)
t = sub(t, "dix gestes graves par heure et par opérateur", "dix gestes graves (ci-dessus, « Session fermée après 15 minutes ») par heure et par opérateur")
t = addm(t, S('S176'))
f.rep(69, t, ['S176'], "", debut="- Sécurité de l'espace (décision de Claude du 13/12/2026)")

# l. 74 : journée ouvrée, jours fériés compris (S183)
t = f.l(74)
t = sub(t, "(du lundi au vendredi, de 7 h à 22 h, heure de Paris)", "(du lundi au vendredi, jours fériés compris, de 7 h à 22 h, heure de Paris)")
t = addm(t, S('S183'))
f.rep(74, t, ['S183'], "", debut="  - Un administrateur de l'éditeur annonce chaque maintenance")

# l. 94 : factures et avoirs de PILIQI lus par tout opérateur (S101)
t = f.l(94)
t = t + " Les factures et avoirs de PILIQI sont des pièces de l'éditeur ; ils se lisent dans « Factures de PILIQI », par tout opérateur, avec leurs lignes, leurs montants et le nombre de factures au-delà qu'ils facturent ; c'est la seule donnée de l'activité d'une société que l'éditeur lit hors d'une ouverture " + S('S101') + "."
f.rep(94, t, ['S101'], "", debut="- De l'abonnement d'une société, la fiche montre")

f.build()
