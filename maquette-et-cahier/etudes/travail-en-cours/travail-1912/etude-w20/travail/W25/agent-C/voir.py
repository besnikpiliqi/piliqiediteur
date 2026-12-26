import sys,re,html,os,glob
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/outils')
import integrer as I
EC=I.EC
def chemin(nn,pg):
    d={'roles':None}
    cands=glob.glob(EC+'/images-module-%s/%s.html'%(nn,pg))+glob.glob(EC+'/images-module-1d/images-module-%s-%s.html'%(nn,pg))
    if not cands:
        cands=glob.glob(EC+'/**/%s.html'%pg,recursive=True)
    return cands[0] if cands else None
def txt(p,maxlen=3000,aside=True):
    t=open(p,encoding='utf8').read()
    i=t.find('<body'); b=t[i:]
    b=re.sub(r'<svg.*?</svg>','',b,flags=re.S); b=re.sub(r'<style.*?</style>','',b,flags=re.S); b=re.sub(r'<script.*?</script>','',b,flags=re.S)
    m=re.search(r'<aside.*',b,flags=re.S)
    a=''
    if m:
        a=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',m.group(0))))
        b=b[:m.start()]
    b=re.sub(r'<[^>]+>',' ',b)
    return html.unescape(re.sub(r'\s+',' ',b))[:maxlen], a[:2500]
def els(nn,pg,only=None):
    p=I.P(nn).pages[pg]
    print('PAGE',nn,pg,'|',p['titre'],'|',p['compte'],'|',p['sp'])
    print('DESC',p['desc'])
    for e in p['elements']:
        if only is not None and e['i'] not in only: continue
        d=e['decision']
        print(' ',e['i'],e['zone'],repr(e['libelle'][:60]),e['data_a'],(e['data_r'] or '')[:60],e['href'],'->',d.get('action'),d.get('cible') or d.get('cible_hors') or '')
if __name__=='__main__':
    nn,pg=sys.argv[1],sys.argv[2]
    only=set(int(x) for x in sys.argv[3].split(',')) if len(sys.argv)>3 and sys.argv[3] else None
    els(nn,pg,only)
    if len(sys.argv)<=4:
        p=chemin(nn,pg); print(p)
        t,a=txt(p); print('TEXTE',t); print('ASIDE',a)
