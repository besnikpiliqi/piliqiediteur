"""Correction du tour 1 de la proposition du lot 2 de W30.

Usage : python3 -I corriger_tour1.py
  Lit avant-correction-tour1/proposition.json (copie d'avant, jamais changée) et écrit proposition.json.
  Chaque remplacement est exact et unique ; la raison de chaque entrée changée dit « Tour 1 : … » et le défaut suivi
  (numéros de la liste du tour 1, T1-1 à T1-31, dans l'ordre où la relecture les donne).
  Ne relance jamais fusionner.py : il repartirait de G1 et G2, sans ces corrections.
"""

import json
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
DOSSIER = os.path.dirname(ICI)
sys.path.insert(0, ICI)
from corr_base import trouver, remplacer, raison, question, ligne_contenu, inserer_apres  # noqa: E402

SOURCE = os.path.join(DOSSIER, 'avant-correction-tour1', 'proposition.json')
SORTIE = os.path.join(DOSSIER, 'proposition.json')
DEPOT = '/tmp/claude-0/s/776445562285/scratchpad/regles-w30'

R = '.claude/rules/'


def ligne_depot(rel, n):
    lignes = open(os.path.join(DEPOT, rel), encoding='utf-8').read().split('\n')
    return lignes[n - 1]


def nouvelle_entree(entrees, rel, n, ancien, nouveau, texte_raison, questions=None, apres_cle=None):
    avant = ligne_depot(rel, n)
    if avant.count(ancien) != 1:
        sys.exit(f'{rel}:{n} : « {ancien[:80]} » trouvé {avant.count(ancien)} fois dans la ligne du dépôt')
    e = {'fichier': rel, 'ligne': n, 'avant': avant, 'apres': avant.replace(ancien, nouveau),
         'raison': texte_raison, 'questions': list(questions or [])}
    # rangée juste après la dernière entrée du même fichier, sinon à la fin
    pos = max([i for i, x in enumerate(entrees) if x['fichier'] == rel], default=len(entrees) - 1)
    entrees.insert(pos + 1, e)
    return e


def main():
    entrees = json.load(open(SOURCE, encoding='utf-8'))

    # ------------------------------------------------------------------ cabinets.md
    cb31 = trouver(entrees, R + 'cabinets.md', 31)
    remplacer(cb31, 'retirer ses invitations et demandes de lien encore ouvertes. Suspendu',
              'retirer ses invitations et demandes de lien encore ouvertes, hors ses factures (voir plus bas). Suspendu')
    raison(cb31, "Tour 1 (T1-1, bloquant) : la ligne, règle sans marque, ne laissait au cabinet qui n'est pas vérifié à "
                 "l'Ordre et actif que la fin de ses liens et le retrait de ses invitations ; la l. 35 et « Restent permis » "
                 "de `cabinets-suite.md` lui permettent les gestes sur ses factures une fois le lien fini (avoir, paiement "
                 "noté, répartition d'une provision, avoir d'acompte, crédit imputé ou remboursé) ; sans « hors ses "
                 "factures », la règle sans marque primait et l'« À faire » de la provision ou du crédit d'un cabinet radié "
                 "ne se fermait jamais. Le renvoi « voir plus bas » mène à la l. 35, qui porte la marque de Claude.")

    cb34 = trouver(entrees, R + 'cabinets.md', 34)
    remplacer(cb34, "; son départ met fin à tous ses liens (voir `cabinets-suite.md`) (décision de Claude, option recommandée).",
              "; son départ : voir `cabinets-suite.md` (départ : décision de Claude, option recommandée).")
    raison(cb34, "Tour 1 (T1-3) : la marque est bornée au départ (« départ : décision de Claude, option recommandée »), pour "
                 "que la révocation, la radiation et la suspension restent lues comme règles de l'éditeur et qu'une réponse "
                 "à E4 ne fasse récrire que le départ ; l'option a d'E4, qui remplace la part « résiliation » d'une règle "
                 "de l'éditeur, est écrite parce que la tâche le commande et qu'E4 le pose à l'éditeur ; la forme courte "
                 "renvoie à `cabinets-suite.md`, « Départ d'un cabinet », et rend 16 caractères à `cabinets.md` pour la "
                 "l. 31.")

    cb35 = trouver(entrees, R + 'cabinets.md', 35)
    raison(cb35, "Tour 1 (T1-1) : la l. 31 dit maintenant « hors ses factures (voir plus bas) », qui mène ici : les deux "
                 "lignes s'accordent.")

    # ------------------------------------------------------------------ cabinets-suite.md
    cs = trouver(entrees, R + 'cabinets-suite.md', 'nouveau')

    ligne_contenu(cs, '- Garde « client lié »',
        "- Garde « client lié » : dans un établissement d'un cabinet, toute nouvelle fiche client exige un dossier dont "
        "le lien n'a pas pris fin, et toute facture, quel que soit son chemin (« Honoraires à facturer », facture tapée, "
        "facture ou reçu d'acompte de la provision), à sa naissance comme à son émission, une fiche reliée à un tel "
        "dossier ; la fiche naît seulement par « Depuis un dossier », sans saisie à la main ni import ; à la fin du lien, "
        "un brouillon de facture du dossier ne s'émet plus et se supprime seulement (décision de Claude, option "
        "recommandée).")
    inserer_apres(cs, '- Garde « client lié »', [
        "- Fiche d'un client lié : sa dénomination, son SIREN et son adresse ne se saisissent jamais, ni à sa naissance, "
        "ni par « Clients : modifier » ; seuls « Reprendre l'identité du dossier » et la recopie du SIREN corrigé d'une "
        "société (voir « Tables de la base, suite ») les changent ; sa référence à son dossier ne change jamais "
        "(décision de Claude, option recommandée)."])
    ligne_contenu(cs, '- Le serveur relit la garde',
        "- Le serveur relit la garde dans la transaction de l'écriture, la ligne du lien verrouillée en partage, par la "
        "seule lecture que permet `isolation-cabinets.md`, et la base la garantit (voir « Tables de la base, suite ») ; "
        "il exige aussi, pour toute fiche et toute facture, un cabinet actif et vérifié (voir `cabinets.md`, « Un "
        "cabinet validé ») ; la garde ne lit que les dossiers et les liens du cabinet, jamais une société inscrite "
        "(décision de Claude, option recommandée).")
    ligne_contenu(cs, '- Le refus de la garde',
        "- Le refus de la garde dit toujours « Seul un client lié à votre cabinet a une fiche et des factures ici. », "
        "quel que soit le motif qui tient au client (pas de dossier, lien fini, SIREN inscrit ou non, SIREN d'un "
        "cabinet), sans nommer la société ni son état ; au cabinet qui n'est pas actif ou pas vérifié, le refus dit "
        "son propre état (décision de Claude, option recommandée).")
    ligne_contenu(cs, '- Restent permis',
        "- Restent permis, même le lien fini, y compris au cabinet radié de l'Ordre ou qui n'est plus vérifié, tant que "
        "sa société et l'établissement de la facture ne sont pas en lecture seule : sur une facture déjà émise, l'avoir, "
        "le paiement noté, le lien de paiement et la relance ; sur une provision non imputée, la note de sa répartition "
        "et l'avoir d'acompte de la part rendue ; sur un crédit, son imputation et son remboursement noté ; quand cet "
        "établissement est fermé, ce qui y reste se règle hors de PILIQI et sort de l'« À faire », comme au départ du "
        "cabinet (voir « Production comptable du cabinet ») (décision de Claude, option recommandée).")
    ligne_contenu(cs, "- Une invitation ouverte d'un SIREN qui s'inscrit",
        "- Une invitation ouverte d'un SIREN qui s'inscrit lui-même avant de l'accepter devient caduque à la validation "
        "de la société, « Close » pour le cabinet, sans la raison (voir `isolation-cabinets.md`, « pour les rendre "
        "caduques ») ; le cabinet n'apprend l'inscription qu'en invitant de nouveau ce SIREN par « Inviter un client », "
        "l'invitation devenant alors une demande de rattachement (voir « Équipe et dossiers du cabinet ») (décision de "
        "Claude, option recommandée, QW30-11).")
    ligne_contenu(cs, "- Au-dessus du bouton de la page de l'invitation",
        "- Au-dessus du bouton de la page de l'invitation, un texte informe le client : « [Cabinet] utilise PILIQI "
        "gratuitement, hors une commission de [prix] HT sur chacun de ses propres paiements en ligne, et ne reçoit rien "
        "de l'éditeur pour vous inviter. Votre abonnement permet à [Cabinet] de suivre votre dossier dans PILIQI sans "
        "frais pour lui. Vous payez votre abonnement, dont « Votre comptable » ([prix] HT par mois). Vous pouvez "
        "refuser. Si vous retirez « Votre comptable » ou changez de cabinet, vous gardez votre compte et vos données. » ; "
        "chaque prix est lu au moment de l'affichage, jamais écrit dans le code (voir « Commission du paiement en "
        "ligne », « Annonce ») (décision de Claude, option recommandée).")
    ligne_contenu(cs, '- Le refus de la mission, noté dans le dossier',
        "- Le refus de la mission, noté dans le dossier par le propriétaire ou le signataire du cabinet, met fin au "
        "lien : le dossier passe « au lien terminé » et les cinq ans de la vigilance partent de la date du refus ; la "
        "société n'en lit que la fin du lien, comme une fin décidée du côté du cabinet, jamais son motif, ni à son "
        "journal d'audit, ni dans un message, ni dans son « À faire » (décision de Claude, option recommandée).")
    inserer_apres(cs, '- Un cabinet quitte PILIQI par « Quitter PILIQI »', [
        "- Verrous du départ : la naissance d'un lien, par tout chemin, verrouille en partage, après la ligne de la "
        "société cliente (voir `cabinets.md`), celle de la société du cabinet, et relit qu'il est actif ; « Quitter "
        "PILIQI », son annulation et la tâche qui applique le départ la verrouillent en écriture ; cette tâche passe la "
        "société du cabinet « Résiliée » et rend « Close » ses invitations et demandes ouvertes, puis met fin à chaque "
        "lien dans sa propre transaction, qui verrouille la société cliente, puis le lien, comme toute fin d'un lien "
        "(décision de Claude, option recommandée)."])
    ligne_contenu(cs, '- Avant la confirmation, et dans l\'e-mail qui la confirme',
        "- Avant la confirmation, et dans l'e-mail qui la confirme, PILIQI liste sans bloquer le départ les provisions "
        "non imputées, les crédits de clients, les factures encore dues et les invitations et demandes ouvertes, chacun "
        "lu sur son index (voir « Tables de la base, suite »), et dit que le paiement d'une facture encore due après la "
        "date d'effet ne se note plus dans PILIQI : le cabinet le note et en déclare l'encaissement hors de PILIQI "
        "(voir « Facture électronique (SUPER PDP) », « Encaissement des services », règle que relit le lot qui code "
        "le départ) (décision de Claude, option recommandée, QW30-7).")
    ligne_contenu(cs, "- L'export complet porte la vigilance",
        "- L'export complet porte la vigilance de chaque dossier, avec ses dates, que le cabinet garde lui-même cinq "
        "ans après la fin de la relation ou le refus de la mission (CMF, L. 561-12) ; au départ comme à la révocation du "
        "cabinet, qui met sa société en lecture seule, la date où le lien prend fin tient lieu, pour l'effacement de la "
        "vigilance que garde PILIQI, de la fin de la relation que personne n'a notée, et s'écrit sur la relation de ce "
        "lien (voir « Équipe et dossiers du cabinet ») (décision de Claude, option recommandée, QW30-8).")
    ligne_contenu(cs, '- Au jour où le départ prend effet',
        "- Dès la confirmation du départ, le propriétaire de chaque client lié lit dans son « À faire » et par e-mail "
        "« Votre cabinet [dénomination] quitte PILIQI le JJ/MM/AAAA : votre lien avec lui prendra fin ce jour-là. », "
        "et, si le départ s'annule, « Votre cabinet [dénomination] ne quitte plus PILIQI : votre lien continue. » ; au "
        "jour où le départ prend effet, chaque lien finit avec les effets d'une fin décidée du côté du cabinet "
        "(ci-dessus, « Verrous du départ »), chaque invitation et demande ouverte passe « Close », et le propriétaire de "
        "chaque client lit dans son « À faire » et par e-mail « Votre cabinet [dénomination] a quitté PILIQI : votre "
        "lien avec lui a pris fin le JJ/MM/AAAA. Vous gardez vos pièces, la comptabilité de votre société, les "
        "livrables et FEC déjà remis et les CA3 déposées pour vous ; votre cabinet vous transmet hors de PILIQI ce "
        "qu'il ne vous a pas encore remis. » (décret n° 2012-432, art. 156) (décision de Claude, option recommandée).")
    ligne_contenu(cs, '- Après son effet, la société du cabinet',
        "- Après son effet, la société du cabinet est « Résiliée », en lecture seule comme toute société résiliée ; "
        "« Effacer maintenant » ne s'ouvre qu'une fois toutes les copies de fin de lien remises (voir « Données "
        "personnelles », « Départ »), et un cabinet réactivé ne retrouve aucun lien (RGPD, art. 28, § 3, g) (décision "
        "de Claude, option recommandée).")

    ligne_contenu(cs, '- Chaque règle de ce fichier a ses tests ciblés',
        "- Chaque règle de ce fichier, et celles de la fin du lien et du dossier relié dans « Équipe et dossiers du "
        "cabinet » et « Production comptable du cabinet », a ses tests ciblés (décision de Claude, option recommandée) :")
    ligne_contenu(cs, "  - chaque cause de la fin d'un lien et son message",
        "  - chaque cause de la fin d'un lien et son message, la résolution pour impayé, la fin de l'abonnement par "
        "l'éditeur et le refus de la mission compris, dont le motif n'est jamais montré à la société (journal d'audit, "
        "message, « À faire ») ;")
    ligne_contenu(cs, '  - la garde « client lié »',
        "  - la garde « client lié » : fiche et facture permises pour un client lié, suspendu compris, et refusées sans "
        "dossier, lien fini, SIREN inscrit, non inscrit ou d'un cabinet, toujours avec le même message ; émission "
        "refusée après la fin du lien d'un brouillon fait pendant le lien, qui se supprime seulement ; facture refusée au "
        "cabinet dont le SIREN est corrigé, son lien encore actif, et au cabinet qui n'est pas actif ; « Nouveau "
        "client » d'un établissement du cabinet sans saisie à la main ni import ; une fiche et une facture tapée d'un "
        "dossier lié sans lettre signée, « Honoraires à facturer » et la provision refusés sans elle ;")
    inserer_apres(cs, '  - la garde « client lié »', [
        "  - la fiche d'un client lié : dénomination, SIREN, adresse et référence au dossier jamais changés à la main, "
        "même par une requête forgée, « Reprendre l'identité du dossier » permis, le SIREN corrigé d'une société recopié "
        "dans le dossier et ses fiches ;"])
    ligne_contenu(cs, "  - la répartition d'une provision non imputée",
        "  - la répartition d'une provision non imputée : part rendue et part gardée dont la somme égale le reste, refus "
        "d'une somme différente d'un centime de part et d'autre, d'une part négative et d'une seconde note ; avoir "
        "d'acompte de la part rendue, comptée dans le montant à régler jusqu'à cet avoir ; facture d'acompte impayée annulée par un avoir d'acompte, sans répartition, et "
        "acompte payé en partie dont seule la part encaissée se répartit, après l'avoir de son reste dû ; crédit imputé "
        "ou remboursé ; « À faire » fermé quand tout est noté et le crédit soldé, ouvert tant qu'il reste un centime, et "
        "fermé pour ce qui reste dans un établissement du cabinet qui se ferme ;")
    ligne_contenu(cs, "  - l'invitation d'un SIREN qui s'inscrit",
        "  - l'invitation d'un SIREN qui s'inscrit avant de l'accepter, rendue caduque et montrée « Close » sans la "
        "raison, puis l'invitation nouvelle de ce SIREN devenue demande de rattachement, et la page de l'invitation, "
        "chaque prix lu au moment de l'affichage ;")
    ligne_contenu(cs, '  - le départ : sa liste',
        "  - le départ : sa liste et son e-mail, avec l'encaissement à déclarer hors de PILIQI, son annulation avant la "
        "date d'effet, chaque client prévenu à la confirmation, à l'annulation et au jour d'effet, chaque lien fini dans "
        "sa propre transaction, chaque invitation et demande « Close » ; le départ ou la révocation du cabinet avec une "
        "provision non imputée, sans note ni « À faire », la liste du départ la montrant avant ; après le départ ou la "
        "révocation, la vigilance d'une relation sans fin notée gardée la veille des cinq ans comptés depuis la fin du "
        "lien et effacée le jour même, celle d'une relation dont la fin est notée comptée depuis cette date ; « Effacer "
        "maintenant » d'un cabinet parti, que le déclencheur du dossier au lien terminé laisse passer ; après la "
        "radiation, la note de la répartition, l'avoir d'acompte et l'imputation ou le remboursement noté d'un crédit "
        "permis, l'« À faire » né puis fermé ;")
    inserer_apres(cs, '  - le départ : sa liste', [
        "  - le dossier : rattachement d'une déclaration quand le cabinet n'a aucun établissement ouvert, au dernier "
        "fermé ; reliaison qui remet à zéro le montant à régler et ferme son « À faire », la provision dont la "
        "répartition restait à noter imputée sur une facture du nouveau lien ou constatée par un avoir d'acompte, la "
        "part gardée jamais imputée ; vigilance rangée par relation : celle de la relation en cours gardée après "
        "l'échéance de l'ancienne, l'ancienne effacée à son terme, celle d'une relation sans fin notée suivant la "
        "nouvelle, l'ancienne relation, reprise, sortie de l'« À faire » et de son rappel ; « La relation continue hors de PILIQI » redemandée chaque année à la date du choix ;"])
    ligne_contenu(cs, '  - la concurrence (groupe `concurrence`)',
        "  - la concurrence (groupe `concurrence`) : fin du lien et émission d'un brouillon déjà fait, fin du lien et "
        "note de la répartition, fin du lien et imputation d'un crédit, fin du lien et avoir, reliaison et avoir, fin du lien et écriture "
        "de production du dossier, fin du lien et correction du SIREN de la société, départ et naissance d'un lien "
        "(acceptation d'une invitation ou d'une demande, rattachement d'une déclaration, ajout de « Votre comptable » "
        "sur une invitation « En attente »), deux « Depuis un dossier » du même dossier dans le même établissement, "
        "deux notes de la même répartition, en même temps ;")
    ligne_contenu(cs, '  - en navigateur (`tests/Browser`)',
        "  - en navigateur (`tests/Browser`), chaque geste de la fenêtre « Inviter un client », de la liste des "
        "invitations, de la page de l'invitation, de « Reprendre l'identité du dossier », des deux choix de l'« À "
        "faire » de la fin de la relation et de son rappel, de la note du refus de la mission, de la répartition d'une "
        "provision, notée depuis sa facture ou son reçu d'acompte, et de « Quitter PILIQI ».")

    remplacer(cs, "Fichier nouveau, suite de cabinets.md (39 836 caractères après le lot,",
              "Fichier nouveau, suite de cabinets.md (39 969 caractères après le lot,", cle='raison')
    remplacer(cs, "invitation d'un SIREN qui s'inscrit (K3, K4, N2, PO2 a, C19, C23)",
              "invitation d'un SIREN qui s'inscrit (K3, K4, N2, PO2 a, C23 ; C19 posée en QW30-11)", cle='raison')
    remplacer(cs, "DROIT-a et DROIT-d : décret n° 2012-432, art. 156 et 163, RGPD, art. 28, § 3, g)",
              "DROIT-a et DROIT-d : décret n° 2012-432, art. 156, RGPD, art. 28, § 3, g)", cle='raison')
    raison(cs, "Tour 1 : (T1-1) « Restent permis » s'accorde avec `cabinets.md` l. 31, qui dit maintenant « hors ses "
               "factures » ; (T1-2) la page de l'invitation retrouve la phrase « Votre abonnement permet à [Cabinet] de "
               "suivre votre dossier dans PILIQI sans frais pour lui » (C12, étude de déontologie § 4.3), sans prix ; (T1-5) "
               "les gestes permis le lien fini demandent aussi que l'établissement de la facture ne soit pas en lecture "
               "seule (`societe-et-etablissements.md` l. 18), et ce qui reste dans un établissement fermé se règle hors "
               "de PILIQI, l'« À faire » se fermant pour lui (C10, option a) ; (T1-7) la garde vise l'émission d'un "
               "brouillon, numéroté seulement à son émission (`documents-de-vente.md` l. 25), et un brouillon du dossier "
               "se supprime seulement à la fin du lien, sans entrée nouvelle dans la liste fermée des effacements ; (T1-8) "
               "l'identité de la fiche d'un client lié ne se saisit jamais et sa référence au dossier ne change pas, "
               "malgré « Clients : modifier » (`catalogue.md` l. 28) ; (T1-9) l'invitation d'un SIREN qui s'inscrit "
               "lui-même devient caduque, « Close » sans la raison, comme le disent déjà `isolation-cabinets.md` l. 65 "
               "et `cabinets.md` l. 46 : C19, option a de la critique, que `decisions-de-claude.md` retient, en ferait "
               "une demande de rattachement, contre `equipe-du-cabinet.md` l. 60 (décision de l'éditeur : seul l'envoi "
               "apprend au cabinet l'inscription) et `isolation-et-lectures.md` l. 83, sans écriture hors portée "
               "prévue ; une recommandation ne remplaçant jamais une décision de l'éditeur déjà écrite, la conversion "
               "devient l'option b de QW30-11 ; (T1-12) le serveur exige aussi un cabinet actif et vérifié "
               "(`cabinets.md` l. 33 et 35), et le refus qui tient au cabinet dit son propre état ; (T1-22) la société ne "
               "lit jamais le motif d'un refus de la mission (CMF, L. 561-18, à relire : W30-9) ; (T1-23) verrous du "
               "départ : la naissance d'un lien verrouille en partage la société du cabinet après la société cliente "
               "(`cabinets.md` l. 42 la verrouille « d'abord »), le départ la verrouille en écriture, puis finit chaque "
               "lien dans sa propre transaction, dans le même ordre que toute fin d'un lien, ce qui évite tout "
               "interblocage ; paires de concurrence et gestes en navigateur ajoutés ; (T1-25) chaque client est prévenu "
               "dès la confirmation, avec la date d'effet, à l'annulation et au jour d'effet (décret n° 2012-432, "
               "art. 156) ; (T1-26) « Effacer maintenant » ne s'appuie que sur le RGPD, art. 28, § 3, g, l'art. 163, "
               "dernier alinéa, visant la transmission du dossier au successeur ; (T1-29) la liste et l'e-mail du départ "
               "disent que l'encaissement d'une facture encore due après la date d'effet se déclare hors de PILIQI "
               "(`facture-electronique.md` l. 52 à 54) ; (T1-31) le message du départ ne promet plus que ce qui est remis "
               "et dit que le cabinet transmet le reste hors de PILIQI (QW30-12) ; (T1-10, T1-17, T1-18, T1-28) tests de la "
               "vigilance par relation, du rattachement sans établissement ouvert, de la reliaison et du rappel de "
               "chaque année. `cabinets.md` passe à 39 969 caractères (T1-1 et T1-3).")
    question(cs, 'QW30-11')
    question(cs, 'QW30-12')

    return entrees


if __name__ == '__main__':
    import corriger_tour1_suite  # noqa: E402
    entrees = main()
    corriger_tour1_suite.suite(entrees, nouvelle_entree)
    open(SORTIE, 'w', encoding='utf-8').write(json.dumps(entrees, ensure_ascii=False, indent=1) + '\n')
    print(f'{SORTIE} : {len(entrees)} entrées')
