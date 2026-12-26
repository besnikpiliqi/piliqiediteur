import re,sys
from html.parser import HTMLParser
VOID={'meta','link','br','hr','img','input','path','circle','rect','line','polyline','polygon','source','col'}
class P(HTMLParser):
    def __init__(s): super().__init__(); s.st=[]; s.err=[]
    def handle_starttag(s,t,a):
        if t in VOID: return
        s.st.append((t,s.getpos()))
    def handle_startendtag(s,t,a): pass
    def handle_endtag(s,t):
        if t in VOID: return
        if not s.st: s.err.append(('close sans ouvrir',t,s.getpos())); return
        if s.st[-1][0]==t: s.st.pop(); return
        # tolérer li/p non fermés
        for i in range(len(s.st)-1,-1,-1):
            if s.st[i][0]==t:
                bad=s.st[i+1:]
                if any(b[0] in ('div','section','main','ul','nav','header') for b in bad): s.err.append(('désaccord',t,[b[0] for b in bad],s.getpos()))
                del s.st[i:]; return
        s.err.append(('close sans ouvrir',t,s.getpos()))
def verifier(s):
    p=P(); p.feed(s); p.close()
    r=list(p.err)
    r+= [('non fermé',t,pos) for t,pos in p.st if t not in ('p','li','html','body')]
    return r
if __name__=='__main__':
    for f in sys.argv[1:]:
        print(f, verifier(open(f,encoding='utf-8').read())[:6])
