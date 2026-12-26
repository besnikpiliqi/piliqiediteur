# Texte visible d'une page (sans bande, script, style, head), une ligne par élément.
import html, re, sys
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
BANDE = re.compile(r'<aside\b[^>]*\bclass="annotation"[^>]*>.*?</aside>', re.S)
for p in sys.argv[1:]:
    s = open(p if p.startswith('/') else EC + p, encoding='utf-8', errors='replace').read()
    bande = BANDE.search(s)
    t = BANDE.sub(' ', s)
    for tag in ('script', 'style', 'head'):
        t = re.sub(r'<%s\b.*?</%s>' % (tag, tag), ' ', t, flags=re.S)
    t = re.sub(r'<!--.*?-->', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', '\n', t)
    t = html.unescape(t).replace('\u2019', "'").replace('\u00a0', ' ').replace('\u202f', ' ')
    L = [re.sub(r'\s+', ' ', x).strip() for x in t.split('\n')]
    print('#####', p, '| title:', re.search(r'<title>(.*?)</title>', s, re.S).group(1) if re.search(r'<title>(.*?)</title>', s, re.S) else '')
    print(' / '.join(x for x in L if x))
