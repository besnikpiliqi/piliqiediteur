"""Porte du lot W28 (espace du cabinet comme il faut) : lots/W28a.json à lots/W28d.json.

Lancer : flock /tmp/claude-0/s/776445562285/scratchpad/etude-w20/verif/porte.lock python3 -I porte-lot-w28.py
Sortie : travail/W28/o-porte-lot-w28.txt ; code 1 s'il reste un problème ou une page à dessiner ou à retirer.

A. Montants : la porte refait chaque montant en Decimal (arrondi au centime, demi vers le haut, une fois par ligne, TVA par taux)
   et compare chaque montant écrit au sien ; chaque montant calculé se cherche dans les lots comme un montant entier (ni chiffre, ni
   virgule, ni « chiffre espace » collés devant, ni chiffre derrière) ; tout montant d'un « doit apparaître » ou d'un contenu exigé
   doit être calculé ou déclaré inchangé (INCHANGES), sinon c'est un problème.
B. Consignes : avant le dessin (pas de copie « avant »), chaque texte « doit disparaître » est sur la page, aucun texte
   « doit apparaître » n'y est, et le menu de la page n'est pas déjà le menu cible ; sinon la consigne est fausse. Les variantes
   figées et les pages en attente ne changent pas (empreintes dans travail/W28/empreintes-avant-dessin.json : une empreinte notée se
   compare, une page nouvelle s'ajoute, le fichier se réécrit à chaque passage ; une entrée « chemin (précision) » se lit par son chemin).
C. Pages et fichiers corrigés : copie « avant » dans travail/W28/avant/<lot>/, page changée, ce qui doit disparaître absent, ce qui
   doit apparaître présent, menu égal au menu cible (nav#side : titres « ng », entrées « nl », le pied « Règles fiscales … » à part) ;
   contrôles de l'écran (ci-dessous).
D. Pages nouvelles : fichier, <title> différent de celui de la page de départ, bande « Nouvel écran » qui cite une règle
   (« fichier.md l. n ») dont la ligne existe et au moins une des règles de son entrée, compte lisible, contenu exigé présent,
   contenu interdit absent, menu cible, liens attendus dans lots/<lot>-liens.json, ligne du LISEZMOI-ECH-<lot>.md.
E. Contrôles de l'écran (pages nouvelles et corrigées) : ni marque de travail ni data-etiquette hors de la bande, ni « magasin »,
   ni citation de règle ou de question hors de la bande, quatre images webp plus récentes que la page, alertes du rapport ;
   une page déjà dessinée sans rapport-cumule.json de son lot est un problème.
F. Pages à retirer (travail du coordinateur, pas du dessinateur) : chacune compte tant qu'elle est encore dans la maquette.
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
W = R + 'etude-w20/travail/W28/corr-critique/essai-montant/'
T = W + 'travail/W28/'
REGLES = '/home/user/piliqiediteur/.claude/rules/'
REGLES_APRES = [T + 'archi/regles-apres-w28/', W + 'travail/W27/archi/regles-apres/', REGLES]
MONTANT = re.compile(r'(?<![\d,])(?<!\d )-?\d{1,3}(?: \d{3})*,\d{2}(?!\d)')
LOTS = ['W28' + x for x in 'abcd']
SORTIE = T + 'o-porte-lot-w28.txt'
EMPREINTES = T + 'empreintes-avant-dessin.json'
BANDE = re.compile(r'<aside\b[^>]*\bclass="annotation"[^>]*>.*?</aside>', re.S)
MARQ = re.compile(r'class="([^"]*)"')
MAUV = {'ajout', 'ajout-col', 'ajout-ligne', 'correction', 'correction--ligne', 'correction--bloc', 'correction--suite'}
probs = {k: [] for k in 'ABCDE'}
a_dessiner = []
a_retirer = []


def n(s):
    s = (s or '').replace('\u2019', "'").replace('\u00a0', ' ').replace('\u202f', ' ').replace('\u2009', ' ')
    return re.sub(r'\s+', ' ', s).strip()


def lire(f):
    with open(f, encoding='utf-8', errors='replace') as h:
        return h.read()


def visible(s):
    """Texte visible : sans la bande, les scripts, les styles, le <head> ni les commentaires."""
    t = BANDE.sub(' ', s)
    t = re.sub(r'<script\b.*?</script>', ' ', t, flags=re.S)
    t = re.sub(r'<style\b.*?</style>', ' ', t, flags=re.S)
    t = re.sub(r'<head\b.*?</head>', ' ', t, flags=re.S)
    t = re.sub(r'<!--.*?-->', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return ' ' + n(html.unescape(t)) + ' '


def texte_fichier(chemin, s):
    """Une page HTML se lit par son texte visible ; un fichier .md tel quel."""
    return ' ' + n(s) + ' ' if chemin.endswith('.md') else visible(s)


def empreinte(f):
    return hashlib.sha256(open(f, 'rb').read()).hexdigest()


def menu(s):
    """Entrées du menu principal (nav#side) : titres de groupe « #… », entrées ; le pied « Règles fiscales … » ôté."""
    m = re.search(r'<nav\b[^>]*\bid="side"[^>]*>(.*?)</nav>', s, re.S)
    if not m:
        return None
    out = []
    for g in re.finditer(r'<div class="ng"[^>]*>(.*?)</div>|<span class="nl"[^>]*>(.*?)</span>', m.group(1), re.S):
        if g.group(1) is not None:
            out.append('#' + n(html.unescape(re.sub(r'<[^>]+>', '', g.group(1)))))
        else:
            out.append(n(html.unescape(re.sub(r'<[^>]+>', '', g.group(2)))))
    return [x for x in out if not x.startswith('Règles fiscales')]


def ecart_menu(m, cible):
    cible = [n(x) for x in cible]
    if m is None:
        return 'aucun menu (nav#side) sur la page'
    if m == cible:
        return ''
    en_trop = [x for x in m if x not in cible]
    manquent = [x for x in cible if x not in m]
    if not en_trop and not manquent:
        return 'entrées dans un autre ordre que le menu cible'
    return 'menu différent du menu cible (en trop : %s ; manquent : %s)' % (', '.join(en_trop) or '—', ', '.join(manquent) or '—')


# ---------------------------------------------------------------------------------------------- A. montants
def r2(x):
    return D(x).quantize(D('0.01'), ROUND_HALF_UP)


def f(x):
    return '{:,.2f}'.format(x).replace(',', ' ').replace('.', ',')


def facture(lignes):
    ht = sum(D(m) for m, _ in lignes)
    bases = {}
    for m, t in lignes:
        bases[t] = bases.get(t, D(0)) + D(m)
    tva = sum(r2(b * D(t)) for t, b in bases.items())
    return {'ht': ht, 'tva': tva, 'ttc': ht + tva}


ATTENDU = {}
tp = r2(D('6.5') * D('92.00'))
x = facture([(tp, '0.20')])
ATTENDU['NC18 temps passé de Mobile Express'] = {'598,00': x['ht'], '119,60': x['tva'], '717,60': x['ttc']}
x = facture([(D('250.00'), '0.20')])
ATTENDU['NC16 travail en plus d’Atelier Morel'] = {'250,00': x['ht'], '50,00': x['tva'], '300,00': x['ttc']}
x = facture([(D('450.00'), '0.20')])
ATTENDU['X9.4 travail en plus de Mobile Express (inchangé)'] = {'450,00': x['ht'], '90,00': x['tva'], '540,00': x['ttc']}
ATTENDU['NC19 rentabilité de 0427 (chiffres de R17.4)'] = {'9 790,00': D('890.00') * 11, '82,69': r2(D('9790.00') / D('118.4'))}
if D('81.5') + D('25.9') + D('11') != D('118.4'):
    probs['A'].append('NC19 : les heures par mission de R17.4 ne font pas 118,4 h')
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
# Montants qu'un « doit apparaître » ou un contenu exigé recopie tels quels sans qu'ils soient calculés ici : aucun aujourd'hui.
INCHANGES = set()


def present_borne(montant, texte):
    return re.search(r'(?<![\d,])(?<!\d )' + re.escape(montant) + r'(?!\d)', texte) is not None


for groupe, d in ATTENDU.items():
    for ecrit in d:
        if not present_borne(ecrit, tout_texte):
            probs['A'].append('%s : le montant %s n’est dans aucun lot' % (groupe, ecrit))
permis = {e for d in ATTENDU.values() for e in d} | INCHANGES
for lot, d in donnees.items():
    for e in d.get('pages_a_corriger', []) + d.get('fichiers_a_corriger', []):
        for a in e.get('doit_apparaitre', []):
            for m in MONTANT.findall(n(a['texte'])):
                if m not in permis:
                    probs['A'].append('%s : montant %s dans « doit apparaître », ni calculé ni déclaré inchangé' % (e.get('id', e.get('fichier')), m))
    for e in d.get('ecrans', []):
        for a in e.get('contenu_exige', []):
            for m in MONTANT.findall(n(a)):
                if m not in permis:
                    probs['A'].append('%s : montant %s dans le contenu exigé, ni calculé ni déclaré inchangé' % (e['id'], m))


# ---------------------------------------------------------------------------------------------- outils des écrans
def lignes_regle(fichier):
    for d in REGLES_APRES:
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


def regles_de(raison):
    """Paires (fichier, ligne) que cite la raison d'une entrée : « a.md l. 25 et l. 100 ; b.md l. 33 »."""
    out = set()
    for fic, suite in re.findall(r'([\w-]+\.md) ((?:l\. \d+(?:,| et)? ?)+)', raison):
        for ligne in re.findall(r'\d+', suite):
            out.add((fic, ligne))
    return out


def cite_une_regle_du_lot(bande, raison, ident, gr):
    attendues = regles_de(raison)
    if not attendues:
        return
    citees = set()
    for fic, suite in re.findall(r'([\w-]+\.md),? ((?:l\. \d+(?:,| et)? ?)+)', bande):
        for ligne in re.findall(r'\d+', suite):
            citees.add((fic, ligne))
    if not attendues & citees:
        probs[gr].append('%s : la bande ne cite aucune des règles de son entrée (%s)' % (ident, raison))


SANS_RAPPORT = set()


def rapport(lot):
    try:
        return json.load(open(R + 'dessin-1d/ECH-%s/rapport-cumule.json' % lot, encoding='utf-8'))
    except (OSError, ValueError):
        return None


def rapport_de(lot, rap):
    """Rapport d'une page déjà dessinée : son absence est un problème, noté une fois par lot."""
    if rap is None:
        if lot not in SANS_RAPPORT:
            SANS_RAPPORT.add(lot)
            probs['E'].append('%s : page dessinée, mais dessin-1d/ECH-%s/rapport-cumule.json absent ou illisible' % (lot, lot))
        return {}
    return rap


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
        if re.search(r'contraste|trop haute|texte coupé', a, re.I) or (re.search(r'défilement de côté|hors de l.écran', a, re.I) and re.match(r'\[(light|dark) 1280\]', a)):
            probs[gr].append('%s : alerte %s' % (nom, a[:160]))


# ---------------------------------------------------------------------------------------------- B, C. pages et fichiers corrigés
anciennes = json.load(open(EMPREINTES, encoding='utf-8')) if os.path.isfile(EMPREINTES) else {}
notees = {}


def garde(chemin, ident):
    """Variante figée ou page en attente : elle ne change pas pendant le lot."""
    if not os.path.isfile(EC + chemin):
        probs['B'].append('%s : page à garder absente %s' % (ident, chemin))
        return
    notees[chemin] = empreinte(EC + chemin)
    if anciennes.get(chemin) not in (None, notees[chemin]):
        probs['C'].append('%s : %s a changé (elle ne se touche pas)' % (ident, chemin))


for lot, d in donnees.items():
    rap = rapport(lot)
    att = d.get('en_attente', {}).get('pages', [])
    for c in att:
        c = c.split(' (')[0]
        if c.endswith('.html'):
            garde(c, '%s en attente' % lot)
    entrees = [dict(e, sorte='page') for e in d.get('pages_a_corriger', [])]
    entrees += [dict(e, sorte='fichier', id='%s-fichier-%d' % (lot, i + 1), chemin=e['fichier'], page=e['fichier'])
                for i, e in enumerate(d.get('fichiers_a_corriger', []))]
    for e in entrees:
        p = EC + e['chemin']
        if not os.path.isfile(p):
            probs['B'].append('%s : %s à corriger absent(e) %s' % (e['id'], e['sorte'], e['chemin']))
            continue
        avant = T + 'avant/%s/%s' % (lot, e['chemin'].replace('/', '__'))
        s = lire(p)
        for fg in e.get('figees', []):
            garde(fg, e['id'])
        cible = e.get('menu_cible')
        if not os.path.isfile(avant):
            v = texte_fichier(e['chemin'], s)
            for x in e['doit_disparaitre']:
                if n(x['texte']) not in v:
                    probs['B'].append('%s : consigne fausse, « %s » n’est pas sur %s' % (e['id'], x['texte'], e['chemin']))
            for x in e['doit_apparaitre']:
                if n(x['texte']) in v:
                    probs['B'].append('%s : consigne fausse, « %s » est déjà sur %s' % (e['id'], x['texte'], e['chemin']))
            if cible and not ecart_menu(menu(s), cible):
                probs['B'].append('%s : consigne fausse, le menu de %s est déjà le menu cible' % (e['id'], e['chemin']))
            notees[e['chemin']] = empreinte(p)
            a_dessiner.append('%s %s (copie avant absente : %s)' % (e['id'], e['chemin'], avant[len(T):]))
            continue
        sa = lire(avant)
        va, v = texte_fichier(e['chemin'], sa), texte_fichier(e['chemin'], s)
        for x in e['doit_disparaitre']:
            if n(x['texte']) not in va:
                probs['B'].append('%s : consigne fausse, « %s » n’était pas sur la copie avant' % (e['id'], x['texte']))
            if n(x['texte']) in v:
                probs['C'].append('%s : « %s » est encore sur la page' % (e['id'], x['texte']))
        for x in e['doit_apparaitre']:
            if n(x['texte']) not in v:
                probs['C'].append('%s : « %s » n’est pas sur la page' % (e['id'], x['texte']))
        if sa == s:
            probs['C'].append('%s : page identique à sa copie avant' % e['id'])
        if e['sorte'] == 'fichier':
            continue
        if cible:
            ec = ecart_menu(menu(s), cible)
            if ec:
                probs['C'].append('%s : %s' % (e['id'], ec))
        m = BANDE.search(s)
        if m:
            citations(m.group(0), e['id'])
            ma = BANDE.search(sa)
            if len(re.findall(r'>\s*Changé\s*<', m.group(0))) <= len(re.findall(r'>\s*Changé\s*<', ma.group(0) if ma else '')):
                probs['C'].append('%s : la bande n’a pas de nouvelle ligne « Changé »' % e['id'])
            cite_une_regle_du_lot(m.group(0), e.get('raison', ''), e['id'], 'C')
        else:
            probs['C'].append('%s : pas de bande <aside class="annotation">' % e['id'])
        controle_ecran(e['page'], p, s, rapport_de(lot, rap), 'C')
fusion = dict(anciennes)
for k_, v_ in notees.items():
    fusion.setdefault(k_, v_)
json.dump(fusion, open(EMPREINTES, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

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
            lis = re.findall(r'<li\b[^>]*>(.*?)</li>', m.group(0), re.S)
            premiere = re.search(r'<li\b[^>]*>.*?</li>', m.group(0), re.S)
            if not lis or not premiere or 'marque--nouveau' not in premiere.group(0) or 'Nouvel écran' not in premiere.group(0):
                probs['D'].append('%s : la première ligne de la bande n’est pas « Nouvel écran »' % nom)
            if not re.search(r'\.md,? l\. \d', m.group(0)):
                probs['D'].append('%s : la bande ne cite aucune règle (fichier .md l. n)' % nom)
            citations(m.group(0), nom)
            cite_une_regle_du_lot(m.group(0), e.get('raison', ''), nom, 'D')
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
        if e.get('menu_cible'):
            ec = ecart_menu(menu(s), e['menu_cible'])
            if ec:
                probs['D'].append('%s : %s' % (nom, ec))
        for la in e.get('liens_attendus', []):
            if liens is None or not any(isinstance(l, dict) and l.get('page') == nom and n(l.get('libelle')) == n(la['libelle']) and l.get('cible') == la['cible'] for l in liens):
                probs['D'].append('%s : lien attendu absent de lots/%s-liens.json : %s → %s' % (nom, lot, la['libelle'], la['cible']))
        controle_ecran(nom, p, s, rapport_de(lot, rap), 'E')
    if d.get('ecrans') and any(os.path.isfile(EC + e['dossier'] + '/' + e['page_nouvelle'] + '.html') for e in d['ecrans']):
        if lz_t is None:
            probs['D'].append('LISEZMOI-ECH-%s.md à écrire' % lot)
        else:
            if '| Id | Dossier | Page | Titre | Compte | Sorte | Ce qui se montre | Règles |' not in lz_t:
                probs['D'].append('LISEZMOI-ECH-%s : en-tête du tableau inexact' % lot)
            for nm in noms:
                if not re.search(r'\|\s*%s\s*\|' % re.escape(nm), lz_t):
                    probs['D'].append('LISEZMOI-ECH-%s : pas de ligne pour %s' % (lot, nm))

# ---------------------------------------------------------------------------------------------- F. pages à retirer
for lot, d in donnees.items():
    for r_ in d.get('pages_a_retirer', []):
        if os.path.isfile(EC + r_['chemin']):
            a_retirer.append('%s %s (encore dans la maquette ; le coordinateur la déplace dans etude-w20/retires/)' % (lot, r_['chemin']))

# ---------------------------------------------------------------------------------------------- sortie
lignes = []
total = 0
for k, titre in (('A', 'Montants'), ('B', 'Consignes'), ('C', 'Pages corrigées'), ('D', 'Pages nouvelles'), ('E', 'Écrans')):
    lignes.append('== %s. %s : %d problème(s)' % (k, titre, len(probs[k])))
    lignes += ['   ' + x for x in probs[k]]
    total += len(probs[k])
lignes.append('== Reste à dessiner : %d page(s)' % len(a_dessiner))
lignes += ['   ' + x for x in a_dessiner]
lignes.append('== F. Reste à retirer (coordinateur) : %d page(s)' % len(a_retirer))
lignes += ['   ' + x for x in a_retirer]
total += len(a_dessiner) + len(a_retirer)
lignes.append('TOTAL : %d (dont %d à dessiner et %d à retirer)' % (total, len(a_dessiner), len(a_retirer)))
open(SORTIE, 'w', encoding='utf-8').write('\n'.join(lignes) + '\n')
print('\n'.join(lignes[:12] + ['…'] + lignes[-3:]) if len(lignes) > 40 else '\n'.join(lignes))
sys.exit(1 if total else 0)
