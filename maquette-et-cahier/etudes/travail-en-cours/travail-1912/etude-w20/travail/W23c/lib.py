import re, os
R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
T = R + 'etude-w20/travail/W23c/'
TH = '\u202f'

def eur(s):
    """'5 879,28' -> '5\u202f879,28 €' (style du modèle)"""
    return s.replace(' ', TH) + ' €'

def sub(s, old, new, n=1):
    c = s.count(old)
    assert c == n, 'attendu %d occurrence(s), trouvé %d : %r' % (n, c, old[:90])
    return s.replace(old, new)

def contenu_modele(fichier, debut):
    raw = open(T + fichier, encoding='utf-8').read()
    i = raw.index(debut)
    fin = '</div></main>'
    assert raw.endswith(fin)
    return raw[i:len(raw) - len(fin)]

def decouper(s, marque_debut):
    """(tête, queue) : tête = tout avant le contenu de l'onglet ; queue = '</div></main>...' après le contenu"""
    i = s.index(marque_debut)
    q = s.rindex('</div></main>')
    return s[:i], s[q:]

def lis_bande(s):
    m = re.search(r'<aside class="annotation"[^>]*>.*?</aside>', s, re.S)
    return m

def patch_sombre(s, cles=('pc-', 'piliqi-charges', 'piliqi-credit', 'chx', 'fi-sec', 'tiles', 'steps', 'ca3', 'big-amt')):
    """Reprend, pour le thème sombre automatique, les règles `:root[data-theme="dark"] …` de l'écran modèle."""
    st = s[:s.index('</style>')]
    out = []
    for m in re.finditer(r'(?m)^:root\[data-theme="dark"\] ([^{\n]*)\{([^}\n]*)\}', st):
        sel, corps = m.group(1), m.group(2)
        if any(k in sel for k in cles):
            sels = ','.join(':root:not([data-theme="light"]) ' + x.strip().replace(':root[data-theme="dark"] ', '') for x in sel.split(','))
            out.append(sels + '{' + corps + '}')
    return '<style>@media (prefers-color-scheme: dark){' + ''.join(out) + '}</style>'
