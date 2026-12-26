"""Finitions W26 : destination de chaque élément des pages changées par les finitions, avant (copie d'avant les finitions,
inventaire, décisions et _reliure de avant-finitions/moteur) et maintenant, appariés par le contexte de leur ligne (fonction
contextes() de reindexer_finitions.py) : un élément dont la ligne existe avant et après et dont la destination a changé est
listé. Lecture seule. Écrit lignes-finitions.json."""
import collections, json, os, sys
R = '/tmp/claude-0/s/776445562285/scratchpad/'
T = R + 'etude-w20/travail/W26/'
F = T + 'finitions/'
A = T + 'avant-finitions/moteur/'
M = R + 'maquette-cliquable/moteur/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
sys.path.insert(0, F)
import reindexer_finitions as RX  # noqa: E402
os.chdir(M)
sys.path.insert(0, M)
import decisions  # noqa: E402

old_rel = json.load(open(A + '_reliure.json'))['liens']
new_rel = json.load(open(M + '_reliure.json'))['liens']
explicites = {(x[1], x[2], x[3]) for x in json.load(open(F + 'liens-explicites.json'))}


def effet(nn, pg, i, x, rel):
    a = x.get('action')
    if a == 'page':
        return nn + ':' + x['cible']
    if a == 'hors':
        l = rel.get(nn, {}).get(pg, {}).get(str(i))
        return l.replace('|x', '') if l else None
    return a


res, cpt = [], collections.Counter()
cache = {}
pages = RX.pages_changees()
for item in pages:
    nn, pg, chemin = item[0], item[1], item[2]
    if nn not in cache:
        vi = json.load(open(A + 'parties/%s/inventaire.json' % nn))
        vd = json.load(open(A + 'parties/%s/decisions.json' % nn))
        ni, nd = decisions.charger(nn)
        cache[nn] = ({p['page']: p for p in vi['pages']}, decisions.fusionner(vi, vd)[0],
                     {p['page']: p for p in ni['pages']}, decisions.fusionner(ni, nd)[0])
    vp, vf, np_, nf = cache[nn]
    if pg not in vp or pg not in np_:
        continue
    cv = RX.contextes(RX.avant_html(chemin))
    cn = RX.contextes(open(EC + chemin, encoding='utf-8').read())
    paires = RX.apparier(vp[pg]['elements'], np_[pg]['elements'], cv, cn)
    for ia, ib in paires.items():
        ea = vp[pg]['elements'][ia] if isinstance(ia, int) and ia < len(vp[pg]['elements']) else None
        eb = np_[pg]['elements'][ib] if isinstance(ib, int) and ib < len(np_[pg]['elements']) else None
        if ea is None or eb is None:
            continue
        x = effet(nn, pg, ea['i'], vf[pg][ea['i']], old_rel)
        y = effet(nn, pg, eb['i'], nf[pg][eb['i']], new_rel)
        cpt['éléments appariés'] += 1
        if x != y:
            k = 'explicite' if (nn, pg, eb['i']) in explicites else eb['zone']
            cpt['changés ' + k] += 1
            res.append({'partie': nn, 'page': pg, 'i_avant': ea['i'], 'i': eb['i'], 'zone': eb['zone'],
                        'libelle': eb['libelle'], 'contexte': cn[ib][2],
                        'avant': x, 'apres': y})
json.dump(res, open(F + 'verif-liens/lignes-finitions.json', 'w'), ensure_ascii=False, indent=0)
print(dict(cpt))
for r in res:
    if r['zone'] == 'contenu':
        print(r['partie'], r['page'][:45], '#%d' % r['i'], r['libelle'][:20], '|', str(r['contexte'])[:60], '|', r['avant'], '->', r['apres'])
