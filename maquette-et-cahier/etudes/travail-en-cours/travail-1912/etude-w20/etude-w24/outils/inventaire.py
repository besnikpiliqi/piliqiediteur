import json,os,re,filecmp,sys
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours'
W='/tmp/claude-0/s/776445562285/scratchpad/etude-w20'
g=json.load(open(W+'/travail/audit-modeles/groupes.json'))
ecart=['accueil-c-209','equipe-droits-219','telecharger-214','a-traiter-216','journal-dossiers-221','dos-synthese','dos-fiche','dos-charges','dos-tva','dos-mission','dos-conseil','dos-paie','dos-juridique','menu-cabinet']
out={}
for k in ecart:
    rows=[]
    for e in g[k]:
        part,name=e.split('__',1)
        if part=='1d':
            p=f'images-module-1d/{name}.html'
        else:
            p=f'images-module-{part}/{name}.html'
        ex=os.path.exists(os.path.join(EC,p))
        cop=f'images-module-1d/images-module-{part}-{name}.html'
        cex=os.path.exists(os.path.join(EC,cop))
        same=None
        if ex and cex: same=filecmp.cmp(os.path.join(EC,p),os.path.join(EC,cop),shallow=False)
        corr=False
        if ex:
            s=open(os.path.join(EC,p),encoding='utf-8').read()
            corr='Corrigé le 20/12/2026</b> · même écran' in s or 'disposition de l’écran d’origine' in s or 'Corrigé le 21/12/2026' in s
            t=re.search(r'<title>(.*?)</title>',s).group(1)
        else: t=''
        rows.append(dict(page=p,existe=ex,copie1d=cop if cex else None,copie_identique=same,deja_refaite=corr,titre=t))
    out[k]=rows
json.dump(out,open(sys.argv[1],'w'),ensure_ascii=False,indent=1)
for k,v in out.items():
    print('##',k,len(v))
    for r in v: print('  ',r['page'],'| existe' if r['existe'] else '| ABSENTE','| 1d:'+('=' if r['copie_identique'] else ('≠' if r['copie1d'] else '-')),'| refaite' if r['deja_refaite'] else '','|',r['titre'])
