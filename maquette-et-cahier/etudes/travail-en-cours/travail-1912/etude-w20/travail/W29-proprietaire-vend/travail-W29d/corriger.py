import json, re, os, sys
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
AV = W + 'travail/W29-proprietaire-vend/avant/W29d/'
d = json.load(open(W + 'lots/W29d.json', encoding='utf-8'))
modele = open(EC + 'images-module-2/N2-fenetre-changer-d-application-expert-comptable.html', encoding='utf-8').read()

def ligne_css(debut):
    lignes = [l for l in modele.split('\n') if l.startswith(debut)]
    assert len(lignes) == 1, (debut, len(lignes))
    return lignes[0]

css = '\n'.join(ligne_css(x) for x in [
    '.annotation{', '.annotation__titre{', '.annotation__liste{', '.annotation__liste li{', '.annotation b{',
    '@media (max-width:640px){.annotation{', '@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .annotation{',
    ':root[data-theme="dark"] .annotation{'])
m = re.search(r'<aside class="annotation" aria-label="Annotation de maquette"><p class="annotation__titre">.*?</p>', modele, re.S)
assert m
tete = m.group(0)

def li(texte):
    assert texte.startswith('Changé · ')
    return '<li><b>Changé</b> · ' + texte[len('Changé · '):] + '</li>'

deja_outil = {'W29d-C19', 'W29d-C21', 'W29d-C22'}
for e in d['pages_a_corriger']:
    if e['sorte'] == 'index' or e['id'] in deja_outil:
        continue
    p = EC + e['chemin']
    assert os.path.exists(AV + e['chemin'].replace('/', '__'))
    s = open(p, encoding='utf-8').read()
    n = int(e['id'].split('-C')[1])
    if n <= 17:
        s, c = re.subn(r'[ \t]*<div class="tuile-interrupteur">(?:(?!<div class="tuile-interrupteur">).)*?aria-labelledby="titre-je-vends"></button>\s*</div>\n?', '', s, flags=re.S)
        assert c == 1, (e['id'], c)
        assert 'titre-je-vends' not in s, e['id']
    if n in (24, 25):
        s, c = re.subn(r'<section class="fi-sec"><div class="sh2"><div class="tt"><h3>Votre vente</h3></div></div>.*?</section>', '', s, flags=re.S)
        assert c == 1, (e['id'], c)
    lignes = ''.join(li(t) for t in e['ligne_changee_proposee'])
    if e['bande_a_creer']:
        assert '<aside' not in s or 'class="annotation"' not in s, e['id']
        assert '.annotation{' not in s, e['id']
        assert s.count('</head>') == 1
        h = s.index('</head>')
        k = s.rindex('</style>', 0, h)
        s = s[:k] + css + '\n' + s[k:]
        b = list(re.finditer(r'<body[^>]*>', s))
        assert len(b) == 1, e['id']
        z = b[0].end()
        s = s[:z] + tete + '<ul class="annotation__liste">' + lignes + '</ul></aside>' + s[z:]
    else:
        s, c = re.subn(r'</ul>(\s*</aside>)', lambda m_: lignes + '</ul>' + m_.group(1), s)
        assert c == 1, (e['id'], c)
    open(p, 'w', encoding='utf-8').write(s)
    print('ok', e['id'])
