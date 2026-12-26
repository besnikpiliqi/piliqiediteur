import json,os,re
W='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
lot=json.load(open(W+'lots/W29e.json',encoding='utf-8'))
titres={'PR1-postes-reconnus-bulle':'Postes reconnus · bulle « i »',
'PR1-postes-reconnus-vide':'Postes reconnus · aucun poste',
'PR1-postes-reconnus-proprietaire':'Postes reconnus · liste',
'PR4-retirer-ce-navigateur':'Retirer ce navigateur',
'PR4-retirer-deja-retire':'Retirer · poste déjà retiré',
'PR4-retirer':'Retirer un poste',
'PR5-lecture-seule-cede':'Lecture seule · établissement cédé',
'PR5-lecture-seule-suspendu':'Lecture seule · établissement suspendu'}
remises=['PR1-postes-reconnus-bulle','PR1-postes-reconnus-vide','PR4-retirer-ce-navigateur','PR4-retirer-deja-retire','PR4-retirer','PR5-lecture-seule-cede','PR5-lecture-seule-suspendu']
L=['# Lot W29e : postes reconnus vus par le propriétaire','',
"Le propriétaire vend d'office dans chaque établissement de sa société : sur les 19 pages de ses postes reconnus, « Caisse » est la première entrée du groupe « Ventes » du menu. En lecture seule, le menu garde ses entrées et la caisse refuse la vente. Chaque page reçoit une ligne « Changé » dans sa bande.",'',
"Les sept variantes des remises sans bande (images-remises-p1-p2) en reçoivent une. Leurs contrastes en sombre, déjà sous le seuil avant ce lot (pastille de la cloche, en-têtes du tableau, « Retirer »), sont corrigés dans leur style, comme sur leur copie d'images-module-1d, et leurs trois fenêtres « Retirer » se posent sous la bande, qu'elles ne recouvrent pas. Sur les trois fenêtres « Retirer » d'images-module-1d, le décalage de la fenêtre suit la nouvelle hauteur de la bande.",'',
'| Id | Dossier | Page | Titre | Compte | Sorte | Ce qui se montre | Règles |','|---|---|---|---|---|---|---|---|']
for e in lot['pages_a_corriger']:
    dossier,fichier=os.path.split(e['chemin']); page=fichier[:-5]
    base=re.sub(r'^images-remises-p1-p2-','',page)
    ro=base.startswith('PR5')
    montre="« Caisse » en tête de « Ventes »"+(" ; établissement en lecture seule, rien d'autre ne change" if ro else ' ; le reste de la page ne change pas')
    if dossier=='images-remises-p1-p2' and base in remises:
        montre="« Caisse » en tête de « Ventes » ; bande ajoutée ; contrastes en sombre corrigés"+(' ; fenêtre posée sous la bande' if base.startswith('PR4') else '')+(" ; établissement en lecture seule" if ro else '')
    if dossier=='images-module-1d' and base.startswith('PR4'):
        montre="« Caisse » en tête de « Ventes » ; fenêtre reposée sous la bande"
    titre='Postes reconnus · quatre postes' if base=='PR1-postes-reconnus-bulle' and dossier!='images-module-2c' else titres[base]
    regles='comptes-et-equipe.md l. 33 ; caisse-et-clotures.md l. 18'+(' ; societe-et-etablissements.md l. 18 ; comptes-et-equipe.md l. 36' if ro else '')
    L.append('| %s | %s | %s | %s | %s | %s | %s | %s |'%(e['id'],dossier,page,titre,e['who'],e['sorte'],montre,regles))
open(EC+'images-module-1d/LISEZMOI-ECH-W29e.md','w',encoding='utf-8').write('\n'.join(L)+'\n')
C=[]
for e in lot['pages_a_corriger']:
    p='maquette-et-cahier/en-cours/'+e['chemin']
    C.append(p)
    for v in ['clair-1280','clair-390','sombre-1280','sombre-390']:
        C.append(p[:-5]+'-'+v+'.webp')
C.append('maquette-et-cahier/en-cours/images-module-1d/LISEZMOI-ECH-W29e.md')
open(W+'travail/W29-proprietaire-vend/W29e-a-commiter.txt','w',encoding='utf-8').write('\n'.join(C)+'\n')
R='/tmp/claude-0/s/776445562285/scratchpad/maquette/'
absent=[c for c in C if not os.path.isfile(R+c)]
vieux=[]
for e in lot['pages_a_corriger']:
    f=EC+e['chemin']
    for v in ['clair-1280','clair-390','sombre-1280','sombre-390']:
        if os.path.getmtime(f[:-5]+'-'+v+'.webp')<os.path.getmtime(f): vieux.append(e['id']+' '+v)
print('lignes',len(C),'absents',absent,'vieux',vieux)
import subprocess
st=subprocess.run(['git','-C',R,'status','--porcelain','-uall'],capture_output=True,text=True).stdout.splitlines()
chang={l[3:] for l in st}
print('a commiter non modifies', [c for c in C if c not in chang])
