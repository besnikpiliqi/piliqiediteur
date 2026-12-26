# Aide au dessin du lot W20b : toute page nouvelle se refait depuis sa page de départ.
import re, os, sys, json, html
R='/tmp/claude-0/s/776445562285/scratchpad/'
EC=R+'maquette/maquette-et-cahier/en-cours/'
W=R+'etude-w20/'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import base_o as o

def lire(p): return open(EC+p,encoding='utf-8').read()
def court(s):
    s=re.sub(r'data:[a-z/+\-0-9]+;base64,[A-Za-z0-9+/=]+','data:…',s)
    return re.sub(r'<svg.*?</svg>','<svg/>',s,flags=re.S)
def annot(s):
    m=re.search(r'<aside\b[^>]*annotation[^>]*>.*?</aside>',s,re.S); return m.group(0) if m else ''
def main_de(s):
    m=re.search(r'<main\b.*?</main>',s,re.S); return m.group(0)
def texte(s):
    s=re.sub(r'<svg.*?</svg>','',s,flags=re.S)
    s=re.sub(r'<(/?)(li|p|h[1-6]|tr|section|div|article|header)\b[^>]*>','\n',s)
    s=re.sub(r'<[^>]+>',' ',s); s=re.sub(r'[ \t]+',' ',s); return re.sub(r'\n\s*\n+','\n',s)

MARQUE_CSS=o.MARQUE_CSS
PAPIER_CSS=o.PAPIER_CSS

def regles_css(s):
    out=[]
    for m in re.finditer(r'<style[^>]*>(.*?)</style>', s[:s.index('</head>')], re.S):
        out+=[(sel,corps,brut) for sel,corps,brut in o._regles(m.group(1))]
    return out

def plat(regles):
    """liste de (media, regle_interne)"""
    out=[]
    for sel,corps,brut in regles:
        if sel.startswith('@media'):
            for s2,c2,b2 in o._regles(corps): out.append((sel,b2.strip()))
        elif sel.startswith('@'):
            out.append(('',brut.strip()))
        else: out.append(('',brut.strip()))
    return out

class Page(o.Page):
    def __init__(self, chemin):
        super().__init__(chemin)
    def titre(self,t):
        i=self.s.index('</head>')
        m=re.search(r'<title>.*?</title>',self.s[:i],re.S)
        assert m
        self.s=self.s[:m.start()]+'<title>%s · PILIQI</title>'%html.escape(t,quote=False)+self.s[m.end():]
        return self
    def retirer_pop(self):
        i=self.s.find('<div class="pop')
        if i>=0:
            fin=self.s.rfind('</div></body>')
            self.s=self.s[:i]+self.s[fin:]
        return self
    def nettoyer(self):
        m=re.search(r'<aside\b[^>]*annotation[^>]*>.*?</aside>',self.s,re.S)
        avant,aside,apres=self.s[:m.start()],m.group(0),self.s[m.end():]
        def netto_balise(mm):
            b=mm.group(0)
            cm=re.search(r'\sclass="([^"]*)"',b)
            if not cm: return b
            toks=cm.group(1).split()
            mauv=[t for t in toks if t.startswith('ajout') or t=='correction' or t.startswith('correction--')]
            if not mauv: return b
            reste=[t for t in toks if t not in mauv]
            b=b.replace(cm.group(0),(' class="%s"'%' '.join(reste)) if reste else '')
            b=re.sub(r'\sdata-etiquette="[^"]*"','',b)
            b=b.replace('display:block;margin:20px 0 8px','display:block')
            b=re.sub(r'\sdata-ancien="1"','',b)
            return b
        def netto(txt): return re.sub(r'<[a-zA-Z][^<>]*\sclass="[^"]*"[^<>]*>',netto_balise,txt)
        self.s=netto(avant)+aside+netto(apres)
        self.s=re.sub(r'\sstyle="outline:2px dashed[^"]*"','',self.s)
        return self
    def css_manquant(self, modele, cle):
        """ajoute les règles CSS du modèle dont le sélecteur manque à la page (celles de la page gardent leur valeur)."""
        if cle in self.s: return self
        mod=lire(modele)
        def cles(regles):
            out=set()
            for med,r in plat(regles):
                sel=r.split('{',1)[0].strip()
                out.add((med,sel))
            return out
        deja=cles(regles_css(self.s))
        par_media={}
        for med,r in plat(regles_css(mod)):
            sel=r.split('{',1)[0].strip()
            if (med,sel) in deja: continue
            if sel.startswith(':root') or sel.startswith(':where(:root') or sel.startswith('html'): continue
            par_media.setdefault(med,[]).append(r)
        out=''
        for med,rs in par_media.items():
            out+= (med+'{'+''.join(rs)+'}') if med else ''.join(rs)
        if out: self.css(out,cle)
        return self
    def css_haute(self):
        i=self.s.index('</head>')
        self.s=self.s[:i]+'<style>@media (max-width:640px){main.main{max-height:7000px;overflow:hidden}}</style>'+self.s[i:]
        return self
    def nav_on(self, libelle):
        """allume l'entrée de menu portant ce libellé, éteint l'ancienne."""
        m=re.search(r'<nav aria-label="Menu principal".*?</nav>',self.s,re.S); nav=m.group(0)
        nav2=re.sub(r'(<button class=")ni on(")',r'\1ni\2',nav)
        pat=re.compile(r'<button class="ni"([^>]*)>((?:(?!</button>).)*?<span class="nl">%s</span>)'%re.escape(libelle),re.S)
        assert pat.search(nav2), 'entrée de menu absente : '+libelle
        nav2=pat.sub(lambda mm:'<button class="ni on"'+mm.group(1)+'>'+mm.group(2),nav2,count=1)
        self.s=self.s[:m.start()]+nav2+self.s[m.end():]
        return self
    def main_remplacer(self, interne):
        m=re.search(r'(<main\b[^>]*>).*?(</main>)',self.s,re.S)
        self.s=self.s[:m.start()]+m.group(1)+interne+m.group(2)+self.s[m.end():]
        return self
    def inert_fond(self):
        self.s=self.s.replace('<header class="top">','<header class="top" inert="">',1)
        self.s=re.sub(r'<div class="shell"(?! inert)','<div class="shell" inert=""',self.s,count=1)
        return self
    def ov(self, html_ov):
        """pose un recouvrement .ov (palette) dans #app, après le .shell, fond inerte"""
        fin=self.s.rfind('</div></body>')
        self.s=self.s[:fin]+html_ov+self.s[fin:]
        return self.inert_fond()
    def corps_de(self):
        return main_de(self.s)

SVG_FERMER=o.SVG_FERMER
def li_nouveau(titre,phrase,regle): return o.li_nouveau(titre,phrase,regle)
def li_ajout(texte,regle): return o.li_ajout(texte,regle)

def titre_attr(t): return html.escape(t,quote=False)

def sidebar_items(s):
    """[(groupe, libelle)] des entrées d'un menu principal, sans les dossiers ni les pages de données."""
    nav=re.search(r'<nav aria-label="Menu principal".*?</nav>',s,re.S).group(0)
    nom=re.search(r'<button class="fi-ten"[^>]*>.*?<b>(.*?)</b>',nav,re.S)
    g=''; out=[]
    for m in re.finditer(r'<div class="ng">(.*?)</div>|<button class="(ni[^"]*)"[^>]*>(.*?)</button>',nav,re.S):
        if m.group(1) is not None: g=re.sub('<[^>]+>','',m.group(1)).strip(); continue
        b=m.group(3)
        if 'dsq' in b: continue
        l=re.search(r'<span class="nl">(.*?)</span>(?=<span class="p25-cpt"|</button>|$)',b+'</button>',re.S)
        t=re.sub(r'<[^>]+>','',re.sub(r'<svg.*?</svg>','',l.group(1) if l else b,flags=re.S)).strip()
        if 'Règles fiscales' in t: continue
        out.append((g,t))
    return (re.sub('<[^>]+>','',nom.group(1)) if nom else ''), out

def palette_ov(sous_defaut, items, max_n=12):
    lignes=[]
    for k,(g,t) in enumerate(items[:max_n]):
        sub=(g+' · '+sous_defaut) if g else sous_defaut
        lignes.append('<button class="pr%s" data-a="palrun"><b>%s</b><small>%s</small></button>'%(' on' if k==0 else '',html.escape(t,quote=False),html.escape(sub,quote=False)))
    return ('<div class="ov" data-a="mclose-bg"><div aria-label="Rechercher, aller à…" aria-modal="true" class="mod pal" role="dialog">'
            '<div class="mh"><h2>Rechercher, aller à…</h2><button aria-label="Fermer" class="ib" data-a="mclose">'+SVG_FERMER+'</button></div>'
            '<div class="mb"><input autocomplete="off" autofocus="" class="in big" data-i="pal" id="palq" placeholder="Un écran…" value=""/>'
            '<div class="palres" id="palres">'+''.join(lignes)+'</div></div></div></div>')

liens=[]
def lien(page,libelle,cible): liens.append({'page':page,'libelle':libelle,'cible':cible})

def sauver_liens(nom):
    json.dump(liens,open(W+'travail/W20b/liens_%s.json'%nom,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
def ecran(id_):
    for e in json.load(open(W+'lots/W20b.json'))['ecrans']:
        if e['id']==id_: return e
