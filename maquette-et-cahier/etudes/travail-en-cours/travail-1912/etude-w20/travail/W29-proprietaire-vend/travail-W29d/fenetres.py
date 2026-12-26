EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'

def lire(c): return open(EC + c, encoding='utf-8').read()
def ecrire(c, s): open(EC + c, 'w', encoding='utf-8').write(s)

# 1. copies 1d : la bande a gagné une ligne, la fenêtre descend d'autant
for nom, a1, a2, b1, b2 in [
        ('observateur', 412, 435, 1292, 1375),
        ('vendeur', 412, 435, 1292, 1375),
        ('vendeur-occasion', 252, 275, 692, 775)]:
    c = 'images-module-1d/images-remises-p1-p2-B-autorisations-%s.html' % nom
    s = lire(c)
    for av, ap in [('padding-top:calc(7vh + %dpx)}' % a1, 'padding-top:calc(7vh + %dpx)}' % a2),
                   ('padding-top:calc(4vh + %dpx)}' % b1, 'padding-top:calc(4vh + %dpx)}' % b2)]:
        assert s.count(av) == 1, (c, av, s.count(av))
        s = s.replace(av, ap)
    ecrire(c, s)
    print('ok', c)

# 2. variantes des remises : bande créée, fenêtre posée sous elle (même forme que les copies 1d)
STYLE = ('<style id="fenetre-sous-la-bande">\n'
         '/* la fenêtre ouverte est posée sur toute la page : elle ne doit pas recouvrir la bande */\n'
         '.annotation{position:relative;z-index:80}\n'
         '#modal .ov{position:absolute;bottom:auto;min-height:100%;overflow:visible;padding-top:calc(7vh + 66px)}\n'
         '@media (max-width:640px){#modal .ov{padding-top:calc(4vh + 106px)}}\n'
         '</style>\n')
# 3. module 1 : la fenêtre fixe recouvrait la bande créée ; posée dans la page, elle reste sous la bande
STYLE_M1 = ('<style id="fenetre-sous-la-bande">\n'
            '/* la fenêtre ouverte est posée sous la bande, qu’elle ne recouvre pas */\n'
            '.voile--grande{position:absolute;bottom:auto;min-height:100%;overflow:visible;align-items:flex-start}\n'
            '</style>\n')
for c, st in [('images-remises-p1-p2/B-autorisations-observateur.html', STYLE),
              ('images-remises-p1-p2/B-autorisations-vendeur.html', STYLE),
              ('images-module-1/B-autorisations-observateur.html', STYLE_M1),
              ('images-module-1/B-autorisations-vendeur.html', STYLE_M1),
              ('images-module-1/B-autorisations-vendeur-occasion.html', STYLE_M1)]:
    s = lire(c)
    assert 'fenetre-sous-la-bande' not in s and s.count('</head>') == 1, c
    s = s.replace('</head>', st + '</head>')
    ecrire(c, s)
    print('ok', c)
