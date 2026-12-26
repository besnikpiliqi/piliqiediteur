"""Vague A : pose les 16 liens de lots/W29-liens.json (w20.json et decisions.json des parties, marqués « W29 ») et remet les
deux règles « contenu|continuer| » des parties 08 et 2 qui menaient à une page retirée.
Usage : python3 -I liens_w29.py [--ecrire]"""
import json
import os
import re
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
W = R + 'etude-w20/'
MOT = R + 'maquette-cliquable/moteur/'
sys.path.insert(0, MOT)
from commun import norm  # noqa: E402


def lire(f):
    with open(f, encoding='utf-8') as h:
        return json.load(h)


def ecrire(f, d):
    brut = open(f, encoding='utf-8').read() if os.path.isfile(f) else None
    forme = (1, '')
    if brut is not None:
        for ind in (1, 2, None, 0, 4):
            for fin in ('', '\n'):
                if json.dumps(json.loads(brut), ensure_ascii=False, indent=ind) + fin == brut:
                    forme = (ind, fin)
                    break
    with open(f, 'w', encoding='utf-8') as h:
        h.write(json.dumps(d, ensure_ascii=False, indent=forme[0]) + forme[1])


def main():
    faire = '--ecrire' in sys.argv
    liens = lire(W + 'lots/W29-liens.json')
    par_partie = {}
    probs = []
    for lk in liens:
        nn = lk['partie']
        inv = {p['page']: p['elements'] for p in lire(MOT + 'parties/%s/inventaire.json' % nn)['pages']}
        if lk['page'] not in inv:
            probs.append('%s:%s absente' % (nn, lk['page']))
            continue
        c = [e for e in inv[lk['page']] if norm(e['libelle']) == norm(lk['libelle']) and e['zone'] != 'menu']
        if len(c) != 1:
            probs.append('%s:%s « %s » : %d éléments' % (nn, lk['page'], lk['libelle'], len(c)))
            continue
        cn, cp = lk['cible'].split(':', 1)
        cible_inv = {p['page'] for p in lire(MOT + 'parties/%s/inventaire.json' % cn)['pages']}
        if cp not in cible_inv:
            probs.append('%s : cible %s absente' % (lk['page'], lk['cible']))
            continue
        d = {'decision': 'page', 'cible': cp} if cn == nn else {'decision': 'hors', 'cible_hors': lk['cible']}
        d.update(raison='W29 : ' + lk['raison'], w20='W29', w16='nouveau', page=lk['page'], index=c[0]['i'], libelle=c[0]['libelle'])
        par_partie.setdefault(nn, []).append(d)
        print(nn, lk['page'], c[0]['i'], c[0]['libelle'], '->', lk['cible'])
    for p in probs:
        print('PROBLÈME', p)
    if probs:
        return 1
    regles = {'2': ('L2-lien-vente', {'cible': 'L3-lien-confirmation',
                                     'raison': 'étape 5 : la confirmation (l’étape « Votre vente » de la page du lien n’existe plus)'}),
              '08': ('1:A-creation-etape-3', {'cible_hors': '1:A-creation-etape-4',
                                             'raison': 'continuer : le récapitulatif de la création (étape 3), dessiné en partie 01'})}
    for nn, neuves in par_partie.items():
        fd = MOT + 'parties/%s/decisions.json' % nn
        fw = MOT + 'parties/%s/w20.json' % nn
        dec = lire(fd)
        w = lire(fw) if os.path.isfile(fw) else {'partie': nn, 'entrees': []}
        cles = {(x['page'], x['index']) for x in neuves}
        dec['elements'] = [x for x in dec.get('elements', []) if (x.get('page'), x.get('index')) not in cles] + neuves
        w['entrees'] = [x for x in w['entrees'] if (x['page'], x['index']) not in cles] + neuves
        if faire:
            ecrire(fd, dec)
            ecrire(fw, w)
    for nn, (ancienne, nouveau) in regles.items():
        fd = MOT + 'parties/%s/decisions.json' % nn
        dec = lire(fd)
        r = [x for x in dec.get('regles', []) if x.get('cle') == 'contenu|continuer|']
        assert len(r) == 1 and ancienne in (r[0].get('cible'), r[0].get('cible_hors')), (nn, r)
        r[0].update(nouveau)
        print('règle', nn, json.dumps(r[0], ensure_ascii=False))
        if faire:
            ecrire(fd, dec)
    return 0


if __name__ == '__main__':
    sys.exit(main())
