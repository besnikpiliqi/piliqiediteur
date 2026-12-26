"""Tour 6 : met à jour textes_proposition.py et ecrire_proposition_md.py depuis leurs copies d'avant
(avant-correction-tour6/textes_proposition.py et avant-correction-tour6/ecrire_proposition_md.py).

Usage : python3 -I corriger_textes_tour6.py
Chaque remplacement est exact et unique. La section des corrections du tour 6 est dans textes_tour6.py.
"""

import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
D = os.path.dirname(ICI)
AVANT = os.path.join(D, 'avant-correction-tour6')


def rempl(t, ancien, nouveau):
    n = t.count(ancien)
    if n != 1:
        sys.exit(f'« {ancien[:80]} » trouvé {n} fois')
    return t.replace(ancien, nouveau)


# ====================================================================== textes_proposition.py
t = open(os.path.join(AVANT, 'textes_proposition.py'), encoding='utf-8').read()

# --- Couverture : les deux lignes de isolation-et-lectures.md l. 51 citent la correction du tour 6
t = rempl(t,
          "672 lignes « laissée », chacune avec sa raison, 310 lignes qui citent un ou plusieurs points du plan et 5 "
          "lignes « correction du tour 1 ».",
          "670 lignes « laissée », chacune avec sa raison, 310 lignes qui citent un ou plusieurs points du plan, 5 "
          "lignes « correction du tour 1 » et 2 lignes « correction du tour 6 ».")
t = rempl(t,
          "et `vitesse-et-tables-de-totaux.md` l. 19 ; leurs lignes de couverture citent la correction.",
          "et `vitesse-et-tables-de-totaux.md` l. 19 ; leurs lignes de couverture citent la correction. Le tour 6 en "
          "ajoute une : `isolation-et-lectures.md` l. 51, que la couverture laissait ; ses deux lignes de couverture "
          "citent la correction.")

# --- Verrous du départ (T6-1, T6-2)
t = rempl(t,
          "et relit la date d'un départ confirmé qui n'a pas encore pris effet ; « Quitter PILIQI », son annulation et "
          "la tâche du départ la verrouillent en écriture, en `FOR NO KEY UPDATE` ;",
          "et relit la date d'un départ confirmé qui n'a pas encore pris effet, la naissance étant refusée depuis l'effet "
          "d'un départ jusqu'à la réactivation, même avant que la tâche passe la société « Résiliée » ; « Quitter "
          "PILIQI », son annulation et la tâche du départ la verrouillent en écriture, en `FOR NO KEY UPDATE` ;")
t = rempl(t,
          "sans toucher aux autres dossiers ; un lien né après une réactivation n'est jamais touché ; l'instant de la "
          "naissance d'un lien et celui du passage « Résiliée »",
          "sans toucher aux autres dossiers ; un lien né après une réactivation n'est jamais touché ; un lien né avant le "
          "dernier passage « Résiliée » de son cabinet ne s'ouvre plus au cabinet, même avant que la tâche l'ait fini "
          "(`verrouiller_lien_actif` ne le rend pas, la relecture du lien le tient pour fini) ; l'instant de la "
          "naissance d'un lien et celui du passage « Résiliée »")

# --- Verrous d'un dossier (T6-5)
t = rempl(t,
          "- **Verrous d'un dossier** : ordre société cliente, société du cabinet, lien, dossier,",
          "- **Verrous d'un dossier** : ordre société cliente, société du cabinet, invitation ou demande de lien, lien, "
          "dossier,")

# --- Instants du départ d'un cabinet (T6-3, T6-1, T6-4)
t = rempl(t,
          "en partage pour la naissance, en écriture pour le passage ; la tâche du départ ne finit que les liens actifs "
          "nés avant le passage.",
          "en partage pour la naissance, en écriture pour le passage ; contrainte nommée qui exige l'instant de la "
          "naissance sur toute ligne qui n'est pas une déclaration et l'interdit sur une déclaration, déclencheur nommé "
          "qui refuse de le changer une fois écrit, contrainte nommée qui interdit l'instant du passage sur une société "
          "qui n'est pas un cabinet ; la tâche du départ ne finit que les liens actifs nés avant le passage, et "
          "`verrouiller_lien_actif` et la relecture du lien par un compte du cabinet tiennent pour fini, pour le cabinet, "
          "un lien né avant le dernier passage, s'il y en a eu un ; l'instant de la naissance est nommé parmi les champs "
          "que lisent la tâche du départ, la garde « client lié » et cette relecture (`isolation-cabinets.md` l. 39 et "
          "81, `isolation-et-lectures.md` l. 51).")

# --- Tests : départ et révocation du cabinet (T6-1, T6-2)
t = rempl(t,
          "la tâche arrêtée puis reprise après une réactivation ne finissant que les liens nés avant le passage "
          "« Résiliée », chaque invitation et demande « Close », chaque client prévenu à la confirmation, à "
          "l'annulation et au jour d'effet ; un client lié après la confirmation et avant que le départ prenne effet, le "
          "jour d'effet compris, par chaque chemin, prévenu à la naissance du lien,",
          "la tâche arrêtée puis reprise après une réactivation ne finissant que les liens nés avant le passage "
          "« Résiliée », et, entre la réactivation et la reprise, une facture, un message, un dépôt et une lecture du "
          "cabinet sur un lien du départ que la tâche n'a pas encore fini refusés avec le message d'un lien fini, puis ce "
          "lien fini par la tâche, un lien né après la réactivation et ceux d'un cabinet jamais passé « Résiliée » "
          "restant ouverts au cabinet, chaque invitation et demande « Close », chaque client prévenu à la confirmation, "
          "à l'annulation et au jour d'effet ; un client lié après la confirmation et avant que le départ prenne effet, "
          "le jour d'effet compris, par chaque chemin, prévenu à la naissance du lien, et, au premier instant du "
          "lendemain du jour d'effet, la tâche pas encore passée, la naissance refusée par chaque chemin,")

# --- Tests : concurrence (T6-5, T6-6)
t = rempl(t,
          "deux naissances du même SIREN ; départ et naissance d'un lien ; confirmation du départ",
          "deux naissances du même SIREN ; départ et naissance d'un lien, sans interblocage ; confirmation du départ")
t = rempl(t,
          "tâche du départ et naissance d'un lien qui tient déjà le verrou partagé de la société du cabinet, ce lien fini "
          "par la tâche ;",
          "tâche du départ, dont la transaction commence avant celle de la naissance, et naissance d'un lien, jugée au "
          "dernier instant du jour d'effet, qui tient déjà le verrou partagé de la société du cabinet, ce lien fini par "
          "la tâche ; naissance d'un lien dont la transaction commence avant celle du passage « Résiliée » et qui "
          "n'obtient le verrou partagé de la société du cabinet qu'après une réactivation, ce lien gardé par la tâche "
          "qui tourne encore ;")

open(os.path.join(ICI, 'textes_proposition.py'), 'w', encoding='utf-8').write(t)
print('textes_proposition.py écrit')

# ====================================================================== ecrire_proposition_md.py
e = open(os.path.join(AVANT, 'ecrire_proposition_md.py'), encoding='utf-8').read()
e = rempl(e,
          "import textes_tour5 as T5  # noqa: E402\n",
          "import textes_tour5 as T5  # noqa: E402\n"
          "import textes_tour6 as T6  # noqa: E402\n")
# l'entrée ajoutée par le tour 6 a son propre point, et ne compte pas parmi celles du tour 1
e = rempl(e,
          "        elif e['raison'].startswith('Tour 1'):\n"
          "            ids.append('correction du tour 1, hors plan')\n",
          "        elif e['raison'].startswith('Tour 1'):\n"
          "            ids.append('correction du tour 1, hors plan')\n"
          "        elif e['raison'].startswith('Tour 6'):\n"
          "            ids.append('correction du tour 6, hors plan')\n")
e = rempl(e,
          "    n_t1 = len(entrees) - n_g1 - n_g2\n",
          "    n_t6 = sum(1 for e in entrees if e['raison'].startswith('Tour 6'))\n"
          "    n_t1 = len(entrees) - n_g1 - n_g2 - n_t6\n")
e = rempl(e,
          "    w(f'  - Parmi les lignes remplacées, {n_t1} sont des entrées ajoutées par les corrections du tour 1, hors plan "
          "(voir « Corrections du tour 1 »).')\n",
          "    w(f'  - Parmi les lignes remplacées, {n_t1} sont des entrées ajoutées par les corrections du tour 1, hors plan "
          "(voir « Corrections du tour 1 »), et {n_t6} par la correction du tour 6 (`isolation-et-lectures.md` l. 51, "
          "voir « Corrections du tour 6 »).')\n")
e = rempl(e,
          "    w(T5.CORRECTIONS_TOUR5)\n    w('')\n",
          "    w(T5.CORRECTIONS_TOUR5)\n    w('')\n"
          "    w('## Corrections du tour 6')\n    w('')\n"
          "    w(T6.CORRECTIONS_TOUR6)\n    w('')\n")
e = rempl(e,
          "« Tour 5 : … » ce que la correction du tour 5 y a changé (défauts T5-1 à T5-3).",
          "« Tour 5 : … » ce que la correction du tour 5 y a changé (défauts T5-1 à T5-3), « Tour 6 : … » ce que la "
          "correction du tour 6 y a changé ou ajouté (défauts T6-1 à T6-6).")
open(os.path.join(ICI, 'ecrire_proposition_md.py'), 'w', encoding='utf-8').write(e)
print('ecrire_proposition_md.py écrit')
