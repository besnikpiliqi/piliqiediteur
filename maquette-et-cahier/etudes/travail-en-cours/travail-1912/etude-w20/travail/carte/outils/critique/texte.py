"""Texte lisible d'une page de la maquette (lecture seule) ; option -m MOTIF pour ne garder que les lignes qui le contiennent."""
import sys, re, html
from html.parser import HTMLParser

class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.t=[]; self.skip=0
    def handle_starttag(self, tag, a):
        if tag in ('script','style'): self.skip+=1
        if tag in ('p','div','li','tr','h1','h2','h3','h4','br','section','td','th','aside','dd','dt'): self.t.append('\n')
    def handle_endtag(self, tag):
        if tag in ('script','style'): self.skip-=1
    def handle_data(self, d):
        if not self.skip: self.t.append(d)

args=sys.argv[1:]; motif=None
if args and args[0]=='-m': motif=re.compile(args[1], re.I); args=args[2:]
for f in args:
    p=P(); p.feed(open(f,encoding='utf-8').read())
    lignes=[re.sub(r'\s+',' ',l).strip() for l in ''.join(p.t).split('\n')]
    lignes=[l for l in lignes if l]
    print('=====', f)
    for l in lignes:
        if motif is None or motif.search(l): print(l)
