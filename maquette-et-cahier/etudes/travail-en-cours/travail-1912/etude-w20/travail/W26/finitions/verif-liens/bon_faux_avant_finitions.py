"""Finitions W26 : les écarts « bon→faux » (avant le lot W26 → maintenant) avaient-ils déjà cette destination avant les
finitions (copie avant-finitions/moteur) ? Lecture seule."""
import collections, json, os, sys
R = '/tmp/claude-0/s/776445562285/scratchpad/'
F = R + 'etude-w20/travail/W26/finitions/'
A = R + 'etude-w20/travail/W26/avant-finitions/moteur/'
M = R + 'maquette-cliquable/moteur/'
sys.path.insert(0, F)
import reindexer_finitions as RX  # noqa: E402
os.chdir(M)
sys.path.insert(0, M)
import decisions  # noqa: E402
changees = {(x[0], x[1]) for x in RX.pages_changees()}
old_rel = json.load(open(A + '_reliure.json'))['liens']
cache = {}


def effet(nn, pg, i, x, rel):
    a = x.get('action')
    if a == 'page':
        return ['lien', nn + ':' + x['cible']]
    if a == 'hors':
        l = rel.get(nn, {}).get(pg, {}).get(str(i))
        return ['lien', l.replace('|x', '')] if l else ['rien', None]
    return [a, None]


bf = [e for e in json.load(open(F + 'verif-liens/ecarts-classes.json')) if e['classe'] == 'bon→faux']
cpt = collections.Counter()
for e in bf:
    nn, pg, i = e['partie'], e['page'], e['i']
    if nn not in cache:
        vi = json.load(open(A + 'parties/%s/inventaire.json' % nn))
        vd = json.load(open(A + 'parties/%s/decisions.json' % nn))
        cache[nn] = ({p['page']: p for p in vi['pages']}, decisions.fusionner(vi, vd)[0])
    vp, vf = cache[nn]
    if (nn, pg) in changees:
        etat = 'page changée par les finitions'
        av = None
    elif pg not in vp:
        etat = 'page absente avant'
        av = None
    else:
        el = vp[pg]['elements'][i]
        assert el['libelle'] == e['libelle'], (nn, pg, i)
        av = effet(nn, pg, i, vf[pg][i], old_rel)
        etat = 'même destination avant les finitions' if av == e['apres'] else 'destination changée par les finitions'
    cpt[etat] += 1
    print(etat, '|', nn, pg[:50], '#%d' % i, e['libelle'], '| avant W26', e['avant'][1], '| avant finitions', av and av[1], '| maintenant', e['apres'][1])
print(cpt)
