"""Correction du tour 3 de la proposition du lot 2 de W30.

Usage : python3 -I corriger_tour3.py
  Lit avant-correction-tour3/proposition.json (copie d'avant, jamais changée) et écrit proposition.json.
  Chaque remplacement est exact et unique ; la raison de chaque entrée changée dit « Tour 3 (T3-n) : … », T3-1 à T3-7
  étant les sept défauts de la relecture du tour 3, dans l'ordre de sa liste (V2-1 à V2-7 de verification-tour2.md).
  Aucune entrée n'est ajoutée : la proposition garde ses 87 entrées.
  Ne relance jamais corriger_tour2.py ni un script plus ancien : ils repartiraient d'une copie plus ancienne.
"""

import json
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
DOSSIER = os.path.dirname(ICI)
sys.path.insert(0, ICI)
from corr_base import trouver, remplacer, raison  # noqa: E402

SOURCE = os.path.join(DOSSIER, 'avant-correction-tour3', 'proposition.json')
SORTIE = os.path.join(DOSSIER, 'proposition.json')

R = '.claude/rules/'

FICHE = "la fiche du cabinet choisi dans la page où une société désigne elle-même un cabinet"


def main():
    entrees = json.load(open(SOURCE, encoding='utf-8'))
    n_avant = len(entrees)

    # ================================================================== tables-de-la-base-suite.md (nouveau)
    ts = trouver(entrees, R + 'tables-de-la-base-suite.md', 'nouveau')

    # T3-5 et T3-7 : ordre du dossier et des documents ; envoi du cabinet lié
    remplacer(ts,
              "les verrouille dans cet ordre, plusieurs dossiers par `id` croissant ; un geste qui fait naître ou émet "
              "une facture appelle donc `verrouiller_lien_actif` avant de verrouiller le dossier ; le dossier, table de "
              "niveau Cabinet",
              "les verrouille dans cet ordre, plusieurs dossiers par `id` croissant, et le dossier avant toute ligne des "
              "documents (acompte, facture, crédit) que le geste verrouille et avant la série de numérotation de "
              "l'établissement ; un geste qui fait naître ou émet une facture appelle donc `verrouiller_lien_actif` avant "
              "de verrouiller le dossier ; un envoi du cabinet lié chez son client verrouille en partage, avant toute "
              "écriture, la ligne de la société cliente dans `societes`, comme une ligne d'une autre portée (voir "
              "« Tables de la base », « se verrouille par une fonction de la base faite pour cela »), puis relit sous "
              "verrou le cabinet actif, puis le lien actif, la ligne de la société dans `place_documents`, autre table, "
              "restant la dernière (voir « Place des documents déposés », « se verrouille en dernier ») ; le dossier, "
              "table de niveau Cabinet")

    # T3-2 : la fin du lien pose la colonne au lieu de l'y ajouter
    remplacer(ts,
              "la colonne change par incrément dans la transaction de chaque geste qui la change (fin du lien, note de "
              "la répartition, avoir, imputation, remboursement noté, fermeture d'un établissement du cabinet, qui en "
              "retire ce qui y reste, et sa réouverture, qui l'y remet, relu dans ses documents) ;",
              "la fin du lien, quelle qu'en soit la cause, départ et révocation du cabinet compris, la pose au montant "
              "d'un dossier au lien terminé, relu dans les documents de ses fiches, sans l'ajouter à ce qu'elle porte "
              "déjà ; les autres gestes la changent par incrément dans leur transaction (note de la répartition, avoir, "
              "imputation, remboursement noté, fermeture d'un établissement du cabinet, qui en retire ce qui y reste, et "
              "sa réouverture, qui l'y remet, relu dans ses documents) ;")

    # T3-1 : plus de mise à zéro au départ ni à la révocation
    remplacer(ts,
              "la fin d'un lien par le départ ou la révocation du cabinet la met à zéro, et la tâche qui applique ce "
              "départ ou cette révocation met à zéro celle de chacun de ses autres dossiers, un dossier par transaction ;",
              "la tâche qui applique le départ ou la révocation du cabinet ne touche qu'aux dossiers dont elle finit le "
              "lien, la colonne restant exacte, sans être lue ni comparée, tant que la société du cabinet est en lecture "
              "seule ;")

    # T3-2 : test de la seconde fin du lien
    remplacer(ts,
              "la reliaison avec une part rendue notée, comptée jusqu'à son avoir d'acompte ;",
              "la reliaison avec une part rendue notée, comptée jusqu'à son avoir d'acompte, puis une seconde fin du "
              "lien avant cet avoir, la part comptée une seule fois, sans écart à la nuit, et sortie à l'avoir "
              "d'acompte ;")

    raison(ts,
           "Tour 3 : (T3-1) la mise à zéro du montant à régler au départ et à la révocation du cabinet est retirée : la "
           "fin d'un lien qu'ils causent tient la colonne comme toute fin d'un lien, et la tâche ne touche plus aux "
           "autres dossiers ; cela annule la mise à zéro demandée au tour 1 (V1 de `verification-tour1.md`), qui n'a "
           "plus d'objet depuis T2-1, ni la nuit ni l'« À faire » ne lisant la colonne tant que la société du cabinet "
           "est en lecture seule ; la colonne y reste exacte, si bien que la fermeture d'un établissement, permise dans "
           "une société résiliée ou révoquée (`societe-et-etablissements.md` l. 21), en retire ce qui y reste sans "
           "passer sous zéro, et qu'une réactivation pendant la tâche du départ (`abonnements.md` l. 81) ne laisse "
           "aucun écart ; la levée et la réactivation la recalculent toujours. (T3-2) La fin du lien pose la colonne au "
           "montant relu dans les documents de ses fiches au lieu de l'y ajouter : une part rendue notée avant une "
           "reliaison, déjà dans la colonne du dossier lié, n'est comptée qu'une fois à une seconde fin du lien ; test. "
           "(T3-5) Le dossier se verrouille avant toute ligne des documents et avant la série de numérotation ; "
           "`documents-de-vente.md` l. 36 ne fixe que le verrou de la série, à l'émission. (T3-7) Contradiction avec le "
           "lot 1 réglée : un envoi du cabinet lié (`vitesse-et-tables-de-totaux.md` l. 97) relit sous verrou le lien "
           "actif avant d'écrire, alors que la fin d'un lien verrouille d'abord la ligne de la société cliente dans "
           "`societes` (`cabinets.md` l. 42) puis le lien ; une écriture de l'envoi dont la clé vise cette société y "
           "prend un verrou partagé, qui attend la fin du lien pendant que celle-ci attend le lien ; l'envoi verrouille "
           "donc d'abord en partage cette ligne ; la ligne que la fonction de la place verrouille en dernier est celle "
           "de la société dans `place_documents` (`place-des-documents.md` l. 16), autre table, qui garde sa place, et "
           "`vitesse-et-tables-de-totaux.md` ne change pas (voir `reponses-tour3.md`).")

    # ================================================================== cabinets-suite.md (nouveau)
    cs = trouver(entrees, R + 'cabinets-suite.md', 'nouveau')

    # T3-1 : la tâche du départ ne met plus à zéro les autres dossiers
    remplacer(cs,
              ", comme toute fin d'un lien, et met à zéro le montant à régler de chacun de ses autres dossiers, un "
              "dossier par transaction (voir « Tables de la base, suite », « Verrous d'un dossier »)",
              ", et tient son montant à régler, comme toute fin d'un lien, sans toucher aux autres dossiers (voir "
              "« Tables de la base, suite », « Verrous d'un dossier »)")

    # T3-6 : la date du départ sur la fiche du cabinet choisi
    remplacer(cs,
              "la page de l'invitation, la page de rattachement et la fenêtre où une société ajoute « Votre comptable » "
              "disent « [Cabinet] quitte PILIQI",
              "la page de l'invitation, la page de rattachement, la fenêtre où une société ajoute « Votre comptable » et, "
              "dans la page où une société désigne elle-même un cabinet vérifié, la fiche du cabinet choisi disent "
              "« [Cabinet] quitte PILIQI")

    # T3-3 : le message du jour d'effet ne promet aucune remise au nom du cabinet
    remplacer(cs,
              "les CA3 déposées pour vous ; votre cabinet vous transmet hors de PILIQI ce qu'il ne vous a pas encore "
              "remis. »",
              "les CA3 déposées pour vous ; ce qu'il ne vous a pas encore remis se règle avec lui hors de PILIQI. »")

    # T3-1 et T3-6 : tests du départ
    remplacer(cs,
              "la date du départ sur la page de l'invitation, la page de rattachement, la fenêtre où une société ajoute "
              "« Votre comptable » et celle où le cabinet accepte une demande, aucune invitation ni demande fermée à la "
              "confirmation ; le montant à régler de chaque dossier mis à zéro au départ et à la révocation, lien fini "
              "plus tôt compris, et recalculé à la réactivation ;",
              "la date du départ sur la page de l'invitation, la page de rattachement, la fenêtre où une société ajoute "
              "« Votre comptable », " + FICHE + " et la fenêtre où le cabinet accepte une demande, aucune invitation ni "
              "demande fermée à la confirmation ; le montant à régler de chaque dossier dont le départ ou la révocation "
              "finit le lien tenu comme à toute fin d'un lien, celui d'un dossier au lien fini plus tôt inchangé, et, "
              "pour un cabinet parti, recalculé à la réactivation sans écart à la nuit ; la fermeture d'un établissement "
              "d'un cabinet parti ou révoqué, une provision non imputée y restant, permise et sans erreur, puis, pour le "
              "cabinet parti, la réactivation sans écart ;")

    # T3-1, T3-5 et T3-7 : paires de concurrence
    remplacer(cs,
              "fin du lien et facture qui impute une provision, sans interblocage, fermeture d'un établissement",
              "fin du lien et facture qui impute une provision, note de la répartition et avoir d'acompte du même "
              "acompte, fin du lien et envoi d'un document du cabinet chez son client, l'envoi accepté ou refusé selon "
              "l'ordre, sans interblocage, réactivation d'un cabinet parti pendant la tâche du départ, sans écart à la "
              "nuit, fermeture d'un établissement")

    # T3-6 : geste en navigateur
    remplacer(cs,
              "et la date d'un départ confirmé sur la page de l'invitation, la page de rattachement, la fenêtre où une "
              "société ajoute « Votre comptable » et celle où le cabinet accepte une demande.",
              "et la date d'un départ confirmé sur la page de l'invitation, la page de rattachement, la fenêtre où une "
              "société ajoute « Votre comptable », " + FICHE + " et la fenêtre où le cabinet accepte une demande.")

    raison(cs,
           "Tour 3 : (T3-1) la tâche du départ ne met plus à zéro le montant à régler des autres dossiers : chaque fin "
           "d'un lien le tient comme toute fin d'un lien (`tables-de-la-base-suite.md`, « Lectures de la fin du lien »), "
           "ce qui annule la mise à zéro du tour 2 ; tests de la fermeture d'un établissement d'un cabinet parti ou "
           "révoqué, une provision y restant, et de la réactivation pendant la tâche du départ (un cabinet révoqué ne se "
           "réactive pas, `abonnements.md` l. 81) ; (T3-3) le message du jour d'effet ne promet plus de remise au nom du "
           "cabinet : ce qu'il n'a pas encore remis « se règle avec lui hors de PILIQI », le cabinet pouvant envisager "
           "de retenir ses travaux faute de paiement de ses honoraires, après en avoir informé le président du conseil "
           "régional de l'ordre (décret n° 2012-432, art. 168 ; `cabinets.md` l. 71), en accord avec QW30-12, option "
           "a ; (T3-5, T3-7) paires de concurrence de la note de la répartition et de l'avoir d'acompte du même "
           "acompte, et de la fin du lien et d'un envoi du cabinet chez son client ; (T3-6) la date d'un départ "
           "confirmé s'affiche aussi sur la fiche du cabinet choisi dans la page où une société désigne elle-même un "
           "cabinet vérifié (`cabinets.md` l. 55, plein, d'où sa place ici), qui sans elle n'apprenait le départ "
           "qu'après l'acceptation du cabinet ; tests du geste, en navigateur compris.")

    # ================================================================== isolation-cabinets.md l. 33
    ic33 = trouver(entrees, R + 'isolation-cabinets.md', 33)
    remplacer(ic33,
              "après la relecture sous verrou du lien actif et du cabinet actif ;",
              "après le verrou en partage de la ligne de cette société dans `societes`, dont rien ne lui est rendu, puis "
              "la relecture sous verrou du cabinet actif et du lien actif (voir « Tables de la base, suite », « Verrous "
              "d'un dossier ») ;")
    raison(ic33,
           "Tour 3 (T3-7) : contradiction avec le lot 1, dont le texte sur la place change donc ici : l'envoi du cabinet "
           "lié chez son client verrouille d'abord en partage la ligne de la société cliente dans `societes`, comme la "
           "fin d'un lien la verrouille d'abord (`cabinets.md` l. 42), puis relit le cabinet et le lien, dans l'ordre de "
           "`tables-de-la-base-suite.md` (« Verrous d'un dossier ») ; ce verrou d'une ligne d'une autre portée est nommé "
           "ici, la liste ne permettant que ce qu'elle nomme ; la ligne de `place_documents` reste la dernière.")

    # ================================================================== isolation-cabinets.md l. 40
    ic40 = trouver(entrees, R + 'isolation-cabinets.md', 40)
    remplacer(ic40,
              "sans ouvrir les autres documents ni la caisse (décision de Claude, option recommandée).",
              "sans ouvrir les autres documents ni la caisse ; de même, sans rien en montrer, les provisions non "
              "imputées, les factures d'acompte impayées et les crédits des fiches de chaque dossier, que lisent, pour "
              "tenir son montant à régler, la fin du lien, celle que décide le client comprise, la reliaison, la levée de "
              "la suspension et la réactivation de la société du cabinet, et le contrôle de chaque nuit de ce montant, "
              "chacun depuis le contexte de la société du cabinet, filtré par elle, établissement par établissement, sur "
              "ses index (voir « Tables de la base, suite », « Lectures de la fin du lien ») (décision de Claude, option "
              "recommandée).")
    raison(ic40,
           "Tour 3 (T3-4) : les lectures qui tiennent le montant à régler d'un dossier (fin du lien, celle que décide le "
           "client comprise, reliaison, levée de la suspension, réactivation) et son contrôle de chaque nuit lisent les "
           "documents de tous les établissements du cabinet hors de l'`EtablissementScope` ; elles sont nommées ici, "
           "comme `isolation-espace-de-la-societe.md` l. 54 nomme celles des tâches de la comptabilité : depuis le "
           "contexte de la société du cabinet, filtrées par elle, établissement par établissement, sur les index de "
           "`tables-de-la-base-suite.md`, sans rien en montrer ; la l. 77 ne nomme que l'écriture du dossier.")

    # ================================================================== isolation-cabinets.md l. 81
    ic81 = trouver(entrees, R + 'isolation-cabinets.md', 81)
    remplacer(ic81,
              "sa date, pour la page de l'invitation, la page de rattachement et la fenêtre où une société ajoute "
              "« Votre comptable »,",
              "sa date, pour la page de l'invitation, la page de rattachement, la fenêtre où une société ajoute "
              "« Votre comptable » et " + FICHE + " vérifié,")
    raison(ic81,
           "Tour 3 (T3-6) : la date d'un départ confirmé se lit aussi pour la fiche du cabinet choisi dans la page où une "
           "société désigne elle-même un cabinet vérifié (`cabinets.md` l. 55), qui sans elle n'apprenait le départ "
           "qu'après l'acceptation du cabinet (`cabinets-suite.md`, « Départ d'un cabinet »).")

    # ================================================================== equipe-du-cabinet.md l. 61
    eq61 = trouver(entrees, R + 'equipe-du-cabinet.md', 61)
    remplacer(eq61,
              "qui reste dans l'« À faire » jusqu'à son avoir d'acompte, et l'« À faire » se ferme pour le reste",
              "qui reste dans l'« À faire » jusqu'à son avoir d'acompte, comptée une seule fois si le lien prend fin de "
              "nouveau, et l'« À faire » se ferme pour le reste")
    raison(eq61,
           "Tour 3 (T3-2) : une nouvelle fin du lien pose le montant à régler au montant relu dans les documents, au lieu "
           "de l'y ajouter, et compte donc une seule fois la part rendue notée avant la reliaison "
           "(`tables-de-la-base-suite.md`, « Lectures de la fin du lien »).")

    # ================================================================== nouveau-piliqi.md (fin)
    np = trouver(entrees, R + 'nouveau-piliqi.md', 'fin')
    remplacer(np,
              "la date du départ sur la page de l'invitation, la page de rattachement, la fenêtre où une société ajoute "
              "« Votre comptable » et celle où le cabinet accepte une demande,",
              "la date du départ sur la page de l'invitation, la page de rattachement, la fenêtre où une société ajoute "
              "« Votre comptable », " + FICHE + " et la fenêtre où le cabinet accepte une demande,")
    raison(np,
           "Tour 3 (T3-6) : la date du départ sur la fiche du cabinet choisi, dans la page où une société désigne "
           "elle-même un cabinet, attend aussi son image.")

    if len(entrees) != n_avant:
        sys.exit('le nombre des entrées a changé')
    with open(SORTIE, 'w', encoding='utf-8') as f:
        json.dump(entrees, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print(f'{len(entrees)} entrées écrites dans {SORTIE}')


if __name__ == '__main__':
    main()
