import json,re,os
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
d=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/lots/W20m.json'))['ecrans']
T={'E054':('Comptes · vu par J. Masson','menu'),'E151':('Comptes · créer un administrateur','fenêtre'),'E215':('Comptes · vu par C. Lemoine','menu'),
'E331':('Comptes · vu par N. Lebrun','menu'),'E332':('Livre de police · clore le livre','fenêtre'),'E333':('Comptes · vu par J. Morel','menu'),
'E334':('Données personnelles · J. Morel','menu'),'E335':('Comptes · vu par N. Bernard','menu'),'E336':('Données personnelles · N. Bernard','menu'),
'E337':('Données personnelles · noter une demande','fenêtre'),'E338':('Après votre départ · société effacée','après'),
'E031':('Profil · appareil de confiance retiré','après'),'E047':('Conditions générales · aperçu du PDF','aperçu'),'E105':('Profil · un appareil déconnecté','après'),
'E145':('Conditions générales · version acceptée (PDF)','aperçu'),'E182':('Double authentification · code de secours','fenêtre'),
'E183':('Conditions générales · aperçu d’une version','aperçu'),'E412':('Double authentification · code confirmé','après'),
'E413':('Profil · télécharger mes données (expert-comptable)','fenêtre'),'E414':('Profil · ajouter un véhicule','fenêtre')}
APRES={'E151':('Comptes · administrateur créé'),'E337':('Données personnelles · demande notée'),'E413':('Profil · données prêtes (expert-comptable)'),'E414':('Profil · véhicule ajouté')}
rows=[]
def ligne(e,page,titre,sorte):
    s=open(EC+e['dossier']+'/'+page+'.html',encoding='utf-8').read()
    m=re.search(r'<b class="marque marque--nouveau">Nouvel écran</b> · (.*?)</li>',s,re.S)
    t=re.sub(r'<[^>]+>','',m.group(1))
    mm=re.match(r'(.*?) : (.*) \(([^()]*(?:\([^()]*\))?[^()]*)\)\.?$',t,re.S)
    quoi=mm.group(2); regle=mm.group(3)
    if regle.startswith('(') : pass
    compte=e['depart']['compte'] or 'page publique, sans compte'
    return '| %s | %s | %s | %s | %s | %s | %s | %s |'%(e['id'],e['dossier'],page,titre,compte,sorte,(mm.group(1)+' : '+quoi).replace('|','/'),regle)
for e in d:
    t,so=T[e['id']]
    rows.append(ligne(e,e['page_nouvelle'],t,so))
    if os.path.exists(EC+e['dossier']+'/'+e['page_nouvelle']+'-apres.html'):
        rows.append(ligne(e,e['page_nouvelle']+'-apres',APRES[e['id']],'après'))
txt=('# Lot W20m · Écrans manquants des parties 21 et 2b (comptes, données personnelles, profil, conditions générales)\n\n'
'Pages nouvelles dessinées pour que chaque bouton mène à un écran : pages « Comptes » et « Données personnelles » vues par d’autres comptes, fenêtre « Créer un administrateur », clôture du livre de police, état après le départ, et, dans le profil, appareil retiré ou déconnecté, code de secours, résultat du code confirmé, téléchargement des données, ajout d’un véhicule et aperçus PDF des conditions générales. Chaque page recopie sa page de départ ; seul ce que la règle demande change.\n\n'
'| Id | Dossier | Page | Titre | Compte | Sorte | Ce qui se montre | Règles |\n|---|---|---|---|---|---|---|---|\n'+'\n'.join(rows)+'\n')
open(EC+'images-module-1d/LISEZMOI-ECH-W20m.md','w',encoding='utf-8').write(txt)
print(len(rows)); print(txt[-1500:])
