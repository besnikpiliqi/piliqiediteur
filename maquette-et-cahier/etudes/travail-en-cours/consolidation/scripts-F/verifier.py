import json, re

RULES = '/home/user/piliqiediteur/.claude/rules/'
BASE = '/tmp/claude-0/s/776445562285/scratchpad/consolidation/'
GROUPE = ['prix-et-tva.md', 'prix-et-tva-des-achats.md', 'achats-et-stock.md', 'paiements-et-avoirs.md',
          'demandes-repetees.md', 'catalogue.md', 'documents-de-vente.md', 'devis.md',
          'hebergement-chantiers-location.md', 'territoires-et-ventes-hors-de-france.md']
NES = ['tva-sur-la-marge.md']


def lignes(path):
    t = open(path, encoding='utf-8').read()
    assert t.endswith('\n') and not t.endswith('\n\n'), path
    return t[:-1].split('\n')


nouveau = {f: lignes(BASE + 'nouveau/' + f) for f in GROUPE + NES}
couvert = {f: set() for f in nouveau}
erreurs = []
stats = {}


def loc(s):
    f, n = s.rsplit(':', 1)
    return f, int(n)


for f in GROUPE + NES:
    j = json.load(open(BASE + 'journal/' + f + '.json', encoding='utf-8'))
    assert j['fichier'] == f
    st = {}
    if f in GROUPE:
        old = lignes(RULES + f)
        assert len(j['anciennes']) == len(old), (f, len(j['anciennes']), len(old))
        for k, a in enumerate(j['anciennes']):
            assert a['ligne'] == k + 1
            st[a['etat']] = st.get(a['etat'], 0) + 1
            t = old[k]
            if a['etat'] in ('inchangée', 'déplacée'):
                nf, nn = loc(a['nouvelle'])
                if nouveau[nf][nn - 1] != t:
                    erreurs.append((f, a))
                couvert[nf].add(nn)
            elif a['etat'] == 'réécrite':
                nf, nn = loc(a['nouvelle'])
                assert nf == f
                if nouveau[nf][nn - 1] == t or not a['S']:
                    erreurs.append((f, a))
                couvert[nf].add(nn)
            elif a['etat'] == 'supprimée':
                assert a['nouvelle'] is None and a['S'], (f, a)
            else:
                erreurs.append((f, a))
    for x in j['nouvelles_sans_ancienne']:
        nf, nn = loc(x['nouvelle'])
        assert nf == f and x['S']
        assert nn not in couvert[nf], (f, nn)
        couvert[nf].add(nn)
        st['ajoutée'] = st.get('ajoutée', 0) + 1
    stats[f] = st

for f, ls in nouveau.items():
    manque = set(range(1, len(ls) + 1)) - couvert[f]
    if manque:
        erreurs.append((f, 'lignes sans origine', sorted(manque)))

print('erreurs:', erreurs)
for f, st in stats.items():
    print(f, st)

# recherches
motifs = [r'\bl\. ?[0-9]', r'\blignes? [0-9]+ (à|et) [0-9]+', r'\bAPI\b', r'est accepté', r"compte de l'établissement",
          r'transfert', r'Si le paiement en ligne', r'remplace l\.', r'0 % pour le pain']
for f, ls in nouveau.items():
    for n, t in enumerate(ls, 1):
        for m in motifs:
            for mm in re.finditer(m, t):
                print(f'{f}:{n}: [{m}] …{t[max(0, mm.start() - 60):mm.end() + 60]}…')
