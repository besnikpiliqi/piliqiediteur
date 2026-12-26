import os,re,glob,json
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
mods=[f'images-module-{n}' for n in ['13','14','15','16','17','18','21','22','23','24','25','26','26b','1d']]
out=[]
for m in mods:
    for p in sorted(glob.glob(EC+m+'/*.html')):
        b=os.path.basename(p)
        if b.startswith('depart-') or b=='index.html': continue
        s=open(p,encoding='utf-8').read()
        a=re.search(r'<aside class="annotation"[^>]*>(.*?)</aside>',s,re.S)
        ann=re.sub(r'<[^>]+>','',a.group(1)) if a else ''
        ann=re.sub(r'\s+',' ',ann).strip()
        t=re.search(r'<title>(.*?)</title>',s,re.S)
        mod='Modernisé' in ann
        if mod or b.startswith('R'):
            out.append(dict(m=m,f=b,mod=mod,title=t.group(1).strip() if t else '',ann=ann[:600]))
json.dump(out,open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/audit-modeles/pages.json','w'),ensure_ascii=False,indent=0)
print(len(out))
import collections
print(collections.Counter((o['m'],o['mod']) for o in out))
