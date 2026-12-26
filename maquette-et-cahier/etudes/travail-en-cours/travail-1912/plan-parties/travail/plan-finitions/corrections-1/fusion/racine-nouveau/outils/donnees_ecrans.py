"""Relève ce que chaque écran de la maquette affiche : intitulés, colonnes des tableaux,
champs des formulaires, termes des fiches, cartes et chiffres.

Entrées : historique/parties/ecrans-par-partie.tsv (le relevé : 3 563 écrans, hors lignes de pied « # ») et les pages
hors du relevé que range la clé « ecrans_hors_releve » de decoupage/*.json (site public, pages nées après le relevé),
avec le code et le titre que leur donne outils/appliquer_decoupage.py (début du nom de la page, balise <title>).
Sortie : plan-parties/donnees/donnees-par-ecran.jsonl, un écran par ligne, et
plan-parties/donnees/donnees-par-ecran-bilan.txt.
Les gestes (boutons) sont déjà relevés dans historique/parties/boutons-par-ecran.tsv.
"""
import csv
import glob
import json
import os
import re
import sys

import lxml.html

R = '/tmp/claude-0/s/776445562285/scratchpad'
DECOUPAGE = f'{R}/plan-parties/decoupage'
BASE = f'{R}/maquette/maquette-et-cahier'
SORTIE = f'{R}/plan-parties/donnees/donnees-par-ecran.jsonl'
BILAN = f'{R}/plan-parties/donnees/donnees-par-ecran-bilan.txt'

ESP = re.compile(r'\s+')


def net(t, n=160):
    t = ESP.sub(' ', t or '').strip()
    return t[:n]


def texte(e, n=160):
    return net(e.text_content(), n)


def sans_bruit(root):
    """Retire l'annotation de maquette, les styles et les scripts."""
    for x in root.xpath('//aside[contains(@class,"annotation")]|//script|//style|//noscript|//template'):
        x.drop_tree()


def zones(root):
    """Le contenu de la page (main) et les fenêtres (dialog), séparés de l'en-tête et du menu."""
    fen = root.xpath('//dialog|//*[@role="dialog"]|//*[@role="alertdialog"]')
    fen_ids = {id(f) for f in fen}
    # une fenêtre dans une fenêtre ne se compte qu'une fois
    fen = [f for f in fen if not any(id(a) in fen_ids for a in f.iterancestors())]
    main = root.xpath('//main')
    if main:
        contenu = main[0]
    else:
        contenu = root.find('body') if root.find('body') is not None else root
    return contenu, fen


def dans_fenetre(e, fen_set):
    return any(id(a) in fen_set for a in e.iterancestors())


def libelle_champ(c, root):
    cid = c.get('id')
    if cid:
        lab = root.xpath(f'//label[@for="{cid}"]')
        if lab:
            return texte(lab[0], 100)
    for a in c.iterancestors():
        if a.tag == 'label':
            t = net(a.text_content(), 400)
            s = net(c.text_content(), 400)
            if s and s in t:
                t = net(t.replace(s, ' '), 400)
            if t:
                return t[:100]
        cls = a.get('class', '') or ''
        if 'fld' in cls or 'champ' in cls or 'field' in cls:
            lb = a.xpath('.//label|.//*[contains(@class,"lb")]|.//*[contains(@class,"label")]')
            if lb:
                t = net(lb[0].text_content(), 400)
                s = net(c.text_content(), 400)
                if s and s in t:
                    t = net(t.replace(s, ' '), 400)
                return t[:100]
            break
    return net(c.get('aria-label') or c.get('placeholder') or c.get('name') or c.get('title') or '', 100)


def releve(zone, root, fen_set=None, exclure_fenetres=False):
    def garde(e):
        return not (exclure_fenetres and fen_set and dans_fenetre(e, fen_set))

    r = {}
    tit = [net(h.text_content(), 120) for h in zone.xpath('.//h1|.//h2|.//h3|.//h4|.//legend|.//caption') if garde(h)]
    r['intitules'] = [t for t in dict.fromkeys(tit) if t][:40]
    tabs = []
    for t in zone.xpath('.//table'):
        if not garde(t):
            continue
        ent = [net(th.text_content(), 60) for th in t.xpath('.//thead//th') or t.xpath('.//tr[1]/th')]
        corps = t.xpath('.//tbody/tr') or t.xpath('.//tr')[1:]
        ex = [net(td.text_content(), 60) for td in corps[0].xpath('./td|./th')] if corps else []
        tabs.append({'colonnes': ent, 'lignes': len(corps), 'exemple': ex})
    # tableaux en grille (div role=table / grid)
    for t in zone.xpath('.//*[@role="table" or @role="grid"]'):
        if not garde(t):
            continue
        ent = [net(x.text_content(), 60) for x in t.xpath('.//*[@role="columnheader"]')]
        rows = t.xpath('.//*[@role="row"]')
        tabs.append({'colonnes': ent, 'lignes': max(0, len(rows) - 1), 'exemple': []})
    r['tableaux'] = tabs[:30]
    champs = []
    for c in zone.xpath('.//input|.//select|.//textarea'):
        if not garde(c):
            continue
        typ = c.get('type', c.tag) if c.tag == 'input' else c.tag
        if typ in ('hidden', 'submit', 'button', 'reset', 'image'):
            continue
        ch = {'libelle': libelle_champ(c, root), 'type': typ}
        if c.get('name'):
            ch['nom'] = c.get('name')
        if c.tag == 'select':
            ch['choix'] = [net(o.text_content(), 50) for o in c.xpath('.//option')][:12]
        v = c.get('value')
        if v and typ not in ('checkbox', 'radio'):
            ch['valeur'] = net(v, 60)
        if c.get('required') is not None:
            ch['obligatoire'] = True
        champs.append(ch)
    r['champs'] = champs[:80]
    termes = []
    for dt in zone.xpath('.//dt'):
        if not garde(dt):
            continue
        dd = dt.getnext()
        termes.append([net(dt.text_content(), 60), net(dd.text_content(), 80) if dd is not None and dd.tag == 'dd' else ''])
    r['termes'] = termes[:60]
    cartes = []
    for k in zone.xpath('.//*[contains(@class,"tuile") or contains(@class,"kpi") or contains(@class,"carte") '
                        'or contains(@class,"card") or contains(@class,"stat")]'):
        if not garde(k):
            continue
        # garde la carte la plus extérieure seulement
        if any(('tuile' in (a.get('class') or '') or 'kpi' in (a.get('class') or '') or 'carte' in (a.get('class') or '')
                or 'card' in (a.get('class') or '') or 'stat' in (a.get('class') or '')) for a in k.iterancestors()):
            continue
        t = texte(k, 140)
        if t:
            cartes.append(t)
    r['cartes'] = list(dict.fromkeys(cartes))[:40]
    return r


def hors_releve(chemins_du_releve):
    """Pages de la clé « ecrans_hors_releve » du découpage, absentes du relevé, chacune une fois ; code et titre
    comme outils/appliquer_decoupage.py, dont la porte refuse les doublons et les pages introuvables."""
    vues = set(chemins_du_releve)
    pages = []
    for f in sorted(glob.glob(f'{DECOUPAGE}/*.json')):
        for e in json.load(open(f, encoding='utf-8')).get('ecrans_hors_releve', []):
            c = e['chemin']
            if c in vues:
                continue
            vues.add(c)
            t = ''
            if os.path.isfile(f'{BASE}/{c}'):
                m = re.search(r'<title>(.*?)</title>', open(f'{BASE}/{c}', encoding='utf-8').read(), re.S)
                t = re.sub(r'\s+', ' ', m.group(1)).strip() if m else ''
            pages.append({'chemin': c, 'code': os.path.basename(c).split('-')[0], 'titre': t,
                          'partie proposée': '', 'hors_releve': e['partie']})
    return pages


def main():
    ecr = list(csv.DictReader(open(f'{R}/historique/parties/ecrans-par-partie.tsv', encoding='utf-8'), delimiter='\t'))
    ecr = [e for e in ecr if not e['chemin'].startswith('#')]  # lignes de bilan du fichier, pas des écrans
    hors = hors_releve([e['chemin'] for e in ecr])
    ecr += hors
    n_ok = n_err = 0
    erreurs = []
    vides = []
    with open(SORTIE, 'w', encoding='utf-8') as out:
        for i, e in enumerate(ecr):
            chemin = e['chemin']
            try:
                root = lxml.html.parse(f'{BASE}/{chemin}').getroot()
                sans_bruit(root)
                contenu, fen = zones(root)
                fen_set = {id(f) for f in fen}
                rec = {'chemin': chemin, 'code': e['code'], 'titre': e['titre'], 'partie_etude': e['partie proposée']}
                if e.get('hors_releve'):
                    rec['hors_releve'] = e['hors_releve']  # partie que lui donne la clé « ecrans_hors_releve »
                rec['page'] = releve(contenu, root, fen_set, exclure_fenetres=True)
                rec['fenetres'] = []
                for f in fen:
                    tit = f.xpath('.//h1|.//h2|.//h3')
                    d = releve(f, root)
                    d['titre'] = texte(tit[0], 100) if tit else net(f.get('aria-label') or '', 100)
                    d['ouverte'] = f.get('open') is not None or 'hidden' not in (f.get('class') or '') and f.get('hidden') is None
                    rec['fenetres'].append(d)
                p = rec['page']
                if not (p['tableaux'] or p['champs'] or p['termes'] or p['cartes'] or rec['fenetres']):
                    vides.append(chemin)
                out.write(json.dumps(rec, ensure_ascii=False) + '\n')
                n_ok += 1
            except Exception as ex:  # un écran illisible est noté, pas sauté en silence
                n_err += 1
                erreurs.append(f'{chemin}\t{type(ex).__name__}: {ex}')
            if i % 250 == 0:
                print(i, len(ecr), flush=True)
    with open(BILAN, 'w', encoding='utf-8') as b:
        b.write(f'{n_ok} écrans relevés (dont {len(hors)} pages hors du relevé, clé « ecrans_hors_releve »), {n_err} '
                f'illisibles, {len(vides)} sans tableau, champ, terme, carte ni fenêtre\n')
        for x in erreurs:
            b.write('ILLISIBLE\t' + x + '\n')
        for x in vides:
            b.write('SANS DONNÉE RELEVÉE\t' + x + '\n')
    print(open(BILAN, encoding='utf-8').read()[:1500])
    sys.exit(1 if n_err else 0)


main()
