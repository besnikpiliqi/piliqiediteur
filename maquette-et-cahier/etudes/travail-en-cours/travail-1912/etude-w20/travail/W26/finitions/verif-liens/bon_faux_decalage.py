"""Finitions W26 : les 41 écarts « bon→faux » de classer_ecarts.py (tous des « Ouvrir » de listes « À faire » sur des pages
changées par les finitions) viennent-ils d'un décalage de rang (une ligne retirée par Q2 avant eux) ? Pour chacun, cherche le
rang r' de l'« Ouvrir » d'avant le lot W26 dont la destination est celle de maintenant et compte les lignes retirées entre
les deux. Lecture seule."""
import collections, json, os, sys
R = '/tmp/claude-0/s/776445562285/scratchpad/'
F = R + 'etude-w20/travail/W26/finitions/'
W = R + 'etude-w20/travail/W26/'
M = R + 'maquette-cliquable/moteur/'
os.chdir(M)
sys.path.insert(0, M)
import decisions  # noqa: E402
old_rel = json.load(open(R + 'maquette-cliquable/sauvegardes-moteur/avant-w26/_reliure.json'))['liens']
new_rel = json.load(open('_reliure.json'))['liens']


def effet(nn, pg, i, x, rel):
    a = x.get('action')
    if a == 'page':
        return nn + ':' + x['cible']
    if a == 'hors':
        l = rel.get(nn, {}).get(pg, {}).get(str(i))
        return l.replace('|x', '') if l else None
    return a


def ouvrir(els, lib):
    return [e['i'] for e in els if e['zone'] == 'contenu' and e['libelle'] == lib]


cache = {}
bf = [e for e in json.load(open(F + 'verif-liens/ecarts-classes.json')) if e['classe'] == 'bon→faux']
cpt = collections.Counter()
for e in bf:
    nn, pg, j = e['partie'], e['page'], e['i']
    if nn not in cache:
        vi = json.load(open(W + 'tmp-avant/parties/%s/inventaire.json' % nn))
        vd = json.load(open(W + 'tmp-avant/parties/%s/decisions.json' % nn))
        ni, nd = decisions.charger(nn)
        cache[nn] = ({p['page']: p for p in vi['pages']}, decisions.fusionner(vi, vd)[0],
                     {p['page']: p for p in ni['pages']}, decisions.fusionner(ni, nd)[0])
    vp, vf, np_, nf = cache[nn]
    ov = ouvrir(vp[pg]['elements'], e['libelle'])
    on = ouvrir(np_[pg]['elements'], e['libelle'])
    k = on.index(j)
    dest_av = [effet(nn, pg, i, vf[pg][i], old_rel) for i in ov]
    dest_now = [effet(nn, pg, i, nf[pg][i], new_rel) for i in on]
    # suite des destinations d'avant moins les lignes retirées = suite de maintenant ?
    sm = collections.Counter(dest_av) - collections.Counter(dest_now)
    retirees = [d for d in dest_av if sm[d] > 0]
    reste = list(dest_av)
    for d in retirees:
        reste.remove(d)
    ok = reste == dest_now
    cle = 'décalage (lignes retirées : %d ; même suite de destinations sinon : %s)' % (len(dest_av) - len(dest_now), ok)
    cpt[cle] += 1
    print(cle, '|', nn, pg[:50], 'rang', k, '|', e['avant'][1], '->', e['apres'][1], '| retirées :', retirees)
print(cpt)
