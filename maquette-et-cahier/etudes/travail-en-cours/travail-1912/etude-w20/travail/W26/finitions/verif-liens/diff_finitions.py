"""Finitions W26 : ce que les finitions ont changé aux destinations de la maquette cliquable. Compare l'état d'avant les
finitions (avant-finitions/moteur : inventaire.json, decisions.json, _reliure.json) à aujourd'hui, page par page, après
alignement des éléments (zone, libellé) par difflib (une ligne retirée d'une page ne décale rien). Classe chaque destination
changée : entrée de dossier du menu, onglet du dossier, élément posé par liens_finitions.py (explicite), autre élément de
menu ou d'en-tête, autre contenu. Écrit diff-finitions.json. Lecture seule du moteur."""
import collections, difflib, json, os, re, sys
R = '/tmp/claude-0/s/776445562285/scratchpad/'
M = R + 'maquette-cliquable/moteur'
A = R + 'etude-w20/travail/W26/avant-finitions/moteur/'
F = R + 'etude-w20/travail/W26/finitions/'
OUT = F + 'verif-liens/'
sys.path.insert(0, M)
os.chdir(M)
import decisions
ONG = {'Synthèse', 'Fiche', 'Pièces', 'Ventes et achats', 'Charges', 'Banque', 'Écritures', 'Comptes', 'TVA', 'Contrôles',
       'Paie et DSN', 'Juridique', 'Conseil et IS', 'Mission', 'Échanges'}
old_rel = json.load(open(A + '_reliure.json'))['liens']
new_rel = json.load(open('_reliure.json'))['liens']
explicites = {(x[1], x[2], x[3]) for x in json.load(open(F + 'liens-explicites.json'))}  # [défaut, partie, page, index, libellé, cible]


def effet(nn, pg, i, x, rel):
    a = x.get('action')
    if a == 'page':
        return nn + ':' + x['cible'] + ('|x' if x.get('autre_exemple') else '')
    if a == 'hors':
        return rel.get(nn, {}).get(pg, {}).get(str(i))
    return a


def sorte(nn, n, e, inv_page):
    if (nn, n, e['i']) in explicites:
        return 'explicite (M2, B4, B11)'
    if e['zone'] == 'menu' and re.match(r'\d{4} ', e['libelle']):
        return 'entrée de dossier du menu'
    if e['libelle'] in ONG and inv_page.get('sp') == 'cab':
        return 'onglet du dossier'
    if e['zone'] in ('menu', 'entete'):
        return 'autre menu ou en-tête'
    return 'autre contenu'


compte = collections.Counter()
autres = []
for nn in sorted(os.listdir(A + 'parties')):
    if not os.path.isfile(A + 'parties/%s/inventaire.json' % nn):
        continue
    vi = json.load(open(A + 'parties/%s/inventaire.json' % nn))
    vd = json.load(open(A + 'parties/%s/decisions.json' % nn))
    vf = decisions.fusionner(vi, vd)[0]
    ni, nd = decisions.charger(nn)
    nf = decisions.fusionner(ni, nd)[0]
    vp = {p['page']: p for p in vi['pages']}
    for p in ni['pages']:
        n = p['page']
        if n not in vp:
            compte['page nouvelle'] += 1
            continue
        a = [e for e in vp[n]['elements'] if e['zone'] != 'note']
        b = [e for e in p['elements'] if e['zone'] != 'note']
        ea_ = [effet(nn, n, e['i'], vf[n][e['i']], old_rel) for e in a]
        eb_ = [effet(nn, n, e['i'], nf[n][e['i']], new_rel) for e in b]
        # alignement sur (zone, libellé, destination) : un élément inchangé s'aligne sur lui-même, même si une ligne voisine
        # de même libellé a été retirée ; dans un bloc remplacé, les éléments de même (zone, libellé) se répondent dans l'ordre
        sm = difflib.SequenceMatcher(None, [(e['zone'], e['libelle'], ea_[k]) for k, e in enumerate(a)],
                                     [(e['zone'], e['libelle'], eb_[k]) for k, e in enumerate(b)], autojunk=False)
        paires = []
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == 'equal':
                continue
            if op != 'replace':
                compte['éléments ' + op] += max(i2 - i1, j2 - j1)
                continue
            sm2 = difflib.SequenceMatcher(None, [(e['zone'], e['libelle']) for e in a[i1:i2]],
                                          [(e['zone'], e['libelle']) for e in b[j1:j2]], autojunk=False)
            for op2, k1, k2, l1, l2 in sm2.get_opcodes():
                if op2 == 'equal':
                    paires += [(i1 + k, j1 + l) for k, l in zip(range(k1, k2), range(l1, l2))]
                else:
                    compte['éléments ' + op2] += max(k2 - k1, l2 - l1)
        for ka, kb in paires:
            ea, eb = a[ka], b[kb]
            x, y = ea_[ka], eb_[kb]
            if x == y:
                continue
            if True:
                s = sorte(nn, n, eb, p)
                if (x or '').replace('|x', '') == (y or '').replace('|x', ''):
                    s += ' (marque « Autre exemple » seule)'
                compte[s] += 1
                if s.startswith('autre'):
                    autres.append({'partie': nn, 'page': n, 'i': eb['i'], 'zone': eb['zone'], 'libelle': eb['libelle'],
                                   'avant': x, 'apres': y, 'source': nf[n][eb['i']].get('source'),
                                   'w20': nf[n][eb['i']].get('w20')})
json.dump(autres, open(OUT + 'diff-finitions.json', 'w'), ensure_ascii=False, indent=0)
for k, v in sorted(compte.items()):
    print('%6d  %s' % (v, k))
c = collections.Counter((x['zone'], x['libelle'][:30], (x['avant'] or '')[-45:], (x['apres'] or '')[-45:]) for x in autres)
print('autres changements (premiers) :')
for k, v in c.most_common(40):
    print('%5d %s' % (v, k))
