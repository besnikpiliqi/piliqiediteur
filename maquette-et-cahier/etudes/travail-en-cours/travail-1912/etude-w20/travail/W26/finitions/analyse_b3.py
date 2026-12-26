import re,html,sys
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
P=sys.argv[1:]
NUM=['4 916,00','9 396,00','18 156,00','9 636,00','371,00','5 287,00','5 250,00','9 025,00','9 062,00','17 785,00','17 822,00','10 007,00','9 970,00','99,21','62,21','37,00','5 187,79','9 907,79','17 884,21','9 124,21']
def texte(s):
    b=s[s.find('<body'):]
    m=re.search(r'<aside class="annotation".*?</aside>',b,re.S)
    if m: b=b.replace(m.group(0),'')
    b=re.sub(r'<(script|style)[^>]*>.*?</\1>','',b,flags=re.S)
    return html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',b)))
for f in P:
    t=texte(open(EC+f,encoding='utf-8').read())
    print('==',f.split('/')[-1], {n:t.count(n) for n in NUM if t.count(n)})
    for m in re.finditer(r'Estimation[^€]{0,80}',t): print('   ', t[m.start():m.start()+200])
