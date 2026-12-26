"""Finitions W26 : classe les écarts de controle-valeurs.py (ecarts-valeurs.json, avant le lot W26 → maintenant) : déjà là à
01:49 (avant les finitions, avant-finitions/ecarts-valeurs.json) ; posés par les finitions (entrée « W26-finitions ») ; sur une
page changée par les finitions (rang décalé par une ligne ôtée ou ajoutée : voir bon_faux_contexte.py) ; autres. Lecture seule."""
import collections, json, sys
R = '/tmp/claude-0/s/776445562285/scratchpad/'
W = R + 'etude-w20/travail/W26/'
F = W + 'finitions/'
sys.path.insert(0, F)
import reindexer_finitions as RX  # noqa: E402
changees = {(x[0], x[1]) for x in RX.pages_changees()}
now = json.load(open(W + 'ecarts-valeurs.json'))
old = json.load(open(W + 'avant-finitions/ecarts-valeurs.json'))
cle = lambda e: (e['partie'], e['page'], tuple(e['cle']), tuple(e['avant']), tuple(e.get('apres') or ()))
vieux = {cle(e) for e in old}
cpt = collections.Counter()
autres = []
for e in now:
    if cle(e) in vieux:
        k = 'déjà là avant les finitions (98 de la relecture)'
    elif e.get('w_apres') == 'W26-finitions':
        k = 'posé par les finitions (W26-finitions)'
    elif (e['partie'], e['page']) in changees:
        k = 'page changée par les finitions (rang)'
    else:
        k = 'autre'
        autres.append(e)
    cpt[k] += 1
print('écarts', len(now), '; à 01:49 :', len(old))
for k, v in cpt.most_common():
    print(v, k)
c2 = collections.Counter((e.get('w_avant'), e.get('w_apres'), e['avant'][0], (e.get('apres') or [None])[0]) for e in autres)
print(c2.most_common(20))
for e in autres[:15]:
    print(e['partie'], e['page'][:45], e['cle'], e['avant'], '->', e.get('apres'))
