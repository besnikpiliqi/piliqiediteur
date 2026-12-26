"""Vérification indépendante du tour 4 (W26), reprise de l'outil des tours 2 et 3 : balayage de toutes les pages de en-cours (hors depart-*), lecture seule.

Sorties : /dev/shm/verif-tour4/balayage.json (détail) et le résumé sur la sortie standard.
Contrôles :
  A. « À faire » : tuile, carte, « Tout », « Tous les dossiers », somme des filtres, somme des puces, lignes de la liste ;
     toute ligne « 0633 … Programmer l'approbation » restante.
  B. Parenthèses : « décision de Claude » dans une parenthèse déjà ouverte, ou précédée de « , ( », dans les html et les .md.
  C. Expert-comptable déclaré (rôle lu dans l'en-tête) : tournures adressées au propriétaire ou d'un cabinet lié, hors bande.
  D. Livre de police : rachat 2027-147 avec « Manquante », « Compléter », filtre « Pièce manquante 1 », alerte d'un rachat
     sans pièce d'identité, « mention datée ».
"""
import glob
import json
import os
import re
import sys

from bs4 import BeautifulSoup

EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
OUT = '/dev/shm/verif-tour4/balayage.json'


def norm(t):
    return re.sub(r'\s+', ' ', t.replace('\u00a0', ' ').replace('\u202f', ' ').replace("'", '’')).strip()


def entier(t):
    m = re.search(r'-?\d[\d  ]*', t or '')
    return int(re.sub(r'\D', '', m.group(0))) if m else None


INTERDITS_ECD = ['votre comptable', 'votre expert-comptable', 'votre crédit', 'faites vérifier', 'préparée en janvier',
                 'par le cabinet', 'cabinet lié', 'votre cabinet', 'à vérifier par votre', 'vous voyez le même écran',
                 'votre comptable le confirme', '(propriétaire)', 'envoyée pour accord', 'donner votre accord',
                 'votre accord', 'votre tva']


def profondeur_avant(texte, pos):
    d = 0
    for ch in texte[:pos]:
        if ch == '(':
            d += 1
        elif ch == ')':
            d = max(0, d - 1)
    return d


def parentheses(texte_blocs):
    res = []
    for bloc in texte_blocs:
        for m in re.finditer(r'décision de Claude', bloc):
            # début de la parenthèse qui contient la marque
            ouv = bloc.rfind('(', 0, m.start())
            if ouv < 0:
                continue
            d = profondeur_avant(bloc, ouv)
            virgule = bloc[max(0, ouv - 2):ouv] == ', '
            if d >= 1 or virgule:
                res.append(bloc[max(0, ouv - 120):m.end() + 60])
        for m in re.finditer(r'\(décision de Claude[^()]*\)\s*\(décision de Claude[^()]*\)', bloc):
            res.append('DOUBLE : ' + bloc[max(0, m.start() - 60):m.end()])
    return res


def a_faire(corps):
    r = {}
    for lib in corps.select('.chiffre__libelle'):
        if norm(lib.get_text()) == 'À faire':
            p = lib.parent
            v = p.select_one('.chiffre__valeur')
            d = p.select_one('.chiffre__detail')
            r.setdefault('tuiles', []).append((entier(v.get_text()) if v else None, norm(d.get_text()) if d else ''))
    cartes = []
    for f in corps.select('.filtres'):
        btns = f.select('button.filtre, a.filtre, span.filtre')
        nombres = {}
        for b in btns:
            n = b.select_one('.filtre__nombre')
            lab = norm(b.get_text().replace(n.get_text(), '') if n else b.get_text())
            if n:
                nombres[lab] = entier(n.get_text())
        if 'Tout' not in nombres:
            continue
        carte = f.parent
        info = {'filtres': nombres}
        vc = carte.parent.select_one('.verif-compte') if carte.parent else None
        if vc:
            info['carte'] = entier(vc.get_text())
        chips = carte.select('.chips14 > span, .chips14 > a, .chips14 > button')
        if chips:
            info['puces'] = {norm(c.get_text().replace(c.small.get_text(), '') if c.small else c.get_text()):
                             (entier(c.small.get_text()) if c.small else None) for c in chips}
        ul = carte.select_one('ul.liste13')
        if ul:
            info['lignes'] = len(ul.find_all('li', recursive=False))
        cartes.append(info)
    if cartes:
        r['cartes'] = cartes
    return r


def ecarts_a_faire(r):
    e = []
    tuiles = r.get('tuiles', [])
    for c in r.get('cartes', []):
        f = c['filtres']
        tout = f['Tout']
        autres = [v for k, v in f.items() if k != 'Tout' and v is not None]
        if 'carte' in c and c['carte'] != tout:
            e.append('carte %s ≠ Tout %s' % (c['carte'], tout))
        if 'lignes' in c and c['lignes'] != tout:
            e.append('lignes %s ≠ Tout %s' % (c['lignes'], tout))
        if set(f) >= {'Urgent', 'En attente', 'Pour information'} and sum(autres) != tout:
            e.append('somme des filtres %s ≠ Tout %s (%s)' % (sum(autres), tout, f))
        p = c.get('puces')
        if p:
            tous = p.get('Tous les dossiers')
            if tous is not None and tous != tout:
                e.append('Tous les dossiers %s ≠ Tout %s' % (tous, tout))
            s = sum(v for k, v in p.items() if k != 'Tous les dossiers' and v is not None)
            if tous is not None and s != tous:
                e.append('somme des puces %s ≠ Tous les dossiers %s' % (s, tous))
        for tv, td in tuiles:
            if tv is not None and tv != tout:
                e.append('tuile %s ≠ Tout %s' % (tv, tout))
            u = entier(td)
            if u is not None and 'Urgent' in f and u != f['Urgent'] and 'urgent' in td:
                e.append('tuile « %s » ≠ Urgent %s' % (td, f['Urgent']))
    return e


def main():
    pages = sorted(p for p in glob.glob(EC + 'images-module-*/*.html') if not os.path.basename(p).startswith('depart-'))
    mds = sorted(glob.glob(EC + '**/*.md', recursive=True))
    det = {'a_faire': {}, 'a_faire_ecarts': {}, 'programmer_0633': [], 'parentheses': {}, 'ecd': {}, 'ecd_pages': [],
           'livre': {}, 'nb_pages': len(pages)}
    for i, p in enumerate(pages):
        rel = p[len(EC):]
        s = open(p, encoding='utf8').read()
        b = s.find('<body')
        corps_txt = s[b:] if b >= 0 else s
        soupe = BeautifulSoup(corps_txt, 'lxml')
        # B. parenthèses, bande comprise : bloc par élément de liste, paragraphe ou cellule
        blocs = [norm(x.get_text()) for x in soupe.find_all(['li', 'p', 'td', 'dd', 'figcaption', 'small'])
                 if 'décision de Claude' in x.get_text()]
        pp = parentheses(blocs)
        if pp:
            det['parentheses'][rel] = sorted(set(pp))
        bande = soupe.select('aside.annotation')
        for a in bande:
            a.decompose()
        txt = norm(soupe.get_text(' '))
        # A
        if 'À faire' in txt:
            r = a_faire(soupe)
            if r:
                det['a_faire'][rel] = r
                e = ecarts_a_faire(r)
                if e:
                    det['a_faire_ecarts'][rel] = e
        for li in soupe.find_all('li'):
            t = norm(li.get_text(' '))
            if '0633' in t and 'Programmer l’approbation' in t and len(t) < 400:
                det['programmer_0633'].append((rel, t[:200]))
        # C
        tete = soupe.select_one('header.top')
        tt = norm(tete.get_text(' ')) if tete else ''
        if 'Expert-comptable déclaré' in tt or 'expert-comptable déclaré' in tt.lower():
            det['ecd_pages'].append(rel)
            corps = soupe
            for x in corps.select('header.top, nav.side'):
                x.decompose()
            t2 = norm(corps.get_text(' ')).lower()
            trouves = {w: t2.count(w) for w in INTERDITS_ECD if w in t2}
            if trouves:
                det['ecd'][rel] = trouves
        # D
        if '2027-147' in txt or 'Pièce manquante' in txt or 'sans pièce d’identité' in txt or 'Livre de police' in txt:
            d = {}
            for tr in soupe.find_all(['tr', 'li']):
                t = norm(tr.get_text(' '))
                if '2027-147' in t and len(t) < 600:
                    for w in ('Manquante', 'Compléter', 'Pièce manquante'):
                        if w in t:
                            d.setdefault('ligne_2027_147', []).append(t[:300])
                            break
            for m in re.finditer(r'Pièce manquante\s*(\d+)', txt):
                if m.group(1) != '0':
                    d.setdefault('filtre_non_nul', []).append(m.group(0))
            for m in re.finditer(r'[^.]{0,80}sans pièce d’identité[^.]{0,120}', txt):
                d.setdefault('sans_piece', []).append(m.group(0))
            if 'mention datée' in txt:
                d['mention_datee'] = True
            if '2027-147' in txt:
                d['a_2027_147'] = True
            for m in re.finditer(r'Registre des objets\s*\d+\s*Livre de police\s*(\d+)', txt):
                d.setdefault('pastille_onglet_livre', []).append(m.group(1))
            if any(k for k in d if k != 'a_2027_147'):
                det['livre'][rel] = d
        if i % 500 == 0:
            print('…', i, rel, file=sys.stderr)
    for p in mds:
        rel = p[len(EC):]
        s = open(p, encoding='utf8').read()
        blocs = [norm(x) for x in s.split('\n') if 'décision de Claude' in x]
        pp = parentheses(blocs)
        if pp:
            det['parentheses'][rel] = sorted(set(pp))
        if '2027-147' in s:
            for ligne in s.split('\n'):
                if '2027-147' in ligne and ('Manquante' in ligne or 'manquante' in ligne or 'Compléter' in ligne):
                    det['livre'].setdefault(rel, {}).setdefault('md', []).append(norm(ligne)[:300])
    json.dump(det, open(OUT, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('pages', len(pages), 'md', len(mds))
    print('A. pages avec « À faire » lues :', len(det['a_faire']), '; pages en écart :', len(det['a_faire_ecarts']))
    for k, v in det['a_faire_ecarts'].items():
        print('   ', k, v)
    print('A. lignes « 0633 Programmer l’approbation » :', len(det['programmer_0633']))
    for k in det['programmer_0633'][:20]:
        print('   ', k)
    print('B. parenthèses doublées :', len(det['parentheses']), 'fichiers')
    for k, v in det['parentheses'].items():
        print('   ', k, v[:3])
    print('C. pages de l’expert-comptable déclaré (en-tête) :', len(det['ecd_pages']), '; avec un mot relevé :', len(det['ecd']))
    print('D. livre de police, pages relevées :', len(det['livre']))
    for k, v in det['livre'].items():
        print('   ', k, json.dumps(v, ensure_ascii=False)[:400])


main()
