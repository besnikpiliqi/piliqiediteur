"""W20 (20/12/2026) : range dans la maquette cliquable les écrans dessinés par les lots W20.

Usage (depuis n'importe où) :
  python3 -I integrer.py galeries LOT [LOT ...]    ajoute une section par page nouvelle dans la galerie de sa partie (idempotent)
  python3 -I integrer.py preparer LOT [LOT ...]    relance index_global.py et inventaire.py des parties touchées,
                                                   écrit moteur/parties/NN/w20.json (entrées des lots donnés remplacées)
  python3 -I integrer.py telechargements           écrit dans w20.json les boutons des écrans « téléchargement » : affichage
  python3 -I integrer.py suite                     écrit dans w20.json, pour chaque élément de chaque partie encore « à dessiner »
                                                   dont l'écran a été dessiné par un lot W20 (même texte d'écran que le plan),
                                                   le lien vers la page nouvelle (« affichage » pour un téléchargement) ;
                                                   à lancer après telechargements, avant manuel
  python3 -I integrer.py manuel                    écrit dans w20.json les boutons décidés à la main (travail/reste-104 et reste-130-decisions.json,
                                                   hors « a_dessiner ») : à lancer après preparer et telechargements, avant appliquer
  python3 -I integrer.py corrigees LOT [LOT ...]   écrit dans w20.json les liens que les lots posent sur des pages déjà dans la maquette
                                                   (<lot>-liens-pages-corrigees.json, <lot>-liens-etats.json) : après manuel, avant appliquer
  python3 -I integrer.py appliquer [NN ...]        fusionne w20.json dans decisions.json (toutes les parties qui en ont un si rien n'est donné)

Ce que fait `preparer` :
  1. les boutons qui menaient à l'écran « à dessiner » mènent à la page nouvelle (lien dans la partie, sinon « hors »
     avec `cible_hors`, que relier.py change en lien vers l'autre partie) ;
  2. dans chaque page nouvelle (et ses pages « -apres »), les liens du lot (`W/lots/<lot>-liens.json`) ;
  3. les autres éléments encore « à décider » prennent la décision de l'élément pareil de la page de départ
     (même zone et même clé, dans l'ordre), sinon de la page modèle (« vu par »), sinon restent « à dessiner ».
Rien n'est écrit hors de etude-w20 et de maquette-cliquable/moteur/parties ; la maquette (EC) n'est touchée que par `galeries`
(fichiers index.html des galeries)."""
import html
import json
import os
import re
import shutil
import subprocess
import sys

W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = os.path.dirname(W)
EC = os.path.join(R, 'maquette', 'maquette-et-cahier', 'en-cours')
MOTEUR = os.path.join(R, 'maquette-cliquable', 'moteur')
SAUVE = os.path.join(R, 'maquette-cliquable', 'sauvegardes-moteur', 'avant-w20')
sys.path.insert(0, MOTEUR)
import decisions  # noqa: E402
from commun import norm, autre_exemple, meme_compte  # noqa: E402

JOURNAL = []


def log(m):
    JOURNAL.append(m)


def lire_json(f):
    with open(f, encoding='utf8') as o:
        return json.load(o)


def ecrire_json(f, d):
    os.makedirs(os.path.dirname(f), exist_ok=True)
    with open(f, 'w', encoding='utf8') as o:
        json.dump(d, o, ensure_ascii=False, indent=1)


def partie_de_dossier(d):
    assert d.startswith('images-module-'), d
    return d[len('images-module-'):]


def lot(nom):
    return lire_json(os.path.join(W, 'lots', nom + '.json'))


def liens_du_lot(nom):
    f = os.path.join(W, 'lots', nom + '-liens.json')
    return lire_json(f) if os.path.isfile(f) else []


def pages_du_lot_ecran(e):
    """Page nouvelle puis ses pages « -apres » (fichiers présents), dans l'ordre des noms."""
    d = os.path.join(EC, e['dossier'])
    n = e['page_nouvelle']
    out = []
    if os.path.isfile(os.path.join(d, n + '.html')):
        out.append(n)
    ap = sorted(f[:-5] for f in os.listdir(d) if f.startswith(n + '-apres') and f.endswith('.html')
                and re.fullmatch(re.escape(n) + r'-apres(-\d+)?', f[:-5]))
    return out + ap


def lisezmoi(nom):
    """{page: {titre, montre}} depuis le tableau du LISEZMOI du lot."""
    f = os.path.join(EC, 'images-module-1d', 'LISEZMOI-ECH-%s.md' % nom)
    res = {}
    if not os.path.isfile(f):
        return res
    tete = None
    for ligne in open(f, encoding='utf8'):
        if not ligne.startswith('|'):
            continue
        cols = [c.strip() for c in ligne.strip().strip('|').split('|')]
        if tete is None:
            if 'Page' in cols and 'Titre' in cols:
                tete = cols
            continue
        if set(''.join(cols)) <= set('-: '):
            continue
        if len(cols) < len(tete):
            continue
        r = dict(zip(tete, cols))
        p = r.get('Page', '').strip('`').strip()
        p = re.sub(r'\.html$', '', p)
        if p:
            res[p] = {'titre': r.get('Titre', ''), 'montre': r.get('Ce qui se montre', '')}
    return res


def section(page, titre, montre):
    t = html.escape(titre, quote=True)
    m = html.escape(montre, quote=False)
    figs = []
    for groupe, classe in (('1280', 'grille'), ('390', 'grille grille--telephone')):
        f = []
        for mode, mot in (('clair', 'Clair'), ('sombre', 'Sombre')):
            f.append('      <figure><div class="cadre"><img src="%s-%s-%s.webp" alt="%s, mode %s, %s px"></div><figcaption>%s · %s px</figcaption></figure>'
                     % (page, mode, groupe, t, mode, groupe, mot, groupe))
        figs.append('    <div class="%s">\n%s\n    </div>' % (classe, '\n'.join(f)))
    return ('<section class="ecran" id="%s">\n'
            '    <div class="ecran__tete"><h3>%s</h3><span class="etiquette">Nouveau</span><span class="fichier">%s</span></div>\n'
            '    <p>%s <a href="%s.html">Ouvrir la page</a></p>\n%s\n  </section>' % (page, t, page, m, page, '\n'.join(figs)))


def galeries(lots):
    for nom in lots:
        L = lot(nom)
        lz = lisezmoi(nom)
        for e in L['ecrans']:
            f = os.path.join(EC, e['dossier'], 'index.html')
            s = open(f, encoding='utf8').read()
            apres = e['depart']['page']
            for p in pages_du_lot_ecran(e):
                if re.search(r'<section class="ecran" id="%s"' % re.escape(p), s):
                    apres = p
                    continue
                info = lz.get(p)
                if not info:
                    log('%s : %s absente du LISEZMOI, titre pris de la page' % (nom, p))
                    h = open(os.path.join(EC, e['dossier'], p + '.html'), encoding='utf8').read()
                    m = re.search(r'<title>(.*?)</title>', h, re.S)
                    info = {'titre': html.unescape(m.group(1)).strip() if m else p, 'montre': e['ecran']}
                bloc = section(p, info['titre'] or p, info['montre'] or e['ecran'])
                m = re.search(r'<section class="ecran" id="%s"' % re.escape(apres), s)
                if m:
                    k = s.index('</section>', m.end()) + len('</section>')
                else:
                    tous = [x.end() for x in re.finditer(r'</section>', s)]
                    k = tous[-1] if tous else s.rindex('</main>')
                s = s[:k] + '\n  ' + bloc + s[k:]
                apres = p
                log('galerie %s : + %s' % (e['dossier'], p))
            with open(f, 'w', encoding='utf8') as o:
                o.write(s)


def lancer(args):
    r = subprocess.run([sys.executable, '-I'] + args, cwd=MOTEUR, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout[-3000:], r.stderr[-3000:])
        raise SystemExit('échec : %s' % ' '.join(args))
    return r.stdout


class Partie:
    def __init__(self, nn):
        self.nn = nn
        self.inv = lire_json(os.path.join(MOTEUR, 'parties', nn, 'inventaire.json'))
        self.dec = lire_json(os.path.join(MOTEUR, 'parties', nn, 'decisions.json'))
        # sans les entrées W20 déjà fusionnées : on repart des décisions d'avant
        d = dict(self.dec)
        d['elements'] = [x for x in self.dec.get('elements', []) if 'w20' not in x]
        self.final, self.err, _ = decisions.fusionner(self.inv, d)
        self.pages = {p['page']: p for p in self.inv['pages']}


PARTIES = {}


def P(nn):
    if nn not in PARTIES:
        PARTIES[nn] = Partie(nn)
    return PARTIES[nn]


def trouver_partie(page, indices):
    for nn in indices:
        if page in P(nn).pages:
            return nn
    for nn in toutes_parties():
        if page in P(nn).pages:
            return nn
    return None


def toutes_parties():
    return [x.strip() for x in open(os.path.join(R, 'maquette-cliquable', 'parties-finies.txt'), encoding='utf8').read().split() if x.strip()]


def vers(nn_ici, nn_cible, page_cible, raison, lot_nom, extra=None):
    """Entrée de décision vers `page_cible` de la partie `nn_cible`, vue depuis la partie `nn_ici`."""
    if nn_ici == nn_cible:
        d = {'decision': 'page', 'cible': page_cible}
    else:
        d = {'decision': 'hors', 'cible_hors': '%s:%s' % (nn_cible, page_cible)}
    d['raison'] = raison
    d['w20'] = lot_nom
    if extra:
        d.update(extra)
    return d


def traduire(final_src, nn_src, nn_ici, dessines, lot_nom):
    """Décision finale d'un élément de la page source, traduite pour la partie `nn_ici`. None si rien d'utile."""
    a = final_src.get('action')
    if a == 'page':
        return vers(nn_ici, nn_src, final_src['cible'], 'W20 : comme l’élément pareil de la page de départ', lot_nom)
    if a == 'hors':
        d = {'decision': 'hors', 'cible_hors': final_src.get('cible_hors'), 'candidats_hors': final_src.get('candidats_hors', []),
             'raison': 'W20 : comme l’élément pareil de la page de départ', 'w20': lot_nom}
        if d['cible_hors'] and d['cible_hors'].split(':', 1)[0] == nn_ici:
            return {'decision': 'page', 'cible': d['cible_hors'].split(':', 1)[1], 'raison': d['raison'], 'w20': lot_nom}
        return d
    if a == 'a_dessiner':
        return {'decision': 'a_dessiner', 'ecran': final_src.get('ecran') or 'écran à dessiner',
                'raison': 'W20 : comme l’élément pareil de la page de départ', 'w20': lot_nom}
    if a in ('affichage', 'sans_effet'):
        return {'decision': a, 'raison': 'W20 : comme l’élément pareil de la page de départ', 'w20': lot_nom}
    return None


VOILES_DATA_A = ('mclose-bg', 'm1fermerfenetre-fond')
VOILES_CLASSES = {'ov', 'voile', 'pile-m__voile', 'modal-fige'}


def est_voile(x):
    """Fond d'une fenêtre (voile) : un geste d'affichage qui ferme la fenêtre, jamais un lien vers une autre page."""
    return x.get('data_a') in VOILES_DATA_A or bool(VOILES_CLASSES & set(x.get('classes') or []))


def apparier(els_n, els_s):
    """index de la page nouvelle -> index de la page source : même zone et même clé dans l'ordre, puis même clé, puis même libellé."""
    res = {}
    pris = set()
    for cle_f in (lambda e: (e['zone'], e['cle']), lambda e: e['cle'], lambda e: norm(e['libelle']).lower()):
        rang_s = {}
        for e in els_s:
            rang_s.setdefault(cle_f(e), []).append(e['i'])
        vus = {}
        for e in els_n:
            if e['i'] in res:
                continue
            k = cle_f(e)
            j = vus.get(k, 0)
            cands = [x for x in rang_s.get(k, []) if x not in pris]
            vus[k] = j + 1
            if cands:
                x = rang_s[k][j] if j < len(rang_s[k]) and rang_s[k][j] not in pris else cands[0]
                res[e['i']] = x
                pris.add(x)
    return res


def preparer(lots):
    sans_inv = os.environ.get('W20_SANS_INVENTAIRE') == '1'
    if not sans_inv:
        lancer(['index_global.py'])
    touchees = set()
    plan = {e['id']: e for e in lire_json(os.path.join(W, 'plan.json'))}
    donnees = []
    for nom in lots:
        for e in lot(nom)['ecrans']:
            nn = partie_de_dossier(e['dossier'])
            touchees.add(nn)
            for b in plan.get(e['id'], {}).get('boutons', []):
                touchees.add(b['partie'])
            donnees.append((nom, e))
    for nn in sorted(touchees):
        if not sans_inv:
            lancer(['inventaire.py', nn])
    PARTIES.clear()
    entrees = {}  # nn -> [entrée]
    compte = {'boutons': 0, 'boutons_refuses': 0, 'liens': 0, 'liens_introuvables': 0, 'depart': 0, 'modele': 0, 'reste_a_dessiner': 0, 'cible_absente': 0}

    deja_vus = set()

    def ajouter(nn, page, i, d):
        pg = P(nn).pages[page]
        if d.get('decision') == 'page' and d.get('cible') not in P(nn).pages:
            log('%s #%d : cible %s absente de la partie %s, entrée laissée' % (page, i, d.get('cible'), nn))
            compte['cible_absente'] += 1
            return
        if d.get('decision') == 'page' and d.get('cible') != page and pg['elements'][i]['zone'] not in ('menu', 'entete', 'note') \
                and autre_exemple(pg['compte'], P(nn).pages[d['cible']]['compte']) is None:
            log('%s #%d : %s est d’un compte de l’autre côté, élément laissé hors' % (page, i, d['cible']))
            compte['autre_cote'] = compte.get('autre_cote', 0) + 1
            d = {'decision': 'hors', 'cible_hors': None, 'raison': 'W20 : la page proposée est d’un compte de l’autre côté (cabinet ↔ société)', 'w20': d.get('w20')}
        if d.get('decision') == 'page' and d.get('cible') != page and pg['elements'][i]['zone'] in ('menu', 'entete') \
                and not meme_compte(P(nn).pages[d['cible']]['compte'], pg['compte']):
            log('%s #%d : entrée de menu vers %s, page d’un autre compte, laissée hors' % (page, i, d['cible']))
            compte['menu_autre_compte'] = compte.get('menu_autre_compte', 0) + 1
            d = {'decision': 'hors', 'cible_hors': None, 'raison': 'W20 : entrée de menu dont la page est dessinée pour un autre compte (relier.py)', 'w20': d.get('w20')}
        if (nn, page, i) in deja_vus:
            compte['doublons'] = compte.get('doublons', 0) + 1
            return
        deja_vus.add((nn, page, i))
        d = dict(d, page=page, index=i, libelle=pg['elements'][i]['libelle'], w16='nouveau')
        entrees.setdefault(nn, []).append(d)

    # carte des boutons « à dessiner » résolus : (partie, page, index) -> (partie de la page nouvelle, page nouvelle)
    dessines = {}
    for nom, e in donnees:
        nn = partie_de_dossier(e['dossier'])
        if e['page_nouvelle'] not in P(nn).pages:
            log('%s %s : page %s absente de l’inventaire de la partie %s (galerie ?)' % (nom, e['id'], e['page_nouvelle'], nn))
            continue
        for b in plan.get(e['id'], {}).get('boutons', []):
            dessines[(b['partie'], b['page'], b['index'])] = (nn, e['page_nouvelle'])
    for nom, e in donnees:
        nn = partie_de_dossier(e['dossier'])
        if e['page_nouvelle'] not in P(nn).pages:
            continue
        cpt_n = P(nn).pages[e['page_nouvelle']]['compte']
        # 1. les boutons qui menaient à l'écran
        for b in plan.get(e['id'], {}).get('boutons', []):
            pb = P(b['partie'])
            if b['page'] not in pb.pages:
                log('%s %s : page de bouton %s:%s absente' % (nom, e['id'], b['partie'], b['page']))
                continue
            els = pb.pages[b['page']]['elements']
            if b['index'] >= len(els) or norm(els[b['index']]['libelle']) != norm(b['libelle']):
                log('%s %s : bouton %s:%s #%d « %s » déplacé ou changé' % (nom, e['id'], b['partie'], b['page'], b['index'], b['libelle']))
                compte['boutons_refuses'] += 1
                continue
            if autre_exemple(pb.pages[b['page']]['compte'], cpt_n) is None and b['partie'] == nn:
                log('%s %s : bouton %s:%s #%d d’un compte de l’autre côté, laissé à dessiner' % (nom, e['id'], b['partie'], b['page'], b['index']))
                compte['boutons_refuses'] += 1
                continue
            ajouter(b['partie'], b['page'], b['index'], vers(b['partie'], nn, e['page_nouvelle'], 'W20 : écran dessiné (%s, %s)' % (e['id'], nom), nom))
            compte['boutons'] += 1
        # page de départ et pages modèles
        nn_dep = trouver_partie(e['depart']['page'], [b['partie'] for b in plan.get(e['id'], {}).get('boutons', [])] + [nn])
        modeles = []
        for m in e.get('modeles_vus_par_un_autre_compte', []):
            # un modèle s'écrit « partie:page » (lots W25) ou {'page': « partie:page », …} (lots W20 à W24)
            mp, mn = (m['page'] if isinstance(m, dict) else m).split(':', 1)
            if mn in P(mp).pages:
                modeles.append((mp, mn))
        liens = [x for x in liens_du_lot(nom)]
        for p in pages_du_lot_ecran(e):
            if p not in P(nn).pages:
                log('%s : page %s absente de l’inventaire %s' % (nom, p, nn))
                continue
            els_n = P(nn).pages[p]['elements']
            fin_n = P(nn).final[p]
            faits = set()
            # 2. liens du lot
            # le fond d'une fenêtre (voile) n'est jamais un lien : son libellé contient tout le texte de la fenêtre
            els_l = [x for x in els_n if not est_voile(x)]
            for lk in [x for x in liens if x['page'] == p]:
                lib = norm(lk['libelle']).lower()
                cands = [x for x in els_l if norm(x['libelle']).lower() == lib and x['zone'] != 'menu' and x['i'] not in faits]
                if not cands:
                    cands = [x for x in els_l if lib and lib in norm(x['libelle']).lower() and x['zone'] != 'menu' and x['i'] not in faits]
                if not cands:
                    cands = [x for x in els_l if norm(x['libelle']).lower() == lib and x['i'] not in faits]
                if not cands:
                    sans = re.sub(r'\s+', '', lib)
                    cands = [x for x in els_l if sans and re.sub(r'\s+', '', norm(x['libelle']).lower()) == sans and x['i'] not in faits]
                if not cands:
                    log('%s : lien « %s » de %s sans élément pareil dans la page' % (nom, lk['libelle'], p))
                    compte['liens_introuvables'] += 1
                    continue
                c = lk['cible']
                for x in cands[:1] if len(cands) > 1 and any(lk2 is not lk and lk2['page'] == p and norm(lk2['libelle']).lower() == lib for lk2 in liens) else cands:
                    if c == 'depart':
                        if nn_dep is None:
                            log('%s : page de départ %s introuvable' % (nom, e['depart']['page']))
                            continue
                        d = vers(nn, nn_dep, e['depart']['page'], 'W20 : lien du lot (retour à la page de départ)', nom)
                    elif c == 'affichage':
                        d = {'decision': 'affichage', 'raison': 'W20 : lien du lot (geste d’affichage)', 'w20': nom}
                    else:
                        cn, cp = c.split(':', 1)
                        d = vers(nn, cn, cp, 'W20 : lien du lot', nom)
                    ajouter(nn, p, x['i'], d)
                    faits.add(x['i'])
                    compte['liens'] += 1
            # 3. le reste encore « à décider » : page de départ, puis modèle
            reste = [x for x in els_n if x['i'] not in faits and fin_n[x['i']]['source'] == 'a_decider']
            if not reste:
                continue
            sources = []
            if nn_dep is not None:
                sources.append(('depart', nn_dep, e['depart']['page']))
            for mp, mn in modeles:
                sources.append(('modele', mp, mn))
            for sorte, sn, sp in sources:
                if not reste:
                    break
                els_s = P(sn).pages[sp]['elements']
                carte = apparier(reste, els_s)
                encore = []
                for x in reste:
                    j = carte.get(x['i'])
                    d = None
                    if j is not None:
                        fs = P(sn).final[sp][j]
                        if fs.get('action') == 'a_dessiner' and (sn, sp, j) in dessines:
                            tn, tp = dessines[(sn, sp, j)]
                            d = vers(nn, tn, tp, 'W20 : écran dessiné par W20', nom)
                        else:
                            d = traduire(fs, sn, nn, dessines, nom)
                        if d and d['decision'] == 'page' and d['cible'] not in P(nn).pages:
                            d = None
                    if d is None:
                        encore.append(x)
                        continue
                    ajouter(nn, p, x['i'], d)
                    compte[sorte] += 1
                reste = encore
            encore = []
            for x in reste:
                dx = x['decision']
                d = None
                for sg in dx.get('suggestions') or []:
                    c = sg.get('page')
                    if c in P(nn).pages and c != p and autre_exemple(P(nn).pages[p]['compte'], P(nn).pages[c]['compte']) is not None:
                        d = {'decision': 'page', 'cible': c, 'au_plus_proche': True,
                             'raison': 'W20 : page proche proposée par l’inventaire (autre exemple)', 'w20': nom}
                        break
                if d is None and dx.get('candidats_hors'):
                    d = {'decision': 'hors', 'cible_hors': dx['candidats_hors'][0], 'candidats_hors': dx['candidats_hors'],
                         'raison': 'W20 : écran dessiné dans une autre partie (inventaire)', 'w20': nom}
                lx = norm(x['libelle']).lower()
                if d is None and (re.match(r'^(afficher|masquer) le mot de passe|^tout\b|^t[ée]l[ée]charger|^exporter', lx) or re.search(r'\b(pdf|csv|xlsx|tableur)\b', lx)):
                    d = {'decision': 'affichage', 'raison': 'W20 : geste d’affichage', 'w20': nom}
                if d is None and (x['zone'] == 'menu' or lx == 'déconnexion'):
                    d = {'decision': 'hors', 'cible_hors': None, 'raison': 'W20 : entrée de menu reliée par relier.py', 'w20': nom}
                if d is None:
                    encore.append(x)
                    continue
                ajouter(nn, p, x['i'], d)
                compte['proche'] = compte.get('proche', 0) + 1
            reste = encore
            for x in reste:
                ajouter(nn, p, x['i'], {'decision': 'a_dessiner', 'ecran': 'Suite de « %s » (%s)' % (norm(x['libelle'])[:60], p),
                                        'raison': 'W20 : aucun élément pareil dans la page de départ ni dans le modèle', 'w20': nom})
                compte['reste_a_dessiner'] += 1
                log('%s : %s #%d « %s » reste à dessiner' % (nom, p, x['i'], norm(x['libelle'])[:60]))
    # 4. pages d'avant W20 dont un élément est devenu « à décider » parce que des pages W20 s'y ajoutent
    #    (entrée de menu ou onglet qui n'est plus unique) : la page d'avant W20, sinon la décision de l'inventaire d'avant W19,
    #    sinon « hors » (relier.py relie les entrées de menu)
    pages_w20 = set()
    for fl in os.listdir(os.path.join(W, 'lots')):
        if re.fullmatch(r'W20[a-z]\.json', fl):
            for e2 in lire_json(os.path.join(W, 'lots', fl))['ecrans']:
                pages_w20.update(pages_du_lot_ecran(e2))
    reparees = {}
    for nn in sorted(touchees):
        pt = P(nn)
        vieux = None
        fv = os.path.join(R, 'maquette-cliquable', 'sauvegardes-moteur', 'avant-w19', nn, 'inventaire.json')
        if os.path.isfile(fv):
            vieux = {p['page']: p['elements'] for p in lire_json(fv)['pages']}
        for pn, pg in pt.pages.items():
            if pn in pages_w20:
                continue
            for x in pg['elements']:
                if pt.final[pn][x['i']]['source'] != 'a_decider':
                    continue
                dx = x['decision']
                d = None
                for sg in dx.get('suggestions') or []:
                    c = sg.get('page')
                    if c in pt.pages and c not in pages_w20 and c != pn and autre_exemple(pg['compte'], pt.pages[c]['compte']) is not None:
                        d = {'decision': 'page', 'cible': c, 'raison': 'W20 : la page d’avant W20 (les pages W20 rendaient le choix ambigu)'}
                        if autre_exemple(pg['compte'], pt.pages[c]['compte']):
                            d['au_plus_proche'] = True
                        break
                if d is None and vieux and pn in vieux:
                    k = sum(1 for y in pg['elements'][:x['i']] if y['zone'] == x['zone'] and norm(y['libelle']) == norm(x['libelle']))
                    memes = [y for y in vieux[pn] if y['zone'] == x['zone'] and norm(y['libelle']) == norm(x['libelle'])]
                    if k < len(memes) and memes[k]['decision'].get('etat') == 'decide':
                        od = memes[k]['decision']
                        a = od.get('action')
                        if a == 'page' and od.get('cible') in pt.pages:
                            d = {'decision': 'page', 'cible': od['cible'], 'raison': 'W20 : décision d’avant W19'}
                        elif a == 'hors':
                            d = {'decision': 'hors', 'cible_hors': od.get('cible_hors'), 'candidats_hors': od.get('candidats_hors', []), 'raison': 'W20 : décision d’avant W19'}
                        elif a in ('affichage', 'sans_effet'):
                            d = {'decision': a, 'raison': 'W20 : décision d’avant W19'}
                if d is None:
                    d = {'decision': 'hors', 'cible_hors': (dx.get('candidats_hors') or [None])[0], 'candidats_hors': dx.get('candidats_hors', []),
                         'raison': 'W20 : laissé hors de la partie (relier.py)'}
                d['w20'] = 'reparation'
                ajouter(nn, pn, x['i'], d)
                reparees[nn] = reparees.get(nn, 0) + 1
    compte['reparees'] = sum(reparees.values())
    # 5. pages W20 : une décision par règle (clé) ou mécanique qui mène à un compte de l'autre côté (contenu),
    #    ou une entrée de menu vers la page d'un autre compte : « hors » (relier.py)
    for nn in sorted(touchees):
        pt = P(nn)
        for pn, pg in pt.pages.items():
            if pn not in pages_w20:
                continue
            for x in pg['elements']:
                r = pt.final[pn][x['i']]
                c = r.get('cible')
                if r.get('action') != 'page' or c == pn or c not in pt.pages or (nn, pn, x['i']) in deja_vus or x['zone'] == 'note':
                    continue
                if x['zone'] in ('menu', 'entete'):
                    mauvais = not meme_compte(pt.pages[c]['compte'], pg['compte'])
                else:
                    mauvais = r.get('source') != 'mecanique' and autre_exemple(pg['compte'], pt.pages[c]['compte']) is None
                if mauvais:
                    ajouter(nn, pn, x['i'], {'decision': 'hors', 'cible_hors': None, 'w20': 'reparation',
                                             'raison': 'W20 : la décision commune mène à un compte de l’autre côté ou d’un autre compte (relier.py)'})
                    compte['regles_corrigees'] = compte.get('regles_corrigees', 0) + 1
    # écriture : les entrées des lots donnés remplacent les anciennes
    for nn in sorted(set(entrees) | touchees):
        f = os.path.join(MOTEUR, 'parties', nn, 'w20.json')
        old = lire_json(f)['entrees'] if os.path.isfile(f) else []
        garde = [x for x in old if x.get('w20') not in lots and x.get('w20') != 'reparation']
        # une entrée « reparation » ne remplace jamais la décision d'un lot gardé (lot W25 : 1 096 décisions des lots W20b
        # à W24 avaient été remplacées ainsi, puis remises par travail/W25/restaurer-lots.py)
        cles_garde = {(x['page'], x['index']) for x in garde}
        neuves = [x for x in entrees.get(nn, []) if not (x.get('w20') == 'reparation' and (x['page'], x['index']) in cles_garde)]
        cles = {(x['page'], x['index']) for x in neuves}
        garde = [x for x in garde if (x['page'], x['index']) not in cles]
        ecrire_json(f, {'partie': nn, 'entrees': garde + neuves})
    print(compte)
    return sorted(touchees)


def telechargements():
    plan = lire_json(os.path.join(W, 'plan.json'))
    entrees = {}
    n = 0
    for e in plan:
        if not e.get('telechargement'):
            continue
        for b in e['boutons']:
            pb = P(b['partie'])
            if b['page'] not in pb.pages:
                continue
            els = pb.pages[b['page']]['elements']
            if b['index'] >= len(els) or norm(els[b['index']]['libelle']) != norm(b['libelle']):
                log('téléchargement %s : bouton %s:%s #%d changé' % (e['id'], b['partie'], b['page'], b['index']))
                continue
            entrees.setdefault(b['partie'], []).append({'page': b['page'], 'index': b['index'], 'libelle': els[b['index']]['libelle'],
                                                        'decision': 'affichage', 'raison': 'W20 : téléchargement d’un fichier (bulle « Fichier téléchargé »)',
                                                        'w20': 'telechargements', 'w16': 'nouveau'})
            n += 1
    for nn, neuves in entrees.items():
        f = os.path.join(MOTEUR, 'parties', nn, 'w20.json')
        old = lire_json(f)['entrees'] if os.path.isfile(f) else []
        cles = {(x['page'], x['index']) for x in neuves}
        garde = [x for x in old if x.get('w20') != 'telechargements' and (x['page'], x['index']) not in cles]
        ecrire_json(f, {'partie': nn, 'entrees': garde + neuves})
    print('téléchargements :', n, 'boutons dans', len(entrees), 'parties')
    return sorted(entrees)


def suite():
    """Éléments encore « à dessiner » (décision d'une règle, d'une copie de page ou d'une entrée W20) dont l'écran est dessiné."""
    plan = lire_json(os.path.join(W, 'plan.json'))
    par_texte = {}
    for e in plan:
        par_texte.setdefault(norm(e['ecran']), []).append(e)
    dessine = {}
    for fl in sorted(os.listdir(os.path.join(W, 'lots'))):
        if not re.fullmatch(r'W20[a-z]\.json', fl):
            continue
        for e in lire_json(os.path.join(W, 'lots', fl))['ecrans']:
            nn = partie_de_dossier(e['dossier'])
            if nn in toutes_parties() and e['page_nouvelle'] in P(nn).pages:
                dessine[e['id']] = (nn, e['page_nouvelle'], fl[:-5])
    compte = {'liens': 0, 'telechargements': 0, 'menus_vers_relier': 0, 'autre_cote_laisses': 0, 'sans_ecran_dessine': 0}
    for nn in toutes_parties():
        pt = P(nn)
        fw = os.path.join(MOTEUR, 'parties', nn, 'w20.json')
        w20 = lire_json(fw)['entrees'] if os.path.isfile(fw) else []
        w20 = [x for x in w20 if x.get('w20') != 'suite']
        par_cle = {}
        for x in w20:
            par_cle.setdefault((x['page'], x['index']), x)
        neuves = []
        for pn, pg in pt.pages.items():
            for x in pg['elements']:
                ew = par_cle.get((pn, x['i']))
                if ew is not None:
                    if ew.get('decision') != 'a_dessiner':
                        continue
                    texte = ew.get('ecran')
                else:
                    r = pt.final[pn][x['i']]
                    if r.get('action') != 'a_dessiner':
                        continue
                    texte = r.get('ecran')
                cands = par_texte.get(norm(texte or ''), [])
                if not cands:
                    compte['sans_ecran_dessine'] += 1
                    continue
                if any(e.get('telechargement') for e in cands):
                    d = {'decision': 'affichage', 'raison': 'W20 suite : téléchargement d’un fichier (bulle « Fichier téléchargé »)', 'w20': 'suite'}
                    compte['telechargements'] += 1
                else:
                    cibles = [dessine[e['id']] + (e['id'],) for e in cands if e['id'] in dessine]
                    if not cibles:
                        compte['sans_ecran_dessine'] += 1
                        continue
                    # d'abord une page de la même partie, du même compte ou d'un autre exemple du même côté
                    def rang(c):
                        tn, tp = c[0], c[1]
                        if tn != nn:
                            return 2
                        ae = autre_exemple(pg['compte'], pt.pages[tp]['compte'])
                        return 0 if ae is False else (1 if ae else 3)
                    tn, tp, lot_nom, eid = min(cibles, key=rang)
                    cpt_c = P(tn).pages[tp]['compte']
                    if x['zone'] in ('menu', 'entete') and tp != pn and not meme_compte(cpt_c, pg['compte']):
                        d = {'decision': 'hors', 'cible_hors': None, 'w20': 'suite',
                             'raison': 'W20 suite : entrée de menu dont l’écran (%s) est dessiné pour un autre compte (relier.py)' % eid}
                        compte['menus_vers_relier'] += 1
                    elif tn == nn and tp != pn and x['zone'] not in ('menu', 'entete', 'note') and autre_exemple(pg['compte'], cpt_c) is None:
                        log('suite %s:%s #%d « %s » : %s dessiné pour un compte de l’autre côté, laissé à dessiner' % (nn, pn, x['i'], norm(x['libelle'])[:50], tp))
                        compte['autre_cote_laisses'] += 1
                        continue
                    else:
                        d = vers(nn, tn, tp, 'W20 suite : écran dessiné (%s, %s)' % (eid, lot_nom), 'suite')
                        compte['liens'] += 1
                d.update(page=pn, index=x['i'], libelle=x['libelle'], w16='nouveau')
                neuves.append(d)
        if not neuves and not os.path.isfile(fw):
            continue
        cles = {(x['page'], x['index']) for x in neuves}
        garde = [x for x in w20 if (x['page'], x['index']) not in cles]
        ecrire_json(fw, {'partie': nn, 'entrees': garde + neuves})
    print('suite :', compte)


def manuel():
    """Boutons décidés à la main : chaque entrée (hors « a_dessiner ») est vérifiée puis remplace l'entrée de même (page, index)."""
    src = []
    for fl in ('reste-104-decisions.json', 'reste-130-decisions.json', 'reste-hors-decisions.json', 'reste-w21-decisions.json'):
        if os.path.isfile(os.path.join(W, 'travail', fl)):
            src += lire_json(os.path.join(W, 'travail', fl))
    entrees = {}
    compte = {'ecrites': 0, 'a_dessiner_laisses': 0, 'refusees': 0}
    for x in src:
        if x['decision'] == 'a_dessiner':
            compte['a_dessiner_laisses'] += 1
            continue
        nn, page, i = x['partie'], x['page'], x['index']
        pt = P(nn)
        if page not in pt.pages:
            log('manuel %s:%s #%d : page absente de la partie' % (nn, page, i))
            compte['refusees'] += 1
            continue
        pg = pt.pages[page]
        if i >= len(pg['elements']) or norm(pg['elements'][i]['libelle']) != norm(x['libelle']):
            log('manuel %s:%s #%d : bouton « %s » changé' % (nn, page, i, x['libelle']))
            compte['refusees'] += 1
            continue
        zone = pg['elements'][i]['zone']
        if x['decision'] == 'hors_menu' and pg['elements'][i]['zone'] not in ('menu', 'entete'):
            log('manuel %s:%s #%d : « hors_menu » sur un élément hors du menu' % (nn, page, i))
            compte['refusees'] += 1
            continue
        if x['decision'] in ('affichage', 'sans_effet', 'hors_menu'):
            if x['decision'] == 'hors_menu':
                d = {'decision': 'hors', 'cible_hors': None, 'raison': 'W20 manuel : ' + x['raison'], 'w20': 'manuel'}
            else:
                d = {'decision': x['decision'], 'raison': 'W20 manuel : ' + x['raison'], 'w20': 'manuel'}
            d.update(page=page, index=i, libelle=pg['elements'][i]['libelle'], w16='nouveau')
            entrees.setdefault(nn, []).append(d)
            compte['ecrites'] += 1
            continue
        if x['decision'] == 'hors':
            nc, _, pc = (x.get('cible_hors') or '').partition(':')
            if nc not in toutes_parties() or pc not in P(nc).pages:
                log('manuel %s:%s #%d : cible %s introuvable' % (nn, page, i, x.get('cible_hors')))
                compte['refusees'] += 1
                continue
        elif x['decision'] == 'page':
            nc, pc = nn, x.get('cible')
            if pc not in pt.pages:
                log('manuel %s:%s #%d : cible %s absente de la partie' % (nn, page, i, pc))
                compte['refusees'] += 1
                continue
        else:
            log('manuel %s:%s #%d : décision %s inconnue' % (nn, page, i, x['decision']))
            compte['refusees'] += 1
            continue
        cc = P(nc).pages[pc]['compte']
        # une entrée de menu mène à une page du même compte, ou à une page sans compte (page de connexion)
        if pc != page and zone in ('menu', 'entete') and norm(cc) and not meme_compte(cc, pg['compte']):
            log('manuel %s:%s #%d : entrée de menu vers %s:%s, page d’un autre compte' % (nn, page, i, nc, pc))
            compte['refusees'] += 1
            continue
        if pc != page and zone not in ('menu', 'entete', 'note') and autre_exemple(pg['compte'], cc) is None:
            log('manuel %s:%s #%d : %s:%s est d’un compte de l’autre côté' % (nn, page, i, nc, pc))
            compte['refusees'] += 1
            continue
        d = vers(nn, nc, pc, 'W20 manuel : ' + x['raison'], 'manuel')
        d.update(page=page, index=i, libelle=pg['elements'][i]['libelle'], w16='nouveau')
        entrees.setdefault(nn, []).append(d)
        compte['ecrites'] += 1
    for nn, neuves in entrees.items():
        f = os.path.join(MOTEUR, 'parties', nn, 'w20.json')
        old = lire_json(f)['entrees'] if os.path.isfile(f) else []
        cles = {(x['page'], x['index']) for x in neuves}
        garde = [x for x in old if x.get('w20') != 'manuel' and (x['page'], x['index']) not in cles]
        ecrire_json(f, {'partie': nn, 'entrees': garde + neuves})
    print('manuel :', compte)
    return sorted(entrees)


ARIAS = {}


def arias(nn, page, n):
    """Noms lus à voix haute (aria-label normalisé) des éléments cliquables de la page, dans l'ordre de l'inventaire ;
    liste vide si la page lue ne compte pas autant d'éléments que l'inventaire."""
    if (nn, page) not in ARIAS:
        import commun
        from bs4 import BeautifulSoup
        src, _ = commun.sources(nn, [{'page': page}])
        res = []
        if page in src:
            els = commun.extraire(BeautifulSoup(commun.corps_seul(commun.lire_fichier(src[page][1])), 'html.parser'))
            if len(els) == n:
                res = [d['aria'] for d in els]
        ARIAS[(nn, page)] = res
    return ARIAS[(nn, page)]


def corrigees(lots):
    """Liens posés par un lot sur des pages déjà dans la maquette (`W/lots/<lot>-liens-pages-corrigees.json` et
    `<lot>-liens-etats.json`) : chaque entrée {page, libelle, cible « NN:page »} prend l'élément de même libellé de la page,
    dans l'ordre (la k-ième entrée d'un libellé va au k-ième élément de ce libellé), dans chaque partie qui a la page.
    Les entrées remplacent celles de même (page, index) dans w20.json ; à lancer après manuel, avant appliquer."""
    src = []
    for nom in lots:
        for suf in ('-liens-pages-corrigees.json', '-liens-etats.json'):
            f = os.path.join(W, 'lots', nom + suf)
            if os.path.isfile(f):
                src += [dict(x, lot=nom) for x in lire_json(f)]
    compte = {'ecrites': 0, 'refusees': 0}
    entrees = {}
    groupes = {}
    for x in src:
        groupes.setdefault((x['page'], norm(x['libelle'])), []).append(x)
    rang = {nom: k for k, nom in enumerate(lots)}
    for cle, xs in groupes.items():
        # deux lots qui posent le même lien : le lot nommé le plus tard remplace les précédents
        dernier = max(rang[x['lot']] for x in xs)
        groupes[cle] = [x for x in xs if rang[x['lot']] == dernier]
    for (page, lib), xs in groupes.items():
        parts = [nn for nn in toutes_parties() if page in P(nn).pages]
        if not parts:
            log('corrigees %s « %s » : page absente de toutes les parties' % (page, xs[0]['libelle']))
            compte['refusees'] += len(xs)
            continue
        for nn in parts:
            pg = P(nn).pages[page]
            idx = [i for i, e in enumerate(pg['elements']) if norm(e['libelle']) == lib]
            if not idx:
                # le texte visible diffère (case d'une grille, icône) : le nom lu à voix haute (aria-label) désigne l'élément
                ar = arias(nn, page, len(pg['elements']))
                idx = [i for i, a in enumerate(ar) if a == lib]
            if len(idx) < len(xs):
                log('corrigees %s:%s « %s » : %d éléments pour %d liens' % (nn, page, xs[0]['libelle'], len(idx), len(xs)))
                compte['refusees'] += len(xs)
                continue
            for k, x in enumerate(xs):
                if x.get('cible') == 'affichage':
                    d = {'decision': 'affichage', 'raison': 'W24 : geste d’affichage posé par le lot %s sur la page corrigée' % x['lot'],
                         'w20': 'corrigees'}
                    d.update(page=page, index=idx[k], libelle=pg['elements'][idx[k]]['libelle'], w16='nouveau')
                    entrees.setdefault(nn, []).append(d)
                    compte['ecrites'] += 1
                    continue
                nc, _, pc = (x.get('cible') or '').partition(':')
                if nc not in toutes_parties() or pc not in P(nc).pages:
                    log('corrigees %s:%s « %s » : cible %s introuvable' % (nn, page, x['libelle'], x.get('cible')))
                    compte['refusees'] += 1
                    continue
                d = vers(nn, nc, pc, 'W24 : lien posé par le lot %s sur la page corrigée' % x['lot'], 'corrigees')
                d.update(page=page, index=idx[k], libelle=pg['elements'][idx[k]]['libelle'], w16='nouveau')
                entrees.setdefault(nn, []).append(d)
                compte['ecrites'] += 1
    for nn, neuves in entrees.items():
        f = os.path.join(MOTEUR, 'parties', nn, 'w20.json')
        old = lire_json(f)['entrees'] if os.path.isfile(f) else []
        cles = {(x['page'], x['index']) for x in neuves}
        garde = [x for x in old if x.get('w20') != 'corrigees' and (x['page'], x['index']) not in cles]
        ecrire_json(f, {'partie': nn, 'entrees': garde + neuves})
    print('corrigees :', compte)
    return sorted(entrees)


def appliquer(parts):
    if not parts:
        parts = sorted(d for d in os.listdir(os.path.join(MOTEUR, 'parties')) if os.path.isfile(os.path.join(MOTEUR, 'parties', d, 'w20.json')))
    for nn in parts:
        fw = os.path.join(MOTEUR, 'parties', nn, 'w20.json')
        if not os.path.isfile(fw):
            continue
        fd = os.path.join(MOTEUR, 'parties', nn, 'decisions.json')
        s = os.path.join(SAUVE, nn, 'decisions.json')
        if not os.path.isfile(s):
            os.makedirs(os.path.dirname(s), exist_ok=True)
            shutil.copy2(fd, s)
        dec = lire_json(fd)
        vus, neuves = set(), []
        for x in lire_json(fw)['entrees']:
            if (x['page'], x['index']) not in vus:
                vus.add((x['page'], x['index']))
                neuves.append(x)
        cles = vus
        avant = len(dec.get('elements', []))
        dec['elements'] = [x for x in dec.get('elements', []) if 'w20' not in x and (x.get('page'), x.get('index')) not in cles] + neuves
        ecrire_json(fd, dec)
        print('%s : %d entrées W20 (éléments %d -> %d)' % (nn, len(neuves), avant, len(dec['elements'])))


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    cmd, args = sys.argv[1], sys.argv[2:]
    if cmd == 'galeries':
        galeries(args)
    elif cmd == 'preparer':
        preparer(args)
    elif cmd == 'telechargements':
        telechargements()
    elif cmd == 'suite':
        suite()
    elif cmd == 'manuel':
        manuel()
    elif cmd == 'corrigees':
        corrigees(args)
    elif cmd == 'appliquer':
        appliquer(args)
    else:
        raise SystemExit(__doc__)
    f = os.path.join(W, 'verif', 'o-integrer-%s.txt' % cmd)
    with open(f, 'w', encoding='utf8') as o:
        o.write('\n'.join(JOURNAL) + '\n')
    print('%d lignes de journal -> %s' % (len(JOURNAL), f))


if __name__ == '__main__':
    main()
