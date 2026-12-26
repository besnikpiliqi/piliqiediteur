import sys,re,html,json,collections
from multiprocessing import Pool
sys.path.insert(0,'/dev/shm/ed'); import revenues as r
def f(p):
    t=open(r.E+p,encoding='utf-8',errors='replace').read(); b=t[t.find('<body'):]
    a=' '.join(re.findall(r'<aside class="annotation.*?</aside>',b,flags=re.S)); b=re.sub(r'<aside class="annotation.*?</aside>|<svg.*?</svg>|<style.*?</style>|<script.*?</script>','',b,flags=re.S)
    x=html.unescape(re.sub(r'(<[^>]+>\s*)+','¦',b)); a=html.unescape(re.sub(r'<[^>]+>',' ',a)); h=re.search(r'<h1[^>]*>(.*?)</h1>',b,re.S)
    d={'soc':'¦Administration de la société¦' in x or '¦Espace client' in x,'cabcpt':'¦Cabinet comptable¦' in x,'avec':'¦Avec votre cabinet¦' in x,'dossvu':'¦Le dossier vu par le cabinet¦' in x or '¦Liaison et partage¦' in x,'monexp':'¦Mon expert-comptable¦' in x,'ech':'¦Échanges¦' in x,'corr':bool(re.search(r'Correction proposée|Changé ·|Retiré ·|Changé\s+·|Retiré\s+·',a)),'marque':'¦Correction proposée¦' in x or '¦Ajout¦' in x,'h1':html.unescape(re.sub('<[^>]+>','',h[1])).strip() if h else ''}
    return p,d
if __name__=='__main__':
    ps=[p for p in r.pres if p.startswith('images-module')]
    D=dict(Pool(8).map(f,ps,20)); json.dump(D,open('/dev/shm/ed/vieilles.json','w'))
    for k in ('soc','cabcpt','avec','dossvu','monexp','ech','corr','marque'): print(k,sum(1 for d in D.values() if d[k]),'dont société',sum(1 for d in D.values() if d[k] and d['soc']))
    L=[p for p,d in D.items() if (d['cabcpt'] or d['avec'] or d['dossvu']) and p not in r.rev]
    print(len(L)); c=collections.Counter((r.part.get(p),p.split('/')[0]) for p in L); print(c.most_common(60))
