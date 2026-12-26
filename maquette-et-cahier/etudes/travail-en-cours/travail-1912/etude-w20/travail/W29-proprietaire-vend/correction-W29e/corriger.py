EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-remises-p1-p2/'
ANCRE = '#modal .ov{position:absolute;bottom:auto;min-height:100%;overflow:visible;padding-top:calc(7vh + 66px)}\n'
AJOUT = '.annotation{position:relative;z-index:80}\n'
for n in ['PR4-retirer-ce-navigateur', 'PR4-retirer-deja-retire', 'PR4-retirer']:
    f = EC + n + '.html'
    s = open(f, encoding='utf-8', newline='').read()
    assert s.count(ANCRE) == 1, (n, s.count(ANCRE))
    assert AJOUT not in s, n
    s = s.replace(ANCRE, AJOUT + ANCRE)
    open(f, 'w', encoding='utf-8', newline='').write(s)
    print('ok', n)
