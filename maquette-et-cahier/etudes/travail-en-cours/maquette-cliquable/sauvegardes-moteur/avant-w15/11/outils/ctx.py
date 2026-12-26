import sys,json
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
from commun import *
src=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/11/sources.json'))
inv=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/11/inventaire.json'))
def contexte(page, idx_list=None, lim=150):
    f=src[page]; f=f if isinstance(f,str) else f[1]
    soup=BeautifulSoup(corps_seul(lire_fichier(f)),'html.parser')
    el=extraire(soup)
    P={p['page']:p for p in inv['pages']}[page]
    out={}
    for d in el:
        e=P['elements'][d['index']]
        if idx_list is not None and d['index'] not in idx_list: continue
        node=d['el']; blk=node
        for _ in range(4):
            if blk.parent is None: break
            blk=blk.parent
            t=' '.join(blk.get_text(' ',strip=True).split())
            if len(t)>len(d['libelle'])+25: break
        out[d['index']]=(d['libelle'],' '.join(blk.get_text(' ',strip=True).split())[:lim], d.get('data_a'), d.get('data_r'))
    return out
if __name__=='__main__':
    page=sys.argv[1]
    P={p['page']:p for p in inv['pages']}[page]
    idx=[e['i'] for e in P['elements'] if e['decision']['etat']!='decide' and e['zone']!='menu']
    for i,(l,t,a,r) in contexte(page,idx,int(sys.argv[2]) if len(sys.argv)>2 else 170).items():
        print(i,'|',l[:40],'|',a,r,'|',t)
