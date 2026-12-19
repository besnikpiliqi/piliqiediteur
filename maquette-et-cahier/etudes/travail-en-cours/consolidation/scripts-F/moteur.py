"""Moteur de réécriture d'un fichier de règles, avec son journal.

Chaque opération vise une ancienne ligne (numérotée depuis 1) :
  rep[n] = (nouveau_texte, [S...], disparait)      ligne réécrite
  sup[n] = ([S...], disparait)                      ligne supprimée
  ins[n] = [(texte, [S...]), ...]                   lignes nouvelles après l'ancienne ligne n (0 = en tête)
  dep = {n: (fichier_cible, index_dans_bloc)}       lignes déplacées vers un autre fichier du groupe
"""
import json

RULES = '/home/user/piliqiediteur/.claude/rules/'
BASE = '/tmp/claude-0/s/776445562285/scratchpad/consolidation/'
SYN = '/tmp/claude-0/s/776445562285/scratchpad/audit-regles/synthese.json'

_syn = json.load(open(SYN, encoding='utf-8'))


def lignes_actuelles(fichier):
    """Toutes les lignes actuelles que la synthèse donne pour ce fichier : {n: [texte, ...]}."""
    res = {}
    for it in _syn:
        for o in it['ou']:
            if o['fichier'] == fichier and o.get('ligne') and o.get('ligne_actuelle'):
                res.setdefault(o['ligne'], []).append((it['id'], o['ligne_actuelle']))
    return res


def lire(fichier):
    txt = open(RULES + fichier, encoding='utf-8').read()
    assert txt.endswith('\n'), fichier
    return txt[:-1].split('\n')


def construire(fichier, rep=None, sup=None, ins=None, dep=None, verifier_contre=None):
    rep = rep or {}
    sup = sup or {}
    ins = ins or {}
    dep = dep or {}
    old = lire(fichier)
    n_old = len(old)
    # contrôle : chaque ligne visée est bien la ligne actuelle de la synthèse
    la = lignes_actuelles(fichier)
    for n in list(rep) + list(sup):
        assert 1 <= n <= n_old, (fichier, n)
        for sid, txt in la.get(n, []):
            if txt != old[n - 1]:
                raise SystemExit(f'{fichier} l. {n} : ligne_actuelle de {sid} différente de la ligne du fichier')
    if verifier_contre:
        for n, debut in verifier_contre.items():
            assert old[n - 1].startswith(debut), (fichier, n, old[n - 1][:80])
    new = []
    anciennes = []
    nouvelles_sans = []

    def poser_inserts(n):
        for texte, S in ins.get(n, []):
            new.append(texte)
            nouvelles_sans.append({'nouvelle': f'{fichier}:{len(new)}', 'S': S})

    poser_inserts(0)
    for n in range(1, n_old + 1):
        t = old[n - 1]
        if n in dep:
            cible, _ = dep[n]
            anciennes.append({'ligne': n, 'etat': 'déplacée', 'nouvelle': None, 'S': ['partage'],
                              'disparait': '', '_cible': cible})
        elif n in sup:
            S, disp = sup[n]
            anciennes.append({'ligne': n, 'etat': 'supprimée', 'nouvelle': None, 'S': S, 'disparait': disp})
        elif n in rep:
            texte, S, disp = rep[n]
            assert texte != t, (fichier, n)
            new.append(texte)
            anciennes.append({'ligne': n, 'etat': 'réécrite', 'nouvelle': f'{fichier}:{len(new)}', 'S': S,
                              'disparait': disp})
        else:
            new.append(t)
            anciennes.append({'ligne': n, 'etat': 'inchangée', 'nouvelle': f'{fichier}:{len(new)}', 'S': [],
                              'disparait': ''})
        poser_inserts(n)
    return old, new, anciennes, nouvelles_sans


def ecrire(fichier, new):
    with open(BASE + 'nouveau/' + fichier, 'w', encoding='utf-8') as f:
        f.write('\n'.join(new) + '\n')


def ecrire_journal(fichier, anciennes, nouvelles_sans, extra=None):
    j = {'fichier': fichier, 'anciennes': anciennes, 'nouvelles_sans_ancienne': nouvelles_sans}
    if extra:
        j.update(extra)
    with open(BASE + 'journal/' + fichier + '.json', 'w', encoding='utf-8') as f:
        json.dump(j, f, ensure_ascii=False, indent=1)
        f.write('\n')
