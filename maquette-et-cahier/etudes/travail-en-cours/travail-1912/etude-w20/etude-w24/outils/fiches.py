# Pour chaque page de EC (hors depart-, index) : titre, h1, entrée de menu allumée, onglet du dossier allumé, 1re ligne de bande, fenêtre ou non
import os,re,json,sys,html
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours'
def txt(x): return html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',x))).strip()
out={}
for d in sorted(os.listdir(EC)):
    if not d.startswith('images-module'): continue
    for f in sorted(os.listdir(os.path.join(EC,d))):
        if not f.endswith('.html') or f.startswith('depart-') or f=='index.html': continue
        s=open(os.path.join(EC,d,f),encoding='utf-8',errors='replace').read()
        t=re.search(r'<title>(.*?)</title>',s,re.S)
        ann=re.search(r'<aside class="annotation".*?</aside>',s,re.S)
        body=s[:ann.start()]+s[ann.end():] if ann else s
        h1=[txt(x) for x in re.findall(r'<h1[^>]*>(.*?)</h1>',body,re.S)][:3]
        menu=[txt(x) for x in re.findall(r'class="ni on"[^>]*>(.*?)</button>',body,re.S)]
        onglet=None
        m=re.search(r'<button class="filtre filtre--actif">([^<]+)</button>',body)
        if m and 'Synthèse</button>' in body[max(0,m.start()-3000):m.start()+3000]: onglet=m.group(1)
        lis=re.findall(r'<li[^>]*>(.*?)</li>',ann.group(0),re.S) if ann else []
        b1=txt(lis[0])[:300] if lis else ''
        fen=bool(re.search(r'class="[^"]*\b(voile|modale|fenetre|dialog)\b',body)) or '<dialog' in body
        h2=[txt(x)[:60] for x in re.findall(r'<h2[^>]*>(.*?)</h2>',body,re.S)][:12]
        out[f'{d}/{f}']=dict(titre=txt(t.group(1)) if t else '',h1=h1,menu=menu,onglet=onglet,bande1=b1,fenetre=fen,h2=h2)
json.dump(out,open(sys.argv[1],'w'),ensure_ascii=False,indent=0)
print(len(out))
