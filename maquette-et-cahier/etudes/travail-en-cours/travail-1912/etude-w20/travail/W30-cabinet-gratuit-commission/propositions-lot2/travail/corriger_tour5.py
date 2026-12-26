"""Correction du tour 5 de la proposition du lot 2 de W30.

Usage : python3 -I corriger_tour5.py
  Lit avant-correction-tour5/proposition.json (copie d'avant, jamais changée) et écrit proposition.json.
  Chaque remplacement est exact et unique ; la raison de chaque entrée changée dit « Tour 5 : (T5-n) … », T5-1 à T5-3
  étant les trois défauts de la relecture du tour 5, dans l'ordre de sa liste (V4-1 à V4-3 de verification-tour4.md).
  Aucune entrée n'est ajoutée : la proposition garde ses 87 entrées ; seules les deux entrées « nouveau »
  (tables-de-la-base-suite.md et cabinets-suite.md) changent, dans leur « apres » et leur « raison ».
  Ne relance jamais corriger_tour4.py ni un script plus ancien : ils repartiraient d'une copie plus ancienne.
"""

import json
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
DOSSIER = os.path.dirname(ICI)
sys.path.insert(0, ICI)
from corr_base import trouver, remplacer, raison  # noqa: E402

SOURCE = os.path.join(DOSSIER, 'avant-correction-tour5', 'proposition.json')
SORTIE = os.path.join(DOSSIER, 'proposition.json')

R = '.claude/rules/'

FIN_TESTS_TABLES = (
    "la vigilance d'une relation en cours gardée après l'échéance de l'ancienne, l'ancienne effacée à son terme "
    "(décision de Claude, option recommandée).")

INSTANTS = (
    "- Instants du départ d'un cabinet : la ligne de la société d'un cabinet dans `societes` porte l'instant de son "
    "dernier passage « Résiliée », nul si elle n'est jamais passée « Résiliée », gardé à sa réactivation et remplacé "
    "par un passage suivant ; la ligne d'un lien dans `liens_cabinet` porte l'instant où le lien est né, celui de son "
    "rattachement quand il vient d'une déclaration, nul tant que la ligne n'est qu'une déclaration, écrit une seule "
    "fois et distinct de son `created_at` ; chacun en `timestamptz` à la microseconde, écrit par le geste lui-même, "
    "sans heure par défaut en base, à l'horloge de la base (`clock_timestamp()`), pris après le verrou de la ligne de "
    "la société du cabinet, en partage pour la naissance, en écriture pour le passage, si bien que l'ordre des deux "
    "verrous, qui s'excluent, donne l'ordre des deux instants ; la tâche du départ ne finit que les liens actifs dont "
    "l'instant de naissance précède celui du passage (voir `cabinets-suite.md`, « Verrous du départ ») (décision de "
    "Claude).")


def main():
    entrees = json.load(open(SOURCE, encoding='utf-8'))
    n_avant = len(entrees)
    avants = [(e['fichier'], e['ligne'], e['avant']) for e in entrees]

    # ================================================================== tables-de-la-base-suite.md (nouveau)
    ts = trouver(entrees, R + 'tables-de-la-base-suite.md', 'nouveau')

    # T5-1 : la ligne de la société du cabinet verrouillée en écriture se prend en FOR NO KEY UPDATE
    remplacer(ts,
              "(voir « Isolation des sociétés et des établissements, lectures permises hors portée », « relit, dans sa "
              "transaction, la ligne du lien ») ; le dossier, table de niveau Cabinet",
              "(voir « Isolation des sociétés et des établissements, lectures permises hors portée », « relit, dans sa "
              "transaction, la ligne du lien ») ; de même, la ligne de la société du cabinet que verrouillent en "
              "écriture « Quitter PILIQI », son annulation, la tâche qui applique le départ ou la révocation, la levée "
              "de sa suspension et sa réactivation (voir `cabinets-suite.md`, « Verrous du départ ») se prend en "
              "`FOR NO KEY UPDATE`, aucun de ces gestes ne changeant son `id` ni son `type` ; le dossier, table de "
              "niveau Cabinet")

    # T5-2 : les deux instants du départ, déclarés à la fin du fichier (les numéros des lignes citées ne bougent pas)
    if not ts['apres'].endswith(FIN_TESTS_TABLES + '\n'):
        sys.exit('tables-de-la-base-suite.md : fin du fichier inattendue')
    ts['apres'] = ts['apres'] + INSTANTS + '\n'

    raison(ts,
           "Tour 5 : (T5-1) T4-1 étendu à la société du cabinet : « Quitter PILIQI », son annulation, la tâche qui "
           "applique le départ ou la révocation, la levée de la suspension et la réactivation verrouillent en écriture "
           "la ligne de la société du cabinet, et une ligne d'une table de niveau Cabinet, par sa clé (societe_id, "
           "type_societe) → societes (id, type) (`tables-de-la-base.md` l. 39), ou du journal d'audit de la société "
           "(`emails-audit-fichiers.md` l. 38) y vérifie sa clé en `FOR KEY SHARE`, que seul `FOR UPDATE` bloque ; pris "
           "en `FOR UPDATE`, ce verrou pourrait interbloquer la réactivation, ou la levée de la suspension, qui tient "
           "la société du cabinet puis attend chaque dossier (l. 24), avec une transaction de la tâche du départ, ou "
           "une fin de lien décidée du côté du client, qui tient la société cliente, le lien et le dossier puis écrit "
           "une ligne qui vise la société du cabinet, et la tâche du départ, qui tient la société du cabinet puis "
           "attend les invitations et demandes ouvertes, avec un retrait d'invitation ou un refus de demande par le "
           "cabinet, qui tient l'invitation ou la demande puis écrit une ligne qui vise la société du cabinet ; "
           "PostgreSQL rendrait alors une erreur technique ; `FOR NO KEY UPDATE` laisse passer ces vérifications et "
           "exclut toujours le `FOR SHARE` de la naissance d'un lien, celui de l'envoi, qui relit le cabinet actif "
           "sous verrou, et le verrou partagé de la vente du propriétaire (documentation de PostgreSQL, « Explicit "
           "Locking », table des verrous de ligne) ; aucun de ces gestes ne change `id` ni `type` ; l'autre voie, une "
           "règle pour toute ligne de `societes` verrouillée en écriture, couvrirait aussi la transmission de la "
           "propriété et la correction du SIREN, et déborde donc le lot 2 ; décision technique, sans argent ni droit "
           "d'un tiers : aucune question ; les paires de concurrence sont dans `cabinets-suite.md` (« Tests ») ; "
           "(T5-2) « Instants du départ d'un cabinet », ajouté à la fin du fichier pour que les numéros de ligne "
           "cités ne bougent pas : le critère « liens nés avant que la société du cabinet passe « Résiliée » » "
           "(`cabinets-suite.md`, « Verrous du départ ») demande deux instants durables, que rien ne fixait ; avec "
           "`now()`, l'heure du début de la transaction, une naissance qui tient déjà le verrou partagé quand la tâche "
           "commence porterait un instant plus tard que le passage, et la tâche ne finirait jamais ce lien, contre K5 "
           "et « un cabinet réactivé ne retrouve aucun lien », et une naissance qui n'obtient ce verrou qu'après une "
           "réactivation porterait un instant plus tôt que le passage, et la tâche finirait ce lien neuf ; pris à "
           "l'horloge de la base (`clock_timestamp()`), une seule horloge, après le verrou de la ligne de la société "
           "du cabinet, que la naissance prend en partage et le passage en écriture, les deux instants suivent l'ordre "
           "des deux verrous, qui s'excluent ; à la microseconde, parce qu'à la seconde (`timestamptz(0)`) une "
           "naissance et le passage de la même seconde seraient égaux et le lien né juste avant le passage resterait ; "
           "l'instant de la naissance est distinct de `created_at`, que l'application remplit à son heure ; pour un lien né "
           "du rattachement d'une déclaration, qui partage la table des liens (`cabinets.md`, « au plus un lien actif "
           "ou une déclaration en cours », et « la déclaration devient d'elle-même son lien »), c'est l'instant du "
           "rattachement, écrit une seule fois, la ligne d'une simple déclaration n'en portant aucun : une déclaration "
           "faite avant le départ et rattachée après une réactivation n'est donc pas finie ; seule la ligne de la "
           "société d'un cabinet porte l'instant du passage ; le geste "
           "écrit lui-même chaque instant, aucune heure par défaut en base (`outillage.md` l. 42) ; l'instant du "
           "passage reste après une réactivation, si bien que le critère se relit si la tâche s'arrête puis reprend, "
           "et un passage suivant le remplace, un second départ finissant les liens nés avant lui ; les tests ne "
           "comparent que l'ordre de deux instants de la base, sans dépendre de l'heure réelle (`outillage.md` l. 66) "
           "; l'autre voie, noter les liens du départ dans la transaction du passage, ajouterait une écriture sur "
           "chaque lien prise à rebours de l'ordre de « Verrous d'un dossier » (société cliente, société du cabinet, "
           "lien) ; décision technique, sans argent ni droit d'un tiers : aucune question.")

    # ================================================================== cabinets-suite.md (nouveau)
    cs = trouver(entrees, R + 'cabinets-suite.md', 'nouveau')

    # T5-3 : la naissance ne relit la date du départ que s'il n'a pas encore pris effet
    remplacer(cs,
              "et relit qu'il est actif et la date de son départ s'il est confirmé ;",
              "et relit qu'il est actif et la date de son départ s'il est confirmé et n'a pas encore pris effet ;")

    # T5-2 : les instants qui portent le critère des liens du départ
    remplacer(cs,
              "; un lien né après une réactivation n'est jamais touché (décision de Claude, option recommandée).",
              "; un lien né après une réactivation n'est jamais touché ; l'instant de la naissance d'un lien et celui "
              "du passage « Résiliée » se prennent à l'horloge de la base (`clock_timestamp()`), chacun après le verrou "
              "de la ligne de la société du cabinet, et celui du passage reste gardé après une réactivation (voir "
              "« Tables de la base, suite », « Instants du départ d'un cabinet ») (décision de Claude, option "
              "recommandée).")

    # T5-3 : l'avis à la naissance d'un lien, borné au départ qui n'a pas encore pris effet
    remplacer(cs,
              "le propriétaire de tout client lié après la confirmation lit le premier de ces avis à la naissance du "
              "lien",
              "le propriétaire de tout client lié après la confirmation et avant que le départ prenne effet lit le "
              "premier de ces avis à la naissance du lien")

    # T5-2 et T5-3 : tests du départ (l. 64)
    remplacer(cs,
              "chaque lien fini dans sa propre transaction, chaque invitation et demande « Close » ; un client lié "
              "après la confirmation, par chaque chemin, prévenu à la naissance du lien,",
              "chaque lien fini dans sa propre transaction, la tâche arrêtée puis reprise après une réactivation ne "
              "finissant que les liens nés avant le passage « Résiliée », chaque invitation et demande « Close » ; un "
              "client lié après la confirmation et avant que le départ prenne effet, le jour d'effet compris, par "
              "chaque chemin, prévenu à la naissance du lien,")

    # T5-1 et T5-2 : paires de concurrence (l. 66)
    remplacer(cs,
              "réactivation d'un cabinet parti pendant la tâche du départ, puis naissance d'un lien, le lien neuf gardé "
              "sans aucun avis du départ et les liens du départ tous finis, sans écart à la nuit,",
              "réactivation d'un cabinet parti pendant la tâche du départ, puis naissance d'un lien, le lien neuf gardé "
              "sans aucun avis du départ et les liens du départ tous finis, sans interblocage ni écart à la nuit, tâche "
              "du départ et retrait d'une invitation ou refus d'une demande par le cabinet, levée de la suspension du "
              "cabinet et fin d'un lien décidée du côté du client, sans interblocage, tâche du départ et naissance d'un "
              "lien qui tient déjà le verrou partagé de la société du cabinet, ce lien fini par la tâche,")

    # la raison du tour 4 se fiait à un renvoi qui ne vaut que pour l'avis du jour d'effet
    remplacer(cs,
              "son client ne reçoit aucun avis du départ (l. 52 renvoie à « Verrous du départ »)",
              "son client ne reçoit aucun avis du départ (l. 48 et 52 : voir Tour 5, T5-3)",
              cle='raison')

    raison(cs,
           "Tour 5 : (T5-1) paires de concurrence, sans interblocage, la ligne de la société du cabinet que "
           "verrouillent en écriture « Quitter PILIQI », son annulation, la tâche du départ ou de la révocation, la "
           "levée de la suspension et la réactivation se prenant en `FOR NO KEY UPDATE` (`tables-de-la-base-suite.md`, "
           "« Verrous d'un dossier ») : la réactivation pendant la tâche du départ, désormais « sans interblocage ni "
           "écart à la nuit », la tâche du départ et un retrait d'invitation ou un refus de demande par le cabinet, et "
           "la levée de la suspension du cabinet et une fin de lien décidée du côté du client, course que la relecture "
           "nomme avec les deux autres ; (T5-2) l. 48 : l'instant de la naissance d'un lien et celui du passage "
           "« Résiliée » se prennent à l'horloge de la base (`clock_timestamp()`), chacun après le verrou de la ligne "
           "de la société du cabinet, celui du passage restant gardé après une réactivation : l'ordre des deux "
           "verrous, qui s'excluent, donne l'ordre des deux instants, et le critère se relit si la tâche s'arrête puis "
           "reprend ; la clause suit « un lien né après une réactivation n'est jamais touché », au lieu d'être mise "
           "juste après « Résiliée », pour que « chacun dans sa propre transaction, qui verrouille la société "
           "cliente » reste attaché aux liens ; les deux colonnes sont déclarées dans `tables-de-la-base-suite.md` "
           "(« Instants du départ d'un cabinet ») ; tests : en concurrence (l. 66), la tâche du départ et une "
           "naissance qui tient déjà le verrou partagé de la société du cabinet, ce lien fini par la tâche ; au départ "
           "(l. 64), la tâche arrêtée puis reprise après une réactivation, qui ne finit que les liens nés avant le "
           "passage ; (T5-3) l'avis à la naissance d'un lien n'est dû que pour un départ confirmé qui n'a pas encore "
           "pris effet : l. 48, « s'il est confirmé et n'a pas encore pris effet », et l. 52, « lié après la "
           "confirmation et avant que le départ prenne effet » ; la relecture proposait « avant le jour d'effet », mais "
           "le départ prend effet à la fin du jour choisi (l. 47) : un client lié ce jour-là, dont le lien finit le "
           "soir même, doit être prévenu, comme les pages qui disent la date jusqu'au jour d'effet, et la borne est "
           "celle de la l. 48 ; un client lié après une réactivation ne lit plus d'avis à la naissance, ce que teste "
           "déjà la l. 66 ; la raison du tour 4 disait à tort que la l. 52 suivait la l. 48 pour cet avis : son renvoi "
           "à « Verrous du départ » ne vaut que pour l'avis du jour d'effet ; test au départ (l. 64) : un client lié "
           "après la confirmation et avant que le départ prenne effet, le jour d'effet compris, prévenu à la "
           "naissance.")

    if len(entrees) != n_avant:
        sys.exit('le nombre des entrées a changé')
    if [(e['fichier'], e['ligne'], e['avant']) for e in entrees] != avants:
        sys.exit('un « avant » a changé')
    with open(SORTIE, 'w', encoding='utf-8') as f:
        json.dump(entrees, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print(f'{len(entrees)} entrées écrites dans {SORTIE}')


if __name__ == '__main__':
    main()
