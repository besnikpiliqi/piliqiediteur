"""Écrit ecrans-par-partie.tsv : un écran (page) par ligne, avec sa partie proposée."""
import json, os, re, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import base_ecrans as B
import parties_ecrans as P

ICI = os.path.dirname(os.path.abspath(__file__))
SORTIE = os.path.join(os.path.dirname(ICI), 'ecrans-par-partie.tsv')
MANUEL = os.path.join(ICI, 'ecrans-manuel.tsv')


def manuel():
    d = {}
    if os.path.exists(MANUEL):
        for l in open(MANUEL, encoding='utf-8'):
            l = l.rstrip('\n')
            if not l or l.startswith('#'):
                continue
            motif, partie = l.split('\t')[:2]
            d[motif] = partie
    return d


def trouver_rec(p, rec, src):
    r = src.get(p['chemin'])
    if r:
        return r[0], rec.get(r[0])
    if (p['dossier'], p['page']) in rec:
        return (p['dossier'], p['page']), rec[(p['dossier'], p['page'])]
    return None, None


def images():
    w = set()
    f = os.path.join(ICI, 'webp.txt')
    if os.path.exists(f):
        w = set(l.strip() for l in open(f, encoding='utf-8'))
    return w


def main():
    webp = images()
    pages, rec, src, retirees = B.charger()
    ecrans, ratt = B.classer(pages)
    man = manuel()
    lignes = []
    nonclasses = []
    for p in ecrans:
        code = B.code_de(p['page'])
        cle, r = trouver_rec(p, rec, src)
        etat = []
        if p['dossier'] in B.COPIES:
            etat.append('sans original (dossier %s)' % p['dossier'])
        retiree = (p['dossier'], p['page']) in retirees
        partie, moyen = None, ''
        for motif, pt in man.items():
            if re.search(motif, p['chemin']):
                partie, moyen = pt, 'manuel'
                break
        if retiree:
            etat.append('retirée de la galerie')
            if not partie:
                partie, moyen = 'aucune (retirée)', 'retirée'
        elif not r:
            etat.append('hors galerie')
        groupe = (r.get('ecran') if r else None) or code
        if not partie and not retiree:
            partie, moyen = P.partie_cadre(p['titre'])
        if not partie and r:
            partie, moyen = P.partie_par_moteur(r)
            if not partie:
                partie = None
        cop = ratt.get(p['chemin'], [])
        lignes.append({
            'chemin': p['chemin'], 'code': code, 'groupe': groupe, 'titre': p['titre'], 'partie': partie,
            'moyen': moyen, 'etat': ', '.join(etat) or 'écran',
            'copies': ' ; '.join('%s (%s)' % (c[0].split('/', 1)[1], c[1]) for c in cop),
            'moteur': '%s:%s' % cle if cle else '',
            'images': sum(1 for v in ('-clair-390', '-clair-1280', '-sombre-390', '-sombre-1280') if p['chemin'][:-5] + v + '.webp' in webp),
            '_p': p, '_r': r,
        })
    # second passage : une page sans partie prend la partie la plus fréquente des autres états du même code
    par_code = collections.defaultdict(collections.Counter)
    par_groupe = collections.defaultdict(collections.Counter)
    for l in lignes:
        if l['partie'] and not l['partie'].startswith('aucune'):
            par_code[(l['chemin'].split('/')[1], l['code'])][l['partie']] += 1
            par_groupe[(l['chemin'].split('/')[1], l['groupe'])][l['partie']] += 1
    for l in lignes:
        if not l['partie']:
            dos = l['chemin'].split('/')[1]
            c = par_code.get((dos, l['code'])) or par_groupe.get((dos, l['groupe']))
            if not c and dos == 'images-module-1d':
                tot = collections.Counter()
                for (d2, c2), v in par_code.items():
                    if c2 == l['code']:
                        tot.update(v)
                c = tot or None
            if c:
                l['partie'], l['moyen'] = c.most_common(1)[0][0], 'autres états du même écran (%s)' % l['code']
            else:
                pt, mo = P.partie_repli(l['code'], l['titre'], l['chemin'])
                if pt:
                    l['partie'], l['moyen'] = pt, mo
                else:
                    nonclasses.append((l['_p'], l['code'], l['_r'], l['moyen']))
                    l['partie'] = '?'
    for l in lignes:
        del l['_p'], l['_r']
    return lignes, nonclasses, ratt


if __name__ == '__main__':
    lignes, nonclasses, ratt = main()
    if '--liste' in sys.argv:
        c = collections.Counter(m for (_, _, _, m) in nonclasses)
        print('non classées', len(nonclasses), c.most_common(20))
        for p, code, r, m in nonclasses:
            print(p['chemin'][8:80], '|', code, '|', p['titre'][:55], '|', (r or {}).get('sp'), '|', ((r or {}).get('compte') or '')[:25], '|', m)
        sys.exit(0)
    json.dump(lignes, open(os.path.join(ICI, 'ecrans.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    with open(SORTIE, 'w', encoding='utf-8') as f:
        f.write('chemin\tcode\tpartie proposée\ttitre\técran de la galerie\tétat\tmoyen du classement\tpage de la maquette cliquable\timages (clair et sombre, 390 et 1280)\tcopies et versions rattachées\n')
        for l in sorted(lignes, key=lambda x: (x['partie'], x['code'], x['chemin'])):
            f.write('\t'.join([l['chemin'], l['code'], l['partie'], l['titre'], l['groupe'], l['etat'], l['moyen'], l['moteur'], str(l['images']), l['copies']]) + '\n')
        comptees = [l for l in lignes if not l['partie'].startswith('aucune')]
        nb_cop = sum(len(v) for v in ratt.values())
        f.write('# contrôle\tpages lues (écrans et copies, sans depart-* ni index) = %d\tlignes = %d (dont %d retirées de la galerie, non comptées) ; copies et versions rattachées = %d\t%d + %d = %d\n' % (
            len(lignes) + nb_cop, len(lignes), len(lignes) - len(comptees), nb_cop, len(lignes), nb_cop, len(lignes) + nb_cop))
        f.write('# écrans comptés\tpages = %d\tcodes distincts = %d\técrans de galerie distincts = %d ; images rattachées = %d\n' % (len(comptees), len({l['code'] for l in comptees}), len({(l['chemin'].split('/')[1], l['groupe']) for l in comptees}), sum(l['images'] for l in comptees)))
    print('lignes', len(lignes), 'non classées', len(nonclasses))
