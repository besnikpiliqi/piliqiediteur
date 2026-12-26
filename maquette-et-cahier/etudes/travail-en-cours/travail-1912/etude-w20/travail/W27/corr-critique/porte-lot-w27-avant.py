"""Porte du lot W27 (caisse au comptoir en option) : lots/W27a.json à lots/W27i.json.

Lancer : flock /tmp/claude-0/s/776445562285/scratchpad/etude-w20/verif/porte.lock python3 -I porte-lot-w27.py
Sortie : travail/W27/o-porte-lot-w27.txt ; code 1 s'il reste un problème.

A. Montants : la porte refait chaque montant en Decimal (arrondi au centime, demi vers le haut, une fois par ligne, TVA par taux)
   et vérifie que les montants écrits dans les lots sont les siens.
B. Consignes : avant le dessin (pas de copie « avant »), chaque texte « doit disparaître » est sur la page et aucun texte
   « doit apparaître » n'y est ; sinon la consigne est fausse. Les variantes figées ne changent pas (empreintes notées au
   premier passage dans travail/W27/empreintes-avant-dessin.json).
C. Pages corrigées : copie « avant » dans travail/W27/avant/<lot>/, page changée, ce qui doit disparaître absent, ce qui doit
   apparaître présent ; contrôles de l'écran (ci-dessous).
D. Pages nouvelles : fichier, <title> différent de celui de la page de départ, bande « Nouvel écran » qui cite une règle
   (« fichier.md l. n ») dont la ligne existe, compte lisible, contenu exigé présent, contenu interdit absent, liens attendus
   dans lots/<lot>-liens.json, ligne du LISEZMOI-ECH-<lot>.md.
E. Contrôles de l'écran (pages nouvelles et corrigées) : ni marque de travail ni data-etiquette hors de la bande, ni « magasin »,
   ni citation de règle ou de question hors de la bande, quatre images webp plus récentes que la page, alertes du rapport.
"""
import hashlib
import html
import json
import os
import re
import sys
from decimal import Decimal as D, ROUND_HALF_UP

R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
W = R + 'etude-w20/'
T = W + 'travail/W27/'
REGLES = '/home/user/piliqiediteur/.claude/rules/'
REGLES_APRES = T + 'archi/regles-apres/'
LOTS = ['W27' + x for x in 'abcdefghi']
SORTIE = T + 'o-porte-lot-w27.txt'
EMPREINTES = T + 'empreintes-avant-dessin.json'
BANDE = re.compile(r'<aside\b[^>]*\bclass="annotation"[^>]*>.*?</aside>', re.S)
MARQ = re.compile(r'class="([^"]*)"')
MAUV = {'ajout', 'ajout-col', 'ajout-ligne', 'correction', 'correction--ligne', 'correction--bloc', 'correction--suite'}
probs = {k: [] for k in 'ABCDE'}
a_dessiner = []


def n(s):
    s = (s or '').replace('\u2019', "'").replace('\u00a0', ' ').replace('\u202f', ' ').replace('\u2009', ' ')
    return re.sub(r'\s+', ' ', s).strip()


def lire(f):
    with open(f, encoding='utf-8', errors='replace') as h:
        return h.read()


def visible(s):
    """Même texte que travail/W27/archi/norm.py : sans la bande, les scripts, les styles, le <head> ni les commentaires."""
    t = BANDE.sub(' ', s)
    t = re.sub(r'<script\b.*?</script>', ' ', t, flags=re.S)
    t = re.sub(r'<style\b.*?</style>', ' ', t, flags=re.S)
    t = re.sub(r'<head\b.*?</head>', ' ', t, flags=re.S)
    t = re.sub(r'<!--.*?-->', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return ' ' + n(html.unescape(t)) + ' '


def empreinte(f):
    return hashlib.sha256(open(f, 'rb').read()).hexdigest()


# ---------------------------------------------------------------------------------------------- A. montants
def r2(x):
    return D(x).quantize(D('0.01'), ROUND_HALF_UP)


def jour(prix, j, nb):
    return r2(D(prix) * j / nb)


TAUX = {'20': D('0.20'), '8.5': D('0.085'), '0': D(0)}


def facture(lignes):
    bases = {}
    for m, t in lignes:
        bases[t] = bases.get(t, D(0)) + D(m)
    tva = {t: r2(b * TAUX[t]) for t, b in bases.items()}
    ht = sum(bases.values())
    return {'ht': ht, 'tva': sum(tva.values()), 'ttc': ht + sum(tva.values()), 'bases': bases, 'tva_t': tva}


def f(x):
    return '{:,.2f}'.format(x).replace(',', ' ').replace('.', ',')


dec = [(79, '20'), (20, '20'), (20, '20'), (20, '8.5'), (20, '0'), (50, '20'), (36, '20')]
cai = [(20, '20'), (20, '20'), (20, '20'), (20, '8.5'), (20, '0')]
nov = [(79, '20'), (20, '20'), (20, '20'), (20, '20'), (jour(20, 19, 30), '8.5'), (jour(20, 29, 30), '0'), (50, '20'), (36, '20')]
cnov = [(20, '20')] * 4 + [(jour(20, 19, 30), '8.5'), (jour(20, 29, 30), '0')]
ATTENDU = {}
x = facture(dec + cai)
ATTENDU['ME décembre'] = {'345,00': x['ht'], '56,40': x['tva'], '401,40': x['ttc'], '53,00': x['tva_t']['20'], '265,00': x['bases']['20'],
                          '3,40': x['tva_t']['8.5'], '40,00': x['bases']['8.5']}
x = facture(nov + cnov)
ATTENDU['ME novembre prévu'] = {'369,00': x['ht'], '63,15': x['tva'], '432,15': x['ttc']}
x = facture(nov + cnov + [('4.20', '20')])
ATTENDU['ME 000012'] = {'373,20': x['ht'], '437,19': x['ttc'], '309,20': x['bases']['20'], '61,84': x['tva_t']['20'], '25,34': x['bases']['8.5'],
                        '2,15': x['tva_t']['8.5'], '38,66': x['bases']['0'], '63,99': x['tva']}
x = facture([(245, '20'), (80, '20')])
ATTENDU['ME 000010'] = {'325,00': x['ht'], '390,00': x['ttc'], '366,00': x['ttc'] - 24}
x = facture([(196, '20'), (80, '20')])
ATTENDU['ME juin à septembre'] = {'276,00': x['ht'], '331,20': x['ttc']}
x = facture([(79, '20'), (20, '20'), (20, '20'), (20, '8.5'), (20, '0'), (50, '20'), (26, '20')] + cai)
ATTENDU['ME baisse'] = {'335,00': x['ht'], '389,40': x['ttc']}
x = facture([(84, '20'), (20, '20'), (20, '20'), (20, '8.5'), (20, '0'), (50, '20'), (36, '20')] + cai)
ATTENDU['ME prix annoncé'] = {'350,00': x['ht'], '407,40': x['ttc']}
an = [(r2(D(m) * 12 * D('0.85')), t) for m, t in dec + cai]
x = facture(an)
ATTENDU['ME à l’année'] = {'3 519,00': x['ht'], '4 094,28': x['ttc'], '575,28': x['tva'], '4 140,00': sum(D(m) for m, _ in dec + cai) * 12,
                           '621,00': sum(D(m) for m, _ in dec + cai) * 12 - x['ht'], '1 200,00': D(20) * 5 * 12}
x = facture(dec + [c for i, c in enumerate(cai) if i != 2] + [(jour(20, 3, 31), '20')])
y = facture(dec + [c for i, c in enumerate(cai) if i != 2])
ATTENDU['ME Vincennes désactivée'] = {'1,94': jour(20, 3, 31), f(x['ht']): x['ht'], f(x['tva']): x['tva'], f(x['ttc']): x['ttc'], f(y['ht']): y['ht'], f(y['ttc']): y['ttc']}
x = facture([(jour(79, 26, 31), '20'), (jour(20, 26, 31), '20'), (jour(20, 26, 31), '20'), (jour(20, 26, 31), '20')])
ATTENDU['Brasserie, deux caisses'] = {'16,77': jour(20, 26, 31), '33,54': jour(20, 26, 31) * 2, '66,26': jour(79, 26, 31), '116,57': x['ht'], '23,31': x['tva'],
                                      '139,88': x['ttc'], '139,00': D(139), '166,80': facture([(139, '20')])['ttc']}
x = facture([(jour(79, 26, 31), '20'), (jour(20, 26, 31), '20')])
ATTENDU['Brasserie, sans caisse'] = {'83,03': x['ht'], '99,64': x['ttc'], '118,80': facture([(99, '20')])['ttc']}
x = facture([(jour(45, 26, 31), '20')] + [(jour(20, 26, 31), '20')] * 3)
ATTENDU['Boulangerie, Étendue'] = {'88,05': x['ht'], '105,66': x['ttc'], '126,00': facture([(105, '20')])['ttc']}
ATTENDU['Cave Ferrand'] = {'11,61': jour(20, 18, 31)}
x = facture([(84, '20'), (20, '20')])
z = facture([(jour(79, 13, 30), '20'), (jour(5, 13, 30), '20'), (jour(20, 13, 30), '20')])
ATTENDU['Atelier Morel'] = {'104,00': x['ht'], '124,80': x['ttc'], '45,07': z['ht'], '54,08': z['ttc'], '303,68': x['ttc'] * 2 + z['ttc']}
x = facture([(45, '20'), (20, '20'), (20, '20'), (20, '8.5'), (20, '0'), (50, '20'), (36, '20')] + cai)
ATTENDU['ME Étendue dès le 01/01/2028'] = {'311,00': x['ht'], '360,60': x['ttc']}
x = facture(an)
ATTENDU['ME à l’année, par taux'] = {'540,60': x['tva_t']['20'], '2 703,00': x['bases']['20'], '34,68': x['tva_t']['8.5'], '408,00': x['bases']['8.5']}
ATTENDU['Maison Ferrand 000011'] = {'245,40': D('199.70') + r2(D(20) * D('1.2')) + r2(D(20) * D('1.085')), '21,70': r2(D(20) * D('1.085'))}
ATTENDU['Atelier Royer'] = {'15,60': facture([(13, '20')])['ttc'], '94,80': facture([(79, '20')])['ttc']}
for groupe, d in ATTENDU.items():
    for ecrit, calc in d.items():
        if ecrit != f(calc):
            probs['A'].append('%s : montant écrit %s, calculé %s' % (groupe, ecrit, f(calc)))

donnees = {}
for lot in LOTS:
    try:
        donnees[lot] = json.load(open(W + 'lots/%s.json' % lot, encoding='utf-8'))
    except (OSError, ValueError) as e:
        probs['B'].append('lots/%s.json illisible : %s' % (lot, e))
tout_texte = n(json.dumps(donnees, ensure_ascii=False))
for groupe, d in ATTENDU.items():
    for ecrit in d:
        if ecrit not in tout_texte:
            probs['A'].append('%s : le montant %s n’est dans aucun lot' % (groupe, ecrit))
# les anciens montants ne restent dans aucun « doit apparaître » ni contenu exigé
ANCIENS = ['287,70', '308,12', '261,20', '303,08', '294,00', '2 499,00', '2 934,54', '100,80', '245,28', '43,68', '54,51']
for lot, d in donnees.items():
    for e in d.get('pages_a_corriger', []):
        for a in e['doit_apparaitre']:
            if any(v in a['texte'] for v in ANCIENS):
                probs['A'].append('%s : ancien montant dans « doit apparaître » : %s' % (e['id'], a['texte']))
    for e in d.get('ecrans', []):
        for a in e.get('contenu_exige', []):
            if any(v in a for v in ANCIENS):
                probs['A'].append('%s : ancien montant dans le contenu exigé : %s' % (e['id'], a))


# ---------------------------------------------------------------------------------------------- outils des écrans
def lignes_regle(fichier):
    for d in (REGLES_APRES, REGLES):
        if os.path.isfile(d + fichier):
            return len(lire(d + fichier).split('\n'))
    return 0


def citations(bande, ident):
    for fic, ligne in re.findall(r'([\w-]+\.md) l\. (\d+)', bande):
        nb = lignes_regle(fic)
        if not nb:
            probs['D'].append('%s : la bande cite %s, fichier de règles inconnu' % (ident, fic))
        elif int(ligne) > nb:
            probs['D'].append('%s : la bande cite %s l. %s, au-delà de sa fin (%d lignes)' % (ident, fic, ligne, nb))


def rapport(lot):
    try:
        return json.load(open(R + 'dessin-1d/ECH-%s/rapport-cumule.json' % lot, encoding='utf-8'))
    except (OSError, ValueError):
        return {}


def controle_ecran(nom, chemin, s, rap, gr):
    hors = BANDE.sub('', s)
    for c in MARQ.findall(hors):
        if MAUV & set(c.split()):
            probs[gr].append('%s : marque de travail à l’écran : class="%s"' % (nom, c))
            break
    if re.search(r'data-etiquette="(Ajout|Correction proposée|Nouvel écran|Nouveau|Changé|Retiré)"', hors):
        probs[gr].append('%s : étiquette de travail (data-etiquette) à l’écran' % nom)
    vis = visible(s)
    if re.search(r'\bmagasins?\b', vis, re.I):
        probs[gr].append('%s : le mot « magasin » à l’écran' % nom)
    if re.search(r'\.md\b|\(Q\d+(\.\d+)*\)|\bQW?\d+-\d+\b', vis):
        probs[gr].append('%s : citation de règle ou de question à l’écran (hors de la bande)' % nom)
    for v in ('clair-1280', 'clair-390', 'sombre-1280', 'sombre-390'):
        im = os.path.join(os.path.dirname(chemin), '%s-%s.webp' % (nom, v))
        if not os.path.isfile(im):
            probs[gr].append('%s : image absente %s' % (nom, v))
        elif os.path.getmtime(im) + 2 < os.path.getmtime(chemin):
            probs[gr].append('%s : image %s plus vieille que la page (recapturer)' % (nom, v))
    for a in rap.get(nom, []):
        if re.search(r'contraste|trop haute', a, re.I) or (re.search(r'défilement de côté|hors de l.écran', a, re.I) and re.match(r'\[(light|dark) 1280\]', a)):
            probs[gr].append('%s : alerte %s' % (nom, a[:160]))


# ---------------------------------------------------------------------------------------------- B, C. pages corrigées
anciennes = json.load(open(EMPREINTES, encoding='utf-8')) if os.path.isfile(EMPREINTES) else None
notees = {}
for lot, d in donnees.items():
    rap = rapport(lot)
    for e in d.get('pages_a_corriger', []):
        p = EC + e['chemin']
        if not os.path.isfile(p):
            probs['B'].append('%s : page à corriger absente %s' % (e['id'], e['chemin']))
            continue
        avant = T + 'avant/%s/%s' % (lot, e['chemin'].replace('/', '__'))
        s = lire(p)
        for fg in e.get('figees', []):
            notees[fg] = empreinte(EC + fg)
            if anciennes is not None and anciennes.get(fg) not in (None, notees[fg]):
                probs['C'].append('%s : la variante figée %s a changé' % (e['id'], fg))
        if not os.path.isfile(avant):
            v = visible(s)
            for x in e['doit_disparaitre']:
                if ' ' + x['texte'] not in v and x['texte'] not in v:
                    probs['B'].append('%s : consigne fausse, « %s » n’est pas sur %s' % (e['id'], x['texte'], e['chemin']))
            for x in e['doit_apparaitre']:
                if x['texte'] in v:
                    probs['B'].append('%s : consigne fausse, « %s » est déjà sur %s' % (e['id'], x['texte'], e['chemin']))
            notees[e['chemin']] = empreinte(p)
            a_dessiner.append('%s %s (copie avant absente : %s)' % (e['id'], e['chemin'], avant[len(T):]))
            continue
        va, v = visible(lire(avant)), visible(s)
        for x in e['doit_disparaitre']:
            if x['texte'] not in va:
                probs['B'].append('%s : consigne fausse, « %s » n’était pas sur la copie avant' % (e['id'], x['texte']))
            if x['texte'] in v:
                probs['C'].append('%s : « %s » est encore sur la page' % (e['id'], x['texte']))
        for x in e['doit_apparaitre']:
            if x['texte'] not in v:
                probs['C'].append('%s : « %s » n’est pas sur la page' % (e['id'], x['texte']))
        if lire(avant) == s:
            probs['C'].append('%s : page identique à sa copie avant' % e['id'])
        m = BANDE.search(s)
        if m:
            citations(m.group(0), e['id'])
        controle_ecran(e['page'], p, s, rap, 'C')
if anciennes is None:
    json.dump(notees, open(EMPREINTES, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

# ---------------------------------------------------------------------------------------------- D. pages nouvelles
for lot, d in donnees.items():
    rap = rapport(lot)
    try:
        liens = json.load(open(W + 'lots/%s-liens.json' % lot, encoding='utf-8'))
    except (OSError, ValueError):
        liens = None
    lz = EC + 'images-module-1d/LISEZMOI-ECH-%s.md' % lot
    lz_t = lire(lz) if os.path.isfile(lz) else None
    noms = [e['page_nouvelle'] for e in d.get('ecrans', [])] + [e['page'] for e in d.get('pages_a_corriger', [])]
    for e in d.get('ecrans', []):
        nom = e['page_nouvelle']
        p = EC + e['dossier'] + '/' + nom + '.html'
        if not os.path.isfile(p):
            a_dessiner.append('%s %s/%s.html (page nouvelle absente)' % (e['id'], e['dossier'], nom))
            continue
        s = lire(p)
        t = re.search(r'<title>(.*?)</title>', s, re.S)
        dep = EC + e['depart']['chemin'] if e['depart'].get('chemin') else ''
        if not t:
            probs['D'].append('%s : pas de <title>' % nom)
        elif dep and os.path.isfile(dep):
            t0 = re.search(r'<title>(.*?)</title>', lire(dep), re.S)
            if t0 and t0.group(1).strip() == t.group(1).strip():
                probs['D'].append('%s : <title> resté celui de la page de départ' % nom)
        m = BANDE.search(s)
        if not m:
            probs['D'].append('%s : pas de bande <aside class="annotation">' % nom)
        else:
            lis = re.findall(r'<li>(.*?)</li>', m.group(0), re.S)
            if not lis or 'marque--nouveau' not in lis[0] or 'Nouvel écran' not in lis[0]:
                probs['D'].append('%s : la première ligne de la bande n’est pas « Nouvel écran »' % nom)
            if not re.search(r'\.md l\. \d', m.group(0)):
                probs['D'].append('%s : la bande ne cite aucune règle (fichier .md l. n)' % nom)
            citations(m.group(0), nom)
        v = visible(s)
        if e.get('who'):
            mots = n(e['who']).split()
            personne = ' '.join(mots[1:3]) if len(mots) > 2 and re.fullmatch(r'[A-ZÉ]{2}', mots[0]) else ' '.join(mots[:2]).rstrip(',')
            if personne not in v:
                probs['D'].append('%s : le compte « %s » ne se lit pas à l’écran' % (nom, personne))
        for x in e.get('contenu_exige', []):
            if n(x) not in v:
                probs['D'].append('%s : contenu exigé absent : « %s »' % (nom, x))
        for x in e.get('contenu_interdit', []):
            if n(x) in v:
                probs['D'].append('%s : contenu interdit présent : « %s »' % (nom, x))
        for la in e.get('liens_attendus', []):
            if liens is None or not any(isinstance(l, dict) and l.get('page') == nom and n(l.get('libelle')) == n(la['libelle']) and l.get('cible') == la['cible'] for l in liens):
                probs['D'].append('%s : lien attendu absent de lots/%s-liens.json : %s → %s' % (nom, lot, la['libelle'], la['cible']))
        controle_ecran(nom, p, s, rap, 'E')
    if d.get('ecrans') and any(os.path.isfile(EC + e['dossier'] + '/' + e['page_nouvelle'] + '.html') for e in d['ecrans']):
        if lz_t is None:
            probs['D'].append('LISEZMOI-ECH-%s.md à écrire' % lot)
        else:
            if '| Id | Dossier | Page | Titre | Compte | Sorte | Ce qui se montre | Règles |' not in lz_t:
                probs['D'].append('LISEZMOI-ECH-%s : en-tête du tableau inexact' % lot)
            for nm in noms:
                if not re.search(r'\|\s*%s\s*\|' % re.escape(nm), lz_t):
                    probs['D'].append('LISEZMOI-ECH-%s : pas de ligne pour %s' % (lot, nm))

# ---------------------------------------------------------------------------------------------- sortie
lignes = []
total = 0
for k, titre in (('A', 'Montants'), ('B', 'Consignes'), ('C', 'Pages corrigées'), ('D', 'Pages nouvelles'), ('E', 'Écrans')):
    lignes.append('== %s. %s : %d problème(s)' % (k, titre, len(probs[k])))
    lignes += ['   ' + x for x in probs[k]]
    total += len(probs[k])
lignes.append('== Reste à dessiner : %d page(s)' % len(a_dessiner))
lignes += ['   ' + x for x in a_dessiner]
total += len(a_dessiner)
lignes.append('TOTAL : %d (dont %d à dessiner)' % (total, len(a_dessiner)))
open(SORTIE, 'w', encoding='utf-8').write('\n'.join(lignes) + '\n')
print('\n'.join(lignes[:12] + ['…'] + lignes[-3:]) if len(lignes) > 40 else '\n'.join(lignes))
sys.exit(1 if total else 0)
