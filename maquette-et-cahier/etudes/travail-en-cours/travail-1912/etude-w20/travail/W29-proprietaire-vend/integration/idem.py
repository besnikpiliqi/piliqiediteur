import json,os,sys,glob
M='/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/sauvegardes-moteur/vague-a/moteur/parties/'
tot=0
for f in sorted(glob.glob(M+'*/w20.json')):
    nn=f.split('/')[-2]
    dec=json.load(open(M+nn+'/decisions.json'))
    w=json.load(open(f))['entrees']
    vus=set();neuves=[]
    for x in w:
        if (x['page'],x['index']) not in vus:
            vus.add((x['page'],x['index']));neuves.append(x)
    new=[x for x in dec.get('elements',[]) if 'w20' not in x and (x.get('page'),x.get('index')) not in vus]+neuves
    a={(x['page'],x['index']):x for x in dec.get('elements',[])}
    b={(x['page'],x['index']):x for x in new}
    d=[k for k in set(a)|set(b) if {kk:v for kk,v in a.get(k,{}).items() if kk not in('w16',)}!={kk:v for kk,v in b.get(k,{}).items() if kk not in('w16',)}]
    if d: print(nn,len(d),d[:3], [ (a.get(k,{}).get('w20'),b.get(k,{}).get('w20')) for k in d[:3]]); tot+=len(d)
print('total',tot)
