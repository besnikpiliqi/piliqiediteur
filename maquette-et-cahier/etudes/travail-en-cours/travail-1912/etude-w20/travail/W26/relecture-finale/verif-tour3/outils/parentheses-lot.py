"""Pour chaque page html ou .md de a-commiter.txt : « (( » et « )) » (texte, entités décodées) et marques imbriquées,
comparés à HEAD ; liste les fichiers où le lot en ajoute."""
import re, html, subprocess, sys
M = '/tmp/claude-0/s/776445562285/scratchpad/maquette/'
L = [l.strip() for l in open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/a-commiter.txt') if l.strip()]
def texte(s, ht):
    if ht:
        s = re.sub(r'<(style|script)\b.*?</\1>', ' ', s, flags=re.S)
        s = html.unescape(re.sub(r'<[^>]+>', '', s))
    return s
def compte(t):
    d = len(re.findall(r'\(\s*\(|\)\s*\)', t))
    imb = 0; pile = []
    for i, ch in enumerate(t):
        if ch == '(':
            pile.append(i)
        elif ch == ')' and pile:
            j = pile.pop()
            if pile and 'décision de Claude' in t[j:i + 1]:
                imb += 1
    return d, imb
n = 0; plus = []
for p in L:
    if not (p.endswith('.html') or p.endswith('.md')):
        continue
    n += 1
    ht = p.endswith('.html')
    cur = texte(open(M + p, encoding='utf8', errors='replace').read(), ht)
    r = subprocess.run(['git', '-C', M, 'show', 'HEAD:' + p], capture_output=True)
    hd = texte(r.stdout.decode('utf8', 'replace'), ht) if r.returncode == 0 else ''
    a, b = compte(cur), compte(hd)
    if a[0] > b[0] or a[1] > b[1]:
        plus.append((p, b, a))
print('fichiers html/md de la liste :', n)
print('fichiers où le lot ajoute « (( », « )) » ou une marque imbriquée :', len(plus))
for p, b, a in plus:
    print('  ', p, 'HEAD', b, 'actuel', a)
