"""Finitions W26 : écarts de controle-valeurs.py sur les pages changées par les finitions, rapportés à leur ligne : élément de
maintenant → même ligne avant les finitions (contexte, reindexer_finitions.apparier) → même rang avant le lot W26 ; compare la
valeur (action, cible, cible_hors) d'avant le lot W26 de cette ligne à celle de maintenant. Lecture seule."""
import collections, json, os, sys
R = '/tmp/claude-0/s/776445562285/scratchpad/'
W = R + 'etude-w20/travail/W26/'
F = W + 'finitions/'
A = W + 'avant-finitions/moteur/'
M = R + 'maquette-cliquable/moteur/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
sys.path.insert(0, F)
import reindexer_finitions as RX  # noqa: E402
os.chdir(M)
sys.path.insert(0, M)
import decisions  # noqa: E402
chemins = {(x[0], x[1]): x[2] for x in RX.pages_changees()}
now = json.load(open(W + 'ecarts-valeurs.json'))
old = json.load(open(W + 'avant-finitions/ecarts-valeurs.json'))
cle = lambda e: (e['partie'], e['page'], tuple(e['cle']), tuple(e['avant']), tuple(e.get('apres') or ()))
vieux = {cle(e) for e in old}
cible = [e for e in now if cle(e) not in vieux and e.get('w_apres') != 'W26-finitions' and (e['partie'], e['page']) in chemins]


def val(x):
    return [x.get('action'), x.get('cible'), x.get('cible_hors')]


def rang(els, i):
    e = els[i]
    return sum(1 for f in els[:i] if f['zone'] == e['zone'] and f['libelle'] == e['libelle'])


def par_rang(els, zone, lib, k):
    l = [f['i'] for f in els if f['zone'] == zone and f['libelle'] == lib]
    return l[k] if k < len(l) else None


cache, paires_c = {}, {}
cpt = collections.Counter()
reste = []
for e in cible:
    nn, pg = e['partie'], e['page']
    if nn not in cache:
        t = {}
        for nom, base in (('w26', W + 'tmp-avant/'), ('af', A)):
            vi = json.load(open(base + 'parties/%s/inventaire.json' % nn))
            vd = json.load(open(base + 'parties/%s/decisions.json' % nn))
            t[nom] = ({p['page']: p for p in vi['pages']}, decisions.fusionner(vi, vd)[0],
                      {(x.get('page'), x.get('index')): x.get('w20') for x in vd.get('elements', [])})
        ni, nd = decisions.charger(nn)
        t['now'] = ({p['page']: p for p in ni['pages']}, decisions.fusionner(ni, nd)[0],
                    {(x.get('page'), x.get('index')): x.get('w20') for x in nd.get('elements', [])})
        cache[nn] = t
    t = cache[nn]
    if (nn, pg) not in paires_c:
        ch = chemins[(nn, pg)]
        cv = RX.contextes(RX.avant_html(ch))
        cn = RX.contextes(open(EC + ch, encoding='utf-8').read())
        p = RX.apparier(t['af'][0][pg]['elements'], t['now'][0][pg]['elements'], cv, cn)
        paires_c[(nn, pg)] = {b: a for a, b in p.items()}
    j = e['i']
    ia = paires_c[(nn, pg)].get(j)
    if ia is None:
        cpt['ligne nouvelle (aucune pareille avant les finitions)'] += 1
        reste.append(('nouvelle', e))
        continue
    els_af = t['af'][0][pg]['elements']
    iw = par_rang(t['w26'][0][pg]['elements'], els_af[ia]['zone'], els_af[ia]['libelle'], rang(els_af, ia))
    v26 = val(t['w26'][1][pg][iw]) if iw is not None else None
    vaf = val(t['af'][1][pg][ia])
    vnow = val(t['now'][1][pg][j])
    if v26 == vnow:
        k = 'même valeur qu’avant le lot W26 (rang décalé seulement)'
    elif vaf == vnow:
        k = 'valeur d’avant les finitions gardée (écart du lot W26, hors des 98 par le rang)'
        reste.append((k, e, v26, vaf, t['af'][2].get((pg, ia))))
    else:
        k = 'valeur changée par les finitions'
        reste.append((k, e, v26, vaf, t['now'][2].get((pg, j))))
    cpt[k] += 1
print('écarts sur pages changées, hors W26-finitions et hors les 98 :', len(cible))
for k, v in cpt.most_common():
    print(v, k)
c3 = collections.Counter((r[0], r[4] if len(r) > 4 else None) for r in reste)
print(c3.most_common())
for r in reste[:40]:
    e = r[1]
    print(r[0][:20], '|', e['partie'], e['page'][:40], e['cle'], '| avant W26', r[2] if len(r) > 2 else None, '| af', r[3] if len(r) > 3 else None, '| now', e.get('apres'), '|', r[4] if len(r) > 4 else '')
