"""Tour 7 : met à jour textes_proposition.py et ecrire_proposition_md.py depuis leurs copies d'avant
(avant-correction-tour7/textes_proposition.py et avant-correction-tour7/ecrire_proposition_md.py).

Usage : python3 -I corriger_textes_tour7.py
Chaque remplacement est exact et unique. La section des corrections du tour 7 est dans textes_tour7.py.
"""

import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
D = os.path.dirname(ICI)
AVANT = os.path.join(D, 'avant-correction-tour7')


def rempl(t, ancien, nouveau):
    n = t.count(ancien)
    if n != 1:
        sys.exit(f'« {ancien[:80]} » trouvé {n} fois')
    return t.replace(ancien, nouveau)


# ====================================================================== textes_proposition.py
t = open(os.path.join(AVANT, 'textes_proposition.py'), encoding='utf-8').read()

# --- Couverture : une ligne nouvelle pour isolation-cabinets.md l. 44 (T7-1)
t = rempl(t,
          "`couverture-lot2.tsv` a 987 lignes, chacune avec son point ou sa raison : 670 lignes « laissée », chacune avec "
          "sa raison, 310 lignes qui citent un ou plusieurs points du plan, 5 lignes « correction du tour 1 » et 2 lignes "
          "« correction du tour 6 ».",
          "`couverture-lot2.tsv` a 988 lignes, chacune avec son point ou sa raison : 670 lignes « laissée », chacune avec "
          "sa raison, 310 lignes qui citent un ou plusieurs points du plan, 5 lignes « correction du tour 1 », 2 lignes "
          "« correction du tour 6 » et 1 ligne « correction du tour 7 ».")
t = rempl(t,
          "Le tour 6 en ajoute une : `isolation-et-lectures.md` l. 51, que la couverture laissait ; ses deux lignes de "
          "couverture citent la correction.",
          "Le tour 6 en ajoute une : `isolation-et-lectures.md` l. 51, que la couverture laissait ; ses deux lignes de "
          "couverture citent la correction. Le tour 7 en ajoute une : `isolation-cabinets.md` l. 44, qu'aucune ligne de "
          "couverture ne citait ; une ligne nouvelle, « correction du tour 7 », la cite.")

# --- Dossier au lien terminé (T7-2)
t = rempl(t,
          "le rattachement du foyer à un autre dossier lié, l'effacement que demande « Effacer maintenant » et les "
          "effacements à leur terme.",
          "le rattachement du foyer à un autre dossier lié, l'effacement que demande « Effacer maintenant » et les "
          "effacements à leur terme ; il refuse de même ces écritures, avec les mêmes exceptions, hors celles d'un compte "
          "de la société cliente, pour un dossier encore lié dont le lien est né avant le dernier passage « Résiliée » de "
          "la société du cabinet, d'après l'instant de la naissance de ce lien que le dossier recopie.")

# --- Verrous du départ (T7-4, T7-2)
t = rempl(t,
          "et relit la date d'un départ confirmé qui n'a pas encore pris effet, la naissance étant refusée depuis l'effet "
          "d'un départ jusqu'à la réactivation, même avant que la tâche passe la société « Résiliée » ;",
          "et relit qu'il est actif et la date d'un départ confirmé qui n'a pas encore pris effet, un cabinet dont le "
          "départ a pris effet n'étant plus actif, même avant que la tâche passe sa société « Résiliée », jusqu'à sa "
          "réactivation ;")
t = rempl(t,
          "(`verrouiller_lien_actif` ne le rend pas, la relecture du lien le tient pour fini) ;",
          "(`verrouiller_lien_actif` ne le rend pas, la relecture du lien le tient pour fini), et la naissance d'un lien "
          "nouveau entre ce cabinet et ce client met d'abord fin à ce lien du départ, dans la transaction de cette "
          "naissance, avec les effets d'une fin décidée du côté du cabinet, puis relie le dossier ;")

# --- Instants du départ d'un cabinet (T7-2, T7-3, T7-1)
t = rempl(t,
          "en partage pour la naissance, en écriture pour le passage ; contrainte nommée qui exige l'instant de la "
          "naissance sur toute ligne qui n'est pas une déclaration et l'interdit sur une déclaration, déclencheur nommé "
          "qui refuse de le changer une fois écrit, contrainte nommée qui interdit l'instant du passage sur une société "
          "qui n'est pas un cabinet ;",
          "en partage pour la naissance, en écriture pour le passage ; le dossier recopie l'instant de la naissance de son "
          "lien, la même valeur, dans la transaction du lien et à chaque reliaison ; contrainte nommée qui exige "
          "l'instant de la naissance sur toute ligne qui n'est pas une déclaration et l'interdit sur une déclaration, "
          "déclencheur nommé qui refuse de le changer une fois écrit, déclencheur nommé qui refuse de changer la copie "
          "du dossier hors d'une reliaison, contrainte nommée qui interdit l'instant du passage sur une société qui n'est "
          "pas un cabinet, déclencheur nommé qui refuse qu'un cabinet passe « Résiliée » sans que l'instant de ce passage "
          "soit écrit dans la même transaction, ainsi que l'effacement de cet instant ou son changement hors d'un tel "
          "passage ;")
t = rempl(t,
          "l'instant de la naissance est nommé parmi les champs que lisent la tâche du départ, la garde « client lié » et "
          "cette relecture (`isolation-cabinets.md` l. 39 et 81, `isolation-et-lectures.md` l. 51).",
          "l'instant de la naissance est nommé parmi les champs que lisent la tâche du départ, la garde « client lié », "
          "cette relecture, la liste des liens actifs du propriétaire du cabinet et la naissance d'un lien nouveau après "
          "une réactivation, qui lit aussi l'instant du passage (`isolation-cabinets.md` l. 39, 44 et 81, "
          "`isolation-et-lectures.md` l. 51).")

# --- Tests : départ et révocation du cabinet (T7-2, T7-4)
t = rempl(t,
          "un lien né après la réactivation et ceux d'un cabinet jamais passé « Résiliée » restant ouverts au cabinet, "
          "chaque invitation et demande « Close », chaque client prévenu",
          "un lien né après la réactivation et ceux d'un cabinet jamais passé « Résiliée » restant ouverts au cabinet, "
          "une écriture de production et une ligne d'« Honoraires à facturer » du cabinet sur le dossier d'un lien du "
          "départ que la tâche n'a pas encore fini refusées, même par une requête forgée, une réponse du client "
          "acceptée tant que ce lien n'est pas fini, un lien nouveau avec ce client "
          "qui met d'abord fin au lien du départ, puis relie son dossier, sans erreur technique, chaque invitation et "
          "demande « Close », chaque client prévenu")
t = rempl(t,
          "la naissance refusée par chaque chemin, la date du départ sur les pages où un lien se décide,",
          "la naissance refusée par chaque chemin, une facture du cabinet permise au dernier instant du jour d'effet et "
          "refusée au premier instant du lendemain, la tâche pas encore passée, avec le message de son propre état, la "
          "date du départ sur les pages où un lien se décide,")

# --- Tests : concurrence (T7-2, T7-4)
t = rempl(t,
          "le lien neuf gardé sans avis du départ et les liens du départ tous finis, sans interblocage ni écart ;",
          "le lien neuf gardé sans avis du départ et les liens du départ tous finis, sans interblocage ni écart ; "
          "réactivation, puis naissance d'un lien nouveau avec un client dont le lien du départ n'est pas encore fini, et "
          "tâche du départ, le lien du départ fini une seule fois, sans interblocage ;")
t = rempl(t,
          "deux notes de la même répartition ; départ et facture au jour d'effet.",
          "deux notes de la même répartition ; départ et facture au jour d'effet, la facture émise ou refusée selon "
          "l'ordre.")

open(os.path.join(ICI, 'textes_proposition.py'), 'w', encoding='utf-8').write(t)
print('textes_proposition.py écrit')

# ====================================================================== ecrire_proposition_md.py
e = open(os.path.join(AVANT, 'ecrire_proposition_md.py'), encoding='utf-8').read()
e = rempl(e,
          "import textes_tour6 as T6  # noqa: E402\n",
          "import textes_tour6 as T6  # noqa: E402\n"
          "import textes_tour7 as T7  # noqa: E402\n")
# l'entrée ajoutée par le tour 7 a son propre point, et ne compte pas parmi celles du tour 1
e = rempl(e,
          "        elif e['raison'].startswith('Tour 6'):\n"
          "            ids.append('correction du tour 6, hors plan')\n",
          "        elif e['raison'].startswith('Tour 6'):\n"
          "            ids.append('correction du tour 6, hors plan')\n"
          "        elif e['raison'].startswith('Tour 7'):\n"
          "            ids.append('correction du tour 7, hors plan')\n")
e = rempl(e,
          "    n_t1 = len(entrees) - n_g1 - n_g2 - n_t6\n",
          "    n_t7 = sum(1 for e in entrees if e['raison'].startswith('Tour 7'))\n"
          "    n_t1 = len(entrees) - n_g1 - n_g2 - n_t6 - n_t7\n")
e = rempl(e,
          "(voir « Corrections du tour 1 »), et {n_t6} par la correction du tour 6 (`isolation-et-lectures.md` l. 51, "
          "voir « Corrections du tour 6 »).')\n",
          "(voir « Corrections du tour 1 »), {n_t6} par la correction du tour 6 (`isolation-et-lectures.md` l. 51, "
          "voir « Corrections du tour 6 ») et {n_t7} par la correction du tour 7 (`isolation-cabinets.md` l. 44, voir "
          "« Corrections du tour 7 »).')\n")
e = rempl(e,
          "    w(T6.CORRECTIONS_TOUR6)\n    w('')\n",
          "    w(T6.CORRECTIONS_TOUR6)\n    w('')\n"
          "    w('## Corrections du tour 7')\n    w('')\n"
          "    w(T7.CORRECTIONS_TOUR7)\n    w('')\n")
e = rempl(e,
          "« Tour 6 : … » ce que la correction du tour 6 y a changé ou ajouté (défauts T6-1 à T6-6).",
          "« Tour 6 : … » ce que la correction du tour 6 y a changé ou ajouté (défauts T6-1 à T6-6), « Tour 7 : … » ce "
          "que la correction du tour 7 y a changé ou ajouté (défauts T7-1 à T7-4).")
open(os.path.join(ICI, 'ecrire_proposition_md.py'), 'w', encoding='utf-8').write(e)
print('ecrire_proposition_md.py écrit')
