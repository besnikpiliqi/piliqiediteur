"""Tour 4 : met à jour textes_proposition.py depuis sa copie d'avant (avant-correction-tour4/textes_proposition.py).

Usage : python3 -I corriger_textes_tour4.py
Chaque remplacement est exact et unique. La section des corrections du tour 4 est dans textes_tour4.py.
"""

import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
D = os.path.dirname(ICI)
t = open(os.path.join(D, 'avant-correction-tour4', 'textes_proposition.py'), encoding='utf-8').read()


def rempl(ancien, nouveau):
    global t
    n = t.count(ancien)
    if n != 1:
        sys.exit(f'« {ancien[:80]} » trouvé {n} fois')
    t = t.replace(ancien, nouveau)


# --- Verrous du départ (T4-2)
rempl("chaque lien finit dans sa propre transaction, qui verrouille la société cliente, le lien puis le dossier , et "
      "tient le montant à régler de son dossier, sans toucher aux autres dossiers.",
      "seuls les liens nés avant que la société du cabinet passe « Résiliée » finissent, chacun dans sa propre "
      "transaction, qui verrouille la société cliente, le lien puis le dossier, et tient le montant à régler de son "
      "dossier, sans toucher aux autres dossiers ; un lien né après une réactivation n'est jamais touché.")

# --- Verrous d'un dossier (T4-1)
rempl("la ligne de la société dans `place_documents` restant la dernière ; le dossier, table de niveau Cabinet,",
      "la ligne de la société dans `place_documents` restant la dernière ; la ligne de la société cliente que "
      "verrouillent d'abord les gestes qui créent, rattachent ou terminent un lien ou une déclaration se prend en "
      "`FOR NO KEY UPDATE`, qui laisse passer la vérification d'une clé étrangère (`FOR KEY SHARE`) de tout geste du "
      "cabinet lié ou de l'expert-comptable déclaré qui écrit chez le client sous le lien ou la déclaration verrouillés "
      "en partage ; le dossier, table de niveau Cabinet,")

# --- Tests : place des documents (T4-1)
rempl("- **Place des documents** : aucun dépôt du cabinet lié ni de l'expert-comptable déclaré chez une société "
      "suspendue ou résiliée.",
      "- **Place des documents** : aucun dépôt du cabinet lié ni de l'expert-comptable déclaré chez une société "
      "suspendue ou résiliée ; fonction qui verrouille en partage la ligne de la société cliente pour l'envoi du "
      "cabinet lié, permise, refusée à un compte sans lien actif avec cette société et sans sa politique.")

# --- Tests : concurrence (T4-1, T4-2, T4-3)
rempl("fin du lien et envoi d'un document du cabinet chez son client, sans interblocage ; réactivation d'un cabinet "
      "parti pendant la tâche du départ, sans écart ; fermeture d'un établissement et avoir ;",
      "fin du lien et envoi d'un document du cabinet chez son client, sans interblocage ; fin du lien et un message, "
      "une demande de documents, la remise d'un livrable ou d'un FEC ou une CA3 déposée par le cabinet, et fin d'une "
      "déclaration et dépôt de l'expert-comptable déclaré, sans interblocage ; réactivation d'un cabinet parti pendant "
      "la tâche du départ, puis naissance d'un lien, le lien neuf gardé sans avis du départ et les liens du départ "
      "tous finis, sans écart ; fin du lien et fermeture, puis réouverture, d'un établissement où le dossier a une "
      "fiche, sans écart ; fermeture d'un établissement et avoir ;")

open(os.path.join(ICI, 'textes_proposition.py'), 'w', encoding='utf-8').write(t)
print('textes_proposition.py écrit')
