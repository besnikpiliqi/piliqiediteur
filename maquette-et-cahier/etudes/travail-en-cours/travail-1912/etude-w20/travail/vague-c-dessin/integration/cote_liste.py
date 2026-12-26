"""Pages neuves et corrigées de la table de la vague C, avec leur adresse dans la maquette assemblée."""
import csv, json, sys, re
R='/tmp/claude-0/s/776445562285/scratchpad/'
M=json.load(open(R+'maquette-cliquable/publie-tout/manifeste.json'))
idx={(nn,p[0]):i for nn,v in M['parties'].items() for i,p in enumerate(v['pages'])}
out=[]; absentes=[]
for l in csv.DictReader(open(R+'etude-w20/travail/ecrans-vagues/vague-c-table.tsv',encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE):
    if l['sorte'] not in ('corriger','nouvelle'): continue
    v=l['page_vivante']
    m=re.match(r'.*images-module-1d/images-module-([0-9a-z]+?(?:-exemples)?)-(.+)\.html$',v) or re.match(r'.*images-module-([^/]+)/([^/]+)\.html$',v)
    k=(m.group(1),m.group(2)) if m else None
    if k not in idx:
        nom=v.rsplit('/',1)[-1][:-5]; t=[kk for kk in idx if kk[1]==nom]; k=t[0] if t else None
    if k in idx: out.append({'h':'#p-%s-%d'%(k[0],idx[k]),'page':'%s:%s'%k,'sorte':l['sorte']})
    else: absentes.append((l['sorte'],v))
json.dump(out,open(sys.argv[1],'w'),ensure_ascii=False)
print(len(out),'pages ;',len(absentes),'absentes',absentes[:12])
