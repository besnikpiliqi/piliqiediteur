import json,re,collections
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties/'
E=json.load(open(P+'donnees/parties/etablissement/factures.ecrans.json',encoding='utf-8'))
X=json.load(open(P+'travail/factures/extraits.json',encoding='utf-8'))
AUTRES={'E12.6-caisse-detaxe':'etablissement/caisse','E12.6-facture-achat-lot':'etablissement/factures-d-achat','E12.6-fiche-objet-renove':'etablissement/produits','E12.6-a-faire-depots':'commun/a-faire','N23.3-page-publique':'etablissement/lien-de-paiement','N23.3-notice':'etablissement/lien-de-paiement','N23.3-page-du-prestataire':'etablissement/lien-de-paiement','N7.3-modele-envoi-d-un-devis':'etablissement/devis'}
def autre(page):
    b=page.split('/')[-1]
    for k,v in AUTRES.items():
        if b.startswith(k) or ('-'+k) in b: return v
    return ''
def n(s):
    s=s.lower().replace('<montant>','<m>')
    s=re.sub(r'(tk|fac|av|dv|rp|bl|ach)-[a-z]+-\d{4}-\d+','<n°>',s)
    s=re.sub(r'\d[\d  ,.]*\s?€','<m>',s)
    s=re.sub(r'\d+','',s)
    s=re.sub(r'\s+',' ',s).strip()
    for t in ('ventes','à émettre','à encaisser','en retard'):
        if s.startswith(t): s=t
    if len(s)>40: s=s[:40]
    return s
inv=collections.OrderedDict()
for ec in E['ecrans']:
    c=ec['code']; L=[]
    seen=set()
    for b in ec['boutons']:
        L.append(dict(lib=b['libelle'],zone=b['zone'].replace('fenetre','fenêtre'),sorte=b['sorte'],cible=b.get('cible',''),pc=b.get('partie_cible',''),page=b.get('premiere_page',''),src='json',autre=autre(b.get('premiere_page',''))))
        seen.add(n(b['libelle']))
    for lib,zone,pages in X[c]:
        k=n(lib)
        if k in seen or (lib.startswith('i [') and 'i' in seen): continue
        # numéros de page de la liste : même geste que « Suivant »
        L.append(dict(lib=lib,zone=zone,sorte='',cible='',pc='',page=pages[0],src='ajout',autre=autre(pages[0])))
        seen.add(k)
    inv[c]=L
json.dump(inv,open(P+'travail/factures/inventaire.json','w'),ensure_ascii=False,indent=0)
tot=sum(len(v) for v in inv.values()); js=sum(1 for v in inv.values() for b in v if b['src']=='json'); aj=tot-js
au=sum(1 for v in inv.values() for b in v if b['autre'])
print('total',tot,'json',js,'ajouts',aj,'autres parties',au)
for c,v in inv.items():
    for b in v:
        if b['src']=='ajout': print(c,'|',b['lib'],'|',b['zone'],'|',b['page'].split('/')[-1])
