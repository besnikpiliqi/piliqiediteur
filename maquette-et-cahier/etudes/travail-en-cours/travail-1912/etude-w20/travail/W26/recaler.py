"""W26a : recale les index (page, index) des décisions de la maquette cliquable après l'insertion des onglets.

Chaque onglet inséré par onglets.py est un élément cliquable de plus : tout élément d'une page changée dont l'index
ancien est plus grand que le point d'insertion avance d'autant (decalages.json, écrit par onglets.py).
Sans ce recalage, decisions.py refuse ces entrées (« le libellé ne correspond plus : relancer inventaire.py »).

  python3 -I recaler.py            essai : compte, fichier par fichier, les entrées qui avancent ; vérifie que chacune
                                   désigne bien, dans l'inventaire d'avant, un élément de son libellé ; n'écrit rien
  python3 -I recaler.py --ecrire   recale (copie de chaque fichier changé dans avant-recalage/, jamais écrasée) ;
                                   refuse d'écrire s'il reste un avertissement, ou si avant-recalage/ existe déjà
                                   (une seconde passe décalerait deux fois)

Fichiers lus (les seuls qui portent des (page, index) relus par le moteur ou par integrer.py) :
  maquette-cliquable/moteur/parties/*/decisions.json (elements), parties/*/w20.json (entrees),
  etude-w20/plan.json et etude-w20/lots/*.json (depart et boutons des écrans), etude-w20/travail/reste-*-decisions.json (manuel),
  etude-w20/travail/W26/decisions-*.json (décisions du sous-lot W26b, à recaler avant d'être intégrées).
Les sorties du moteur (inventaire.json, liens-entre-parties.json, ecrans-a-dessiner.json, sortie/) se refont.
À lancer après onglets.py, avant inventaire.py : l'inventaire d'avant sert au contrôle des libellés.
"""
import json, os, re, sys, glob, shutil, collections
ICI = os.path.dirname(os.path.abspath(__file__))
R = '/tmp/claude-0/s/776445562285/scratchpad'
MOT = R + '/maquette-cliquable/moteur/parties'
W = R + '/etude-w20'
SORTIE = os.environ.get('W26_SORTIE') or ICI
GARDE = os.path.join(SORTIE, 'avant-recalage')


def norm(l):
    return re.sub(r'\s+', ' ', (l or '')).strip()


def charger_decalages():
    f = os.path.join(SORTIE, 'decalages.json')
    if not os.path.isfile(f):
        return None
    res = {}
    for d in json.load(open(f)):
        for z in d['parties']:
            if 'insertions' in z:
                res[d['page']] = z['insertions']   # même page, même fichier : même décalage dans chaque partie
    return res


def nouvel_index(i, ins):
    return i + sum(x['n'] for x in ins if i > x['apres_index'])


def inventaires():
    res = {}
    for nn in sorted(os.listdir(MOT)):
        f = os.path.join(MOT, nn, 'inventaire.json')
        if os.path.isfile(f):
            for p in json.load(open(f))['pages']:
                res.setdefault(p['page'], p['elements'])
    return res


def fichiers():
    fs = sorted(glob.glob(MOT + '/*/decisions.json')) + sorted(glob.glob(MOT + '/*/w20.json'))
    fs += sorted(f for f in glob.glob(W + '/lots/*.json') if not re.search(r'-liens', f))
    fs += [W + '/plan.json']        # integrer.py (preparer, telechargements, suite) y relit page, index et libellé
    fs += sorted(glob.glob(W + '/travail/reste-*-decisions.json'))
    # décisions préparées par le sous-lot W26b (boutons sans écran), en partie sur des pages dont la barre change
    fs += sorted(glob.glob(W + '/travail/W26/decisions-*.json'))
    return fs


def parcourir(o, dec, inv, cpt, probs, f, ecrire):
    """Recale en place chaque dict qui porte page et index (entier)."""
    if isinstance(o, dict):
        p, i = o.get('page'), o.get('index')
        if isinstance(i, int) and p in dec:
            j = nouvel_index(i, dec[p])
            lib = o.get('libelle')
            els = inv.get(p)
            if els is not None and lib is not None and (i >= len(els) or norm(els[i]['libelle']) != norm(lib)):
                # entrée déjà décalée avant W26a (plan.json d'avant les lots W20) : integrer.py l'écarte déjà
                # (« déplacé ou changé ») ; laissée telle quelle, jamais avancée
                probs.append('%s : %s #%d « %s » ne désignait déjà plus cet élément avant W26a : laissée' % (os.path.relpath(f, R), p, i, lib))
                return
            if j != i:
                cpt[f] += 1
                if ecrire:
                    o['index'] = j
        for v in o.values():
            parcourir(v, dec, inv, cpt, probs, f, ecrire)
    elif isinstance(o, list):
        for v in o:
            parcourir(v, dec, inv, cpt, probs, f, ecrire)


def main():
    ecrire = '--ecrire' in sys.argv
    dec = charger_decalages()
    if dec is None:
        print('decalages.json absent : onglets.py n’a pas encore écrit les pages ; rien à recaler')
        if not ecrire:
            # essai sans decalages.json : le plan d'onglets.py donne les mêmes décalages
            sys.path.insert(0, ICI)
            import onglets as O
            par_cle = O.matrice()
            invs = O.inventaires()
            dec = {}
            for x in O.cibles():
                src, edits, info = O.plan_page(x, par_cle, depuis_avant=True)
                if info['insertions']:
                    page = os.path.basename(x['f'])[:-5]
                    for z in O.decalage(page, [O.norm(l) for l in info['barre']['labs']], info['insertions'], invs):
                        if 'insertions' in z:
                            dec[page] = z['insertions']
            print('décalages tirés du plan d’onglets.py : %d pages' % len(dec))
        else:
            sys.exit(1)
    if ecrire and os.path.isdir(GARDE) and os.listdir(GARDE):
        print('avant-recalage/ existe déjà : le recalage a déjà été écrit ; une seconde passe décalerait deux fois. Rien d’écrit.')
        sys.exit(1)
    inv = inventaires()
    cpt, probs = collections.Counter(), []
    if ecrire:
        # d'abord un essai complet : aucun avertissement, sinon rien ne s'écrit
        essai_probs = []
        for f in fichiers():
            try:
                parcourir(json.load(open(f)), dec, inv, collections.Counter(), essai_probs, f, False)
            except Exception as ex:
                essai_probs.append('%s illisible : %s' % (f, ex))
        hors_plan = [p for p in essai_probs if not p.startswith('etude-w20/plan.json')]
        if hors_plan:
            for p in hors_plan[:60]:
                print('AVERTISSEMENT :', p)
            print('%d avertissements hors de plan.json : rien d’écrit' % len(hors_plan))
            sys.exit(1)
    for f in fichiers():
        try:
            d = json.load(open(f))
        except Exception as ex:
            probs.append('%s illisible : %s' % (f, ex)); continue
        avant = cpt[f]
        parcourir(d, dec, inv, cpt, probs, f, ecrire)
        if ecrire and cpt[f] > avant:
            g = os.path.join(GARDE, os.path.relpath(f, R))
            os.makedirs(os.path.dirname(g), exist_ok=True)
            if not os.path.exists(g):
                shutil.copy2(f, g)
            with open(f, 'w', encoding='utf-8') as h:
                json.dump(d, h, ensure_ascii=False, indent=1)
    for f, n in sorted(cpt.items(), key=lambda kv: -kv[1]):
        print('%6d  %s' % (n, os.path.relpath(f, R)))
    print('%s : %d entrées avancent dans %d fichiers' % ('ÉCRIT' if ecrire else 'ESSAI (rien d’écrit)', sum(cpt.values()), len(cpt)))
    for p in probs[:60]:
        print('AVERTISSEMENT :', p)
    hp = [p for p in probs if not p.startswith('etude-w20/plan.json')]
    print('%d avertissements (%d dans plan.json, entrées déjà décalées avant W26a et laissées ; %d ailleurs)' % (len(probs), len(probs) - len(hp), len(hp)))


if __name__ == '__main__':
    main()
