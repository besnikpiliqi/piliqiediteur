"""Pages au même contenu visible : écrit jumeaux.json (chemin écarté → chemin gardé)."""
import csv,re,os,html,json,collections,hashlib
from concurrent.futures import ProcessPoolExecutor
E='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def lu(c):
    t=open(E+c,encoding='utf-8').read(); b=t[t.find('<body'):]
    b=re.sub(r'<aside class="annotation".*?</aside>|<script.*?</script>|<style.*?</style>|<svg.*?</svg>|<!--.*?-->','',b,flags=re.S)
    v=' '.join(re.findall(r'(?:value|placeholder)="([^"]*)"|( checked| disabled| inert| hidden|aria-checked="true"|class="(?:[^"]* )?on"|aria-selected="true")',b) and [a or z for a,z in re.findall(r'(?:value|placeholder)="([^"]*)"|( checked| disabled| inert| hidden|aria-checked="true"|aria-selected="true")',b)])
    s=re.sub(r'\s+','',html.unescape(re.sub(r'<[^>]*>',' ',b)))
    return hashlib.md5((s+'¤'+re.sub(r'\s+','',v)).encode()).hexdigest(),len(s)
if __name__=='__main__':
    r=[x for x in csv.DictReader(open('lus.tsv',encoding='utf-8'),delimiter='\t')]
    with ProcessPoolExecutor(4) as ex: h=list(ex.map(lu,[x['chemin'] for x in r],chunksize=50))
    g=collections.defaultdict(list)
    for x,k in zip(r,h): g[k[0]].append(x)
    d={}; court=lambda x: re.sub(r'^images-module-[0-9a-z]+-','',os.path.basename(x['chemin'])[:-5])
    for l in g.values():
        if len(l)<2: continue
        l.sort(key=lambda x:('correction' in x['titre'].lower(),bool(re.match(r'[A-Z]\d+[a-z]?\.\d+-[A-Z]+\d',court(x))),bool(re.match(r'[A-Z]?\d*\.?\d* ·',x['titre'])),len(court(x))))
        for x in l[1:]: d[x['chemin']]=l[0]['chemin']
    json.dump(d,open('jumeaux.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print('groupes',sum(len(l)>1 for l in g.values()),'pages en trop',len(d))
    T={x['chemin']:x for x in r}
    for a,b in list(d.items())[:400]:
        if T[a]['titre']!=T[b]['titre'] : print(court(T[a])[:55],'=',court(T[b])[:55],'|',T[a]['titre'][:45],'|',T[b]['titre'][:45])
