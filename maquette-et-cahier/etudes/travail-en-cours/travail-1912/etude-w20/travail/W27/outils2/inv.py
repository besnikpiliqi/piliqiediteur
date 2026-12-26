import json, re, csv, collections, sys
B='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W27/'
T=json.load(open(B+'outils/textes.json'))
inv=[]
for row in csv.DictReader(open('/tmp/claude-0/s/776445562285/scratchpad/plan-parties/donnees/ecrans-par-partie.tsv',encoding='utf-8'),delimiter='\t'):
    if row['partie']=='retirée': continue
    p=row['chemin'].replace('en-cours/','',1)
    inv.append((p,row['partie'],row['titre'],row['code']))
MARQ={
 'menu_caisse': r'\nCaisse\n',
 'ma_caisse': r'\nMa caisse\n',
 'les_caisses': r'\nLes caisses\n',
 'reglages_caisse': r'\nRéglages de la caisse\n',
 'ventes_attente': r'Ventes? en attente|Mettre en attente',
 'tables': r'\nTables\n|Imprimer l.addition',
 'ouvrir_fermer': r'Ouvrir ma caisse|Fermer ma caisse',
 'ticket_tk': r'TK-[A-Z0-9]{2,5}-20\d\d-\d+',
 'ticket_z': r'\bZ-[A-Z0-9]{2,5}-20\d\d-\d+',
 'clotures_menu': r'\nClôtures de caisse\n',
 'caisse_secu_menu': r'\nCaisse sécurisée\n',
 'je_vends': r'Je vends moi-même ici',
 'especes': r'[Ee]spèces',
}
RE_ET=re.compile(r'\n([A-ZÀ-Ü][A-ZÀ-Ü0-9\.\'’ ,\-]{2,40}) · ([A-Z0-9]{2,5})\n')
res={}
for p,partie,titre,code in inv:
    t=T.get(p)
    if t is None:
        res[p]={'partie':partie,'titre':titre,'absent':True}; continue
    m=RE_ET.search(t)
    et=(m.group(1).strip()+' · '+m.group(2)) if m else None
    res[p]={'partie':partie,'titre':titre,'code':code,'etab':et,'m':[k for k,r in MARQ.items() if re.search(r,t)]}
json.dump(res,open(B+'outils2/inv.json','w'),ensure_ascii=False,indent=0)
print('pages',len(res),'absentes',sum(1 for v in res.values() if v.get('absent')))
c=collections.defaultdict(collections.Counter)
for p,v in res.items():
    if v.get('absent'): continue
    e=v['etab'] or '(sans en-tête)'
    c[e]['pages']+=1
    for k in v['m']: c[e][k]+=1
cles=['pages']+list(MARQ)
print('\t'.join(['etab']+cles))
for e,cc in sorted(c.items(),key=lambda x:-x[1]['pages']):
    print('\t'.join([e]+[str(cc[k]) for k in cles]))
