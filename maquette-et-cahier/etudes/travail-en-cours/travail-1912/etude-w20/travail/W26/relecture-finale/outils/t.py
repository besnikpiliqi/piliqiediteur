"""t.py <chemin abs ou sous EC> [--bande] [--diff autre] : texte visible (sans bande) ou bande ; diff mot à mot."""
import re, sys, html, difflib, os
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def lire(f):
    p = f if f.startswith('/') else EC + f
    return open(p, encoding='utf-8').read()
def corps(s):
    b = s[s.find('<body'):]
    b = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', b, flags=re.S)
    return b
def texte(s, bande=False):
    b = corps(s)
    m = re.search(r'<aside class="annotation".*?</aside>', b, flags=re.S)
    if bande:
        if not m: return ''
        x = m.group(0)
        x = re.sub(r'</li>', '\n', x)
        return html.unescape(re.sub(r'[ \t]+', ' ', re.sub(r'<[^>]+>', ' ', x)))
    b = re.sub(r'<aside class="annotation".*?</aside>', '', b, flags=re.S)
    b = re.sub(r'aria-label="([^"]*)"', lambda m: '', b)
    t = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', b))
    return html.unescape(t)
if __name__ == '__main__':
    a = sys.argv[1:]
    s = lire(a[0])
    if '--bande' in a:
        print(texte(s, True)); sys.exit()
    if '--diff' in a:
        o = lire(a[a.index('--diff') + 1])
        x, y = texte(o).split(' '), texte(s).split(' ')
        sm = difflib.SequenceMatcher(None, x, y, autojunk=False)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op != 'equal':
                print(op, '| AVANT:', ' '.join(x[max(0,i1-6):i2+3])[:600], '\n      | APRES:', ' '.join(y[max(0,j1-6):j2+3])[:600])
        sys.exit()
    t = texte(s)
    print(re.search(r'<title>(.*?)</title>', s).group(1) if re.search(r'<title>(.*?)</title>', s) else '')
    print(t)
