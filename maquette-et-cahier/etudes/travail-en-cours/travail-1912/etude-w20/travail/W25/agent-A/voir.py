import sys,re,os,glob
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/outils')
import integrer as I
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours'
def fichier(nn,pg):
    for f in glob.glob(EC+'/images-module-%s/%s.html'%(nn.lstrip('0') or nn,pg))+glob.glob(EC+'/images-module-1d/images-module-%s-%s.html'%(nn,pg)):
        return f
    r=glob.glob(EC+'/**/%s.html'%pg,recursive=True)
    return r[0] if r else None
if __name__=='__main__':
    nn,pg=sys.argv[1],sys.argv[2]
    rng=sys.argv[3:]
    P=I.P(nn); p=P.pages[pg]
    print(p['titre'],'|',p['compte'],'|',p['ecran'])
    f=fichier(nn,pg); print(f)
    if f:
        t=open(f,encoding='utf8').read()
        m=re.search(r'<aside class="annotation".*?</aside>',t,re.S)
        if m: print(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',m.group(0)))[:1500])
    for e in p['elements']:
        if rng and not (int(rng[0])<=e['i']<=int(rng[1])): continue
        print(e['i'],e['zone'],e['balise'],repr(e['libelle'])[:60],(e.get('data_a') or ''),(e.get('href') or ''))
