"""Aide (lecture seule) : attributs et contexte des éléments cliquables de la partie 10."""
import json, os, sys
MOTEUR = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur'
sys.path.insert(0, MOTEUR)
from bs4 import BeautifulSoup
import commun as C

def charger():
    inv = json.load(open(os.path.join(MOTEUR, 'parties/10/inventaire.json')))
    src, _ = C.sources('10', inv['pages'])
    out = {}
    for p in inv['pages']:
        n = p['page']
        soup = BeautifulSoup(C.corps_seul(C.lire_fichier(src[n][1])), 'html.parser')
        el = C.extraire(soup)
        out[n] = el
    return inv, out

def contexte(el, n=140):
    # texte du plus proche ancêtre « ligne » (tr, li, .card…) sans le libellé
    p = el.parent
    for _ in range(6):
        if p is None: break
        if p.name in ('tr', 'li', 'article', 'section') or 'card' in ' '.join(p.get('class') or []):
            break
        p = p.parent
    t = ' '.join((p.get_text(' ') if p else '').split())
    return t[:n]

if __name__ == '__main__':
    inv, els = charger()
    flt = sys.argv[1:]
    for p in inv['pages']:
        n = p['page']
        for e in p['elements']:
            if e['decision']['etat'] != 'a_decider': continue
            if e['cle'].startswith('menu|') and os.environ.get('SANS_MENU'): continue
            if flt and not all(f in (e['cle'] + ' ' + n) for f in flt): continue
            x = els[n][e['i']]
            a = {k: v for k, v in x['el'].attrs.items() if k.startswith('data-') and k != 'data-a'}
            print(n, e['i'], '«%s»' % e['libelle'][:50], e['data_a'], json.dumps(a, ensure_ascii=False)[:160], '|', contexte(x['el']))
