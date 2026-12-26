"""Porte du lot W27, réduit après l'annulation de l'option « Caisse » (commit e1a783f2) : lots/W27a.json à lots/W27i.json.
W27a à W27h sont retirés (champ « retire ») : la porte les nomme à part, hors du total, et ne les vérifie pas.
W27i : l'e-reporting par journée (pages qui disaient « à partir des Z de caisse »).

Lancer : flock /tmp/claude-0/s/776445562285/scratchpad/etude-w20/verif/porte.lock python3 -I porte-lot-w27.py
Sortie : travail/W27/o-porte-lot-w27.txt ; code 1 s'il reste un problème.

A. Montants : aucun montant n'est calculé dans ce lot ; tout montant écrit dans un « doit apparaître » ou un contenu exigé est
   refusé s'il n'est pas dans la liste permise (vide aujourd'hui), cherché comme un montant entier (ni chiffre ni virgule collés).
B. Consignes : avant le dessin (pas de copie « avant »), chaque texte « doit disparaître » est sur la page et aucun texte
   « doit apparaître » n'y est ; sinon la consigne est fausse. Les variantes figées ne changent pas (empreintes notées dans
   travail/W27/empreintes-avant-dessin.json : une empreinte notée se compare, une page nouvelle s'ajoute, le fichier se réécrit à chaque passage).
C. Pages corrigées : copie « avant » dans travail/W27/avant/<lot>/, page changée, ce qui doit disparaître absent, ce qui doit
   apparaître présent, bande présente avec une nouvelle ligne « Changé » et qui cite une des règles de son entrée ; contrôles de l'écran.
D. Pages nouvelles : fichier, <title> différent de celui de la page de départ, bande dont la première ligne est « Nouvel écran » et qui cite
   une règle (« fichier.md l. n ») dont la ligne existe, compte lisible, contenu exigé présent, contenu interdit absent, liens attendus
   dans lots/<lot>-liens.json, ligne du LISEZMOI-ECH-<lot>.md.
E. Contrôles de l'écran (pages nouvelles et corrigées) : ni marque de travail ni data-etiquette hors de la bande, ni « magasin »,
   ni citation de règle ou de question hors de la bande, quatre images webp plus récentes que la page, alertes du rapport ;
   une page déjà dessinée sans rapport-cumule.json de son lot est un problème.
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
MONTANT = re.compile(r'(?<![\d,])(?<!\d )\d{1,3}(?: \d{3})*,\d{2}(?!\d)')
ATTENDU = {}          # aucun montant calculé dans W27i
INCHANGES = set()     # montants recopiés tels quels des pages (aucun)


def present_borne(montant, texte):
    return re.search(r'(?<![\d,])(?<!\d )' + re.escape(montant) + r'(?!\d)', texte) is not None


donnees, retires = {}, []
for lot in LOTS:
    try:
        d = json.load(open(W + 'lots/%s.json' % lot, encoding='utf-8'))
    except (OSError, ValueError) as e:
        probs['B'].append('lots/%s.json illisible : %s' % (lot, e))
        continue
    if d.get('retire'):
        if d.get('ecrans') or d.get('pages_a_corriger'):
            probs['B'].append('%s : lot retiré qui garde des écrans ou des pages à corriger' % lot)
        retires.append(lot)
        continue
    donnees[lot] = d
tout_texte = n(json.dumps(donnees, ensure_ascii=False))
permis = {e for d in ATTENDU.values() for e in d} | INCHANGES
for groupe, d in ATTENDU.items():
    for ecrit in d:
        if not present_borne(ecrit, tout_texte):
            probs['A'].append('%s : le montant %s n’est dans aucun lot' % (groupe, ecrit))
for lot, d in donnees.items():
    for e in d.get('pages_a_corriger', []):
        for a in e['doit_apparaitre']:
            for m in MONTANT.findall(n(a['texte'])):
                if m not in permis:
                    probs['A'].append('%s : montant %s dans « doit apparaître », ni calculé ni permis' % (e['id'], m))
    for e in d.get('ecrans', []):
        for a in e.get('contenu_exige', []):
            for m in MONTANT.findall(n(a)):
                if m not in permis:
                    probs['A'].append('%s : montant %s dans le contenu exigé, ni calculé ni permis' % (e['id'], m))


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


def regles_de(raison):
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
anciennes = json.load(open(EMPREINTES, encoding='utf-8')) if os.path.isfile(EMPREINTES) else {}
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
            if anciennes.get(fg) not in (None, notees[fg]):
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
            ma = BANDE.search(lire(avant))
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
            premiere = re.search(r'<li\b[^>]*>.*?</li>', m.group(0), re.S)
            if not premiere or 'marque--nouveau' not in premiere.group(0) or 'Nouvel écran' not in premiere.group(0):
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
lignes.append('== Lots retirés (option « Caisse » annulée, e1a783f2), hors du total : %s' % (', '.join(retires) or 'aucun'))
lignes.append('TOTAL : %d (dont %d à dessiner)' % (total, len(a_dessiner)))
open(SORTIE, 'w', encoding='utf-8').write('\n'.join(lignes) + '\n')
print('\n'.join(lignes[:12] + ['…'] + lignes[-3:]) if len(lignes) > 40 else '\n'.join(lignes))
sys.exit(1 if total else 0)
