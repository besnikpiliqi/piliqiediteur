"""Correction du tour 2 de la proposition du lot 2 de W30.

Usage : python3 -I corriger_tour2.py
  Lit avant-correction-tour2/proposition.json (copie d'avant, jamais changée) et écrit proposition.json.
  Chaque remplacement est exact et unique ; la raison de chaque entrée changée dit « Tour 2 (T2-n) : … », T2-1 à T2-8
  étant les huit défauts de la relecture du tour 2, dans l'ordre de sa liste (V1 à V8 de verification-tour1.md).
  Aucune entrée n'est ajoutée : la proposition garde ses 87 entrées.
  Ne relance jamais fusionner.py ni corriger_tour1.py : ils repartiraient d'une copie plus ancienne.
"""

import json
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
DOSSIER = os.path.dirname(ICI)
sys.path.insert(0, ICI)
from corr_base import trouver, remplacer, raison, ligne_contenu, inserer_apres  # noqa: E402

SOURCE = os.path.join(DOSSIER, 'avant-correction-tour2', 'proposition.json')
SORTIE = os.path.join(DOSSIER, 'proposition.json')

R = '.claude/rules/'


def main():
    entrees = json.load(open(SOURCE, encoding='utf-8'))
    n_avant = len(entrees)

    # ================================================================== tables-de-la-base-suite.md (nouveau)
    ts = trouver(entrees, R + 'tables-de-la-base-suite.md', 'nouveau')

    # T2-2 : renvoi de la garde vers l'ordre des verrous
    remplacer(ts, "aucune ligne rendue vaut refus, et la fin du lien verrouille cette ligne en écriture ;",
              "aucune ligne rendue vaut refus, et la fin du lien verrouille cette ligne en écriture, dans l'ordre des "
              "verrous (ci-dessous, « Verrous d'un dossier ») ;")

    # T2-2 : ordre et contexte des verrous du lien et du dossier
    inserer_apres(ts, '- Dossiers du cabinet :', [
        "- Verrous d'un dossier : un geste qui verrouille plusieurs lignes parmi la société cliente, la société du "
        "cabinet, le lien et le dossier les verrouille dans cet ordre, plusieurs dossiers par `id` croissant ; un geste qui fait naître ou émet une facture appelle donc `verrouiller_lien_actif` avant "
        "de verrouiller le dossier ; le dossier, table de niveau Cabinet (voir « Tables de la base », « Niveaux »), se "
        "verrouille et s'écrit par la politique de la société du cabinet, que porte le contexte de chacun de ses "
        "établissements (voir « Tables de la base », « une ligne de sa propre portée »), pour tout compte qui y fait le "
        "geste, rôle dans le dossier ou non, son établissement de facturation ne limitant ni sa lecture ni son verrou ; "
        "la fin d'un lien décidée du côté du client le verrouille depuis le contexte du cabinet (voir "
        "`isolation-cabinets.md`, « depuis le contexte du cabinet ») ; aucune ligne rendue au verrou d'un dossier vaut "
        "refus (décision de Claude)."])

    # T2-1, T2-2, T2-4 : montant à régler, ses gestes, son contrôle de nuit et son « À faire »
    ligne_contenu(ts, '- Lectures de la fin du lien, chacune sur son index',
        "- Lectures de la fin du lien, chacune sur son index : un index partiel (etablissement_id, client_id) des seuls "
        "acomptes dont le reste non imputé dépasse la part gardée notée, nulle tant que rien n'est noté ; sur le "
        "dossier, la colonne du montant à régler depuis la fin du lien, en centimes, positive ou nulle par une "
        "contrainte nommée : pour un dossier au lien terminé, le reste non imputé des acomptes hors la part gardée "
        "notée, part rendue comprise jusqu'à son avoir d'acompte, le reste dû des factures d'acompte impayées et les "
        "crédits de ses fiches ; pour un dossier lié, ses seules parts rendues notées qui attendent leur avoir "
        "d'acompte ; chacun compté dans les seuls établissements du cabinet qui ne sont pas fermés, temporairement, "
        "pour cessation ou pour cession, la suspension seule d'un établissement ne l'en retirant pas ; la colonne "
        "change par incrément dans la transaction de chaque geste qui la change (fin du lien, note de la répartition, "
        "avoir, imputation, remboursement noté, fermeture d'un établissement du cabinet, qui en retire ce qui y reste, "
        "et sa réouverture, qui l'y remet, relu dans ses documents) ; la reliaison la ramène aux parts rendues notées "
        "qui attendent leur avoir d'acompte, lues fiche par fiche sur l'index partiel ci-dessus ; la levée de la "
        "suspension de la société du cabinet et sa réactivation la recalculent depuis ces documents, dans leur "
        "transaction, depuis le contexte du cabinet ; la fin d'un lien par le départ ou la révocation du cabinet la met "
        "à zéro, et la tâche qui applique ce départ ou cette révocation met à zéro celle de chacun de ses autres "
        "dossiers, un dossier par transaction ; chacun de ces gestes verrouille en écriture la ligne de chaque dossier "
        "qu'il touche, lié ou au lien terminé, la fermeture et la réouverture celle de chaque dossier qui a une fiche "
        "dans l'établissement, puis relit l'état de l'établissement et du dossier avant de changer la colonne "
        "(ci-dessus, « Verrous d'un dossier ») ; contrôlée par la vérification d'intégrité de chaque nuit (voir "
        "« Vitesse et tables de totaux », « La vérification d'intégrité de chaque nuit »), qui ne la lit pas tant que "
        "la société du cabinet est en lecture seule, et sinon la compare, pour chaque dossier, à ces documents ; un "
        "index partiel (societe_id) de ses seules lignes non nulles, que lit, hors le temps où la société du cabinet "
        "est en lecture seule, l'« À faire » « [Client] : [montant] de provision ou de crédit reste à régler depuis la "
        "fin du lien. » ; ce qui reste dans un établissement fermé n'est jamais noté réglé et revient à sa "
        "réouverture ; les crédits de chaque fiche, lus dans `totaux_avoirs_ouverts` (décision de Claude, option "
        "recommandée).")

    # T2-1, T2-2, T2-4 : tests
    remplacer(ts, "« Effacer maintenant » d'un cabinet parti, que le déclencheur du dossier au lien terminé laisse "
                  "passer ;",
              "« Effacer maintenant » d'un cabinet parti, que le déclencheur du dossier au lien terminé laisse "
              "passer ; le verrou d'un dossier par un compte sans rôle dans le dossier, depuis un ancien établissement "
              "de facturation compris, permis, et sans la politique de la société du cabinet, qui ne rend aucune ligne "
              "et refuse ; la vérification de la nuit sans écart après la suspension de la société du cabinet puis sa "
              "levée, le départ ou la révocation avec un dossier au lien déjà terminé, la fermeture puis la "
              "réouverture d'un établissement, sa fermeture pendant sa suspension par l'éditeur puis sa réouverture "
              "après la levée, et la réactivation d'un cabinet parti ; la reliaison avec une part rendue notée, "
              "comptée jusqu'à son avoir d'acompte ;")

    raison(ts, "Tour 2 : (T2-1) le contrôle de nuit du montant à régler suit l'état du cabinet et des établissements : il "
               "ne lit pas la colonne tant que la société du cabinet est en lecture seule, l'« À faire » non plus ; un "
               "seul prédicat dit ce qui compte, les établissements qui ne sont pas fermés (`societe-et-etablissements.md` "
               "l. 107 : l'établissement cédé est fermé pour cession), la suspension seule d'un établissement ne "
               "retirant rien, ce qui évite de soustraire deux fois un établissement suspendu puis fermé "
               "(`administration-de-l-editeur.md` l. 57-58) ; la réouverture remet, depuis les seuls documents de cet "
               "établissement, ce que la fermeture a retiré, celui qui rouvre pouvant ne pas lire les autres "
               "établissements du cabinet ; la levée de la suspension et la réactivation recalculent tout depuis le "
               "contexte du cabinet ; le départ et la révocation mettent à zéro tous les dossiers, lien fini plus tôt "
               "compris, un dossier par transaction ; la radiation n'y entre pas, la société du cabinet n'étant pas en "
               "lecture seule ; rien n'est jamais noté réglé dans un établissement fermé, la fermeture pouvant n'être "
               "que temporaire (`societe-et-etablissements.md` l. 22 et 26) ; `vitesse-et-tables-de-totaux.md` l. 19 "
               "renvoie ici et ne change pas. (T2-2) ordre des verrous de tout geste qui en prend plusieurs (société "
               "cliente, société du cabinet, lien, dossier, plusieurs dossiers par `id` croissant), "
               "`verrouiller_lien_actif` appelée avant le verrou du dossier, ce qui ôte l'interblocage entre la fin du "
               "lien et une facture qui impute une provision ; contexte : la politique de la société du cabinet, le "
               "dossier étant une table de niveau Cabinet, lisible et verrouillable dans le contexte de chacun de ses "
               "établissements (`tables-de-la-base.md` l. 34, 39, 120-121, 125 et 166), son établissement de facturation "
               "ne limitant rien, et la fin décidée du côté du client le verrouille depuis le contexte du cabinet, que "
               "`isolation-cabinets.md` l. 77 nomme déjà : aucune fonction nouvelle ; aucune ligne rendue vaut refus, "
               "comme pour le lien (T1-11). (T2-4) le montant d'un dossier lié garde ses seules parts rendues notées "
               "qui attendent leur avoir d'acompte, lues à la reliaison sur l'index partiel des acomptes, fiche par "
               "fiche : l'« À faire » de la part rendue dure ainsi jusqu'à son avoir d'acompte et se lit toujours sur "
               "l'index (societe_id) du dossier, sans lire toutes les provisions des clients liés ni compter deux "
               "fois une part rendue (voir `reponses-tour2.md`). Tests de chacun de ces cas.")

    # ================================================================== cabinets-suite.md (nouveau)
    cs = trouver(entrees, R + 'cabinets-suite.md', 'nouveau')

    # T2-1 : établissement fermé, jamais réglé pour toujours
    remplacer(cs, "quand cet établissement est fermé, ce qui y reste se règle hors de PILIQI et sort de l'« À faire », "
                  "comme au départ du cabinet (voir « Production comptable du cabinet »)",
              "tant que cet établissement est fermé, ce qui y reste sort de l'« À faire », sans jamais être noté "
              "réglé, et y revient à sa réouverture (voir « Production comptable du cabinet »)")

    # T2-7 : caducité à la création de la société
    remplacer(cs, "devient caduque à la validation de la société, « Close » pour le cabinet,",
              "devient caduque à la création de la société qui prend ce SIREN, dans sa transaction, avant sa "
              "validation, « Close » pour le cabinet,")

    # T2-2, T2-3, T2-1 : verrous du départ
    remplacer(cs, "celle de la société du cabinet, et relit qu'il est actif ;",
              "celle de la société du cabinet, et relit qu'il est actif et la date de son départ s'il est confirmé ;")
    remplacer(cs, "puis met fin à chaque lien dans sa propre transaction, qui verrouille la société cliente, puis le "
                  "lien, comme toute fin d'un lien (décision de Claude, option recommandée).",
              "puis met fin à chaque lien dans sa propre transaction, qui verrouille la société cliente, puis le "
              "lien, puis le dossier, comme toute fin d'un lien, et met à zéro le montant à régler de chacun de ses "
              "autres dossiers, un dossier par transaction (voir « Tables de la base, suite », « Verrous d'un "
              "dossier ») (décision de Claude, option recommandée).")

    # T2-1 : départ, lecture seule tant qu'elle dure
    remplacer(cs, "au jour où le départ prend effet, sa société passe en lecture seule et ce qui reste se règle hors "
                  "de PILIQI, sans note de répartition ni « À faire »",
              "au jour où le départ prend effet, sa société passe en lecture seule et, tant qu'elle l'est, ce qui "
              "reste se règle hors de PILIQI, sans note de répartition ni « À faire »")

    # T2-3 : client lié après la confirmation du départ
    remplacer(cs, "« Votre cabinet [dénomination] ne quitte plus PILIQI : votre lien continue. » ;",
              "« Votre cabinet [dénomination] ne quitte plus PILIQI : votre lien continue. » ; le propriétaire de "
              "tout client lié après la confirmation lit le premier de ces avis à la naissance du lien, et, jusqu'au "
              "jour d'effet, la page de l'invitation, la page de rattachement et la fenêtre où une société ajoute "
              "« Votre comptable » disent « [Cabinet] quitte PILIQI le JJ/MM/AAAA : un lien avec lui prendrait fin ce "
              "jour-là. », et la fenêtre où le cabinet accepte une demande « Votre cabinet quitte PILIQI le "
              "JJ/MM/AAAA : ce lien prendrait fin ce jour-là. », la confirmation ne fermant aucune invitation ni "
              "demande ;")

    # T2-1 : réactivation
    remplacer(cs, "et un cabinet réactivé ne retrouve aucun lien (RGPD, art. 28, § 3, g)",
              "et un cabinet réactivé ne retrouve aucun lien (RGPD, art. 28, § 3, g), le montant à régler de ses "
              "dossiers se recalculant à la réactivation (voir « Tables de la base, suite »)")

    # Tests
    remplacer(cs, "et fermé pour ce qui reste dans un établissement du cabinet qui se ferme ;",
              "sans ce qui reste dans un établissement du cabinet fermé, qui y revient à sa réouverture ;")
    remplacer(cs, "rendue caduque et montrée « Close » sans la raison,",
              "rendue caduque dès la création de la société, avant sa validation, et montrée « Close » sans la "
              "raison,")
    remplacer(cs, "chaque invitation et demande « Close » ;",
              "chaque invitation et demande « Close » ; un client lié après la confirmation, par chaque chemin, "
              "prévenu à la naissance du lien, la date du départ sur la page de l'invitation, la page de "
              "rattachement, la fenêtre où une société ajoute « Votre comptable » et celle où le cabinet accepte une "
              "demande, aucune invitation ni demande "
              "fermée à la confirmation ; le montant à régler de chaque dossier mis à zéro au départ et à la "
              "révocation, lien fini plus tôt compris, et recalculé à la réactivation ;")
    remplacer(cs, "reliaison qui remet à zéro le montant à régler et ferme son « À faire »,",
              "reliaison qui ramène le montant à régler et son « À faire » à la seule part rendue déjà notée, "
              "jusqu'à son avoir d'acompte,")
    remplacer(cs, "ajout de « Votre comptable » sur une invitation « En attente »), deux « Depuis un dossier »",
              "ajout de « Votre comptable » sur une invitation « En attente »), confirmation du départ et acceptation "
              "d'une invitation, le client prévenu une seule fois, fin du lien et facture qui impute une provision, "
              "sans interblocage, fermeture d'un établissement et avoir sur une facture de cet établissement, deux "
              "« Depuis un dossier »")
    remplacer(cs, "de la répartition d'une provision, notée depuis sa facture ou son reçu d'acompte, et de « Quitter "
                  "PILIQI ».",
              "de la répartition d'une provision, notée depuis sa facture ou son reçu d'acompte, de « Quitter "
              "PILIQI », et la date d'un départ confirmé sur la page de l'invitation, la page de rattachement, la "
              "fenêtre où une société ajoute « Votre comptable » et celle où le cabinet accepte une demande.")

    remplacer(cs, "Fichier nouveau, suite de cabinets.md (39 969 caractères après le lot,",
              "Fichier nouveau, suite de cabinets.md (39 989 caractères après le lot,", cle='raison')
    raison(cs, "Tour 2 : (T2-1) « Restent permis » : ce qui reste dans un établissement fermé sort de l'« À faire » tant "
               "qu'il l'est et y revient à sa réouverture, jamais noté réglé, la fermeture pouvant être temporaire ; au "
               "départ, le reste se règle hors de PILIQI tant que la société est en lecture seule, et la réactivation "
               "recalcule le montant à régler ; (T2-2) la fin d'un lien du départ verrouille aussi le dossier, après "
               "le lien, et la tâche met à zéro les autres dossiers ; (T2-3) la naissance d'un lien relit, sous le "
               "verrou partagé de la société du cabinet, la date d'un départ confirmé : tout client lié après la "
               "confirmation reçoit son avis à la naissance du lien, par tout chemin (rattachement d'une déclaration "
               "et demande acceptée par le cabinet compris), et les trois pages où un client décide d'un lien, comme la "
               "fenêtre où le cabinet accepte une demande, disent la date ; la confirmation ne ferme aucune "
               "invitation ni demande, ce qui ne se déferait pas si le départ s'annulait ; "
               "(T2-7) l'invitation devient caduque à la création de la société qui prend le SIREN, dans sa "
               "transaction (`inscription-et-verification.md` l. 40 ; `isolation-cabinets.md` l. 65, « désormais "
               "inscrit »), et non plus à sa validation ; (T2-4) test de la reliaison ; tests et paires de "
               "concurrence de chacun. Le chiffre de `cabinets.md` après le lot passe à 39 989 avec T2-8.")

    # ================================================================== cabinets.md l. 31 (T2-8)
    cb31 = trouver(entrees, R + 'cabinets.md', 31)
    remplacer(cb31, "hors ses factures (voir plus bas).", "hors ses factures (voir plus bas, décision de Claude).")
    raison(cb31, "Tour 2 (T2-8) : « hors ses factures » est une décision de Claude ajoutée dans une ligne sans marque ; "
                 "elle porte maintenant sa marque, pour ne pas se lire comme venant de l'éditeur ; `cabinets.md` passe "
                 "à 39 989 caractères et ne prend plus rien.")

    # ================================================================== catalogue.md l. 75 (T2-6)
    ca75 = trouver(entrees, R + 'catalogue.md', 75)
    remplacer(ca75, "n'en change l'identité que par « Reprendre l'identité du dossier »",
              "n'en change l'identité que par « Reprendre l'identité du dossier » ou la recopie du SIREN corrigé de la "
              "société")
    raison(ca75, "Tour 2 (T2-6) : la recopie du SIREN corrigé de la société, que permettent `cabinets-suite.md` "
                 "(« Fiche d'un client lié ») et `tables-de-la-base-suite.md` (« Le SIREN d'un dossier lié »), change "
                 "aussi l'identité de la fiche.")

    # ================================================================== equipe-du-cabinet.md l. 61 (T2-4)
    eq61 = trouver(entrees, R + 'equipe-du-cabinet.md', 61)
    remplacer(eq61, "à la reliaison, le montant à régler depuis la fin du lien revient à zéro et son « À faire » se "
                    "ferme : la provision dont la répartition restait à noter s'impute sur une facture du nouveau lien "
                    "ou se constate par un avoir d'acompte, une part rendue déjà notée se constate par son avoir "
                    "d'acompte et une part gardée ne s'impute jamais",
              "à la reliaison, le montant à régler depuis la fin du lien revient à la seule part rendue déjà notée, "
              "qui reste dans l'« À faire » jusqu'à son avoir d'acompte, et l'« À faire » se ferme pour le reste : la "
              "provision dont la répartition restait à noter s'impute sur une facture du nouveau lien ou se constate "
              "par un avoir d'acompte, et une part gardée ne s'impute jamais")
    raison(eq61, "Tour 2 (T2-4) : une part rendue déjà notée, somme due au client, garde son rappel après la reliaison, "
                 "jusqu'à son avoir d'acompte (`tables-de-la-base-suite.md`, « Lectures de la fin du lien »).")

    # ================================================================== production-comptable-du-cabinet.md (fin)
    pr = trouver(entrees, R + 'production-comptable-du-cabinet.md', 'fin')
    remplacer(pr, "tant qu'une répartition reste à noter, une part rendue à constater,",
              "tant qu'une répartition reste à noter, une part rendue à constater, même après une reliaison,")
    remplacer(pr, "sa société passe au même instant en lecture seule : rien ne se note, aucune entrée de l'« À faire » "
                  "n'en naît et ce qui reste se règle hors de PILIQI",
              "sa société passe au même instant en lecture seule : tant qu'elle l'est, rien ne se note, aucune entrée "
              "de l'« À faire » ne se lit et ce qui reste se règle hors de PILIQI")
    remplacer(pr, "de même, ce qui reste dans un établissement du cabinet qui se ferme sort de l'« À faire » et se "
                  "règle hors de PILIQI.",
              "de même, tant qu'un établissement du cabinet est fermé, ce qui y reste sort de l'« À faire », sans "
              "jamais être noté réglé, et y revient à sa réouverture.")
    raison(pr, "Tour 2 : (T2-1) rien n'est réglé pour toujours dans un établissement fermé, sa fermeture pouvant être "
               "temporaire (`societe-et-etablissements.md` l. 22 et 26), ni dans une société du cabinet en lecture "
               "seule, que sa réactivation rouvre ; (T2-4) la part rendue notée reste dans l'« À faire » après une "
               "reliaison, jusqu'à son avoir d'acompte.")

    # ================================================================== isolation-cabinets.md
    ic39 = trouver(entrees, R + 'isolation-cabinets.md', 39)
    remplacer(ic39, "relu dans le cabinet sous verrou partagé dans la transaction de l'écriture,",
              "relu dans le cabinet sous verrou partagé dans la transaction de l'écriture, puis, pour qui fait un "
              "geste sur une fiche du dossier, même sans rôle dans le dossier, l'état et le montant à régler du "
              "dossier, sous son verrou, sans les lui montrer (voir « Tables de la base, suite », « Verrous d'un "
              "dossier »),")
    raison(ic39, "Tour 2 (T2-2) : le compte qui facture ou fait un autre geste sur une fiche, même sans rôle dans le "
                 "dossier, verrouille le dossier et n'en lit que l'état et le montant à régler, par la politique de la "
                 "société du cabinet.")

    ic77 = trouver(entrees, R + 'isolation-cabinets.md', 77)
    remplacer(ic77, "le dossier du cabinet qu'il relie (identifiant seulement), passé « au lien terminé » depuis le "
                    "contexte du cabinet",
              "le dossier du cabinet qu'il relie (identifiant seulement), verrouillé après le lien, passé « au lien "
              "terminé » et son montant à régler tenu depuis le contexte du cabinet, sans rien en rendre à la société")
    raison(ic77, "Tour 2 (T2-2) : la fin décidée du côté du client verrouille le dossier après le lien et tient son "
                 "montant à régler depuis le contexte du cabinet, dans l'ordre de `tables-de-la-base-suite.md` "
                 "(« Verrous d'un dossier »), sans rien en rendre à la société.")

    ic81 = trouver(entrees, R + 'isolation-cabinets.md', 81)
    remplacer(ic81, "de même dès la confirmation du départ et à son annulation, depuis le contexte de sa société "
                    "(départ et client prévenu",
              "de même dès la confirmation du départ et à son annulation, depuis le contexte de sa société ; entre la "
              "confirmation et l'effet du départ, sa date, pour la page de l'invitation, la page de rattachement et "
              "la fenêtre où une société ajoute « Votre comptable », et le propriétaire de chaque client lié pendant "
              "ce temps, pour le prévenir à la naissance du lien (départ et client prévenu")
    raison(ic81, "Tour 2 (T2-3) : la date d'un départ confirmé se lit pour les pages où un lien se décide et pour "
                 "prévenir le client lié après la confirmation (`cabinets-suite.md`, « Départ d'un cabinet »).")

    # ================================================================== nouveau-piliqi.md (fin) (T2-3)
    np = trouver(entrees, R + 'nouveau-piliqi.md', 'fin')
    remplacer(np, "l'avis du départ dans l'« À faire » de chaque client, à la confirmation, à l'annulation et au jour "
                  "d'effet,",
              "l'avis du départ dans l'« À faire » de chaque client, à la confirmation, à l'annulation, au jour "
              "d'effet et à la naissance d'un lien après la confirmation, la date du départ sur la page de "
              "l'invitation, la page de rattachement, la fenêtre où une société ajoute « Votre comptable » et celle "
              "où le cabinet accepte une demande,")
    raison(np, "Tour 2 (T2-3) : l'avis au client lié après la confirmation du départ et la date du départ sur les "
               "pages où un lien se décide attendent aussi leur image.")

    # ================================================================== CLAUDE.md, ligne du tableau de la suite des tables
    cl38 = trouver(entrees, 'CLAUDE.md', 38)
    remplacer(cl38, "répartition d'une provision à la fin du lien, lectures de la fin du lien",
              "répartition d'une provision à la fin du lien, verrous d'un dossier, lectures de la fin du lien")
    raison(cl38, "Tour 2 (T2-2) : la suite nomme aussi les verrous d'un dossier.")

    if len(entrees) != n_avant:
        sys.exit('le nombre d\'entrées a changé')
    with open(SORTIE, 'w', encoding='utf-8') as f:
        json.dump(entrees, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print(f'{SORTIE} : {len(entrees)} entrées')


if __name__ == '__main__':
    main()
