import json,re,sys,html,os
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
F=json.load(open(os.path.dirname(__file__)+'/fiches.json'))
def txt(x): return html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',x))).strip()
for p in sys.argv[1:]:
    s=open(EC+p,encoding='utf-8').read()
    a=re.search(r'<aside class="annotation".*?</aside>',s,re.S)
    if a: s=s[:a.start()]+s[a.end():]
    # fenêtre : chercher role="dialog" ou class voile
    m=re.search(r'<[^>]+(role="dialog"|class="[^"]*\b(voile|modale|overlay)\b)[^>]*>',s)
    fond=s[:m.start()] if m else s
    fen=s[m.start():] if m else ''
    h2f=[txt(x)[:40] for x in re.findall(r'<h[23][^>]*>(.*?)</h[23]>',fond,re.S)]
    h2w=[txt(x)[:40] for x in re.findall(r'<h[23][^>]*>(.*?)</h[23]>',fen,re.S)][:3]
    f=F.get(p,{})
    print(f"{p.split('/')[0].replace('images-module-','m')}/{p.split('/')[1][:-5]} | fen={'oui' if m else 'non'} | fond:{h2f[:9]} | fenêtre:{h2w} | {f.get('bande1','')[:110]}")
