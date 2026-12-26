import re, json, sys, os
from html.parser import HTMLParser
from multiprocessing import Pool
RACINE='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier'
SORTIE='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W30-cabinet-gratuit-commission/outils/textes.jsonl'
VOID={'br','img','input','meta','link','hr','area','base','col','embed','source','track','wbr'}
BLOC={'p','div','li','tr','h1','h2','h3','h4','h5','h6','section','article','header','footer','nav','table','ul','ol','button','label','option','dt','dd','summary','caption','aside','main','form','fieldset','legend','figure','figcaption','a','td','th','select','textarea'}
class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True)
        s.vis=[]; s.cache=[]; s.ann=[]; s.menu=[]; s.tete=[]; s.pied=[]; s.attr=[]; s.pile=[]; s.title=''; s.intitle=False
    def handle_starttag(s,t,a):
        a=dict(a)
        for k,v in a.items():
            if v and (k in ('aria-label','title','alt','data-ancien','data-etiquette','data-tip','data-msg') or (k.startswith('data-') and len(v)>25)): s.attr.append(v+'\n')
        if t=='title': s.intitle=True
        cache = ('hidden' in a) or bool(re.search(r'display\s*:\s*none', a.get('style') or '')) or t=='template' or t=='script'
        ann = 'annotation' in (a.get('class') or '').split() or (a.get('aria-label') or '').startswith('Annotation de maquette') or 'bande-annotation' in (a.get('class') or '')
        if t in BLOC or t=='br': s.emit('\n')
        if t in ('input',):
            v=a.get('value'); ph=a.get('placeholder'); ty=a.get('type','')
            if ty not in ('hidden','checkbox','radio') and (v or ph): s.emit(' ['+(v or ph)+'] ')
            if ty in ('checkbox','radio'): s.emit(' (x) ' if 'checked' in a else ' ( ) ')
        if t=='img' and a.get('alt'): s.emit(' <img:'+a['alt']+'> ')
        if t not in VOID:
            st=s.pile[-1][1:] if s.pile else (False,False,None)
            cl=(a.get('class') or '').split()
            z=None
            if t=='nav' and ('side' in cl or (a.get('aria-label') or '')=='Menu principal'): z='menu'
            elif t=='header' and 'top' in cl: z='tete'
            elif t=='footer': z='pied'
            s.pile.append((t, st[0] or cache, st[1] or ann, st[2] or z))
    def handle_startendtag(s,t,a):
        s.handle_starttag(t,a)
        if t not in VOID: s.handle_endtag(t)
    def handle_endtag(s,t):
        if t=='title': s.intitle=False
        for i in range(len(s.pile)-1,-1,-1):
            if s.pile[i][0]==t:
                del s.pile[i:]; break
        if t in BLOC: s.emit('\n')
    def emit(s,x):
        c,an,z=(s.pile[-1][1],s.pile[-1][2],s.pile[-1][3]) if s.pile else (False,False,None)
        if an: s.ann.append(x)
        elif c: s.cache.append(x)
        elif z: getattr(s,z).append(x)
        else: s.vis.append(x)
    def handle_data(s,d):
        if s.intitle: s.title+=d; return
        s.emit(d)
def net(l):
    x=''.join(l).replace('\xa0',' ').replace('\u202f',' ')
    x=re.sub(r'[ \t\r]+',' ',x); x=re.sub(r' ?\n ?','\n',x); x=re.sub(r'\n+','\n',x)
    return x.strip()
def un(rel):
    s=open(os.path.join(RACINE,rel),encoding='utf-8',errors='replace').read()
    s=re.sub(r'<style\b.*?</style>','',s,flags=re.S)
    sv=' '.join(t for m in re.findall(r'<svg\b.*?</svg>',s,flags=re.S) for t in re.findall(r'<(?:text|title|tspan)[^>]*>([^<]+)<',m))
    s=re.sub(r'<svg\b.*?</svg>','',s,flags=re.S)
    p=P(); p.feed(s); p.close()
    return json.dumps({'f':rel,'t':p.title.strip(),'v':net(p.vis),'c':net(p.cache),'a':net(p.ann),'m':net(p.menu),'h':net(p.tete),'p':net(p.pied),'x':net(p.attr),'s':sv,'on':[net([re.sub(r'<[^>]+>',' ',x)]) for x in re.findall(r'<(?:button|a)\b[^>]*class="(?:ni|mi|tb|tab|fi-tab)[^"]*\bon\b[^"]*"[^>]*>(.*?)</(?:button|a)>',s,flags=re.S)][:4],'h1':[net([re.sub(r'<[^>]+>',' ',x)]) for x in re.findall(r'<h1\b[^>]*>(.*?)</h1>',s,flags=re.S)][:4],'sp':(re.search(r'<body[^>]*data-sp="(\w+)"',s) or [None,''])[1],'tab':[net([re.sub(r'<[^>]+>',' ',x)]) for x in re.findall(r'<(?:button|a)\b[^>]*class="[^"]*(?:filtre--actif|fi-tabs-item-active|onglet--actif|tab--on)[^"]*"[^>]*>(.*?)</(?:button|a)>',s,flags=re.S)][:4],'img':re.findall(r'<img[^>]+src="(?!data:)([^"]+)"',s)},ensure_ascii=False)
if __name__=='__main__':
    fs=[]
    for d,_,n in os.walk(os.path.join(RACINE,'en-cours')):
        for f in n:
            if f.endswith('.html'): fs.append(os.path.relpath(os.path.join(d,f),RACINE))
    fs.sort()
    with Pool(8) as pool, open(SORTIE,'w') as o:
        for l in pool.imap(un,fs,chunksize=8): o.write(l+'\n')
    print(len(fs))
