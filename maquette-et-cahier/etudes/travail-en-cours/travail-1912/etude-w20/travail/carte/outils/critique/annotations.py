"""Pour chaque page donnée : lignes d'annotation (avant l'en-tête de l'application) et lignes de l'image qui citent une formule."""
import sys, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from html.parser import HTMLParser
MOT = re.compile(r"\b(Simple|Essentielle|Étendue|Complète)\b|formules?\b")
class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.t=[]; self.skip=0; self.ann=0; self.pile=[]
    def handle_starttag(self, tag, a):
        cl=dict(a).get('class') or ''
        if tag in ('script','style'): self.skip+=1
        self.pile.append(('ann' in cl or 'annot' in cl or 'bande' in cl))
        if tag in ('p','div','li','tr','h1','h2','h3','br','td','aside'): self.t.append('\n')
    def handle_endtag(self, tag):
        if tag in ('script','style'): self.skip-=1
        if self.pile: self.pile.pop()
    def handle_data(self, d):
        if not self.skip: self.t.append(d)
for f in sys.argv[1:]:
    p=P(); p.feed(open(f,encoding='utf-8').read())
    lignes=[re.sub(r'\s+',' ',l).strip() for l in ''.join(p.t).split('\n')]
    lignes=[l for l in lignes if l]
    try: i=lignes.index('Annotation de maquette · ne se code pas')
    except ValueError: i=-1
    # fin de l'annotation : première ligne de l'application (bouton d'avatar ou nom de l'application)
    fin=len(lignes)
    for k in range(i+1,len(lignes)):
        if re.match(r'^(PPILIQI|[A-Z]{2}[A-Z]\. |PILIQI)', lignes[k]) or 'Propriétaire ·' in lignes[k] or 'Administrateur ·' in lignes[k]: fin=k; break
    ann=[l for l in lignes[i+1:fin] if MOT.search(l)] if i>=0 else []
    img=[l for l in lignes[fin:] if MOT.search(l)]
    print('=====', f, '| annotation :', len(ann), '| image :', len(img))
    for l in ann: print('  A ·', l[:260])
    for l in img: print('  I ·', l[:260])
