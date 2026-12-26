import re, sys
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
L = [l.strip() for l in open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/relecture-finale/qw26a1-programmer-0633.txt') if l.strip()]
T = 'Programmer l’approbation des comptes 2027'
def enclosing(s, pos):
    a = s.rfind('<li', 0, pos)
    while a >= 0 and s[a:a+4] not in ('<li>', '<li '):
        a = s.rfind('<li', 0, a)
    b = s.find('</li>', pos)
    return a, b + 5
for f in L:
    s = open(EC + f, encoding='utf-8').read()
    occ = [m.start() for m in re.finditer(r'0633</span>\s*' + re.escape(T), s)]
    occ2 = [m.start() for m in re.finditer(re.escape(T), s)]
    out = []
    for p in occ:
        a, b = enclosing(s, p)
        ul = s.rfind('<ul', 0, a); ulc = s[ul:s.find('>', ul)+1]
        ule = s.find('</ul>', a)
        n = s[ul:ule].count('<li')
        # en-tête proche avant la liste
        head = re.sub(r'<svg.*?</svg>', '', s[max(0, ul-600):ul], flags=re.S)
        head = re.sub(r'<[^>]+>', ' ', head); head = re.sub(r'\s+', ' ', head)[-140:]
        out.append('%s items=%d | %s' % (ulc[:50], n, head))
    print(f, len(occ), len(occ2), '\n   ' + '\n   '.join(out))
