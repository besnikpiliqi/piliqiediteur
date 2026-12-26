"""Correction du tour 7 de la proposition du lot 2 de W30.

Usage : python3 -I corriger_tour7.py
  Lit avant-correction-tour7/proposition.json (copie d'avant, jamais changée) et écrit proposition.json.
  Chaque remplacement est exact et unique ; la raison de chaque entrée changée dit « Tour 7 : (T7-n) … », T7-1 à T7-4
  étant les quatre défauts de la relecture du tour 7, dans l'ordre de sa liste (V6-1 à V6-4 de verification-tour6.md).
  Les 88 entrées d'avant gardent leur « avant » ; changent seulement :
    - cabinets-suite.md (nouveau) et tables-de-la-base-suite.md (nouveau), dans leur « apres » et leur « raison » ;
    - isolation-cabinets.md l. 39 et l. 81, et isolation-et-lectures.md l. 51, dans leur « apres » et leur « raison » ;
  et une entrée est ajoutée à la fin de la liste : isolation-cabinets.md l. 44, remplacée sur place (89 entrées).
  Ne relance jamais corriger_tour6.py ni un script plus ancien : ils repartiraient d'une copie plus ancienne.
"""

import json
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
DOSSIER = os.path.dirname(ICI)
sys.path.insert(0, ICI)
from corr_base import trouver, remplacer, raison  # noqa: E402

SOURCE = os.path.join(DOSSIER, 'avant-correction-tour7', 'proposition.json')
SORTIE = os.path.join(DOSSIER, 'proposition.json')
DEPOT = '/tmp/claude-0/s/776445562285/scratchpad/regles-w30'

R = '.claude/rules/'

RENVOI_INSTANTS = "voir « Tables de la base, suite », « Instants du départ d'un cabinet »"


def ligne_du_depot(rel, n):
    with open(os.path.join(DEPOT, rel), encoding='utf-8') as fh:
        lignes = fh.read().split('\n')
    return lignes[n - 1]


def main():
    entrees = json.load(open(SOURCE, encoding='utf-8'))
    n_avant = len(entrees)
    avants = [(e['fichier'], e['ligne'], e['avant']) for e in entrees]
    if n_avant != 88:
        sys.exit(f'copie d\'avant inattendue : {n_avant} entrées')

    # ================================================================== isolation-et-lectures.md l. 51 (T7-1)
    il51 = trouver(entrees, R + 'isolation-et-lectures.md', 51)
    nouveau51 = (
        "  - Tout geste d'un compte du cabinet ou de l'expert-comptable déclaré qui lit ou écrit chez le client relit, "
        "dans sa transaction, la ligne du lien, verrouillée en partage, et vérifie qu'il est actif, que la case ou le "
        "partage est encore accordé, que le lien ouvre encore l'établissement visé et que le rôle du compte l'autorise "
        "encore, et, pour un compte du cabinet, que l'instant de la naissance du lien ne précède pas le dernier passage "
        "« Résiliée » de la société du cabinet, s'il y en a eu un (" + RENVOI_INSTANTS + ") ; la fin du lien, le "
        "retrait d'une case, d'un partage ou d'un établissement et le changement d'un rôle verrouillent la ligne du lien "
        "en écriture ; chaque paire a son test du groupe `concurrence` (décision de Claude, option recommandée ; instant "
        "de la naissance : décision de Claude).")
    if not il51['apres'].startswith("  - Tout geste d'un compte du cabinet"):
        sys.exit('isolation-et-lectures.md l. 51 : « apres » inattendu')
    il51['apres'] = nouveau51
    raison(il51,
           "Tour 7 : (T7-1) placée juste après « vérifie qu'il est actif », la clause « pour un compte du cabinet » "
           "pouvait se lire comme portant aussi sur la case ou le partage, l'établissement visé et le rôle, que "
           "l'expert-comptable déclaré n'aurait plus eu à vérifier, alors qu'ils valent pour lui comme pour le cabinet "
           "(`cabinets.md` l. 61) ; elle vient donc après les trois vérifications communes, qui gardent leurs mots ; "
           "« l'instant de sa naissance », juste après « un compte du cabinet », pouvait se lire comme la naissance du "
           "compte : la ligne dit « l'instant de la naissance du lien » ; la règle et la marque ne changent pas ; "
           "décision technique : aucune question.")

    # ================================================================== isolation-cabinets.md l. 39 (T7-1)
    ic39 = trouver(entrees, R + 'isolation-cabinets.md', 39)
    remplacer(ic39,
              "le seul état du lien du dossier de la fiche et l'instant de sa naissance (",
              "le seul état du lien du dossier de la fiche et l'instant de la naissance de ce lien (")
    raison(ic39,
           "Tour 7 : (T7-1) dans « l'instant de sa naissance », « sa » pouvait viser la fiche, le dossier ou le lien : la "
           "ligne dit « l'instant de la naissance de ce lien » ; décision technique : aucune question.")

    # ================================================================== isolation-cabinets.md l. 81 (T7-2)
    ic81 = trouver(entrees, R + 'isolation-cabinets.md', 81)
    remplacer(ic81,
              "et le propriétaire de chaque client lié pendant ce temps, pour le prévenir à la naissance du lien (départ et "
              "client prévenu : décision de Claude, option recommandée).",
              "et le propriétaire de chaque client lié pendant ce temps, pour le prévenir à la naissance du lien ; après la "
              "réactivation du cabinet, à la naissance d'un lien nouveau avec un client dont le lien du départ n'est pas "
              "encore fini, l'instant du dernier passage « Résiliée » du cabinet et celui de la naissance du lien du "
              "départ, pour mettre d'abord fin à ce lien du départ (voir `cabinets-suite.md`, « Verrous du départ ») "
              "(départ et client prévenu : "
              "décision de Claude, option recommandée ; instants à la naissance d'un lien nouveau : décision de Claude).")
    raison(ic81,
           "Tour 7 : (T7-2) la naissance d'un lien nouveau entre un cabinet réactivé et un client dont le lien du départ "
           "n'est pas encore fini met d'abord fin à ce lien (`cabinets-suite.md`, « Verrous du départ ») ; pour le "
           "reconnaître, elle compare l'instant de sa naissance, sur la ligne du lien, qui appartient à la société "
           "cliente (`isolation-et-lectures.md` l. 46), à l'instant du dernier passage « Résiliée » du cabinet, sur la "
           "ligne de la société du cabinet : l'une des deux est hors de la portée de qui fait le geste, le client qui "
           "accepte ou le cabinet qui accepte une demande ; par la raison de T6-4 et de T7-1 (`isolation-et-lectures.md` "
           "l. 57 : lecture limitée aux champs nécessaires), les deux instants sont nommés, avec le seul usage de cette "
           "lecture ; ce n'est pas une règle nouvelle, c'est la lecture que fait la correction de T7-2, nommée là où la "
           "liste des lectures du départ l'exige ; décision technique : aucune question.")

    # ================================================================== tables-de-la-base-suite.md (nouveau)
    ts = trouver(entrees, R + 'tables-de-la-base-suite.md', 'nouveau')

    # T7-2 (a) : le déclencheur du dossier au lien terminé refuse aussi les écritures du cabinet sur le dossier d'un lien
    # du départ (l. 16)
    remplacer(ts,
              "l'effacement que demande « Effacer maintenant », fait par la fonction du rôle des migrations, et les "
              "effacements à leur terme (décision de Claude, option recommandée).",
              "l'effacement que demande « Effacer maintenant », fait par la fonction du rôle des migrations, et les "
              "effacements à leur terme ; il refuse de même ces écritures, avec les mêmes exceptions, hors celles d'un "
              "compte de la société cliente, pour un dossier encore lié dont le lien est né avant le dernier passage "
              "« Résiliée » de la société du cabinet, d'après l'instant de la naissance de ce lien que le dossier recopie "
              "(ci-dessous, « Instants du départ d'un cabinet ») (décision de Claude, option recommandée ; dossier d'un "
              "lien du départ : décision de Claude).")

    # T7-2 (a) : la copie de l'instant sur le dossier ; T7-3 : le déclencheur de l'instant du passage ; leurs tests (l. 27)
    remplacer(ts,
              "si bien que l'ordre des deux verrous, qui s'excluent, donne l'ordre des deux instants ; une contrainte de "
              "contrôle nommée exige l'instant de la naissance sur toute ligne de `liens_cabinet` qui n'est pas une "
              "déclaration et l'interdit sur une déclaration, un déclencheur nommé refuse de le changer une fois écrit, "
              "et une contrainte de contrôle nommée interdit l'instant du passage sur une société qui n'est pas un "
              "cabinet ;",
              "si bien que l'ordre des deux verrous, qui s'excluent, donne l'ordre des deux instants ; le dossier recopie "
              "l'instant de la naissance de son lien, la même valeur, jamais un second appel de l'horloge, dans la "
              "transaction de ce lien et à chaque reliaison, dans une colonne jamais nulle ; une contrainte de contrôle "
              "nommée exige l'instant de la naissance sur toute ligne de `liens_cabinet` qui n'est pas une déclaration et "
              "l'interdit sur une déclaration, un déclencheur nommé refuse de le changer une fois écrit, un déclencheur "
              "nommé refuse de changer la copie du dossier hors d'une reliaison, une contrainte de contrôle nommée "
              "interdit l'instant du passage sur une société qui n'est pas un cabinet, et un déclencheur nommé refuse "
              "qu'un cabinet passe « Résiliée » sans que l'instant de ce passage soit écrit dans la même transaction, "
              "ainsi que l'effacement de cet instant ou son changement hors d'un tel passage ;")
    remplacer(ts,
              "ces contraintes, ce déclencheur et ces comparaisons ont leurs tests, dont un lien né par chaque chemin, "
              "rattachement par la tâche de chaque heure compris, qui porte son instant, et le lien d'un cabinet jamais "
              "passé « Résiliée », qui reste ouvert (décision de Claude).",
              "ces contraintes, ces déclencheurs et ces comparaisons ont leurs tests, dont un lien né par chaque chemin, "
              "rattachement par la tâche de chaque heure compris, qui porte son instant, son dossier, relié compris, "
              "portant la même valeur, le lien d'un cabinet jamais passé « Résiliée », qui reste ouvert, un passage « Résiliée » "
              "sans son instant refusé, et l'instant du passage gardé, ni effacé ni changé, à la réactivation (décision "
              "de Claude).")

    raison(ts,
           "Tour 7 : (T7-2) l. 16 : après une réactivation, le déclencheur du dossier au lien terminé ne regardait que "
           "l'état du dossier, encore « lié » tant que la tâche n'a pas fini son lien du départ : le cabinet réactivé "
           "pouvait encore écrire, par une requête forgée, la production de ce dossier dans ses propres tables "
           "(révision, échéances, lignes d'« Honoraires à facturer », livrables, lettres de mission, écritures), contre "
           "`cabinets-suite.md` (« un cabinet réactivé ne retrouve aucun lien ») et `equipe-du-cabinet.md` l. 72 ; le "
           "déclencheur refuse de même ces écritures pour un dossier encore lié dont le lien est né avant le dernier "
           "passage « Résiliée » ; écarts de la lettre : « avec les mêmes exceptions », sans quoi le déclencheur "
           "bloquerait la tâche elle-même (passage « Close » des honoraires à facturer, tenue du montant à régler) et "
           "la reliaison du dossier par la naissance d'un lien nouveau ; « hors celles d'un compte de la société "
           "cliente » : le client écrit dans des tables du dossier, depuis son contexte, ses réponses, son accord sur "
           "une CA3 et la signature de la lettre de mission (`isolation-cabinets.md` l. 58 à 60), et ses gestes "
           "trouvent le lien actif jusqu'à ce que la tâche le finisse (`cabinets-suite.md`, « Verrous du départ ») : "
           "à la lettre, ces gestes, admis par l'application, auraient buté sur le déclencheur, en erreur technique ; "
           "l. 27 : le dossier recopie l'instant de la naissance de son lien, la même valeur, dans la transaction du "
           "lien et à chaque reliaison, plutôt qu'une lecture nouvelle de la ligne du lien, qui appartient à la société "
           "cliente : le déclencheur ne lit ainsi que le dossier et la ligne de la société du cabinet, dans son propre "
           "contexte ; un déclencheur nommé garde la copie, que seule la reliaison change ; (T7-3) l. 27 : un déclencheur "
           "nommé refuse qu'un cabinet passe « Résiliée » sans que l'instant de ce passage soit écrit dans la même "
           "transaction, ainsi que l'effacement de cet instant ou son changement hors d'un tel passage : un instant nul "
           "voulant dire « jamais parti », un passage écrit sans son instant ou un instant effacé à la réactivation "
           "laissait la tâche ne finir aucun lien et rouvrait au cabinet réactivé tous les liens du départ, sans "
           "erreur ; un déclencheur et non une contrainte de contrôle, qui ne lit pas une autre ligne "
           "(`tables-de-la-base.md` l. 90), l'état pouvant être tenu hors de la ligne de `societes` ; « ce déclencheur » "
           "devient « ces déclencheurs » dans la phrase des tests, qui gagne la copie du dossier, le passage sans son "
           "instant refusé et l'instant gardé à la réactivation ; décisions techniques, sans argent ni droit d'un "
           "tiers : aucune question.")

    # ================================================================== cabinets-suite.md (nouveau)
    cs = trouver(entrees, R + 'cabinets-suite.md', 'nouveau')

    # T7-4 : un cabinet dont le départ a pris effet n'est plus actif, même avant que la tâche passe sa société
    # « Résiliée » (l. 48)
    remplacer(cs,
              "la naissance étant refusée depuis l'effet d'un départ jusqu'à la réactivation, même avant que la tâche "
              "passe la société « Résiliée » ;",
              "un cabinet dont le départ a pris effet n'étant plus actif (voir `cabinets.md`), même avant que la tâche "
              "passe sa société « Résiliée », jusqu'à sa réactivation ;")

    # T7-2 (b) : la naissance d'un lien nouveau avec le même client met d'abord fin au lien du départ (l. 48)
    remplacer(cs,
              "la liste de ses clients liés comprise, le tient pour fini ; l'instant de la naissance d'un lien",
              "la liste de ses clients liés comprise, le tient pour fini ; la naissance d'un lien nouveau entre ce cabinet "
              "et ce client met d'abord fin à ce lien du départ, dans la transaction de cette naissance, comme le ferait "
              "la tâche, avec les effets d'une fin décidée du côté du cabinet, puis relie le dossier de ce client au lien "
              "nouveau, dans l'ordre des verrous (voir « Tables de la base, suite », « Verrous d'un dossier ») ; "
              "l'instant de la naissance d'un lien")

    # T7-2 et T7-4 : tests du départ (l. 64)
    remplacer(cs,
              "un lien né après la réactivation et ceux d'un cabinet jamais passé « Résiliée » restant ouverts au "
              "cabinet, chaque invitation et demande « Close » ;",
              "un lien né après la réactivation et ceux d'un cabinet jamais passé « Résiliée » restant ouverts au "
              "cabinet, une écriture de production et une ligne d'« Honoraires à facturer » du cabinet sur le dossier "
              "d'un lien du départ que la tâche n'a pas encore fini refusées, même par une requête forgée, une réponse "
              "du client à une question de ce dossier acceptée tant que ce lien n'est pas fini, et un lien nouveau avec ce client qui met d'abord fin au lien du départ, puis relie son "
              "dossier, sans erreur technique, chaque invitation et demande « Close » ;")
    remplacer(cs,
              "et, au premier instant du lendemain du jour d'effet, la tâche pas encore passée, la naissance refusée par "
              "chaque chemin, la date du départ",
              "et, au premier instant du lendemain du jour d'effet, la tâche pas encore passée, la naissance refusée par "
              "chaque chemin, et une facture du cabinet permise au dernier instant du jour d'effet et refusée au premier "
              "instant du lendemain, la tâche pas encore passée, avec le message de son propre état, la date du départ")

    # T7-4 et T7-2 : tests de concurrence (l. 66)
    remplacer(cs,
              "ajout de « Votre comptable » sur une invitation « En attente »), sans interblocage, confirmation du départ",
              "ajout de « Votre comptable » sur une invitation « En attente »), sans interblocage, départ et facture au "
              "jour d'effet, la facture émise ou refusée selon l'ordre, confirmation du départ")
    remplacer(cs,
              "le lien neuf gardé sans aucun avis du départ et les liens du départ tous finis, sans interblocage ni écart "
              "à la nuit,",
              "le lien neuf gardé sans aucun avis du départ et les liens du départ tous finis, sans interblocage ni écart "
              "à la nuit, réactivation d'un cabinet parti, puis naissance d'un lien nouveau avec un client dont le lien "
              "du départ n'est pas encore fini, et tâche du départ, le lien du départ fini une seule fois, sans "
              "interblocage,")

    raison(cs,
           "Tour 7 : (T7-4) l. 48 : un cabinet dont le départ a pris effet n'est plus actif (`cabinets.md`), même avant "
           "que la tâche passe sa société « Résiliée », jusqu'à sa réactivation : le jour d'effet est la date de fin "
           "annoncée au client (« prendra fin ce jour-là », puis « a pris fin le JJ/MM/AAAA »), mais la société du "
           "cabinet n'est écrite « Résiliée » que par la tâche, qui passe après ; le cabinet, encore actif dans cet "
           "intervalle, pouvait émettre une facture datée du lendemain, après la fin annoncée, contre E1, version "
           "stricte, et la l. 50 (« au jour où le départ prend effet, sa société passe en lecture seule ») ; une seule "
           "définition suffit : le serveur exige déjà un cabinet actif et vérifié pour toute fiche et toute facture "
           "(l. 21) et `cabinets.md` un cabinet actif pour toute lecture et tout geste chez le client, et la l. 22 dit "
           "le message ; la naissance, qui relit qu'il est actif, reste refusée ; c'est la remarque R1 de "
           "`reponses-tour6.md`, réglée ; test au départ (l. 64) : une facture permise au dernier instant du jour "
           "d'effet et refusée au premier instant du lendemain, la tâche pas encore passée, avec le message de son "
           "propre état ; test de concurrence (l. 66) : « départ et facture au jour d'effet », que `proposition.md` "
           "annonçait sans règle, la facture émise ou refusée selon l'ordre ; (T7-2) l. 48 : après une réactivation, la "
           "liste tient pour non lié un client dont le lien du départ n'est pas encore fini, si bien que le cabinet "
           "peut l'inviter, l'invitation devenant une demande de rattachement ; si le client acceptait avant la tâche, "
           "l'index unique partiel « au plus un lien actif » (`cabinets.md` l. 42) et l'unicité (societe_id, siren) des "
           "dossiers s'y opposaient, le dossier encore « lié » n'étant pas relié (`equipe-du-cabinet.md` l. 61) et "
           "`cabinets.md` l. 41 ne faisant finir le lien précédent que par le lien d'un autre cabinet : le cas finissait "
           "en erreur technique ; la naissance d'un lien nouveau entre ce cabinet et ce client met donc d'abord fin à ce "
           "lien du départ, comme le ferait la tâche, avec les effets d'une fin décidée du côté du cabinet, puis relie "
           "le dossier, dans l'ordre des verrous (`tables-de-la-base-suite.md`, « Verrous d'un dossier ») : c'est "
           "`cabinets.md` l. 41 étendu au même cabinet ; la tâche, qui ne finit que les liens actifs, passe ensuite ce "
           "lien sans y toucher ; écart de la lettre : « dans la transaction de cette naissance » au lieu de « dans sa "
           "propre transaction », que la même ligne emploie pour la transaction de chaque lien de la tâche ; l'autre "
           "voie, refuser la naissance avec un message au cabinet et au client, n'est pas prise : elle laisserait au "
           "client et au cabinet un geste à refaire, et la voie prise ne fait que ce que la tâche aurait fait quelques "
           "minutes plus tard, sans changer aucune décision de l'éditeur ni toucher à l'argent ou au droit d'un tiers ; "
           "tests au départ (l. 64) : une écriture de production et une ligne d'« Honoraires à facturer » du cabinet "
           "refusées sur le dossier d'un lien du départ que la tâche n'a pas encore fini, même par une requête forgée, "
           "une réponse du client acceptée tant que ce lien n'est pas fini, de l'autre côté de la limite, et un lien nouveau avec ce client qui met d'abord fin au lien du départ, puis "
           "relie son dossier, sans erreur technique ; test de concurrence (l. 66) : réactivation, puis naissance d'un "
           "lien nouveau avec un client dont le lien du départ n'est pas encore fini, et tâche du départ, le lien du "
           "départ fini une seule fois, sans interblocage ; décisions techniques, sans argent ni droit d'un tiers : aucune "
           "question.")

    # ================================================================== isolation-cabinets.md l. 44 (entrée nouvelle, T7-1)
    rel = R + 'isolation-cabinets.md'
    if any(e['fichier'] == rel and e['ligne'] == 44 for e in entrees):
        sys.exit('isolation-cabinets.md l. 44 : une entrée existe déjà')
    avant44 = ligne_du_depot(rel, 44)
    if not avant44.startswith("    - même quand son cabinet n'est plus vérifié ou n'est plus actif, la liste de ses liens"):
        sys.exit('isolation-cabinets.md l. 44 : ligne inattendue')
    apres44 = avant44
    ancien = "(dénomination, SIREN, date du lien)"
    if apres44.count(ancien) != 1:
        sys.exit('isolation-cabinets.md l. 44 : passage introuvable')
    apres44 = apres44.replace(
        ancien,
        "(dénomination, SIREN, date du lien et instant de la naissance du lien, " + RENVOI_INSTANTS + ")")
    marque = "(décision de Claude, option recommandée)."
    if not apres44.endswith(marque):
        sys.exit('isolation-cabinets.md l. 44 : marque inattendue')
    apres44 = apres44[:-len(marque)] + "(décision de Claude, option recommandée ; instant de la naissance : décision de Claude)."
    entrees.append({
        'fichier': rel,
        'ligne': 44,
        'avant': avant44,
        'apres': apres44,
        'raison': (
            "Tour 7 : (T7-1) entrée ajoutée par la correction du tour 7 : la liste des liens actifs que lit le "
            "propriétaire d'un cabinet, même quand son cabinet n'est plus vérifié ou n'est plus actif, est remplacée sur "
            "place ; depuis T6-1, la liste des clients liés du cabinet tient pour fini un lien né avant le dernier "
            "passage « Résiliée » de sa société (`cabinets-suite.md`, « Verrous du départ ») : elle lit donc, sur la "
            "ligne de chaque lien, qui appartient à la société cliente (`isolation-et-lectures.md` l. 46), l'instant de "
            "sa naissance, que la liste des champs ne nommait pas ; par la raison même de T6-4 (`isolation-et-lectures.md` "
            "l. 57 : lecture limitée aux champs nécessaires), il y est nommé ; l'instant du passage est sur la ligne de "
            "la société du cabinet, lue dans son propre contexte ; la marque d'avant reste, et la partie nouvelle porte "
            "la sienne ; décision technique : aucune question."),
        'questions': [],
    })

    # ================================================================== contrôles
    if len(entrees) != n_avant + 1:
        sys.exit('le nombre des entrées n\'est pas 89')
    if [(e['fichier'], e['ligne'], e['avant']) for e in entrees[:n_avant]] != avants:
        sys.exit('un « avant » a changé')
    for e in entrees:
        if e['ligne'] == 'nouveau' or e['fichier'] == 'CLAUDE.md':
            continue
        if '\n' in e['apres']:
            sys.exit(f"saut de ligne dans {e['fichier']}:{e['ligne']}")
    with open(SORTIE, 'w', encoding='utf-8') as f:
        json.dump(entrees, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print(f'{len(entrees)} entrées écrites dans {SORTIE}')


if __name__ == '__main__':
    main()
