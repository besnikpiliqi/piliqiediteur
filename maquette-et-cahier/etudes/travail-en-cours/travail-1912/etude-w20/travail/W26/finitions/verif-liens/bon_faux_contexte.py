"""Finitions W26 : chacun des 41 écarts « bon→faux » de classer_ecarts.py, rapporté à sa ligne (contexte de reindexer_finitions)
au lieu de son rang : la ligne d'avant les finitions (avant-finitions, appariée par contexte) puis la même ligne d'avant le
lot W26 (même rang parmi les éléments de même zone et libellé : aucune ligne ôtée entre les deux) ; compare la destination
d'avant le lot W26 de cette ligne à celle de maintenant. Lecture seule."""
import collections, json, os, sys
R = '/tmp/claude-0/s/776445562285/scratchpad/'
F = R + 'etude-w20/travail/W26/finitions/'
W = R + 'etude-w20/travail/W26/'
A = W + 'avant-finitions/moteur/'
M = R + 'maquette-cliquable/moteur/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
sys.path.insert(0, F)
import reindexer_finitions as RX  # noqa: E402
os.chdir(M)
sys.path.insert(0, M)
import decisions  # noqa: E402
rel = {'w26': json.load(open(R + 'maquette-cliquable/sauvegardes-moteur/avant-w26/_reliure.json'))['liens'],
       'af': json.load(open(A + '_reliure.json'))['liens'], 'now': json.load(open(M + '_reliure.json'))['liens']}
chemins = {(x[0], x[1]): x[2] for x in RX.pages_changees()}


def effet(nn, pg, i, x, r):
    a = x.get('action')
    if a == 'page':
        return nn + ':' + x['cible']
    if a == 'hors':
        l = r.get(nn, {}).get(pg, {}).get(str(i))
        return l.replace('|x', '') if l else None
    return a


def rang(els, i):
    e = els[i]
    return sum(1 for f in els[:i] if f['zone'] == e['zone'] and f['libelle'] == e['libelle'])


def par_rang(els, zone, lib, k):
    l = [f['i'] for f in els if f['zone'] == zone and f['libelle'] == lib]
    return l[k] if k < len(l) else None


cache = {}
bf = [e for e in json.load(open(F + 'verif-liens/ecarts-classes.json')) if e['classe'] == 'bon→faux']
cpt = collections.Counter()
for e in bf:
    nn, pg, j = e['partie'], e['page'], e['i']
    if nn not in cache:
        t = {}
        for nom, base in (('w26', W + 'tmp-avant/'), ('af', A)):
            vi = json.load(open(base + 'parties/%s/inventaire.json' % nn))
            vd = json.load(open(base + 'parties/%s/decisions.json' % nn))
            t[nom] = ({p['page']: p for p in vi['pages']}, decisions.fusionner(vi, vd)[0])
        ni, nd = decisions.charger(nn)
        t['now'] = ({p['page']: p for p in ni['pages']}, decisions.fusionner(ni, nd)[0])
        cache[nn] = t
    t = cache[nn]
    ch = chemins[(nn, pg)]
    cv = RX.contextes(RX.avant_html(ch))
    cn = RX.contextes(open(EC + ch, encoding='utf-8').read())
    paires = RX.apparier(t['af'][0][pg]['elements'], t['now'][0][pg]['elements'], cv, cn)
    inv = {b: a for a, b in paires.items()}
    ia = inv.get(j)
    if ia is None:
        cpt['ligne sans pareille avant les finitions'] += 1
        print('SANS PAREILLE', nn, pg, j)
        continue
    els_af = t['af'][0][pg]['elements']
    k = rang(els_af, ia)
    iw = par_rang(t['w26'][0][pg]['elements'], els_af[ia]['zone'], els_af[ia]['libelle'], k)
    d_w26 = effet(nn, pg, iw, t['w26'][1][pg][iw], rel['w26'])
    d_af = effet(nn, pg, ia, t['af'][1][pg][ia], rel['af'])
    d_now = effet(nn, pg, j, t['now'][1][pg][j], rel['now'])
    cle = ('même destination qu’avant le lot W26' if d_w26 == d_now else 'destination changée') + \
          (' ; inchangée par les finitions' if d_af == d_now else ' ; changée par les finitions')
    cpt[cle] += 1
    print(cle, '|', nn, pg[:45], '#%d' % j, '| ligne :', str(cn[paires[ia]][2])[:60] if False else '', '| avant W26', d_w26,
          '| avant finitions', d_af, '| maintenant', d_now)
print(cpt)
