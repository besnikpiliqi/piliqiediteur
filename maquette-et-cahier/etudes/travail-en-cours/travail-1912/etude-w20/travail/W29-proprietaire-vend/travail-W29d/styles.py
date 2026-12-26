import re, sys
T = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend/travail-W29d/'
AV = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend/avant/W29d/'
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
TABLEAU = ('<style id="tableau-a-1280">/* à 1 280 px le tableau tient dans son cadre : les gestes de la colonne « Actions » passent à la ligne */\n'
           '@media (min-width:641px){.fi-ta .ra{flex-wrap:wrap}}\n</style>\n')
noms = ['B-autorisations-observateur', 'B-autorisations-vendeur', 'B-autorisations-vendeur-occasion', 'B-equipe']
cibles = {}
for n in noms:
    cibles['images-module-1d/images-remises-p1-p2-' + n + '.html'] = None
    if n != 'B-autorisations-vendeur-occasion':
        cibles['images-remises-p1-p2/' + n + '.html'] = 'images-module-1d/images-remises-p1-p2-' + n + '.html'

def premier(s):
    return re.search(r'<style[^>]*>.*?</style>', s, re.S)

essai = '--essai' in sys.argv
for chemin, modele in cibles.items():
    s = open(EC + chemin, encoding='utf-8').read()
    assert 'tableau-a-1280' not in s, chemin
    if modele:
        x = premier(open(AV + modele.replace('/', '__'), encoding='utf-8').read()).group(0)
        m = premier(s)
        assert m.group(0) != x
        s = s[:m.start()] + x + s[m.end():]
    assert s.count('</head>') == 1, chemin
    s = s.replace('</head>', TABLEAU + '</head>')
    dest = (T + 'essai/' + chemin.replace('/', '__')) if essai else (EC + chemin)
    open(dest, 'w', encoding='utf-8').write(s)
    print('ok', chemin)
