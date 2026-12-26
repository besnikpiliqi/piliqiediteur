import sys,re,json,shutil,os
sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W21")
from h import *
W='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
AVANT=W+'travail/W22/avant/'
def sauve(p):
    n=p.split('/')[-1]
    if not os.path.exists(AVANT+n):
        shutil.copy(EC+p+'.html',AVANT+n+'.html' if not n.endswith('.html') else AVANT+n)
LIENS=W+'lots/W22-liens.json'
LIENS_ETATS=W+'lots/W22-liens-etats.json'
def liens(items,fichier=None):
    f=fichier or LIENS
    try: d=json.load(open(f,encoding='utf-8'))
    except Exception: d=[]
    for it in items:
        if it not in d: d.append(it)
    json.dump(d,open(f,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
TABS=[('Plan standard','16:N16.7-plan-standard-du-cabinet'),
 ('Modèle de la plaquette','16:N16.7-modele-de-la-plaquette'),
 ('Modèles d’écritures','16:N16.7-modeles-d-ecritures'),
 ('Règles d’affectation','16:N16.7-regles-d-affectation'),
 ('Cycles de révision','16:N16.7-cycles-de-revision'),
 ('Lettres de mission','16:N16.7-modeles-de-lettres-de-mission')]
def onglets6(actif):
    b=''.join('<button type="button" class="filtre%s">%s</button>'%(' filtre--actif' if t==actif else '',t) for t,_ in TABS)
    return '<div class="bloc-onglets13"><div class="filtres">'+b+'</div></div>'
def liens_onglets(page,actif,fichier=None):
    liens([{"page":page,"libelle":t,"cible":(c if t!=actif else "affichage")} for t,c in TABS],fichier)
def hr(a,b): return a
def remplace_onglets(s,actif):
    pat=re.compile(r'<div class="bloc-onglets13"><div class="filtres">.*?</div></div>',re.S)
    assert len(pat.findall(s))==1
    return pat.sub(lambda m:onglets6(actif),s)
def ajoute_onglets_apres_entete(s,actif):
    k='</header>'
    a=s.index('<main class="main" id="main">')
    i=s.index(k,a)+len(k)
    return s[:i]+onglets6(actif)+s[i:]
