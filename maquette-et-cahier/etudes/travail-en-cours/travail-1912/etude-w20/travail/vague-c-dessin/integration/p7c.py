"""Version 24 : liens simples de la partie 24 (pièce d'une charge, carte de l'établissement d'Atelier Lemoine)."""
import sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-c-dessin/integration')
from commun_v24 import *
inv,dec=decisions.charger('24'); P={p['page']:p for p in inv['pages']}; neuves=[]
def pose(pg,i,d):
    d.update(page=pg,index=i,libelle=P[pg]['elements'][i]['libelle'],w20='vagueC',w16='nouveau'); neuves.append(d)
for i in range(140,146):
    assert commun.norm(P['C20-charges-apres-retrait']['elements'][i]['libelle']).startswith('Voir la pièce')
    pose('C20-charges-apres-retrait',i,{'decision':'hors','cible_hors':'10:N10.1-fenetre-piece-charge-apercu-piece-detail-charge','raison':'Vague C : la fenêtre « La pièce » d’une charge'})
pose('C10-devis-sans-devis-en-ligne',4,{'decision':'page','cible':'C11b-etablissement-au-forfait-seul','raison':'Vague C : la carte de l’établissement ouvre son tableau de bord'})
pose('C11b-etablissement-au-forfait-seul',4,{'decision':'affichage','raison':'Vague C : la page est ce tableau de bord'})
cles={(x['page'],x['index']) for x in neuves}
dec['elements']=[x for x in dec['elements'] if (x['page'],x['index']) not in cles]+neuves
print(decisions.fusionner(inv,dec)[1][:5])
ecrire(MOT+'parties/24/decisions.json',dec)
w=lire(MOT+'parties/24/w20.json'); w['entrees']=[x for x in w['entrees'] if (x['page'],x['index']) not in cles]+neuves
ecrire(MOT+'parties/24/w20.json',w)
