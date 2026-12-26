"""Fait un dossier à publier : python3 -I planches.py <dossier>… → /dev/shm/d/<dossier>/ (index.html, ecrans.json, i/*.webp)."""
import collections,csv,hashlib,html,json,os,shutil,sys
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
R='/tmp/claude-0/s/776445562285/scratchpad/'; ICI=R+'dossiers-ecrans/'; SORT='/dev/shm/d/'; HMAX=9600
P=json.load(open(R+'plan-parties/donnees/parties.json',encoding='utf-8'))['parties']; NOMS=json.load(open(ICI+'noms.json',encoding='utf-8'))
ID=lambda c: hashlib.md5(c.encode()).hexdigest()[:12]
def fichier(c):
    for i in '012':
        f=f'/dev/shm/saisies{i}/{ID(c)}.png'
        if os.path.isfile(f): return f
D={'comptable':('Écrans du comptable','Comptable','#0369a1','#7dd3fc','Tout ce que voit et fait un comptable dans PILIQI, cabinet lié ou expert-comptable déclaré.'),
 'societe':('Écrans de la société','Société','#047857','#6ee7b7','Ce que voient le propriétaire et les administrateurs dans l’espace de leur société.'),
 'etablissement':('Écrans de l’établissement','Établissement','#4338ca','#a5b4fc','Ce que voient le responsable et l’équipe d’un établissement, et ce que reçoit un client : devis et lien de paiement.'),
 'editeur':('Écrans de l’éditeur','Éditeur','#111827','#d1d5db','Votre espace : sociétés, gestes à faire, abonnements, accès perdus et journaux.'),
 'connexion':('Connexion et parties communes','Connexion','#334155','#cbd5e1','Ce qui est le même pour tous : inscription, connexion, profil, menu du compte, recherche et cloche.'),
 'site-public':('Écrans du site public','Site public','#4f46e5','#a5b4fc','Le site que voit tout le monde avant de s’inscrire, avec ses pages légales.')}
def planche(a):
    nom,l=a; H=sum(h for _,_,_,h in l); c=Image.new('RGB',(1280,H),'#ffffff')
    for f,y,w,h in l: c.paste(Image.open(f).convert('RGB').crop((0,0,w,h)),(0,y))
    c.save(nom,quality=58,method=4); return os.path.getsize(nom)
def faire(d):
    titre,nom,coul,clair,phrase=D[d]; out=SORT+d+'/'; shutil.rmtree(out,ignore_errors=True); os.makedirs(out+'i')
    L=[x for x in csv.DictReader(open(R+'plan-parties/donnees/dossiers-ecrans.tsv',encoding='utf-8'),delimiter='\t') if x['dossier']==d]
    secs=list(dict.fromkeys(x['section'] for x in L)); g={}; rec=[]; travaux=[]
    for k,s in enumerate(secs):
        ls=[x for x in L if x['section']==s]; vus=set(); prem=[]; autres=[]
        for x in ls: (autres if x['code'] in vus else prem).append(x); vus.add(x['code'])
        j=0; pile=[]; y=0
        for x in prem+autres:
            f=fichier(x['chemin']); w,h=Image.open(f).size
            if pile and y+h>HMAX: travaux.append((f'{out}i/{k+1}-{j+1}.webp',pile)); j+=1; pile=[]; y=0
            pile.append((f,y,w,h)); x['pos']=(f'{k+1}-{j+1}',y,w,h); y+=h
        if pile: travaux.append((f'{out}i/{k+1}-{j+1}.webp',pile))
        for x in ls:
            f,y,w,h=x['pos']; r={'n':int(x['numero']),'s':k,'g':g.setdefault((s,x['code']),len(g)+1),'t':x['titre'],'f':f,'y':y,'w':w,'h':h}
            if x['phrase']: r['p']=x['phrase']
            rec.append(r)
    with ProcessPoolExecutor(4) as ex: poids=sum(ex.map(planche,travaux))
    v=Image.new('RGB',(480,240*len(secs)),'#fff')
    for k,s in enumerate(secs):
        x=next(x for x in L if x['section']==s); im=Image.open(fichier(x['chemin'])).convert('RGB'); h=im.width//2
        t=Image.new('RGB',(im.width,h),'#fff'); t.paste(im.crop((0,0,im.width,min(h,im.height))),(0,0)); v.paste(t.resize((480,240),Image.LANCZOS),(0,240*k))
    v.save(out+'i/themes.webp',quality=70,method=4)
    im=Image.open(fichier(L[0]['chemin'])).convert('RGB'); im.crop((0,0,im.width,min(im.height,760))).save(out+'i/haut.webp',quality=70,method=4)
    open(out+'ecrans.json','w',encoding='utf-8').write('[\n'+',\n'.join(json.dumps(r,ensure_ascii=False,separators=(',',':')) for r in rec)+'\n]\n')
    sj=[{'i':s.split('/')[-1],'t':NOMS.get(d+' '+s) or P[s]['titre']} for s in secs]; assert len({x['i'] for x in sj})==len(sj)
    p=open(ICI+'page.html',encoding='utf-8').read()
    for a,b in (('§TITRE§',titre),('§NOM§',nom),('§COULEUR§',coul),('§CLAIRE§',clair),('§PHRASE§',phrase),('§SECTIONS§',json.dumps(sj,ensure_ascii=False)),('§RECHERCHE§',f'{titre} de PILIQI, rangés par thème, chacun avec son numéro. On cherche un écran par un mot ou un numéro, on l’agrandit et on passe au suivant. Catalogue d’écrans, planche de maquettes.')): p=p.replace(a,b)
    assert '§' not in p; open(out+'index.html','w',encoding='utf-8').write(p)
    print(d,len(rec),'écrans',len(secs),'thèmes',len(os.listdir(out+'i')),'images',poids//1048576,'Mo')
for d in sys.argv[1:]: faire(d)
