"""Balayage de l'état actuel de la maquette (28b7ae5c) pour la vague B : chaque page, son texte visible, ses menus,
et les marques que la vague B doit ôter ou poser. Écrit scan-vague-b.json à côté. Lecture seule de la maquette.
Lancer : python3 -I vb_scan.py"""
import html
import json
import os
import re

R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
ICI = os.path.dirname(os.path.abspath(__file__))

BANDE = re.compile(r'<aside\b[^>]*\bclass="annotation"[^>]*>.*?</aside>', re.S)
NAV = re.compile(r'<nav\b[^>]*(?:class="side|id="side"|aria-label="Menu principal")[^>]*>(.*?)</nav>', re.S)


def n(s):
    s = (s or '').replace('\u2019', "'").replace('\u00a0', ' ').replace('\u202f', ' ').replace('\u2009', ' ')
    return re.sub(r'\s+', ' ', s).strip()


def visible(s):
    t = BANDE.sub(' ', s)
    t = re.sub(r'<script\b.*?</script>', ' ', t, flags=re.S)
    t = re.sub(r'<style\b.*?</style>', ' ', t, flags=re.S)
    t = re.sub(r'<head\b.*?</head>', ' ', t, flags=re.S)
    t = re.sub(r'<!--.*?-->', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return ' ' + n(html.unescape(t)) + ' '


def tx(x):
    return n(html.unescape(re.sub(r'<[^>]+>', ' ', x)))


def lignes_bande(s):
    m = BANDE.search(s)
    if not m:
        return []
    return [tx(x) for x in re.findall(r'<li\b[^>]*>(.*?)</li>', m.group(0), re.S)]


def menus(s):
    out = []
    for corps in NAV.findall(s):
        m = [('#' + tx(b)) if b else tx(a) for a, b in re.findall(r'class="nl"[^>]*>(.*?)</span>|class="ng"[^>]*>(.*?)</div>', corps, re.S)]
        out.append([x for x in m if not x.startswith('Règles fiscales')])
    return out


def caisse_en_tete(m):
    return '#Ventes' not in m or (m.index('#Ventes') + 1 < len(m) and m[m.index('#Ventes') + 1] == 'Caisse')


MOTIFS = {
    'formule': re.compile(r"(?:[Ff]ormules?|la|l'|à la|de la) (?:Simple|Essentielle|Étendue|Complète)\b|[Ff]ormule propre|[Cc]hanger (?:votre|de|la) formule|quatre formules|[Ll]es formules\b|[Ss]a formule\b|[Vv]otre formule\b|une formule\b"),
    'neuf': re.compile(r'neuf fonctions|\b9 fonctions'),
    'ppl': re.compile(r'[Pp]aiement par lien'),
    'moimeme': re.compile(r'moi-même ici'),
    'rien': re.compile(r'ne prend rien'),
    'gratuit': re.compile(r'\bgratuit'),
    'commission': re.compile(r'\b[Cc]ommissions?\b'),
    'trois_mois': re.compile(r'trois mois offerts|3 mois offerts'),
    'trois_comptes': re.compile(r'\b3 comptes\b|trois comptes compris'),
    'magasin': re.compile(r'\b[Mm]agasins?\b'),
    'page_dediee': re.compile(r'page dédiée'),
    'stockage': re.compile(r'Stockage'),
    'place': re.compile(r'[Pp]lace des (?:documents|fichiers)'),
    'stock_fonction': re.compile(r'« Stock »'),
    'attente_cloture': re.compile(r'[Ee]n attente de la clôture|ce que la clôture déclare'),
}
PPL20 = re.compile(r'[Pp]aiement par lien[^€]{0,80}?\b20(?:,00)? €|\b20(?:,00)? €[^€]{0,40}?[Pp]aiement par lien')


def contexte(t, m, avant=50, apres=70):
    a = max(0, m.start() - avant)
    b = min(len(t), m.end() + apres)
    while a > 0 and t[a - 1] != ' ':
        a += 1
        if a >= m.start():
            a = m.start()
            break
    while b < len(t) and t[b] != ' ' and b > m.end():
        b -= 1
    return t[a:b].strip()


def analyse(chemin):
    s = open(EC + chemin, encoding='utf-8', errors='replace').read()
    v = visible(s)
    tete = v[:600]
    proprio = bool(re.search(r'Propriétaire · ', tete))
    ms = menus(s)
    marques = {}
    for k, rx in MOTIFS.items():
        trouves = [contexte(v, m) for m in rx.finditer(v)]
        if trouves:
            marques[k] = trouves
    p20 = [contexte(v, m, 20, 20) for m in PPL20.finditer(v)]
    if p20:
        marques['ppl20'] = p20
    bande = lignes_bande(s)
    cites = sorted(set(re.findall(r'([a-z0-9-]+\.md) l\. (\d+)', ' '.join(bande))))
    return {'proprietaire': proprio, 'compte_tete': n(tete[:220]), 'menus': ms,
            'menu_sans_caisse': [m for m in ms if not caisse_en_tete(m)], 'marques': marques,
            'citations_bande': cites, 'taille_visible': len(v), 'bande': bool(BANDE.search(s))}


def toutes_pages():
    out = []
    for racine, _, fichiers in os.walk(EC):
        for f in fichiers:
            if f.endswith('.html'):
                out.append(os.path.relpath(os.path.join(racine, f), EC))
    return sorted(out)


if __name__ == '__main__':
    res = {}
    for c in toutes_pages():
        if os.path.basename(c).startswith('depart-'):
            continue
        res[c] = analyse(c)
    # aucune adresse e-mail de la maquette ne se recopie dans le balayage : chacune devient « [adresse masquée] »
    # une adresse coupée par la fin d'un extrait se masque aussi ; un « @ » seul (« ni @ ») reste
    ADRESSE = re.compile(r'[\w.+-]+@[\w.-]*')

    def masque(x):
        if isinstance(x, str):
            return ADRESSE.sub('[adresse masquée]', x)
        if isinstance(x, list):
            return [masque(y) for y in x]
        if isinstance(x, dict):
            return {k: masque(y) for k, y in x.items()}
        return x
    res = masque(res)
    json.dump(res, open(os.path.join(ICI, 'scan-vague-b.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    print(len(res), 'pages balayées')
