"""Accorde aux règles les phrases des écrans (AL/ecarts-ecrans.md). python3 -I textes_regles.py [--ecrit]. Se relance sans effet de plus."""
import re,sys,glob,os,csv,collections,json
S='/tmp/claude-0/s/776445562285/scratchpad/'; EC=S+'maquette/maquette-et-cahier/en-cours/'; ECRIT='--ecrit' in sys.argv
A=r'(?:’|\')'
T=[ # nom, expression, remplacement
('acompte (PAI42)',r'<span class="hp">Un acompte reçu avant la facture ne s’enregistre pas encore dans PILIQI\.</span>',''),
('ticket',r'(</svg>)\s*Retour d’un ticket(</button>)',r'\1Retrouver un ticket\2'),
('T9 (CEQ104)',r'en envoie un nouveau, valable 24 heures : le précédent',r'en envoie un nouveau, valable jusqu’à la même heure : le précédent'),
('FEC (CPT76)',r'Une nouvelle production du même exercice donne le même fichier, de même empreinte\.',r'« Télécharger » rend toujours le fichier déjà produit, à l’identique.'),
('CA3 (DTV27)',r'Votre société déclare sans cabinet lié : PILIQI ne prépare pas la CA3, vous la notez après l’avoir déposée\.',r'Votre société déclare sans comptable : PILIQI prépare les lignes de la CA3, vous la déposez, puis vous la notez.'),
('stock lu (ISC23)',r'Votre (cabinet|expert-comptable) ne voit que les pièces comptables de vos établissements : jamais vos clients, vos fournisseurs ni vos produits, ni la vente',r'Votre \1 ne voit que les pièces comptables de vos établissements et leur stock (quantités et valeur) : jamais vos fiches de clients, de fournisseurs ni de produits, ni la vente'),
('livre (LDP22)',r'Le cabinet contrôle le livre et demande les corrections ; il n’y écrit jamais : il n’a pas vu le vendeur ni sa pièce\.',r'Votre comptable ne lit jamais le livre : il voit seulement l’achat qui en naît, avec son bon signé.'),
('livre, avec balises',r'<b>Le cabinet</b> contrôle le livre et demande les corrections ; il n’y écrit jamais : il n’a pas vu le vendeur ni sa pièce\.',r'<b>Votre comptable</b> ne lit jamais le livre : il voit seulement l’achat qui en naît, avec son bon signé.'),
('tenue (CPT18, CCB24)',r'L’exercice en cours à l’arrivée de la société ne se tient pas dans PILIQI : il reste celui de votre expert-comptable ou de votre cabinet\.',r'Un premier exercice tenu dans PILIQI s’ouvre par un bilan d’ouverture, égal au bilan de clôture précédent.'),
('archiver un fournisseur (CAT85)',r'<button class="fi-btn warning" data-a="foarch" data-id="[^"]*" type="button">Archiver</button>',''),
]
ETAB={'archiver un fournisseur (CAT85)'}
F=[f for f in glob.glob(EC+'**/*.html',recursive=True) if not os.path.basename(f).startswith('depart-') and not os.path.relpath(f,EC).startswith(('maquette/','essai-'))]
C=collections.Counter(); touche=set()
from concurrent.futures import ThreadPoolExecutor
def un(f):
    s=o=open(f,encoding='utf-8',errors='surrogateescape').read(); n=[]
    for k,a,b in T:
        if k in ETAB and '>Établissement<' not in s[:s.find('<main')+1 or None]: continue
        s,c=re.subn(a,b,s)
        if c: n.append((k,c))
    return f,(s if s!=o else None),n
with ThreadPoolExecutor(6) as x:
    for f,s,n in x.map(un,F):
        for k,c in n: C[k]+=1
        if s is not None:
            touche.add(os.path.relpath(f,EC))
            if ECRIT: open(f,'w',encoding='utf-8',errors='surrogateescape').write(s)
print(len(F),'pages lues ;',len(touche),'touchées'); [print(v,k) for k,v in C.items()]
if touche: json.dump(sorted(touche),open(S+'v27/touchees%s.json'%('' if ECRIT else '-essai'),'w'),ensure_ascii=False,indent=0)
