"""Lignes des règles écrites au commit 31ef574e de la branche des règles (19/12/2026), à la place des codes de l'étude.

Les codes A1 à A21 et F1 à F22 de regles-proposees.md ne sont plus des citations : chaque citation du plan nomme la ligne
réelle (abonnements-formules.md l. n, ou la dernière ligne ajoutée à un fichier). Une ligne d'abonnements.md remplacée par une
ligne d'abonnements-formules.md ne se cite plus seule : REMPLACEES donne la ligne qui la remplace.

cite(texte) refait les citations d'une chaîne de règles ; verifier() relit chaque ligne réelle et contrôle qu'elle est bien
celle du code (début du texte, mots propres) et que la ligne remplacée l'est bien. Usage : python3 -I lignes_reelles.py
"""
import re
import sys

REGLES = '/home/user/piliqiediteur/.claude/rules/'
FORM = 'abonnements-formules.md'

# code de l'étude -> (fichier, ligne réelle)
LIGNE = {('F', k): (FORM, 20 + k) for k in range(1, 23)}
LIGNE.update({
    ('A', 1): (FORM, 46), ('A', 2): (FORM, 47), ('A', 3): (FORM, 48), ('A', 4): (FORM, 49), ('A', 5): (FORM, 50),
    ('A', 6): (FORM, 51), ('A', 7): (FORM, 52), ('A', 8): (FORM, 53), ('A', 9): (FORM, 54), ('A', 10): (FORM, 55),
    ('A', 11): (FORM, 56), ('A', 12): (FORM, 57), ('A', 13): (FORM, 58), ('A', 14): (FORM, 59), ('A', 15): (FORM, 60),
    ('A', 16): (FORM, 61), ('A', 18): (FORM, 62), ('A', 17): (FORM, 63), ('A', 19): (FORM, 64), ('A', 20): (FORM, 65),
    ('A', 21): ('abonnements.md', 106),
})

# lignes des autres fichiers, ajoutées à la fin de chacun, ou rangées dans abonnements-formules.md
AUTRES = {
    'comptabilite': ('comptabilite.md', 110),
    'devis': ('devis.md', 73),
    'charges-et-tva': ('charges-et-tva.md', 132),
    'facture-electronique': ('facture-electronique.md', 125),
    'administration-de-l-editeur': ('administration-de-l-editeur.md', 94),
    'cabinets': (FORM, 66),
    'activites-et-limites': (FORM, 67),
}

# début de chaque ligne réelle, pour vérifier la table
DEBUT = {
    21: '- Les quatre formules, prix HT par mois', 22: '- Dans chaque formule :', 23: "- L'Essentielle ajoute les devis en ligne",
    24: "- L'Étendue ajoute la TVA en temps réel", 25: '- La Complète ajoute la comptabilité générale', 26: '- Formule active :',
    27: '- Options, au même prix dans chaque formule', 28: '- Forfait :', 29: '- Établissements du forfait :',
    30: '- Comptes du forfait :', 31: '- Factures comptées, pour toute la société', 32: "- Le compte s'écrit dans la transaction",
    33: '- À 80 % du nombre de factures choisi', 34: '- Le propriétaire choisit aux premières étapes',
    35: "- Baisser n'efface rien", 36: '- Fonctions nées de l', 37: '- Pendant les douze mois qui suivent sa validation',
    38: '- Un nouveau prix de formule ou d', 39: '- Paiement chaque mois ou à l', 40: "- Passer à l'année prend effet",
    41: '- Une hausse en cours d', 42: '- Menus :',
    46: '- Les formules, leurs prix et leurs options sont décidés', 47: '- À l\'année, un établissement fermé',
    48: '- Formule : chaque formule a son prix', 49: '- Chaque mois, chaque ligne du forfait', 50: "- Un cabinet d'expertise comptable choisit",
    51: '- Le cabinet lié et l', 52: "- L'abonnement commence à la validation", 53: "- L'éditeur émet, en son nom, pour une société payée chaque mois",
    54: "- Pour une société payée à l'année", 55: '- Une ligne par prix', 56: '- Un mois où la formule a changé',
    57: "- La facture de l'année, celle d'une hausse", 58: '- TVA : la ligne de chaque établissement en plus',
    59: "- Dans la Simple et l'Essentielle, sans charges", 60: "- À l'année, rien n'est remboursé",
    61: "- À l'année, la résiliation prend effet", 62: '- Les conditions générales, acceptées avant la validation',
    63: '- Réactivation :', 64: '- Devis de 500 factures ou plus', 65: '- La tâche de facturation du mois lit aussi',
    66: '- Le lien avec un cabinet', 67: "- Dans ce qu'a tout établissement",
}
DEBUT_AUTRES = {
    ('abonnements.md', 106): '- Les quatre formules, leurs fonctions',
    ('comptabilite.md', 110): '- Dans la Complète (voir « Abonnements »)',
    ('devis.md', 73): '- Dans la Simple, un devis',
    ('charges-et-tva.md', 132): '- Les charges, leur tableau',
    ('facture-electronique.md', 125): '- « Importer en charge » est dans',
    ('administration-de-l-editeur.md', 94): "- De l'abonnement d'une société, la fiche",
}

# ligne remplacée (fichier, ligne) -> ligne qui la remplace ; « précise » : la ligne d'origine vaut encore en partie
REMPLACEES = {('abonnements.md', n): (FORM, r) for n, r in [
    (24, 48), (25, 21), (26, 21), (27, 31), (28, 27), (29, 32), (30, 33), (31, 34), (32, 35), (33, 36), (36, 37), (37, 38),
    (38, 39), (41, 50), (42, 51), (44, 52), (53, 53), (54, 55), (55, 56), (60, 58), (90, 63), (101, 65)]}
REMPLACEES[('cabinets.md', 92)] = (FORM, 66)
REMPLACEES[('comptabilite.md', 12)] = ('comptabilite.md', 110)
PRECISEES = {('abonnements.md', 15): (FORM, 46), ('abonnements.md', 20): (FORM, 47), ('abonnements.md', 87): (FORM, 61),
             ('activites-et-limites.md', 27): (FORM, 67)}

CODE = re.compile(r'(?<![\w.\-/])([AF])(\d{1,2})(?![\w.])')
INTERVALLE = re.compile(r'(?<![\w.\-/])([AF])(\d{1,2}) à ([AF])(\d{1,2})(?![\w.])')
ANCIENNES = [
    ('cabinets.md (proposée, l. 92)', '%s l. 66' % FORM),
    ('administration-de-l-editeur.md (proposée, après l. 44)', 'administration-de-l-editeur.md l. 94'),
]


def ref(f, n):
    return '%s l. %d' % (f, n)


def _remplace(m):
    f, n = LIGNE[(m.group(1), int(m.group(2)))]
    return ref(f, n)


def _intervalle(m):
    a = LIGNE[(m.group(1), int(m.group(2)))]
    b = LIGNE[(m.group(3), int(m.group(4)))]
    assert a[0] == b[0], m.group(0)
    return '%s l. %d à l. %d' % (a[0], a[1], b[1])


def _ancienne_ligne(m):
    """« abonnements.md l. n » d'une ligne remplacée : la ligne qui la remplace."""
    cle = (m.group(1), int(m.group(2)))
    if cle in REMPLACEES:
        return ref(*REMPLACEES[cle])
    return m.group(0)


def _serre(s):
    """« X l. a, X l. b » -> « X l. a, l. b » ; « X l. a ; X l. b » -> « X l. a ; l. b »."""
    for sep in (',', ' ;'):  # d'abord les virgules, puis les points-virgules
        avant = None
        while avant != s:
            avant = s
            s = re.sub(r'([\w.-]+\.md) (l\. \d+(?: à l\. \d+)?(?:(?:,| ;) l\. \d+(?: à l\. \d+)?)*)(%s) \1 (l\. \d+)' % sep,
                       r'\1 \2\3 \4', s)
    return s


def cite(s):
    """Refait les citations d'une chaîne de règles avec les lignes réelles."""
    for a, b in ANCIENNES:
        s = s.replace(a, b)
    s = re.sub(r'(abonnements\.md|cabinets\.md|comptabilite\.md) l\. (\d+)', _ancienne_ligne, s)
    s = INTERVALLE.sub(_intervalle, s)
    s = CODE.sub(_remplace, s)
    s = _serre(s)
    # une même ligne citée deux fois de suite ne se répète pas
    s = re.sub(r'(l\. \d+), \1(?!\d)', r'\1', s)
    return s


def compte_codes(s):
    return len(INTERVALLE.findall(s)) + len(CODE.findall(INTERVALLE.sub('', s))) + sum(s.count(a) for a, _ in ANCIENNES)


def lignes(f):
    return open(REGLES + f, encoding='utf-8').read().split('\n')


def verifier():
    fautes = []
    form = lignes(FORM)
    for n, debut in DEBUT.items():
        if not form[n - 1].startswith(debut):
            fautes.append('%s l. %d : « %s » attendu, « %s » lu' % (FORM, n, debut, form[n - 1][:60]))
    for (f, n), debut in DEBUT_AUTRES.items():
        ls = lignes(f)
        if not ls[n - 1].startswith(debut):
            fautes.append('%s l. %d : « %s » attendu, « %s » lu' % (f, n, debut, ls[n - 1][:60]))
        if any(x.strip() for x in ls[n:]):
            fautes.append('%s l. %d n’est pas la dernière ligne' % (f, n))
    for (f, n), (g, r) in REMPLACEES.items():
        texte = lignes(g)[r - 1]
        if 'remplace %s l. %d' % (f, n) not in texte and not re.search(r'remplace %s l\. (?:\d+ et l\. )?%d\b' % (re.escape(f), n), texte):
            fautes.append('%s l. %d ne dit pas remplacer %s l. %d' % (g, r, f, n))
    for (f, n), (g, r) in PRECISEES.items():
        texte = lignes(g)[r - 1]
        if '%s l. %d' % (f, n) not in texte:
            fautes.append('%s l. %d ne nomme pas %s l. %d' % (g, r, f, n))
    return fautes


if __name__ == '__main__':
    f = verifier()
    print('lignes réelles vérifiées : %d ; fautes : %d' % (len(DEBUT) + len(DEBUT_AUTRES) + len(REMPLACEES) + len(PRECISEES), len(f)))
    for x in f:
        print('  ' + x)
    for essai in ('F1, F5, F19', 'A10 ; A13 (TVA : siège)', 'F1 à F8, F14, F19, F22 ; A18 ; QM177, QM181',
                  'F9 ; abonnements.md l. 20', 'A6 ; cabinets.md (proposée, l. 92) ; QM164', 'F24.1', 'abonnements.md l. 42',
                  'F17, A18 ; QM171', 'A1 (Q24.1 close)', 'F1 à F22 ; A18, A19 ; ecrans.md'):
        print('  %s  ->  %s' % (essai, cite(essai)))
    sys.exit(1 if f else 0)
