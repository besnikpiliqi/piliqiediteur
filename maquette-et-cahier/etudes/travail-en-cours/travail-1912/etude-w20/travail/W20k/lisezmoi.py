import sys,json,re; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20k')
from lib import *
d=json.load(open(CF,encoding='utf-8'))
ordre=[e['id'] for e in json.load(open(W+'lots/W20k.json'))['ecrans']]
d.sort(key=lambda x:(ordre.index(x[0]),x[2]))
rows=[]
for id_,dos,page,t,cpt,sorte,ce,reg in d:
    if not reg:
        s=lire(dos+'/'+page+'.html'); a=re.search(r'<aside class="annotation".*?</aside>',s,re.S).group(0)
        li=re.findall(r'<li>(.*?)</li>',a,re.S)[0]; li=re.sub(r'<[^>]+>','',li)
        reg=re.findall(r'\(([^()]*\.md l\.[^()]*)\)\.$',li)[-1]
    cpt_aff=cpt.replace(' · ',' · ')
    rows.append('| %s | %s | %s | %s | %s | %s | %s | %s |'%(id_,dos,page,t,cpt_aff,sorte,ce,reg))
txt='''# Lot W20k : écrans manquants des parties 5 et 6 (22 écrans)

Écrans que des boutons de la maquette cliquable ouvraient sans qu’aucune page les dessine : les fichiers PDF téléchargés (clôture du mois, ticket Z, attestation, volet 2 signé, reçu de paiement, archive signée, état du stock), la liste des modèles répétés, la page d’aide « Enregistrer un paiement reçu », les sept entrées du menu de Montreuil · Croix-de-Chavaux vues par S. Haddad, propriétaire, le tableau de bord de Lyon 3e · Guillotière vu par Y. Bernard, et quatre écrans des achats et du catalogue (reprise d’une commande, liste des commandes, « Noter le paiement », « Rattacher à un modèle »). Chaque page est recopiée de sa page de départ, sans marque de travail à l’écran ; ce qui s’ajoute se dit dans la bande, avec sa règle. Une page « après » montre l’état qui suit un geste. Les liens des boutons nouveaux sont dans `etude-w20/lots/W20k-liens.json`.

| Id | Dossier | Page | Titre | Compte | Sorte | Ce qui se montre | Règles |
|---|---|---|---|---|---|---|---|
'''+'\n'.join(rows)+'\n'
open(EC+'images-module-1d/LISEZMOI-ECH-W20k.md','w',encoding='utf-8').write(txt)
print(len(rows),'lignes')
