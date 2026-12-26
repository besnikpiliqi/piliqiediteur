import re, os, json, html as H
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
LIENS = []          # liens de la page en cours de construction
LIENS_ALL = []

def rd(rel):
    return open(EC + rel, encoding='utf-8').read()

def wr(dossier, name, s):
    os.makedirs(EC + dossier, exist_ok=True)
    open(EC + dossier + '/' + name + '.html', 'w', encoding='utf-8').write(s)

def rep(s, old, new, n=1):
    c = s.count(old)
    assert c == n, 'attendu %d occurrence(s), trouvé %d : %r' % (n, c, old[:90])
    return s.replace(old, new)

def rep_re(s, pat, new, n=1, flags=re.S):
    ms = list(re.finditer(pat, s, flags))
    assert len(ms) == n, 'attendu %d, trouvé %d : %r' % (n, len(ms), pat[:90])
    out = s
    for m in reversed(ms):
        out = out[:m.start()] + (new(m) if callable(new) else new) + out[m.end():]
    return out

def div_end(s, start):
    """start : index d'un '<div' ; renvoie l'index qui suit son '</div>' fermant."""
    depth = 0
    for m in re.finditer(r'<(/?)div\b[^>]*>', s[start:]):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return start + m.end()
    raise AssertionError('div non fermé')

def find_window(s):
    """(début, fin) du premier bloc de fenêtre posé après </main>, ou None."""
    i = s.find('</main>')
    m = re.search(r'<div class="(?:pile-m__voile|voile)[^"]*"', s[i:])
    if not m:
        return None
    st = i + m.start()
    return st, div_end(s, st)

def remove_window(s):
    w = find_window(s)
    assert w, 'pas de fenêtre à retirer'
    return s[:w[0]] + s[w[1]:]

def model_window(rel):
    s = rd(rel)
    w = find_window(s)
    assert w, 'pas de fenêtre dans ' + rel
    return s[w[0]:w[1]]

def add_window(s, block):
    """pose la fenêtre à la fin de #app (avant </div></body>)."""
    pre = '<div class="pile-m__voile modal-m">'
    if 'class="pile-m"' not in s and block.startswith(pre + '<div class="voile voile--centre">'):
        # page sans pile : la fenêtre est un voile seul, comme dans les pages de départ de cette famille
        block = block[len(pre):-len('</div>')]
    if 'class="pile-m"' in s:
        # page à « pile » : la fenêtre se pose dans la pile, par-dessus la page, comme dans la page de départ
        return rep(s, '</div></div></body></html>', block + '</div></div></body></html>')
    return rep(s, '</div></body></html>', block + '</div></body></html>')

def cleanup(s):
    a = s.find('<aside class="annotation"'); b = s.find('</aside>', a) + 8
    head, aside, tail = s[:a], s[a:b], s[b:]
    def fix(part):
        part = re.sub(r'<span style="outline:2px dashed #b45309;outline-offset:2px;border-radius:3px">(.*?)</span>', r'\1', part, flags=re.S)
        def cl(m):
            toks = [t for t in m.group(1).split() if not re.match(r'^(ajout|correction)(-[\w-]+)?$', t)]
            return 'class="%s"' % ' '.join(toks) if toks else ''
        part = re.sub(r'class="([^"]*)"', cl, part)
        part = re.sub(r'\sdata-etiquette="[^"]*"', '', part)
        return part
    return fix(head) + aside + fix(tail)

def set_title(s, t, desc=None):
    s = rep_re(s, r'<title>.*?</title>', '<title>%s</title>' % t)
    if desc:
        s = rep_re(s, r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % desc)
    return s

def set_bande(s, lis):
    items = ''.join('<li>%s</li>' % x for x in lis)
    return rep_re(s, r'(<ul class="annotation__liste">).*?(</ul>)', lambda m: m.group(1) + items + m.group(2))

def nouveau(titre, texte, regle):
    return '<b class="marque marque--nouveau">Nouvel écran</b> · %s : %s (%s).' % (titre, texte, regle)

def ajout(texte, regle):
    return '<b>Ajout</b> · %s (%s).' % (texte, regle)

def lien(page, libelle, cible):
    LIENS.append({'page': page, 'libelle': libelle, 'cible': cible})

def finish(dossier, name, s, titre, desc=None, bande=None):
    s = cleanup(s)
    s = set_title(s, titre + ' · PILIQI', desc or ('PILIQI · maquette · ' + titre))
    s = set_bande(s, bande)
    wr(dossier, name, s)
    os.makedirs(W + 'travail/W20i/liens', exist_ok=True)
    json.dump(LIENS, open(W + 'travail/W20i/liens/%s.json' % name, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    LIENS.clear()
    print('écrit', dossier + '/' + name + '.html', len(s)//1000, 'Ko')

def merge_liens():
    d = W + 'travail/W20i/liens/'
    out = []
    for f in sorted(os.listdir(d)):
        out.extend(json.load(open(d + f, encoding='utf-8')))
    json.dump(out, open(W + 'lots/W20i-liens.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('liens :', len(out))

# ---- CSS recopié de la partie 10 (fenêtre posée sur la page, feuille de lecture) ----
_blk = open(W + 'travail/W20i/css-p10.txt', encoding='utf-8').read().split('\n')
CSS_VOILE_MAQ = '\n'.join(l for l in _blk if l.startswith('.voile--maquette'))
CSS_W20 = '\n'.join(l for l in _blk if l.startswith('.w20-') or (l.startswith('@media (max-width:760px){.w20-lec')))

def add_css(s, css):
    """ajoute des règles avant le premier </style>, sauf si elles y sont déjà."""
    i = s.find('</style>')
    assert i > 0
    if css.strip() and css.strip() in s:
        return s
    return s[:i] + '\n' + css + '\n' + s[i:]

def need_voile_maq(s):
    return add_css(s, CSS_VOILE_MAQ) if '.voile--maquette{' not in s else s

def need_w20(s):
    s = need_voile_maq(s)
    return add_css(s, CSS_W20) if '.w20-lec{' not in s else s

def svg_of(rel, anchor):
    """renvoie le premier <svg ...>...</svg> qui suit l'ancre dans la page modèle."""
    s = rd(rel)
    i = s.find(anchor)
    assert i >= 0, anchor
    j = s.find('<svg', i)
    k = s.find('</svg>', j) + 6
    return s[j:k]

CLOSE_SVG = svg_of('images-module-10/N10.1-fenetre-piece-charge-apercu-piece-detail-charge.html', '<button aria-label="Fermer" class="ib" data-a="mclose"')
