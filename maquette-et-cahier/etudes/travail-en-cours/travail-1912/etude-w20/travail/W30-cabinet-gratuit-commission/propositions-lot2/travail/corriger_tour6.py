"""Correction du tour 6 de la proposition du lot 2 de W30.

Usage : python3 -I corriger_tour6.py
  Lit avant-correction-tour6/proposition.json (copie d'avant, jamais changée) et écrit proposition.json.
  Chaque remplacement est exact et unique ; la raison de chaque entrée changée dit « Tour 6 : (T6-n) … », T6-1 à T6-6
  étant les six défauts de la relecture du tour 6, dans l'ordre de sa liste (V5-1 à V5-6 de verification-tour5.md).
  Les 87 entrées d'avant gardent leur « avant » ; changent seulement :
    - cabinets-suite.md (nouveau) et tables-de-la-base-suite.md (nouveau), dans leur « apres » et leur « raison » ;
    - isolation-cabinets.md l. 39 et l. 81, dans leur « apres » et leur « raison » ;
  et une entrée est ajoutée à la fin de la liste : isolation-et-lectures.md l. 51, remplacée sur place (88 entrées).
  Ne relance jamais corriger_tour5.py ni un script plus ancien : ils repartiraient d'une copie plus ancienne.
"""

import json
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
DOSSIER = os.path.dirname(ICI)
sys.path.insert(0, ICI)
from corr_base import trouver, remplacer, raison  # noqa: E402

SOURCE = os.path.join(DOSSIER, 'avant-correction-tour6', 'proposition.json')
SORTIE = os.path.join(DOSSIER, 'proposition.json')
DEPOT = '/tmp/claude-0/s/776445562285/scratchpad/regles-w30'

R = '.claude/rules/'

RENVOI_INSTANTS = "(voir « Tables de la base, suite », « Instants du départ d'un cabinet »)"


def ligne_du_depot(rel, n):
    with open(os.path.join(DEPOT, rel), encoding='utf-8') as fh:
        lignes = fh.read().split('\n')
    return lignes[n - 1]


def main():
    entrees = json.load(open(SOURCE, encoding='utf-8'))
    n_avant = len(entrees)
    avants = [(e['fichier'], e['ligne'], e['avant']) for e in entrees]
    if n_avant != 87:
        sys.exit(f'copie d\'avant inattendue : {n_avant} entrées')

    # ================================================================== tables-de-la-base-suite.md (nouveau)
    ts = trouver(entrees, R + 'tables-de-la-base-suite.md', 'nouveau')

    # T6-5 : l'invitation et la demande de lien prennent place dans l'ordre des verrous (l. 18)
    remplacer(ts,
              "un geste qui verrouille plusieurs lignes parmi la société cliente, la société du cabinet, le lien et le "
              "dossier les verrouille dans cet ordre",
              "un geste qui verrouille plusieurs lignes parmi la société cliente, la société du cabinet, l'invitation ou "
              "la demande de lien, le lien et le dossier les verrouille dans cet ordre")

    # T6-3 : contraintes et déclencheur des deux instants ; T6-1 : la comparaison de verrouiller_lien_actif et de la
    # relecture du lien ; T6-3 : leurs tests (l. 27)
    remplacer(ts,
              "si bien que l'ordre des deux verrous, qui s'excluent, donne l'ordre des deux instants ; la tâche du départ "
              "ne finit que les liens actifs dont l'instant de naissance précède celui du passage (voir "
              "`cabinets-suite.md`, « Verrous du départ ») (décision de Claude).",
              "si bien que l'ordre des deux verrous, qui s'excluent, donne l'ordre des deux instants ; une contrainte de "
              "contrôle nommée exige l'instant de la naissance sur toute ligne de `liens_cabinet` qui n'est pas une "
              "déclaration et l'interdit sur une déclaration, un déclencheur nommé refuse de le changer une fois écrit, "
              "et une contrainte de contrôle nommée interdit l'instant du passage sur une société qui n'est pas un "
              "cabinet ; la tâche du départ ne finit que les liens actifs dont l'instant de naissance précède celui du "
              "passage, et, pour le cabinet, `verrouiller_lien_actif` et la relecture du lien de toute lecture et de tout "
              "geste du cabinet chez son client comparent l'instant de la naissance du lien à celui du dernier passage "
              "« Résiliée » de la société du cabinet, s'il y en a eu un, ligne du cabinet lue dans son propre contexte, et "
              "tiennent pour fini un lien né avant ce passage, même avant que la tâche l'ait fini (voir "
              "`cabinets-suite.md`, « Verrous du départ ») ; ces contraintes, ce déclencheur et ces comparaisons ont "
              "leurs tests, dont un lien né par chaque chemin, rattachement par la tâche de chaque heure compris, qui "
              "porte son instant, et le lien d'un cabinet jamais passé « Résiliée », qui reste ouvert (décision de "
              "Claude).")

    raison(ts,
           "Tour 6 : (T6-5) l. 18 : l'invitation et la demande de lien prennent place dans l'ordre des verrous, entre la "
           "société du cabinet et le lien : la tâche du départ tient la société du cabinet en `FOR NO KEY UPDATE` puis "
           "attend chaque invitation et demande ouverte pour la passer « Close » (`cabinets-suite.md`, « Verrous du "
           "départ ») ; une acceptation d'une invitation ou d'une demande, ou l'ajout de « Votre comptable » sur une "
           "invitation « En attente », verrouille la société cliente (`cabinets.md` l. 42), puis la société du cabinet "
           "en `FOR SHARE`, qui entre en conflit avec `FOR NO KEY UPDATE` ; si elle verrouillait l'invitation avant la "
           "société du cabinet, elle tiendrait l'invitation en attendant la société du cabinet, pendant que la tâche "
           "tiendrait la société du cabinet en attendant l'invitation, et PostgreSQL rendrait une erreur technique ; "
           "l'ordre de la ligne l'exclut ; décision technique, sans argent ni droit d'un tiers : aucune question ; "
           "(T6-3) l. 27 : les deux instants ont leurs contraintes et leur déclencheur nommés, comme chaque autre puce "
           "du fichier : un lien actif dont l'instant de naissance resterait nul, par un chemin de naissance qui "
           "l'oublierait (le rattachement par la tâche de chaque heure, par exemple), ne serait jamais fini par la "
           "tâche, « nul < instant du passage » n'étant jamais vrai en SQL, sans erreur ni alerte, contre K5 ; un "
           "instant récrit plus tard ferait de même ; les règles générales (`tables-de-la-base.md` l. 83-84 et l. 178) "
           "ne disent ni la condition ni le test ; l'instant du passage n'a de sens que sur la société d'un cabinet ; "
           "la puce, venue après la l. 26, dit elle-même ses tests ; écart de la lettre : la clause des contraintes suit "
           "« donne l'ordre des deux instants » au lieu de « distinct de son `created_at` », pour que « chacun en "
           "`timestamptz` à la microseconde » reste attaché aux deux instants et non aux contraintes, et la phrase "
           "des tests dit « ces contraintes, ce déclencheur et ces comparaisons ont leurs tests » au lieu de « chacun "
           "a ses tests », qui ne disait pas de quoi ; le lien d'un cabinet jamais passé « Résiliée », qui reste "
           "ouvert, est l'autre côté de la limite (protocole n° 3) ; (T6-1) l. 27 : `verrouiller_lien_actif` et la "
           "relecture du lien de toute lecture et de tout geste du cabinet chez son client comparent l'instant de la "
           "naissance du lien à celui du dernier passage « Résiliée » de la société du cabinet, sa propre ligne, lue "
           "dans son contexte : après une réactivation, un lien du départ que la tâche n'a pas encore fini restait "
           "actif, et le cabinet réactivé pouvait lire chez ce client, y écrire et lui facturer après le jour où ce "
           "lien devait finir, contre K5, « un cabinet réactivé ne retrouve aucun lien » (`cabinets-suite.md`, "
           "« Départ d'un cabinet ») et E1, version stricte ; « s'il y en a eu un » : l'instant du passage est nul "
           "pour un cabinet qui n'est jamais parti, et une comparaison avec nul fermerait en SQL tous ses liens ; la "
           "règle est le complément exact du critère de la tâche (« précède »), si bien qu'aucun lien n'est à la fois "
           "gardé par la tâche et fermé au cabinet, ni l'inverse ; seuls les gestes du cabinet changent : la tâche, "
           "qui verrouille le lien en écriture, et les gestes du client trouvent toujours le lien actif jusqu'à ce que "
           "la tâche le finisse ; décision technique, sans argent ni droit d'un tiers : aucune question.")

    # ================================================================== cabinets-suite.md (nouveau)
    cs = trouver(entrees, R + 'cabinets-suite.md', 'nouveau')

    # T6-2 : la naissance refusée depuis l'effet du départ jusqu'à la réactivation (l. 48)
    remplacer(cs,
              "et relit qu'il est actif et la date de son départ s'il est confirmé et n'a pas encore pris effet ;",
              "et relit qu'il est actif et la date de son départ s'il est confirmé et n'a pas encore pris effet, la "
              "naissance étant refusée depuis l'effet d'un départ jusqu'à la réactivation, même avant que la tâche passe "
              "la société « Résiliée » ;")

    # T6-1 : un lien du départ ne s'ouvre plus au cabinet, même avant que la tâche l'ait fini (l. 48)
    remplacer(cs,
              "; un lien né après une réactivation n'est jamais touché ; l'instant de la naissance d'un lien",
              "; un lien né après une réactivation n'est jamais touché ; un lien né avant le dernier passage « Résiliée » "
              "de son cabinet ne s'ouvre plus au cabinet, même avant que la tâche l'ait fini : `verrouiller_lien_actif` "
              "ne le rend pas, et la relecture du lien de toute lecture et de tout geste du cabinet chez ce client, la "
              "liste de ses clients liés comprise, le tient pour fini ; l'instant de la naissance d'un lien")

    # T6-1 et T6-2 : tests du départ (l. 64)
    remplacer(cs,
              "la tâche arrêtée puis reprise après une réactivation ne finissant que les liens nés avant le passage "
              "« Résiliée », chaque invitation et demande « Close » ; un client lié après la confirmation et avant que le "
              "départ prenne effet, le jour d'effet compris, par chaque chemin, prévenu à la naissance du lien,",
              "la tâche arrêtée puis reprise après une réactivation ne finissant que les liens nés avant le passage "
              "« Résiliée », et, entre la réactivation et la reprise, une facture, un message, un dépôt et une lecture du "
              "cabinet sur un lien du départ que la tâche n'a pas encore fini refusés avec le message d'un lien fini, "
              "puis ce lien fini par la tâche, un lien né après la réactivation et ceux d'un cabinet jamais passé "
              "« Résiliée » restant ouverts au cabinet, chaque invitation et demande « Close » ; un client lié après la "
              "confirmation et avant que le départ prenne effet, le jour d'effet compris, par chaque chemin, prévenu à "
              "la naissance du lien, et, au premier instant du lendemain du jour d'effet, la tâche pas encore passée, la "
              "naissance refusée par chaque chemin,")

    # T6-5 : « sans interblocage » pour la paire départ et naissance d'un lien (l. 66)
    remplacer(cs,
              "départ et naissance d'un lien (acceptation d'une invitation ou d'une demande, rattachement d'une "
              "déclaration, ajout de « Votre comptable » sur une invitation « En attente »), confirmation du départ",
              "départ et naissance d'un lien (acceptation d'une invitation ou d'une demande, rattachement d'une "
              "déclaration, ajout de « Votre comptable » sur une invitation « En attente »), sans interblocage, "
              "confirmation du départ")

    # T6-6 : les deux courses de l'horloge, l'ordre où commencent les deux transactions fixé (l. 66)
    remplacer(cs,
              "tâche du départ et naissance d'un lien qui tient déjà le verrou partagé de la société du cabinet, ce lien "
              "fini par la tâche,",
              "tâche du départ, dont la transaction commence avant celle de la naissance, et naissance d'un lien, jugée "
              "au dernier instant du jour d'effet, qui tient déjà le verrou partagé de la société du cabinet, ce lien "
              "fini par la tâche, naissance d'un lien dont la transaction commence avant celle du passage « Résiliée » et "
              "qui n'obtient le verrou partagé de la société du cabinet qu'après une réactivation, ce lien gardé par la "
              "tâche qui tourne encore,")

    raison(cs,
           "Tour 6 : (T6-1) l. 48 : un lien né avant le dernier passage « Résiliée » de son cabinet ne s'ouvre plus au "
           "cabinet, même avant que la tâche l'ait fini : la tâche passe la société du cabinet « Résiliée » dans sa "
           "première transaction puis finit les liens un par un, et le propriétaire peut réactiver dès ce passage, le "
           "jour même (`abonnements.md` l. 81), le cabinet redevenant actif (`cabinets.md` l. 35) ; tant que la tâche "
           "n'avait pas atteint un lien du départ, `verrouiller_lien_actif` le rendait et la relecture du lien "
           "(`isolation-et-lectures.md` l. 51) le trouvait actif : le cabinet réactivé pouvait lire chez ce client, y "
           "écrire et lui facturer après le jour où ce lien devait finir, contre K5, la l. 53 (« un cabinet réactivé "
           "ne retrouve aucun lien ») et E1, version stricte ; la phrase commence par le lien qu'elle vise, et non par "
           "« tant que la tâche ne l'a pas fini », qui, placé après « un lien né après une réactivation n'est jamais "
           "touché », se serait rattaché à ce lien-là ; la tâche et les gestes du client ne changent pas ; la "
           "comparaison des deux instants est dans `tables-de-la-base-suite.md` (« Instants du départ d'un cabinet ») "
           "et la relecture la nomme à `isolation-et-lectures.md` l. 51 ; test au départ (l. 64) : entre la "
           "réactivation et la reprise de la tâche, une facture, un message, un dépôt et une lecture du cabinet sur un "
           "lien du départ refusés avec le message d'un lien fini, puis ce lien fini par la tâche, et, de l'autre "
           "côté de la limite, un lien né après la réactivation et ceux d'un cabinet jamais passé « Résiliée » "
           "ouverts ; l'autre voie, laisser la réactivation finir elle-même les liens du départ qui restent, "
           "allongerait la réactivation et toucherait à « le jour même » (`abonnements.md` l. 81) : elle n'est pas "
           "prise ; (T6-2) l. 48 : la naissance est refusée depuis l'effet d'un départ jusqu'à la réactivation, même "
           "avant que la tâche passe la société « Résiliée » : le départ prend effet à la fin du jour choisi (l. 47), "
           "mais la société n'est écrite « Résiliée » que par la tâche, qui passe après ; lu sur l'état écrit, un lien "
           "né dans cet intervalle ne recevait aucun avis à sa naissance, le départ ayant pris effet, et la tâche le "
           "finissait quelques minutes plus tard en écrivant au client une date de fin antérieure à sa naissance, "
           "contre K5 (« clients prévenus ») et la l. 53 ; « jusqu'à la réactivation » est nécessaire : sans cette "
           "borne, un départ déjà effectif refuserait toute naissance après une réactivation, contre la fin de la "
           "l. 48 et le test de la l. 66 ; l'avis de la l. 52 reste juste, toute naissance permise avant une "
           "réactivation l'étant avant l'effet ; test au départ (l. 64) : au premier instant du lendemain du jour "
           "d'effet, la tâche pas encore passée, la naissance refusée par chaque chemin, l'autre côté de la limite que "
           "fixe déjà « le jour d'effet compris » ; (T6-5) l. 66 : « sans interblocage » pour la paire « départ et "
           "naissance d'un lien », l'invitation et la demande de lien prenant place dans l'ordre des verrous, entre la "
           "société du cabinet et le lien (`tables-de-la-base-suite.md`, « Verrous d'un dossier ») ; (T6-6) l. 66 : "
           "`now()` donne l'heure du début de la transaction, si bien que seul l'ordre où commencent les deux "
           "transactions distingue `now()` de `clock_timestamp()` ; les deux tests le fixent : la tâche du départ dont "
           "la transaction commence avant celle d'une naissance qui tient déjà le verrou partagé, ce lien fini par la "
           "tâche, et une naissance dont la transaction commence avant celle du passage et qui n'obtient ce verrou "
           "qu'après une réactivation, ce lien gardé par la tâche qui tourne encore ; écart de la lettre : le premier "
           "test dit la naissance « jugée au dernier instant du jour d'effet » : la tâche ne commence qu'après "
           "l'effet, si bien qu'une naissance dont la transaction commence après la sienne est elle aussi jugée après "
           "l'effet et, depuis T6-2, refusée ; le test fige l'heure de l'application de la naissance au dernier "
           "instant du jour d'effet, comme le permet `outillage.md` l. 66, pendant que l'ordre des transactions est "
           "celui de la base : c'est l'écart d'horloge entre un serveur de l'application et la base que "
           "`clock_timestamp()` rend sans effet ; ce test remplace celui du tour 5, qui ne fixait pas l'ordre des "
           "deux transactions ; décisions techniques, sans argent ni droit d'un tiers : aucune question.")

    # ================================================================== isolation-cabinets.md l. 81
    ic81 = trouver(entrees, R + 'isolation-cabinets.md', 81)
    # T6-4 : la tâche du départ lit l'instant de la naissance de chaque lien : il est nommé parmi les champs lus
    remplacer(ic81,
              "ses liens actifs et, à sa révocation ou à son départ, ses demandes de lien en cours (identifiant, client, "
              "état, origine), pour y mettre fin,",
              "ses liens actifs et, à sa révocation ou à son départ, ses demandes de lien en cours (identifiant, client, "
              "état, origine et, au départ, l'instant de la naissance de chaque lien ; voir « Tables de la base, "
              "suite », « Instants du départ d'un cabinet »), pour y mettre fin,")
    raison(ic81,
           "Tour 6 : (T6-4) la ligne d'un lien appartient à la société cliente (`isolation-et-lectures.md` l. 46), et la "
           "tâche du départ lit, en plus de l'identifiant, du client, de l'état et de l'origine, l'instant de la "
           "naissance de chaque lien, pour ne finir que ceux qui sont nés avant le passage « Résiliée » "
           "(`tables-de-la-base-suite.md`, « Instants du départ d'un cabinet ») ; `isolation-et-lectures.md` l. 57 veut "
           "chaque lecture hors portée limitée aux champs nécessaires : l'instant est nommé parmi eux ; écart de la "
           "lettre : la relecture proposait « ses liens actifs, avec, au départ, l'instant de leur naissance (…), et, à "
           "sa révocation ou à son départ, ses demandes de lien en cours (identifiant, client, état, origine) » ; ainsi "
           "placé, l'ajout aurait détaché des liens la liste « (identifiant, client, état, origine) », qui ne se "
           "serait plus lue que pour les demandes, et la ligne aurait perdu la limite des champs des liens ; l'instant "
           "est donc ajouté dans cette liste, pour les seuls liens et au seul départ ; la relecture du lien par un "
           "geste du cabinet le nomme à `isolation-et-lectures.md` l. 51 (T6-1) ; décision technique : aucune "
           "question.")

    # ================================================================== isolation-cabinets.md l. 39
    ic39 = trouver(entrees, R + 'isolation-cabinets.md', 39)
    # T6-1 et T6-4 : la garde « client lié » lit aussi l'instant de la naissance du lien
    remplacer(ic39,
              "le seul état du lien du dossier de la fiche, relu dans le cabinet sous verrou partagé dans la transaction "
              "de l'écriture,",
              "le seul état du lien du dossier de la fiche et l'instant de sa naissance " + RENVOI_INSTANTS + ", relus "
              "dans le cabinet sous verrou partagé dans la transaction de l'écriture,")
    raison(ic39,
           "Tour 6 : (T6-1, T6-4) depuis T6-1, `verrouiller_lien_actif`, que la garde « client lié » appelle "
           "(`tables-de-la-base-suite.md`, « Garde « client lié » »), compare l'instant de la naissance du lien à celui "
           "du dernier passage « Résiliée » de la société du cabinet et ne rend pas un lien né avant ce passage ; la "
           "garde lit donc, de la ligne du lien, qui appartient à la société cliente, son état et cet instant ; la "
           "relecture de T6-4 nomme l'instant que lit la tâche du départ, et la même raison (`isolation-et-lectures.md` "
           "l. 57 : lecture limitée aux champs nécessaires) veut qu'il soit nommé ici ; la garde se fait dans un "
           "établissement du cabinet, et non chez le client : `isolation-et-lectures.md` l. 51 ne la couvre pas ; "
           "l'instant du passage est sur la ligne de la société du cabinet, lue dans son propre contexte, sans lecture "
           "hors portée ; décision technique : aucune question.")

    # ================================================================== isolation-et-lectures.md l. 51 (entrée nouvelle)
    rel = R + 'isolation-et-lectures.md'
    if any(e['fichier'] == rel and e['ligne'] == 51 for e in entrees):
        sys.exit('isolation-et-lectures.md l. 51 : une entrée existe déjà')
    avant51 = ligne_du_depot(rel, 51)
    if not avant51.startswith("  - Tout geste d'un compte du cabinet ou de l'expert-comptable déclaré qui lit ou écrit"):
        sys.exit('isolation-et-lectures.md l. 51 : ligne inattendue')
    apres51 = avant51
    ancien = "et vérifie qu'il est actif, que la case ou le partage est encore accordé,"
    if apres51.count(ancien) != 1:
        sys.exit('isolation-et-lectures.md l. 51 : passage introuvable')
    apres51 = apres51.replace(
        ancien,
        "et vérifie qu'il est actif et, pour un compte du cabinet, que l'instant de sa naissance ne précède pas le "
        "dernier passage « Résiliée » de la société du cabinet, s'il y en a eu un " + RENVOI_INSTANTS + ", que la case "
        "ou le partage est encore accordé,")
    marque = "(décision de Claude, option recommandée)."
    if not apres51.endswith(marque):
        sys.exit('isolation-et-lectures.md l. 51 : marque inattendue')
    apres51 = apres51[:-len(marque)] + "(décision de Claude, option recommandée ; instant de la naissance : décision de Claude)."
    entrees.append({
        'fichier': rel,
        'ligne': 51,
        'avant': avant51,
        'apres': apres51,
        'raison': (
            "Tour 6 : (T6-1, T6-4) entrée ajoutée par la correction du tour 6 : la ligne de la relecture du lien par "
            "tout geste du cabinet chez son client, que la couverture laissait (relevé D7), est remplacée sur place ; "
            "après une réactivation, un lien du départ que la tâche n'a pas encore fini restait actif, et le cabinet "
            "réactivé pouvait lire chez ce client, y écrire et lui facturer après le jour où ce lien devait finir, "
            "contre K5, « un cabinet réactivé ne retrouve aucun lien » (`cabinets-suite.md`, « Départ d'un cabinet ») "
            "et E1, version stricte ; pour un compte du cabinet, la relecture vérifie aussi que l'instant de la "
            "naissance du lien ne précède pas le dernier passage « Résiliée » de la société du cabinet "
            "(`tables-de-la-base-suite.md`, « Instants du départ d'un cabinet ») ; « ne précède pas » et « s'il y en a "
            "eu un » plutôt que « suit » : l'instant du passage est nul pour un cabinet qui n'est jamais parti, et une "
            "comparaison avec nul fermerait en SQL tous ses liens ; c'est aussi le complément exact du critère de la "
            "tâche du départ ; l'expert-comptable déclaré, qui n'a pas de société de cabinet, ne change pas ; la "
            "lecture de cet instant, sur la ligne du lien, qui appartient à la société cliente (l. 46), est ainsi "
            "nommée, comme le veut la l. 57 ; « relit, dans sa transaction, la ligne du lien », que cite "
            "`tables-de-la-base-suite.md`, reste ; la marque d'avant reste, et la partie nouvelle porte la sienne, "
            "décision technique sans question."),
        'questions': [],
    })

    # ================================================================== contrôles
    if len(entrees) != n_avant + 1:
        sys.exit('le nombre des entrées n\'est pas 88')
    if [(e['fichier'], e['ligne'], e['avant']) for e in entrees[:n_avant]] != avants:
        sys.exit('un « avant » a changé')
    with open(SORTIE, 'w', encoding='utf-8') as f:
        json.dump(entrees, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print(f'{len(entrees)} entrées écrites dans {SORTIE}')


if __name__ == '__main__':
    main()
