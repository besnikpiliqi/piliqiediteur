"""Prépare l'envoi d'un dossier : python3 -I envoi.py <dossier>… → scratchpad/envoi-<dossier>/, les seuls fichiers changés.
Un fichier dont le contenu change prend un nouveau nom (numéro et empreinte) : le navigateur ne montre jamais une image gardée en mémoire.
Une image déjà en ligne garde son nom, même si sa place change.
PP/donnees/dossiers-en-ligne.json tient, pour chaque dossier, le nom et l'empreinte de chaque fichier en ligne ; --publie <dossier>… l'écrit après l'envoi."""
import hashlib,json,os,shutil,sys
R='/tmp/claude-0/s/776445562285/scratchpad/'; REG=R+'plan-parties/donnees/dossiers-en-ligne.json'; EN=json.load(open(REG,encoding='utf-8')) if os.path.isfile(REG) else {}
H=lambda b: hashlib.sha256(b).hexdigest()[:16]
def faire(d):
    S='/dev/shm/d/'+d+'/'; O=R+'envoi-'+d+'/'; shutil.rmtree(O,ignore_errors=True); os.makedirs(O); av=EN.get(d,{}); etat={}; ch=[]
    def met(cle,b,base,ext):
        h=H(b); a=next((x for x in av.values() if x[1]==h),None) if cle!='index' else av.get(cle); nom=a[0] if a and a[1]==h else f'{base}-{h[:6]}.{ext}' if cle!='index' else 'index.html'; etat[cle]=[nom,h]
        if not(a and a[1]==h): open(O+nom,'wb').write(b); ch.append(nom)
        return nom
    E=json.load(open(S+'ecrans.json',encoding='utf-8')); num={f:i+1 for i,f in enumerate(sorted({e['f'] for e in E},key=lambda f: tuple(map(int,f.split('-')))))}
    nom={f:met(f'p{i}',open(f'{S}i/{f}.webp','rb').read(),str(i),'webp')[:-5] for f,i in num.items()}
    h=met('haut',open(S+'i/haut.webp','rb').read(),'h','webp'); t=met('themes',open(S+'i/themes.webp','rb').read(),'t','webp')
    for e in E: e['f']=nom[e['f']]
    j=met('ecrans',('[\n'+',\n'.join(json.dumps(r,ensure_ascii=False,separators=(',',':')) for r in E)+'\n]\n').encode(),'ecrans','json')
    p=open(S+'index.html',encoding='utf-8').read(); p=p.replace('i/haut.webp',h).replace('url(i/themes.webp)',f'url({t})').replace("i.src='i/'+e.f","i.src=e.f").replace("fetch('ecrans.json')",f"fetch('{j}')"); assert "'i/" not in p and 'i/haut' not in p and j in p and t in p
    met('index',p.encode(),'','')
    oter=sorted({a[0] for a in av.values()}-{a[0] for a in etat.values()}); json.dump(etat,open(O+'.etat','w'))
    print(json.dumps(dict(dossier=d,files=[{'as':f,'path':O+f} for f in ch],remove=oter,ko=sum(os.path.getsize(O+f) for f in ch)//1024),ensure_ascii=False))
if sys.argv[1]=='--publie':
    for d in sys.argv[2:]: EN[d]=json.load(open(R+'envoi-'+d+'/.etat')); shutil.rmtree(R+'envoi-'+d)
    json.dump(EN,open(REG,'w',encoding='utf-8'),ensure_ascii=False,indent=0); print({d:len(v) for d,v in EN.items()})
else:
    for d in sys.argv[1:]: faire(d)
