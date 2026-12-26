"""Les 229 écrans acceptés (PARTIES-ET-ECRANS.md) retrouvés dans la maquette cliquable par leur route."""
import json, glob, os, re, collections
F = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/PARTIES-ET-ECRANS.md'
MOT = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties'
ICI = os.path.dirname(os.path.abspath(__file__))


def norm(r):
    try:
        d = json.loads(r)
    except Exception:
        return None
    return json.dumps(d, sort_keys=True, ensure_ascii=False)


def main():
    l229 = []
    for i, l in enumerate(open(F, encoding='utf-8'), 1):
        if 78 <= i < 318:
            m = re.match(r'^\| (\d{3}) \| (.*?) \| `([^`]*)` \|', l)
            if m:
                l229.append((m.group(1), m.group(2), m.group(3)))
    # route -> pages cibles
    cibles = collections.defaultdict(set)
    for f in glob.glob(os.path.join(MOT, '*', 'inventaire.json')):
        part = os.path.basename(os.path.dirname(f))
        d = json.load(open(f, encoding='utf-8'))
        for p in d['pages']:
            for e in p['elements']:
                r = e.get('data_r')
                if not r:
                    continue
                k = norm(r)
                dec = e.get('decision') or {}
                if dec.get('action') == 'page' and dec.get('cible'):
                    cibles[k].add('%s:%s' % (part, dec['cible']))
                elif dec.get('action') == 'hors' and dec.get('cible_hors'):
                    cibles[k].add(dec['cible_hors'])
                elif dec.get('etat') == 'a_decider':
                    for c in dec.get('candidats_hors') or []:
                        cibles[k].add(c)
                    for s in dec.get('suggestions') or []:
                        if s.get('page'):
                            cibles[k].add('%s:%s' % (part, s['page']))
    ecr = json.load(open(os.path.join(ICI, 'ecrans.json'), encoding='utf-8'))
    par_mot = {l['moteur']: l for l in ecr if l['moteur']}
    import sys
    sys.path.insert(0, ICI)
    import parties_ecrans as P
    ONG = {'syn': 'Synthèse', 'fiche': 'Fiche', 'pieces': 'Pièces', 'vach': 'Ventes et achats', 'charges': 'Charges',
           'banque': 'Banque', 'ecr': 'Écritures', 'comptes': 'Comptes', 'tva': 'TVA', 'stock': 'Stock et occasions',
           'ctrl': 'Contrôles', 'conseil': 'Conseil et IS', 'mission': 'Mission', 'echanges': 'Échanges',
           'paie': 'Paie et DSN', 'juridique': 'Juridique'}
    recs = {}
    for f in glob.glob(os.path.join(MOT, '*', 'inventaire.json')):
        part = os.path.basename(os.path.dirname(f))
        for p in json.load(open(f, encoding='utf-8'))['pages']:
            recs['%s:%s' % (part, p['page'])] = p
    par_onglet = collections.defaultdict(list)
    for cle, l in par_mot.items():
        r = recs.get(cle) or {}
        m = (r.get('menu_actif') or [''])[0]
        if r.get('sp') == 'cab' and re.match(r'^\d{4} ', m):
            o = P.onglet_actif(r)
            par_onglet[(m[:4], o)].append(l)
            par_onglet[('*', o)].append(l)
            if re.search(r'(?i)2035', l['titre']):
                par_onglet[(m[:4], 'bnc')].append(l)
                par_onglet[('*', 'bnc')].append(l)
            if re.search(r'(?i)recettes et dépenses', l['titre']):
                par_onglet[(m[:4], 'Recettes et dépenses')].append(l)
    trouves, manques = [], []
    for num, titre, route in l229:
        k = norm(route)
        hit = [par_mot[c] for c in sorted(cibles.get(k, ())) if c in par_mot]
        if not hit:
            try:
                rd = json.loads(route)
            except Exception:
                rd = {}
            if rd.get('v') == 'dos':
                t = rd.get('t')
                o = 'bnc' if t == 'bnc' else ONG.get(t)
                hit = par_onglet.get((rd.get('d'), o)) or (par_onglet.get((rd.get('d'), 'Recettes et dépenses')) if t == 'banque' else None) or par_onglet.get(('*', o)) or []
        if hit:
            parts = collections.Counter(h['partie'] for h in hit)
            trouves.append((num, titre, parts.most_common(1)[0][0], hit[0]['code']))
        else:
            manques.append((num, titre, route))
    json.dump({'trouves': trouves, 'manques': manques}, open(os.path.join(ICI, 'routes229.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('229 lus', len(l229), 'retrouvés', len(trouves), 'non retrouvés', len(manques))
    for m in manques[:40]:
        print('  ', m)


if __name__ == '__main__':
    main()
