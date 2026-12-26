import sys, re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-c-dessin/integration')
from commun_v24 import *
N=pages_nouveau(); R_=lire(MOT+'_reliure.json')['liens']
for nn,pg,libs in [('25','N25.7-a-traiter-commissions','Marquer traitée'),('24','C11b-etablissement-au-forfait-seul','Ouvrir la caisse|Voir le stock bas|Voir les commandes|Reprendre.*|.*Lemoine.*|.*Atelier.*'),
 ('24','C12-autorisations-hors-abonnement','Retirer de l.*'),('24','C20-charges-apres-retrait','Voir la pièce'),('24','C10-devis-sans-devis-en-ligne','.*Montreuil.*|.*Vinci.*|.*Atelier.*'),
 ('23','N23.1-compte-branche-cayenne','.*Cayenne.*'),('23','N23.1-compte-branche-sans-commission','.*Cayenne.*|.*Montreuil.*|.*Lyon.*')]:
    inv,dec=decisions.charger(nn); fin=decisions.fusionner(inv,dec)[0]; P={p['page']:p for p in inv['pages']}
    if pg not in P: print('PARTIE',pg); continue
    for e in P[pg]['elements']:
        if re.fullmatch(libs,commun.norm(e['libelle'])) or e['zone']=='menu' and re.fullmatch(libs.replace('|','|'),commun.norm(e['libelle'])):
            x=fin[pg][e['i']]; r=R_.get(nn,{}).get(pg,{}).get(str(e['i']))
            print(nn,pg,e['i'],e['zone'],commun.norm(e['libelle'])[:40],x['action'],x.get('cible') or x.get('cible_hors') or x.get('ecran') or '', 'reliure=%s'%str(r)[:80])
    print('   compte',P[pg]['compte'][:60])
