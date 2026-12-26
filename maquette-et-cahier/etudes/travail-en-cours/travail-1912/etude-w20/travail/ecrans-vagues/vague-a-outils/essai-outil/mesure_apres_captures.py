"""Après les captures d'essai : entrées faites par l'outil (faites-par-outil.json) pour lesquelles la porte superposée,
lancée avec les rapports des captures d'essai (porte-superposee-avec-rapports.txt), n'a plus aucune ligne hors « image
absente » (les images WebP ne sont pas écrites par les captures d'essai)."""
import json, re, os, sys
P = os.path.dirname(os.path.abspath(__file__)) + '/'
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
t = open(P + 'porte-superposee-avec-rapports.txt', encoding='utf-8').read()
sec, E, C = None, [], []
for l in t.split('\n'):
    m = re.match(r'^== ([A-G])\.', l)
    if m:
        sec = m.group(1); continue
    if l.startswith('== ') or l.startswith('TOTAL'):
        sec = None; continue
    if sec == 'E' and l.startswith('   '): E.append(l.strip())
    if sec == 'C' and l.startswith('   '): C.append(l.strip())
ok = json.load(open(P + 'faites-par-outil.json'))
lot_nom = {}
for l in ['W29' + x for x in 'abcdefghij']:
    for e in json.load(open(W + 'lots/%s.json' % l))['pages_a_corriger']:
        lot_nom[e['id']] = (l, e['page'])
noms_alerte = set(x.split(' : ')[0] for x in E if ' : alerte ' in x)
rapport_absent = set(re.match(r'(W29\w)', x).group(1) for x in E if 'rapport-cumule.json absent' in x)
autres = [x for x in E if ' : alerte ' not in x and ' : image absente ' not in x and 'rapport-cumule.json absent' not in x]
idsC = set(x.split(' ')[0] for x in C)
restent, avec_alerte = [], []
for i in ok:
    lot, nom = lot_nom[i]
    if i in idsC or lot in rapport_absent or any(x.startswith(nom + ' : ') for x in autres):
        restent.append(i)
    elif nom in noms_alerte:
        avec_alerte.append(i)
sans = [i for i in ok if i not in restent and i not in avec_alerte]
print('faites par l’outil :', len(ok))
print('alerte de capture que la porte refuse (déjà là avant l’outil) :', len(avec_alerte), sorted(avec_alerte))
print('autre ligne restante :', len(restent), sorted(restent))
print('sans aucune ligne hors images après les captures :', len(sans))
