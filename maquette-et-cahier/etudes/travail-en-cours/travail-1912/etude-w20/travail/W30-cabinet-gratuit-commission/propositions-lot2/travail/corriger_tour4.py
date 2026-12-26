"""Correction du tour 4 de la proposition du lot 2 de W30.

Usage : python3 -I corriger_tour4.py
  Lit avant-correction-tour4/proposition.json (copie d'avant, jamais changée) et écrit proposition.json.
  Chaque remplacement est exact et unique ; la raison de chaque entrée changée dit « Tour 4 : (T4-n) … », T4-1 à T4-3
  étant les trois défauts de la relecture du tour 4, dans l'ordre de sa liste (V3-1 à V3-3 de verification-tour3.md).
  Aucune entrée n'est ajoutée : la proposition garde ses 87 entrées.
  Ne relance jamais corriger_tour3.py ni un script plus ancien : ils repartiraient d'une copie plus ancienne.
"""

import json
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
DOSSIER = os.path.dirname(ICI)
sys.path.insert(0, ICI)
from corr_base import trouver, remplacer, raison  # noqa: E402

SOURCE = os.path.join(DOSSIER, 'avant-correction-tour4', 'proposition.json')
SORTIE = os.path.join(DOSSIER, 'proposition.json')

R = '.claude/rules/'


def main():
    entrees = json.load(open(SOURCE, encoding='utf-8'))
    n_avant = len(entrees)

    # ================================================================== tables-de-la-base-suite.md (nouveau)
    ts = trouver(entrees, R + 'tables-de-la-base-suite.md', 'nouveau')

    # T4-1 : la ligne de la société cliente des gestes d'un lien se prend en FOR NO KEY UPDATE
    remplacer(ts,
              "(voir « Place des documents déposés », « se verrouille en dernier ») ; le dossier, table de niveau Cabinet",
              "(voir « Place des documents déposés », « se verrouille en dernier ») ; la ligne de la société cliente que "
              "verrouillent d'abord les gestes qui créent, rattachent ou terminent un lien ou une déclaration (voir "
              "`cabinets.md`, « verrouille d'abord la ligne de la société ») se prend en `FOR NO KEY UPDATE`, qui laisse "
              "passer la vérification d'une clé étrangère (`FOR KEY SHARE`) de tout geste du cabinet lié ou de "
              "l'expert-comptable déclaré qui écrit chez le client sous le lien ou la déclaration verrouillés en partage "
              "(voir « Isolation des sociétés et des établissements, lectures permises hors portée », « relit, dans sa "
              "transaction, la ligne du lien ») ; le dossier, table de niveau Cabinet")

    # T4-1 : test de la fonction qui verrouille en partage la ligne de la société cliente pour l'envoi
    remplacer(ts,
              "la garde sans la politique de la fonction de verrou du lien, qui refuse ;",
              "la garde sans la politique de la fonction de verrou du lien, qui refuse ; la fonction qui verrouille en "
              "partage la ligne de la société cliente pour l'envoi du cabinet lié, permise, refusée à un compte sans lien "
              "actif avec cette société, et refusée sans sa politique ;")

    raison(ts,
           "Tour 4 : (T4-1) contradiction avec le lot 1 (T3-7), étendue à tous les gestes du cabinet : tout geste d'un "
           "compte du cabinet ou de l'expert-comptable déclaré qui écrit chez le client tient le lien ou la déclaration "
           "en partage (`isolation-et-lectures.md` l. 51), qu'il s'agisse d'un message, d'une demande de documents, de "
           "la remise d'un livrable ou d'un FEC, d'une CA3 déposée ou du dépôt de l'expert-comptable déclaré, et une "
           "ligne qu'il écrit dont la clé étrangère vise la société cliente dans `societes` y prend `FOR KEY SHARE`, "
           "que bloque un `FOR UPDATE`, pendant que la fin du lien ou de la déclaration tient d'abord cette ligne "
           "(`cabinets.md` l. 42) puis attend le lien ; les gestes qui créent, rattachent ou terminent un lien ou une "
           "déclaration la prennent donc en `FOR NO KEY UPDATE`, que traverse la vérification d'une clé étrangère et "
           "qui exclut toujours un autre `FOR NO KEY UPDATE` et le `FOR SHARE` de l'envoi (documentation de "
           "PostgreSQL, « Explicit Locking », table des verrous de ligne) : ces gestes s'excluent encore entre eux, "
           "l'ordre de l'envoi fixé au tour 3 reste, le cycle se ferme pour tout geste sans verrou de plus, et la règle "
           "vaut pour l'expert-comptable déclaré, qui dépose dans l'espace de la société ; la clause de l'envoi ne "
           "change pas, ni `isolation-cabinets.md`, aucune lecture n'étant ajoutée ; test de la fonction qui verrouille "
           "en partage la ligne de la société cliente pour l'envoi (permise, refusée à un compte sans lien actif, "
           "refusée sans sa politique), comme celle du verrou du lien ; les paires de concurrence sont dans "
           "`cabinets-suite.md` (« Tests »).")

    # ================================================================== cabinets-suite.md (nouveau)
    cs = trouver(entrees, R + 'cabinets-suite.md', 'nouveau')

    # T4-2 : la tâche du départ ne finit que les liens nés avant le passage à « Résiliée »
    remplacer(cs,
              "puis met fin à chaque lien dans sa propre transaction, qui verrouille la société cliente, puis le lien, "
              "puis le dossier, et tient son montant à régler, comme toute fin d'un lien, sans toucher aux autres "
              "dossiers (voir « Tables de la base, suite », « Verrous d'un dossier ») (décision de Claude, option "
              "recommandée).",
              "puis met fin aux seuls liens nés avant que la société du cabinet passe « Résiliée », chacun dans sa "
              "propre transaction, qui verrouille la société cliente, puis le lien, puis le dossier, et tient son "
              "montant à régler, comme toute fin d'un lien, sans toucher aux autres dossiers (voir « Tables de la base, "
              "suite », « Verrous d'un dossier ») ; un lien né après une réactivation n'est jamais touché (décision de "
              "Claude, option recommandée).")

    # T4-1, T4-2 et T4-3 : paires de concurrence
    remplacer(cs,
              "fin du lien et envoi d'un document du cabinet chez son client, l'envoi accepté ou refusé selon l'ordre, "
              "sans interblocage, réactivation d'un cabinet parti pendant la tâche du départ, sans écart à la nuit, "
              "fermeture d'un établissement et avoir sur une facture de cet établissement,",
              "fin du lien et envoi d'un document du cabinet chez son client, l'envoi accepté ou refusé selon l'ordre, "
              "fin du lien et un message, une demande de documents, la remise d'un livrable ou d'un FEC ou une CA3 "
              "déposée par le cabinet pour son client, fin d'une déclaration et un dépôt de l'expert-comptable déclaré, "
              "sans interblocage, réactivation d'un cabinet parti pendant la tâche du départ, puis naissance d'un lien, "
              "le lien neuf gardé sans aucun avis du départ et les liens du départ tous finis, sans écart à la nuit, fin "
              "du lien et fermeture, puis fin du lien et réouverture, d'un établissement où le dossier a une fiche, sans "
              "écart à la nuit, fermeture d'un établissement et avoir sur une facture de cet établissement,")

    raison(cs,
           "Tour 4 : (T4-1) paires de concurrence de la fin du lien et d'un message, d'une demande de documents, de la "
           "remise d'un livrable ou d'un FEC ou d'une CA3 déposée par le cabinet, et de la fin d'une déclaration et d'un "
           "dépôt de l'expert-comptable déclaré, sans interblocage, la ligne de la société cliente que tiennent d'abord "
           "les gestes d'un lien se prenant en `FOR NO KEY UPDATE` (`tables-de-la-base-suite.md`, « Verrous d'un "
           "dossier ») ; (T4-2) la tâche du départ ne finit que les liens nés avant que la société du cabinet passe "
           "« Résiliée » : le départ ne vise que les liens qui existent au jour d'effet (K5, E4), et « un cabinet "
           "réactivé ne retrouve aucun lien » (l. 53) veut que ceux-là finissent tous, même après une réactivation le "
           "jour même (`abonnements.md` l. 81) ; aucun lien ne naît tant que la société est « Résiliée », la naissance "
           "relisant que le cabinet est actif, et ce critère se recalcule si la tâche s'arrête puis reprend ; un lien "
           "né après une réactivation n'est jamais touché et son client ne reçoit aucun avis du départ (l. 52 renvoie à "
           "« Verrous du départ ») ; l'autre voie, refuser la réactivation d'un cabinet parti tant qu'un lien du départ "
           "reste à finir, changerait la réactivation le jour même et demanderait une alerte nouvelle et son image ; "
           "test de concurrence de la réactivation pendant la tâche, puis de la naissance d'un lien ; (T4-3) paire de "
           "concurrence de la fin du lien et de la fermeture, puis de la réouverture, d'un établissement où le dossier "
           "a une fiche, sans écart à la nuit, la fin du lien posant la colonne du montant à régler selon l'état des "
           "établissements qu'elle lit (T3-2).")

    if len(entrees) != n_avant:
        sys.exit('le nombre des entrées a changé')
    with open(SORTIE, 'w', encoding='utf-8') as f:
        json.dump(entrees, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print(f'{len(entrees)} entrées écrites dans {SORTIE}')


if __name__ == '__main__':
    main()
