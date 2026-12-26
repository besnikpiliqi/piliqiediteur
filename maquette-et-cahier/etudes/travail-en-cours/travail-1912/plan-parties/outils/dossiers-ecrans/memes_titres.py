import csv,re,html,os,difflib,collections,sys
E='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
r=list(csv.DictReader(open('/tmp/claude-0/s/776445562285/scratchpad/plan-parties/donnees/dossiers-ecrans.tsv',encoding='utf-8'),delimiter='\t'))
def txt(c):
    t=open(E+c,encoding='utf-8').read(); t=t[t.find('<body'):]; t=re.sub(r'<(script|style|svg|template)\b.*?</\1>',' ',t,flags=re.S); t=re.sub(r'<aside class="annotation.*?</aside>',' ',t,flags=re.S); return html.unescape(re.sub(r'<[^>]+>',' ',t)).split()
g=collections.defaultdict(list)
for x in r: g[(x['dossier'],x['code'],x['titre'])].append(x)
D=sys.argv[1:]; n=0
for (d,c,t),l in g.items():
    if len(l)<2 or D and d not in D: continue
    n+=len(l)-1; b=txt(l[0]['chemin']); print('#',d,t[:90]); 
    for x in l:
        q=difflib.SequenceMatcher(None,b,txt(x['chemin']),autojunk=False).ratio()
        print('   ',x['numero'],'%.3f'%q,x['chemin'].replace('images-module-','m')[:-5][:95],'|',x['phrase'][:70])
print(n)
