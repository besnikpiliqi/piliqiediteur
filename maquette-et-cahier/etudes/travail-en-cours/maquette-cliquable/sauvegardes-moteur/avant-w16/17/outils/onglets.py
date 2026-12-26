import json,sys,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
from commun import norm,meme_compte,famille_du_compte
inv=json.load(open('../inventaire.json'))
TABS={'dossiers','synthèse','fiche','pièces','ventes et achats','charges','banque','écritures','comptes','tva','contrôles','conseil et is','mission','échanges','déclaration 2035','recettes et dépenses','juridique'}
info={}
for p in inv['pages']:
    ma=p['menu_actif'][0] if p['menu_actif'] else ''
    if not (ma[:1].isdigit()): continue
    act=None
    for e in p['elements']:
        if e['zone']=='contenu' and norm(e['libelle']).lower() in TABS and e['decision'].get('action')=='affichage' and 'courant' in e['decision'].get('motif',''):
            act=norm(e['libelle']).lower()
    info[p['page']]=dict(compte=p['compte'],dossier=ma,tab=act,fen=p['a_fenetre'],titre=p['titre'])
if __name__=='__main__':
    import collections
    byk=collections.defaultdict(list)
    for n,v in info.items():
        byk[(v['compte'][:12],v['dossier'][:20],v['tab'])].append(n+('*' if v['fen'] else ''))
    for k,v in sorted(byk.items()): print(k,len(v),v[:3])
