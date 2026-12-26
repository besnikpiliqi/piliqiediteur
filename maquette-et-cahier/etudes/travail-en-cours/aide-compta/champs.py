"""Champs exacts des écrans de comptabilité de la société, sans filtres, codes ni recherche : python3 -I champs.py [partie…] -> champs.json"""
import re,html,json,sys,os,collections
from html.parser import HTMLParser
R='/tmp/claude-0/s/776445562285/scratchpad/'; EC=R+'maquette/maquette-et-cahier/en-cours/'
P='tenue-de-l-exercice ecritures banque lettrage grand-livre-et-balance immobilisations cloture-de-l-exercice controles tva declaration-ca3 credit-de-tva-et-prorata guichet-unique-oss charges remunerations associes-et-dividendes recettes livres-du-micro-entrepreneur achats-et-depenses impots-et-taxes fichier-des-ecritures parametres-fiscaux tresorerie ventes fournisseurs'.split()
VIDE='br hr img input meta link source path use circle rect line'.split()
class X(HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=True); s.pile=[]; s.lab={}; s.champs=[]; s.cour=None; s.txt=[]; s.main=0; s.titre=''; s.modal=[]
    def handle_starttag(s,t,a):
        a=dict(a); s.pile.append((t,a)) if t not in VIDE else None
        if t in('input','select','textarea') and a.get('type') not in('hidden','search','submit','button'):
            lab=next((p for p in reversed(s.pile) if p[0]=='label'),None)
            s.champs.append({'t':t if t!='input' else a.get('type','text'),'id':a.get('id'),'aria':a.get('aria-label'),'ph':a.get('placeholder'),'name':a.get('name'),'dansl':id(lab[1]) if lab else None,'ro':'readonly' in a or 'disabled' in a,'v':a.get('value')})
        if t=='label': a['_t']=[]; a['_k']=id(a)
    def handle_endtag(s,t):
        for i in range(len(s.pile)-1,-1,-1):
            if s.pile[i][0]==t:
                if t=='label': a=s.pile[i][1]; s.lab[a.get('for') or '#'+str(id(a))]=re.sub(r'\s+',' ',''.join(a['_t'])).strip(); s.garde=getattr(s,'garde',[])+[a]
                del s.pile[i:]; break
    def handle_data(s,d):
        if any(p[0] in('style','script','svg','option','select','textarea','button') for p in s.pile): return
        for p in s.pile:
            if p[0]=='label': p[1]['_t'].append(d)
def page(p):
    h=open(EC+p,encoding='utf-8',errors='replace').read(); h=re.sub(r'<style[\s\S]*?</style>|<script[\s\S]*?</script>','',h); h=re.sub(r'data:[a-z/+.-]+;base64,[A-Za-z0-9+/=]+','',h)
    i=h.find('<main'); j=h.find('<nav'); 
    if j>=0: h=h[:j]+h[h.find('</nav>',j):]
    x=X(); x.feed(h); o=[]
    for c in x.champs:
        l=x.lab.get(c['id']) if c['id'] else None
        if not l and c['dansl']: l=x.lab.get('#'+str(c['dansl'])) or next((re.sub(r'\s+',' ',''.join(a['_t'])).strip() for a in getattr(x,'garde',[]) if id(a)==c['dansl']),None)
        l=l or c['aria'] or c['ph'] or '?'
        o.append((c['t'],l,c['ph'] or ''))
    return o
JETE=re.compile(r"^(Rechercher|Par page|Vue|Code de votre application|Tout (cocher|sélectionner)|Sélectionner|Afficher|Trier|Statut|Mot de passe|Ligne \d|Page)|application d.authentification|^Période$|^Mois$|^\?$",re.I)
if __name__=='__main__':
    out=collections.OrderedDict(); T=[]
    for l in open(R+'plan-parties/donnees/dossiers-ecrans.tsv',encoding='utf-8'):
        c=l.rstrip('\n').split('\t')
        if len(c)>=8 and c[0]=='societe': T.append(c)
    vu=set()
    for c in T:
        if c[7] in vu or not os.path.exists(EC+c[7]): continue
        vu.add(c[7]); f=out.setdefault(c[2],collections.OrderedDict())
        for t,l,ph in page(c[7]):
            if JETE.search(l): continue
            k=re.sub(r'\s+',' ',l)[:220]; v=f.setdefault(k,{'type':t,'ecrans':[]})
            if c[1] not in v['ecrans']: v['ecrans'].append(c[1])
    for s,f in out.items():
        print('##',s,len(f))
        for k,v in f.items(): print('  ',v['type'],'|',k[:170],'|',','.join(v['ecrans'][:6]),len(v['ecrans']))
    json.dump(out,open(R+'aide-compta/champs.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
