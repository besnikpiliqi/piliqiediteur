"""Tour 5 : met à jour textes_proposition.py et ecrire_proposition_md.py depuis leurs copies d'avant
(avant-correction-tour5/textes_proposition.py et avant-correction-tour5/ecrire_proposition_md.py).

Usage : python3 -I corriger_textes_tour5.py
Chaque remplacement est exact et unique. La section des corrections du tour 5 est dans textes_tour5.py.
"""

import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
D = os.path.dirname(ICI)
AVANT = os.path.join(D, 'avant-correction-tour5')


def rempl(t, ancien, nouveau):
    n = t.count(ancien)
    if n != 1:
        sys.exit(f'« {ancien[:80]} » trouvé {n} fois')
    return t.replace(ancien, nouveau)


# ====================================================================== textes_proposition.py
t = open(os.path.join(AVANT, 'textes_proposition.py'), encoding='utf-8').read()

# --- Verrous du départ (T5-1, T5-2, T5-3)
t = rempl(t,
          "- **Verrous du départ** : la naissance d'un lien verrouille en partage la société du cabinet, après la "
          "société cliente, et relit la date d'un départ confirmé ; « Quitter PILIQI », son annulation et la tâche du "
          "départ la verrouillent en écriture ;",
          "- **Verrous du départ** : la naissance d'un lien verrouille en partage la société du cabinet, après la "
          "société cliente, et relit la date d'un départ confirmé qui n'a pas encore pris effet ; « Quitter PILIQI », "
          "son annulation et la tâche du départ la verrouillent en écriture, en `FOR NO KEY UPDATE` ;")
t = rempl(t,
          "sans toucher aux autres dossiers ; un lien né après une réactivation n'est jamais touché.",
          "sans toucher aux autres dossiers ; un lien né après une réactivation n'est jamais touché ; l'instant de la "
          "naissance d'un lien et celui du passage « Résiliée » se prennent à l'horloge de la base "
          "(`clock_timestamp()`), après le verrou de la société du cabinet, celui du passage gardé après une "
          "réactivation.")

# --- Verrous d'un dossier (T5-1)
t = rempl(t,
          "qui écrit chez le client sous le lien ou la déclaration verrouillés en partage ; le dossier, table de niveau "
          "Cabinet,",
          "qui écrit chez le client sous le lien ou la déclaration verrouillés en partage ; de même, la ligne de la "
          "société du cabinet que verrouillent en écriture « Quitter PILIQI », son annulation, la tâche du départ ou "
          "de la révocation, la levée de sa suspension et sa réactivation se prend en `FOR NO KEY UPDATE`, aucun de "
          "ces gestes ne changeant son `id` ni son `type` ; le dossier, table de niveau Cabinet,")

# --- Instants du départ d'un cabinet (T5-2) : une puce après « Verrous d'un dossier »
t = rempl(t,
          "- **`app:verifier-isolation`** : chaque clé, contrainte et référence nouvelle ci-dessus.",
          "- **Instants du départ d'un cabinet** : sur la ligne de la société d'un cabinet dans `societes`, l'instant "
          "du dernier passage « Résiliée », nul si elle n'est jamais passée « Résiliée », gardé à sa réactivation et "
          "remplacé par un passage suivant ; sur `liens_cabinet`, l'instant où le lien est né, celui de son "
          "rattachement quand il vient d'une déclaration, nul tant que la ligne n'est qu'une déclaration, écrit une "
          "seule fois et distinct de `created_at` ; chacun en `timestamptz` à la microseconde, écrit par le geste à l'horloge de la base "
          "(`clock_timestamp()`), sans heure par défaut en base, après le verrou de la ligne de la société du cabinet, "
          "en partage pour la naissance, en écriture pour le passage ; la tâche du départ ne finit que les liens actifs "
          "nés avant le passage.\n"
          "- **`app:verifier-isolation`** : chaque clé, contrainte et référence nouvelle ci-dessus.")

# --- Tests : départ et révocation du cabinet (T5-2, T5-3)
t = rempl(t,
          "chaque lien fini dans sa propre transaction, chaque invitation et demande « Close », chaque client prévenu à "
          "la confirmation, à l'annulation et au jour d'effet ; un client lié après la confirmation, par chaque chemin, "
          "prévenu à la naissance du lien,",
          "chaque lien fini dans sa propre transaction, la tâche arrêtée puis reprise après une réactivation ne "
          "finissant que les liens nés avant le passage « Résiliée », chaque invitation et demande « Close », chaque "
          "client prévenu à la confirmation, à l'annulation et au jour d'effet ; un client lié après la confirmation et "
          "avant que le départ prenne effet, le jour d'effet compris, par chaque chemin, prévenu à la naissance du "
          "lien,")

# --- Tests : concurrence (T5-1, T5-2)
t = rempl(t,
          "réactivation d'un cabinet parti pendant la tâche du départ, puis naissance d'un lien, le lien neuf gardé "
          "sans avis du départ et les liens du départ tous finis, sans écart ;",
          "réactivation d'un cabinet parti pendant la tâche du départ, puis naissance d'un lien, le lien neuf gardé "
          "sans avis du départ et les liens du départ tous finis, sans interblocage ni écart ; tâche du départ et "
          "retrait d'une invitation ou refus d'une demande par le cabinet, et levée de la suspension du cabinet et fin "
          "d'un lien décidée du côté du client, sans interblocage ; tâche du départ et naissance d'un lien qui tient "
          "déjà le verrou partagé de la société du cabinet, ce lien fini par la tâche ;")

open(os.path.join(ICI, 'textes_proposition.py'), 'w', encoding='utf-8').write(t)
print('textes_proposition.py écrit')

# ====================================================================== ecrire_proposition_md.py
e = open(os.path.join(AVANT, 'ecrire_proposition_md.py'), encoding='utf-8').read()
e = rempl(e,
          "import textes_tour4 as T4  # noqa: E402\n",
          "import textes_tour4 as T4  # noqa: E402\n"
          "import textes_tour5 as T5  # noqa: E402\n")
e = rempl(e,
          "    w(T4.CORRECTIONS_TOUR4)\n    w('')\n",
          "    w(T4.CORRECTIONS_TOUR4)\n    w('')\n"
          "    w('## Corrections du tour 5')\n    w('')\n"
          "    w(T5.CORRECTIONS_TOUR5)\n    w('')\n")
e = rempl(e,
          "« Tour 4 : … » ce que la correction du tour 4 y a changé (défauts T4-1 à T4-3).",
          "« Tour 4 : … » ce que la correction du tour 4 y a changé (défauts T4-1 à T4-3), « Tour 5 : … » ce que la "
          "correction du tour 5 y a changé (défauts T5-1 à T5-3).")
open(os.path.join(ICI, 'ecrire_proposition_md.py'), 'w', encoding='utf-8').write(e)
print('ecrire_proposition_md.py écrit')
