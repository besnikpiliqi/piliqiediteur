"""Tour 2 des finitions W26 : relevé des liens effectifs (décision de la partie + reliure de relier.py) de chaque élément
de chaque page servie, pour comparer avant et après la chaîne. Lecture seule ; écrit le relevé donné en argument.
Usage : python3 -I liens_effectifs.py <sortie.json>
        python3 -I liens_effectifs.py --comparer <avant.json> <apres.json> <ecarts.json>"""
import collections, json, sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/finitions')


def relever(sortie):
    import liens_finitions as L  # se place dans le dossier du moteur
    parts, pages, finals, servies, ordre, rel = L.charger()
    out = {}
    for k in ordre:
        nn, n = k.split(':', 1)
        p = pages[k]
        for e in p['elements']:
            x = finals[nn][n][e['i']]
            lien = rel.get(nn, {}).get(n, {}).get(str(e['i']))
            t = L.effectif(finals, rel, nn, n, e)
            marque = bool(lien and lien.endswith('|x')) or bool(x.get('autre_exemple'))
            out['%s#%d' % (k, e['i'])] = [e['zone'], e['libelle'][:80], t, marque, p['compte'][:60]]
    json.dump(out, open(sortie, 'w', encoding='utf-8'), ensure_ascii=False)
    print(len(out), 'éléments relevés')


def comparer(fa, fb, fo):
    a = json.load(open(fa, encoding='utf-8'))
    b = json.load(open(fb, encoding='utf-8'))
    # par page : suite (zone, libellé) -> cible ; un élément décalé par un changement de page se retrouve par son rang
    def par_page(d):
        pp = collections.defaultdict(list)
        for k, v in d.items():
            pg, i = k.rsplit('#', 1)
            pp[pg].append((int(i), v))
        return {pg: sorted(l) for pg, l in pp.items()}
    pa, pb = par_page(a), par_page(b)
    ecarts = []
    for pg in sorted(set(pa) | set(pb)):
        la, lb = pa.get(pg, []), pb.get(pg, [])
        if not la or not lb:
            ecarts.append({'page': pg, 'sorte': 'page ' + ('nouvelle' if not la else 'retirée')})
            continue
        ra, rb = collections.defaultdict(list), collections.defaultdict(list)
        for i, v in la:
            ra[(v[0], v[1])].append((i, v))
        for i, v in lb:
            rb[(v[0], v[1])].append((i, v))
        for cle in sorted(set(ra) | set(rb)):
            xa, xb = ra.get(cle, []), rb.get(cle, [])
            for j in range(max(len(xa), len(xb))):
                va = xa[j][1] if j < len(xa) else None
                vb = xb[j][1] if j < len(xb) else None
                if va is None or vb is None:
                    ecarts.append({'page': pg, 'zone': cle[0], 'libelle': cle[1], 'sorte': 'élément ' + ('nouveau' if va is None else 'retiré'),
                                   'avant': va[2:4] if va else None, 'apres': vb[2:4] if vb else None})
                elif va[2:4] != vb[2:4]:
                    ecarts.append({'page': pg, 'zone': cle[0], 'libelle': cle[1], 'sorte': 'cible changée',
                                   'avant': va[2:4], 'apres': vb[2:4], 'compte': vb[4]})
    json.dump(ecarts, open(fo, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    c = collections.Counter((e['sorte'], e.get('libelle', '')[:30]) for e in ecarts)
    print(len(ecarts), 'écarts')
    for k, v in c.most_common(40):
        print(' ', v, k)


if __name__ == '__main__':
    if sys.argv[1:2] == ['--comparer']:
        comparer(*sys.argv[2:5])
    else:
        relever(sys.argv[1])
