import sys,json,os
sys.path.insert(0,'.')
from lib import *
import lib
pages=open('pages.txt').read().split('\n')
rows=[lib._ZP[p] for p in pages]
assert len(rows)==38
ids=[e['id'] for e in ECR]
rows.sort(key=lambda r:(ids.index(r[0]),r[2]))
intro=('# Lot ECH-W20g : écrans dessinés\n\n'
 'Vingt-neuf écrans nouveaux de la partie 13 (espace du cabinet d’expertise comptable), trente-huit pages avec les neuf pages d’après, chacun copié d’une page de départ qu’il laisse intacte. '
 'Les écrans de Paul R., Sarah V., Inès B. et L. Garnier sont dessinés pour les rôles que leur donnent les règles (chef de mission, assistante et gestionnaire de paie, collaboratrice comptable, aucun rôle) ; '
 'la désignation d’un autre cabinet (E282) montre une demande envoyée, que la règle fait attendre l’acceptation du cabinet, et non un lien déjà changé ; '
 'les chiffres de l’accueil d’Inès B., de la banque après validation et de l’« À faire » après la date de fin de relation sont déduits des écrans de départ. '
 'Les boutons nouveaux et leur cible sont dans `W20g-liens.json`.\n\n'
 '| Id | Dossier | Page | Titre | Compte | Sorte | Ce qui se montre | Règles |\n|---|---|---|---|---|---|---|---|\n')
corps=''.join('| %s |\n'%' | '.join(str(x).replace('|','/') for x in r) for r in rows)
open(EC+'images-module-1d/LISEZMOI-ECH-W20g.md','w',encoding='utf-8').write(intro+corps)
sauver_liens()
L=json.load(open(W+'lots/W20g-liens.json'))
print(len(rows),'lignes',len(L),'liens')
cibles={l['cible'] for l in L}
for p in pages:
    if p.endswith('-apres') and '13:'+p not in cibles: print('APRES SANS LIEN',p)
