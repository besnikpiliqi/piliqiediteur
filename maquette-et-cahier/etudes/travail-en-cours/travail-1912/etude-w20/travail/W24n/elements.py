import re,sys
from html.parser import HTMLParser
VOID={'area','base','br','col','embed','hr','img','input','link','meta','source','track','wbr'}
def trouver(s, tag, test):
    """(début, fin) de l'élément dont la balise ouvrante satisfait test(attrs) ; html.parser, octet pour octet."""
    class P(HTMLParser):
        def __init__(self):
            super().__init__(convert_charrefs=False); self.depth=None; self.start=None; self.end=None; self.stack=0
        def handle_starttag(self,t,attrs):
            if self.end is not None: return
            if self.start is None:
                if t==tag and test(dict(attrs)):
                    self.start=self.getpos(); self.raw=self.get_starttag_text(); self.stack=1; self.cur=t
                return
            if t==tag and t not in VOID: self.stack+=1
        def handle_startendtag(self,t,attrs):
            pass
        def handle_endtag(self,t):
            if self.start is None or self.end is not None: return
            if t==tag:
                self.stack-=1
                if self.stack==0: self.end=self.getpos(); self.endtag=t
    p=P(); p.feed(s)
    assert p.start and p.end, 'élément non trouvé'
    lines=s.split('\n')
    def off(pos): 
        l,c=pos; return sum(len(x)+1 for x in lines[:l-1])+c
    a=off(p.start); b=off(p.end); b=s.index('>',b)+1
    return a,b
def element(s, tag, cls):
    cls=set(cls.split())
    return trouver(s, tag, lambda at: cls<=set((at.get('class') or '').split()))
