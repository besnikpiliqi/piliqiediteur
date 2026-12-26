"""Vérifications du plan W (étude du 15/12/2026), sur l'arbre de travail d'aujourd'hui :
  1. chaque page à changer existe (ou, page à part à créer, son origine ; page à part de la passe C du plan V, absente tant que
     la passe C ne l'a pas créée, son origine) ; chaque copie a sa source ;
  2. chaque texte d'avant (« a » → « b ») est à l'écran aujourd'hui (texte ou attributs ; origine pour une page à créer) ;
     pour un « Ajout · », les textes cités déjà présents (repères) et ceux qui ne le sont pas (nouveaux) se listent ;
  3. les noms des pages nouvelles sont libres dans tous les dossiers (1c et 1d compris) et leurs pages de départ existent ;
  4. chaque renvoi « fichier.md l. N » existe dans .claude/rules/ (ou les données fixes) : la ligne se recopie pour relecture ;
  5. lots : 35 pages au plus, une page dans un seul lot, copies avec leur source (et chaque copie d'une page changée dans le plan),
     pages K dans le dernier lot, page de départ
     d'un écran nouveau changée dans un lot qui ne vient pas après le sien ;
  6. montants recalculés en centimes entiers.
Sortie : ../o-verifier-plan-w.txt ; 0 si tout passe, 1 sinon."""
import json
import os
import re
import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w/scripts')
import donnees_plan_w as D
from lire import lire, ecran, attributs, ns, EC
from facons import facon, origine

R = '/tmp/claude-0/s/776445562285/scratchpad/'
REGLES = '/home/user/piliqiediteur/.claude/rules/'
DF = EC + 'donnees-fixes-des-images.md'
ORDRE = ['W1', 'W1b', 'W2', 'W3', 'W4', 'W5', 'W6']
pb, notes = [], []
PASSE_C = {'images-module-1d/images-module-05-E5.1-liste-produits-lecture-seule.html', 'images-module-1d/images-module-06-E6.11-paiement-lecture-seule.html',
           'images-module-1d/images-module-10-E10.2-charges-etablissement-ferme.html', 'images-module-1d/images-module-19-E19.1-produits-lecture-seule.html',
           'images-module-1d/images-module-19-E19.10-bandeau-cession-en-cours.html'}


def avant_fleches(texte):
    """Comme etude-v/verif/porte-lot-v.py : textes entre guillemets qui précèdent chaque « → »."""
    out = []
    corps = texte.split(' · ', 1)[1] if ' · ' in texte else texte
    morceaux = corps.split('→')
    for k, m in enumerate(morceaux[:-1]):
        seg = re.split(r' ; ', m)[-1] if k else m
        seg = seg.split('»', 1)[1] if k and seg.count('»') > seg.count('«') else seg
        out += [ns(y) for y in re.findall(r'«\s*([^«»]+?)\s*»', seg)]
    return out


def paires(texte):
    return [(ns(a), ns(b)) for a, b in re.findall(r'«\s*([^«»]+?)\s*»\s*→\s*«\s*([^«»]+?)\s*»', texte)]


# ---- 1 et 2
for p in D.PAGES:
    pg = p['page']
    if p['facon'] == 'part-a-creer':
        if os.path.exists(EC + pg):
            pb.append('page à part à créer qui existe déjà : ' + pg)
        src = p['o']
    elif p['facon'] == 'part-passe-c':
        if pg not in PASSE_C:
            pb.append('page de façon part-passe-c que la passe C ne crée pas : ' + pg)
        if os.path.exists(EC + pg):
            notes.append('page de la passe C déjà créée, lue à sa place : ' + pg)
            src = pg
        else:
            notes.append('page de la passe C pas encore créée, lue sur son origine %s : %s' % (p['o'], pg))
            src = p['o']
    else:
        if not os.path.exists(EC + pg):
            pb.append('page absente : ' + pg)
            continue
        src = pg
        f = facon(pg)
        attendu = {'part': 'part', 'claude': 'claude', 'cabinet': 'cabinet', 'copie': 'copie'}[p['facon']]
        if f[1] != attendu:
            pb.append('façon : le plan dit %s, pages-suivies.json dit %s : %s' % (p['facon'], f[1], pg))
        if p['facon'] in ('part', 'copie') and p['o'] and not os.path.exists(EC + p['o']):
            pb.append('origine ou source absente : %s (%s)' % (p['o'], pg))
    if not os.path.exists(EC + src):
        pb.append('origine absente : ' + src)
        continue
    t = lire(src)
    e = ecran(t)
    ea = e + ' ' + attributs(t)
    for ch in p['changements']:
        for a, b in paires(ch[0]):
            if a not in e and a not in ea:
                pb.append('texte d’avant absent de l’écran : « %s » (%s)' % (a[:90], pg))
            elif a not in e:
                notes.append('texte d’avant lu dans les attributs seulement : « %s » (%s)' % (a[:60], pg))
            if b in e:
                notes.append('texte d’après déjà à l’écran : « %s » (%s)' % (b[:60], pg))
        if ch[0].startswith('Ajout ·') and 'ligne de bande' not in ch[0]:
            cites = [ns(x) for x in re.findall(r'«\s*([^«»]+?)\s*»', ch[0])]
            reperes = [c for c in cites if c in e]
            nouveaux = [c for c in cites if c not in e]
            if not reperes:
                notes.append('Ajout sans repère présent (placement dit en mots) : %s : %s' % (pg, ch[0][:90]))
            notes.append('Ajout %s : repères %s ; nouveaux %s' % (pg.split('/')[-1], reperes, nouveaux))
# pages de l'en-tête N24.1 : le bouton là où la page montre « Résilier l’abonnement » comme bouton du contrat
for p in D.PAGES:
    if p['page'].startswith('images-module-24/N24.') and os.path.exists(EC + p['page']):
        e = ecran(lire(p['page']))
        a_bouton = any('Changer de formule' in c[0] and c[0].startswith('Ajout') for c in p['changements'])
        montre = 'Durée Sans terme fixé Résilier l’abonnement' in e
        notes.append('bouton « Changer de formule » : %s · plan %s · « Durée Sans terme fixé Résilier l’abonnement » à l’écran %s'
                     % (p['page'].split('/')[-1], a_bouton, montre))
for pg, raison in D.RELUES:
    if not os.path.exists(EC + pg):
        pb.append('page relue absente : ' + pg)

# ---- 3
noms_existants = set()
for racine, ds, fs in os.walk(EC):
    for f in fs:
        if f.endswith('.html'):
            noms_existants.add(re.sub(r'^images-(?:module|remises)-[0-9a-z]+-', '', f[:-5]))
pages_nouvelles = []
for s in D.ECRANS:
    if not os.path.exists(EC + s['depart']):
        pb.append('page de départ absente : %s (%s)' % (s['depart'], s['num']))
    for suf, etat, textes in s['etats']:
        nom = '%s-%s%s' % (s['num'], s['nom'], suf)
        rel = '%s/%s.html' % (s['dossier'], nom)
        pages_nouvelles.append((rel, s))
        if nom in noms_existants:
            pb.append('nom déjà pris : ' + nom)
        for t in textes:
            if '«' in t and t.count('«') != t.count('»'):
                pb.append('guillemets mal fermés : ' + t)
nums = sorted({s['num'] for s in D.ECRANS})
for n in nums:
    pris = [x for x in noms_existants if x == n or x.startswith(n + '-')]
    neuf = n not in ('N24.1', 'N24.6')
    if pris and neuf:
        pb.append('numéro déjà pris : %s (%s)' % (n, pris[:3]))
    notes.append('numéro %s : %s' % (n, 'libre' if not pris else 'écran existant, états ajoutés (%d pages)' % len(pris)))
if len({r for r, s in pages_nouvelles}) != len(pages_nouvelles):
    pb.append('deux pages nouvelles de même nom')

# ---- 4
textes = []
for p in D.PAGES:
    for c in p['changements']:
        textes.append(c[1])
for s in D.ECRANS:
    textes += [s['regles'], s['donnees'], s['quoi']]
textes += list(D.ENTETES.values()) + [D.ENTETE_EMAIL_SR]
# tout ce que le plan publie : chaque ligne et sa règle dans plan.json, les questions, les données fixes proposées
_pj = json.load(open(R + 'etude-w/plan.avant-n513.json', encoding='utf-8'))
for _l in _pj['lots'].values():
    for _e in _l:
        textes.append(_e['facon_texte'])
        for _c in _e['changements']:
            textes += [_c['texte'], _c['regles']]
for _s in _pj['pages_soeurs']['pages']:
    textes += [_s.get('raison', ''), _s.get('regle', ''), _s.get('note', '')] + [_l['regles'] for _l in _s.get('lignes', [])]
textes.append(open(R + 'etude-w/questions.txt', encoding='utf-8').read())
textes.append(open(R + 'etude-w/plan.avant-n513.md', encoding='utf-8').read())
textes.append(open(R + 'etude-w/donnees-fixes-proposees.md', encoding='utf-8').read())
textes = [x.replace('`', '') for x in textes]
renvois = set()
for t in textes:
    for f, reste in re.findall(r'([a-z-]+\.md) (l\. [0-9][0-9 ,.lèetà]*)', t):
        nums_l = [int(x) for x in re.findall(r'\d+', reste)]
        if re.search(r'l\. (\d+) à l\. (\d+)', reste):
            a, b = map(int, re.search(r'l\. (\d+) à l\. (\d+)', reste).groups())
            nums_l += list(range(a, b + 1))
        for n in nums_l:
            renvois.add((f, n))
lignes_regles = []
for f, n in sorted(renvois):
    chemin = DF if f == 'donnees-fixes-des-images.md' else REGLES + f
    if not os.path.exists(chemin):
        pb.append('fichier de règles absent : %s' % f)
        continue
    ls = open(chemin, encoding='utf-8').read().split('\n')
    if n < 1 or n > len(ls) or not ls[n - 1].strip():
        pb.append('ligne absente ou vide : %s l. %d' % (f, n))
    else:
        lignes_regles.append('%s l. %d : %s' % (f, n, ls[n - 1].strip()[:150]))

# ---- 5
lot_de = {}
for p in D.PAGES:
    if p['page'] in lot_de:
        pb.append('page dans deux lots : ' + p['page'])
    lot_de[p['page']] = p['lot']
for rel, s in pages_nouvelles:
    lot_de[rel] = s['lot']
compte = {}
for pg, l in lot_de.items():
    compte[l] = compte.get(l, 0) + 1
for l, n in sorted(compte.items()):
    if n > 35:
        pb.append('lot %s : %d pages (35 au plus)' % (l, n))
for p in D.PAGES:
    if p['facon'] == 'copie' and lot_de.get(p['o'], p['lot']) != p['lot']:
        pb.append('copie hors du lot de sa source : ' + p['page'])
# chaque copie d'une page changée (ou de son origine) est dans le plan, dans le même lot (pages-suivies.json)
import facons as _F
_n_copies = 0
for p in D.PAGES:
    for _cle in [p['page']] + ([p['o']] if p['o'] else []):
        for _c in _F.SOURCES.get(_cle, []):
            _n_copies += 1
            if _c not in lot_de:
                pb.append('copie d’une page changée hors du plan : %s (source %s)' % (_c, _cle))
            elif lot_de[_c] != p['lot']:
                pb.append('copie d’une page changée dans un autre lot : %s (%s) ; source %s (%s)' % (_c, lot_de[_c], _cle, p['lot']))
notes.append('copies des pages changées, toutes dans le plan et dans le lot de leur source : %d' % _n_copies)
liste_k = set(json.load(open(R + 'etude-w/scripts/liste_k.json', encoding='utf-8')))
brut = R + 'etude-caisses/plan-brut.json'
if os.path.exists(brut):
    pk = json.load(open(brut, encoding='utf-8'))
    pages_k_brut = {e['page'] for v in pk['lots'].values() for e in v}
    notes.append('plan-brut.json des caisses : %d pages, %d hors de la liste K provisoire ; réunies à elle' % (len(pages_k_brut), len(pages_k_brut - liste_k)))
    liste_k |= pages_k_brut
for p in D.PAGES:
    dans_k = p['page'] in liste_k or (p['o'] in liste_k if p['o'] else False)
    if dans_k and not p['k']:
        pb.append('page de la liste K hors du dernier lot : ' + p['page'])
    if p['k'] and p['lot'] != ORDRE[-1]:
        pb.append('page K hors du dernier lot : ' + p['page'])
for s in D.ECRANS:
    if s['depart'] in liste_k and not s['k']:
        pb.append('écran nouveau dont la page de départ est de la liste K, hors du dernier lot : %s-%s' % (s['num'], s['nom']))
    if s['depart'] in lot_de and ORDRE.index(lot_de[s['depart']]) > ORDRE.index(s['lot']):
        pb.append('page de départ changée après l’écran nouveau : %s-%s (%s dans %s)' % (s['num'], s['nom'], s['depart'], lot_de[s['depart']]))

# ---- 7 : couleur des mots d'état des écrans nouveaux (etude-u/etats-et-couleurs.md)
table = {}
for l in open(R + 'etude-u/etats-et-couleurs.md', encoding='utf-8'):
    c = [x.strip() for x in l.split('|')]
    if len(c) > 4 and c[1] and c[1] not in ('Mot', '---'):
        table[c[1]] = c[3]
for num, mots in D.COULEURS.items():
    tx = ' '.join(t for s in D.ECRANS if s['num'] == num for e in s['etats'] for t in e[2])
    for mot, coul in mots:
        if table.get(mot) != coul:
            pb.append('couleur : %s « %s » : le plan dit %s, le tableau %s' % (num, mot, coul, table.get(mot)))
        if mot not in tx:
            pb.append('mot d’état absent des textes de %s : %s' % (num, mot))
        notes.append('couleur : %s « %s » %s (tableau : %s)' % (num, mot, coul, table.get(mot)))

# ---- 8 : renvois à m01.js et données tirées de m01.js
M01 = R + 'maquette/maquette-et-cahier/maquette/demo/fictif/m01.js'
m01 = open(M01, encoding='utf-8').read().split('\n')
attendus = {54: 'age: 335', 57: "cle: '0512'", 58: 'age: 300', 82: "regime: 'franchise_en_base'", 94: "code: 'HTL'", 118: "cle: 'srenaud'", 125: "cle: 'hperrin'", 127: "cle: 'kbenali'", 128: "cle: 'amorin'", 129: "cle: 'rdiallo'"}
for n, mot in attendus.items():
    if mot not in m01[n - 1]:
        pb.append('m01.js l. %d ne porte pas %s' % (n, mot))
tous = ' '.join(textes) + ' ' + ' '.join(c[0] for p in D.PAGES for c in p['changements'])
for reste in re.findall(r'm01\.js (l\. [0-9][0-9 ,.lèt]*)', tous):
    for n in map(int, re.findall(r'\d+', reste)):
        if n not in attendus:
            pb.append('m01.js l. %d citée sans vérification' % n)
import datetime
ancrage = datetime.date(2027, 1, 8) + datetime.timedelta(days=329)
if ancrage != datetime.date(2027, 12, 3):
    pb.append('ancrage de m01.js : %s' % ancrage)
val_htl = ancrage - datetime.timedelta(days=300)
notes.append('SARL Hôtel des Tilleuls validée le %s (m01.js l. 58, age 300 ; ancrage 03/12/2027 = 08/01/2027 + 329 jours, l. 70)' % val_htl.strftime('%d/%m/%Y'))
if val_htl != datetime.date(2027, 2, 6):
    pb.append('validation de Hôtel des Tilleuls : %s' % val_htl)
cle = (12 + 3 * (2233443 % 97)) % 97
if cle != 66:
    pb.append('clé de TVA de 002 233 443 : %d' % cle)
# factures de PILIQI de Hôtel des Tilleuls : la première le 01/03/2027 (février), une par mois, aucun avoir
n_nov = (11 - 3) + 1
if n_nov != 9:
    pb.append('numéro de la facture du 01/11/2027 : %d' % n_nov)
calc_htl = [('février 2027 : 23 jours sur 28 : 1 500 × 23 ÷ 28 = 1 232', (2 * 1500 * 23 + 28) // 56 == 1232)]

# ---- 9 : écrans nouveaux et leur page de départ (RETOUCHES de donnees_plan_w.py)
#  a. chaque clé de RETOUCHES nomme un écran ou un état ;
#  b. chaque texte d'avant (« a » d'un « a » → « b » d'une ligne « Changé », tout « » d'une ligne « Retiré ») est à l'écran de la page de
#     départ, ou est un texte d'après (ou d'ajout) d'un changement de cette page dans un lot qui ne vient pas après celui de l'écran ;
#  c. un écran vu par un compte d'une autre portée que la page de départ (autre établissement, autre société) nomme dans une ligne
#     « Retiré » ou « Changé » chaque marque de MARQUES_DE_DEPART que porte la page de départ et que ses propres textes ne gardent pas ;
#     les noms et la société de l'en-tête sont couverts par la ligne d'en-tête.
PORTEE = {'H. Perrin': 'Montreuil · Croix-de-Chavaux', 'N. Roux': 'Montreuil · Croix-de-Chavaux', 'R. Diallo': 'Montreuil · Croix-de-Chavaux',
          'K. Benali': 'Paris 11e · Oberkampf', 'A. Morin': 'Paris 11e · Oberkampf', 'S. Haddad': 'Propriétaire · SAS Mobile Express',
          'C. Lemoine': 'C. Lemoine', 'S. Renaud': 'SARL Hôtel des Tilleuls', 'É. Garnier': 'SAS Brasserie du Quai'}
ENTETE_MARQUES = {'S. Haddad', 'M. Joseph', 'MOBILE EXPRESS', 'H. Perrin'}
plan_j = json.load(open(R + 'etude-w/plan.avant-n513.json', encoding='utf-8'))
lignes_de = {e['page']: e for l in plan_j['lots'].values() for e in l}


def avant_retouche(texte):
    out = []
    for part in re.split(r'(?=(?:Changé|Retiré|Ajout) · )', texte):
        if part.startswith('Changé'):
            out += avant_fleches(part)
        elif part.startswith('Retiré'):
            out += [ns(y) for y in re.findall(r'«\s*([^«»]+?)\s*»', part)]
    return out


cles_ecrans = set()
for s in D.ECRANS:
    cles_ecrans.add('%s-%s' % (s['num'], s['nom']))
    for suf, etat, tx in s['etats']:
        cles_ecrans.add('%s-%s%s' % (s['num'], s['nom'], suf))
for k in D.RETOUCHES:
    if k not in cles_ecrans:
        pb.append('RETOUCHES : clé qui ne nomme aucun écran : ' + k)
n_retouches = 0
for s in D.ECRANS:
    t0 = lire(s['depart'])
    e0 = ecran(t0)
    ea0 = e0 + ' ' + attributs(t0)
    apres_dep = ''
    for p in D.PAGES:
        if p['page'] == s['depart'] and ORDRE.index(p['lot']) <= ORDRE.index(s['lot']):
            for ch in p['changements']:
                apres_dep += ' ' + ' '.join(ns(b) for a, b in paires(ch[0]))
                if ch[0].startswith('Ajout'):
                    apres_dep += ' ' + ' '.join(ns(y) for y in re.findall(r'«\s*([^«»]+?)\s*»', ch[0]))
    i = e0.find('Ctrl K')
    tete = e0[i:i + 250] if i >= 0 else e0[:250]
    for suf, etat, textes in s['etats']:
        nom = '%s-%s%s' % (s['num'], s['nom'], suf)
        rel = '%s/%s.html' % (s['dossier'], nom)
        ent = lignes_de.get(rel)
        if not ent:
            pb.append('page nouvelle absente de plan.json : ' + rel)
            continue
        lignes = [c['texte'] for c in ent['changements']]
        for c in lignes:
            if c.startswith('Nouvel écran') or c.startswith('Ajout · nouvel écran') or c.startswith('Ajout · textes de cet état') or c.startswith('Données fixes'):
                continue
            n_retouches += 1
            for a in avant_retouche(c):
                if a not in ea0 and a not in apres_dep:
                    pb.append('texte d’avant absent de la page de départ : « %s » (%s, départ %s)' % (a[:80], nom, s['depart']))
        qui = ent['compte'].split(' · ')[0]
        portee = 'Aller au contenu' if ent['compte'].startswith('visiteur') else PORTEE.get(qui)
        if portee is None:
            pb.append('portée inconnue du compte %s (%s)' % (qui, nom))
            continue
        if portee in tete:
            continue
        propres = ' '.join(textes) + ' ' + s['quoi']
        tout = ' '.join(lignes)
        entete = any(c.startswith('Changé · en-tête') for c in lignes)
        for m in D.MARQUES_DE_DEPART:
            if m in e0 and m not in propres and m not in tout and not (entete and m in ENTETE_MARQUES):
                pb.append('marque de la page de départ ni gardée ni nommée : « %s » (%s, départ %s)' % (m, nom, s['depart']))
#  d. l'établissement de qui voit un état (« vu par ») est celui que nomme la première ligne de sa bande, si elle en nomme un
ETABS = ['Montreuil', 'Paris 11e', 'Lorient', 'Lyon', 'Vincennes', 'Créteil', 'Saint-Denis', 'Cayenne']
for l in plan_j['lots'].values():
    for ent in l:
        if ent['facon'] != 'nouveau':
            continue
        prem = ent['changements'][0]['texte']
        if ' ; vu par ' not in prem:
            continue
        quoi, vu = prem.split(' ; vu par ', 1)
        e_vu = [x for x in ETABS if x in vu]
        e_quoi = [x for x in ETABS if x in quoi]
        if e_vu and e_quoi and not set(e_vu) & set(e_quoi):
            pb.append('établissement de « vu par » (%s) absent de ce qui se montre (%s) : %s' % (', '.join(e_vu), ', '.join(e_quoi), ent['page']))
notes.append('lignes « Retiré » ou « Changé » des écrans nouveaux vérifiées contre leur page de départ : %d' % n_retouches)

# ---- 6 : montants en centimes
def arrondi(num, den):
    """division arrondie au centime le plus proche, la moitié vers le haut"""
    return (2 * num + den) // (2 * den)


calc = []
calc.append(('Légère, 80 factures en novembre : 1 500 + 30 × 20', 1500 + 30 * 20 == 2100))
calc.append(('plafond : Étendue pour 80 factures, 2 900 ; 2 100 < 2 900', 2100 < 2900))
calc.append(('TVA 20 % de 2 100 = 420 ; TTC 2 520', arrondi(2100 * 20, 100) == 420))
calc.append(('décembre, deux formules : (1 500 × 2 + 2 900 × 29) ÷ 31 = 2 810', arrondi(1500 * 2 + 2900 * 29, 31) == 2810))
calc.append(('TVA 20 % de 2 810 = 562 ; TTC 3 372', arrondi(2810 * 20, 100) == 562 and 2810 + 562 == 3372))
calc.append(('51e facture : 1 500 + 20 = 1 520 ; TVA 304 ; TTC 1 824', arrondi(1520 * 20, 100) == 304 and 1520 + 304 == 1824))
calc.append(('Légère 1 500 : TVA 300, TTC 1 800', arrondi(1500 * 20, 100) == 300))
calc.append(('Étendue 2 900 : TTC 3 480 ; Complète 4 900 : TTC 5 880', 2900 + arrondi(2900 * 20, 100) == 3480 and 4900 + arrondi(4900 * 20, 100) == 5880))
dep = 19849013 + 328400
s1 = dep + 231000 - 421260
s2 = s1 + 345000 - 648000
s3 = s2 + 198000 - 391420 - 294000
s4 = s3 - 1092273
s5 = s4 + 195300 - 296000
calc.append(('trésorerie : départ 20 177 413 ; soldes 19 987 153, 19 684 153, 19 196 733, 18 104 460, 18 003 760',
             (dep, s1, s2, s3, s4, s5) == (20177413, 19987153, 19684153, 19196733, 18104460, 18003760)))
calc.append(('entrées 231 000 + 345 000 + 198 000 + 195 300 = 962 400 + 6 900', 231000 + 345000 + 198000 + 195300 == 962400 + 6900))
calc.append(('sorties d’achats 421 260 + 648 000 + 391 420 + 296 000 = 1 756 680', 421260 + 648000 + 391420 + 296000 == 1756680))
calc.append(('restant à payer de ACH-MTR-2027-000088 : 92 662 − 6 186 = 86 476', 92662 - 6186 == 86476))
calc.append(('achats de la semaine du 13 au 19/12/2027 (QM153, option a) : 86 476 + 214 397 + 90 547 = 391 420', 86476 + 214397 + 90547 == 391420))
calc.append(('ACH-MTR-2027-000089 : 178 664 HT + 35 733 TVA = 214 397 TTC', 178664 + 35733 == 214397))
calc.append(('fidélité : 5 % de 5 980 = 299 ; 5 681', arrondi(5980 * 5, 100) == 299 and 5980 - 299 == 5681))
calc.append(('fidélité : 50 000 − 48 250 = 1 750', 50000 - 48250 == 1750))
calc.append(('trajet : B(5 120) = 512 000 × 0,357 + 139 500 = 322 284 ; B(4 800) = 305 280 ; 17 004',
             arrondi(5120 * 357 * 100, 1000) + 139500 == 322284 and arrondi(4800 * 636 * 100, 1000) == 305280 and 322284 - 305280 == 17004))
calc.append(('Troc : 4 900 ÷ 2 = 2 450 ; TTC 2 940', 4900 // 2 == 2450 and 2450 + arrondi(2450 * 20, 100) == 2940))
calc += calc_htl
for q, ok in calc:
    if not ok:
        pb.append('calcul faux : ' + q)

with open(R + 'etude-abonnements/scan/o-verifier-w-avant-n513.txt', 'w', encoding='utf-8') as o:
    o.write('Vérification du plan W, 15/12/2026, arbre de travail\n')
    o.write('Pages changées : %d ; écrans nouveaux : %d ; pages nouvelles : %d ; par lot : %s\n\n'
            % (len(D.PAGES), len(D.ECRANS), len(pages_nouvelles), ', '.join('%s %d' % (l, compte[l]) for l in ORDRE if l in compte)))
    o.write('== Problèmes (%d)\n' % len(pb))
    for x in pb:
        o.write('- ' + x + '\n')
    o.write('\n== Calculs en centimes\n')
    for q, ok in calc:
        o.write('- %s : %s\n' % ('juste' if ok else 'FAUX', q))
    o.write('\n== Notes\n')
    for x in notes:
        o.write('- ' + x + '\n')
    o.write('\n== Lignes citées, relues aujourd’hui (%d)\n' % len(lignes_regles))
    for x in lignes_regles:
        o.write('- ' + x + '\n')
print('problèmes :', len(pb))
for x in pb:
    print(' -', x)
sys.exit(1 if pb else 0)
