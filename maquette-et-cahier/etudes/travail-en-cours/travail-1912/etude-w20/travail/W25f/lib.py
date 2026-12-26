import re
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def rd(p): return open(EC+p,encoding='utf-8').read()
def wr(p,s): open(EC+p,'w',encoding='utf-8').write(s)

def main_of(s):
    i=s.index('<main'); j=s.index('</main>')+7
    return i,j
def unwrap_ajout(h):
    """Retire les enveloppes <div class="ajout ..."> en gardant leur contenu."""
    while True:
        m=re.search(r'<div class="ajout[^"]*"[^>]*>',h)
        if not m: return h
        i=m.start(); k=m.end(); depth=1; pos=k
        while depth:
            a=re.compile(r'<div\b|</div>').search(h,pos)
            if a.group(0)=='</div>': depth-=1
            else: depth+=1
            pos=a.end()
        h=h[:i]+h[k:pos-6]+h[pos:]
MAUV={'ajout','ajout-col','ajout-ligne','correction','correction--ligne','correction--bloc','correction--suite','ajout--sans-marge'}
def clean_marks(h):
    def f(m):
        toks=[t for t in m.group(1).split() if t not in MAUV]
        return ('class="%s"'%' '.join(toks)) if toks else ''
    h=re.sub(r'class="([^"]*)"',f,h)
    h=re.sub(r'\sdata-etiquette="[^"]*"','',h)
    return h

# ---- CSS : rules du modèle absentes de la page de départ
def parse_css(css):
    out=[]; i=0; n=len(css)
    def block(start):
        depth=0;j=start
        while j<n:
            if css[j]=='{':depth+=1
            elif css[j]=='}':
                depth-=1
                if depth==0:return j
            j+=1
        return n-1
    def rules(c,wrapper):
        p=0
        while p<len(c):
            m=re.compile(r'\s*([^{}]+?)\s*\{').match(c,p)
            if not m: break
            sel=m.group(1); st=m.end()-1
            d=0;j=st
            while j<len(c):
                if c[j]=='{':d+=1
                elif c[j]=='}':
                    d-=1
                    if d==0:break
                j+=1
            body=c[st+1:j]
            if sel.startswith('@media') or sel.startswith('@supports'):
                rules(body,wrapper+[sel])
            elif sel.startswith('@'):
                out.append((wrapper,sel,body))
            else:
                out.append((wrapper,sel,body))
            p=j+1
    rules(css,[])
    return out
def style_text(s):
    return '\n'.join(re.findall(r'<style[^>]*>(.*?)</style>',s,flags=re.S))
def classes_in_sel(sel): return set(re.findall(r'\.([A-Za-z_][\w-]*)',sel))
def css_manquant(depart_html, model_html, new_body):
    dep=parse_css(style_text(depart_html))
    known=set()
    for w,sel,b in dep:
        known|=classes_in_sel(sel)
    used=set()
    for c in re.findall(r'class="([^"]*)"',new_body): used|=set(c.split())
    seen=set(); out={}
    for w,sel,b in parse_css(style_text(model_html)):
        cl=classes_in_sel(sel)
        nov=cl-known
        if nov and (nov&used):
            key=(tuple(w),sel,b)
            if key in seen: continue
            seen.add(key)
            out.setdefault(tuple(w),[]).append('%s{%s}'%(sel,b))
    txt=''
    for w,rs in out.items():
        body=''.join(rs)
        for x in reversed(w): body='%s{%s}'%(x,body)
        txt+=body
    return txt
def add_css(html,css):
    if not css: return html
    return html.replace('</head>','<style>'+css+'</style></head>',1)

def set_title(h,t):
    return re.sub(r'<title>.*?</title>','<title>%s</title>'%t,h,count=1,flags=re.S)
def set_aside(h,lis):
    h=h.replace('<aside aria-label="Annotation de maquette" class="annotation">','<aside class="annotation" aria-label="Annotation de maquette">')
    m=re.search(r'(<ul class="annotation__liste">)(.*?)(</ul>)',h,flags=re.S)
    return h[:m.start(2)]+''.join(lis)+h[m.end(2):]
