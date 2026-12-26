import re,os
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def lire(p): return open(EC+p,encoding='utf-8').read()
def css(s): return '\n'.join(re.findall(r'<style[^>]*>(.*?)</style>',s,flags=re.S))
def liste_regles(s):
    """liste de (contexte, regle) en parcourant les accolades"""
    c=css(s); out=[]; i=0; n=len(c); ctx=[]; start=0; depth=0
    stack=[]
    buf=''
    j=0
    # parseur simple
    sel_start=0
    stack=[]
    while j<n:
        ch=c[j]
        if ch=='{':
            sel=c[sel_start:j].strip()
            stack.append((sel,j))
            sel_start=j+1
        elif ch=='}':
            sel,pos=stack.pop()
            if sel.startswith('@media') or sel.startswith('@supports') or sel.startswith('@container'):
                pass
            else:
                ctxs=[x[0] for x in stack]
                out.append((' '.join(ctxs),sel,c[pos+1:j]))
            sel_start=j+1
        j+=1
    return out
def regles(s,motif):
    r=re.compile(motif)
    res=[]
    for ctx,sel,body in liste_regles(s):
        if r.search(sel):
            t=sel+'{'+body+'}'
            if ctx: t=ctx+'{'+t+'}'
            res.append(t)
    return res
def a_regle(s,motif): return len(regles(s,motif))>0
def ecrire(p,s):
    open(EC+p,'w',encoding='utf-8').write(s)
def strip(s): return re.sub(r'<svg.*?</svg>','<svg/>',s,flags=re.S)

def svg_avant(s,texte,n=1):
    """dernier <svg ...>...</svg> situé juste avant la n-ième occurrence de texte"""
    i=-1
    for _ in range(n): i=s.find(texte,i+1)
    assert i>=0,texte
    j=s.rfind('<svg',0,i)
    k=s.find('</svg>',j)+6
    assert k<=i+10 or True
    return s[j:k]
