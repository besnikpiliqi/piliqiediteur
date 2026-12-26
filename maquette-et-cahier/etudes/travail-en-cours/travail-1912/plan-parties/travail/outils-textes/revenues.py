import csv,re,os,json
R='/tmp/claude-0/s/776445562285/scratchpad/'; E=R+'maquette/maquette-et-cahier/en-cours/'
pres={r['chemin'] for r in csv.DictReader(open(R+'plan-parties/donnees/ecrans-presents.tsv',encoding='utf-8'),delimiter='\t')}
part={r['chemin']:r['partie'] for r in csv.DictReader(open(R+'plan-parties/donnees/ecrans-des-parties.tsv',encoding='utf-8'),delimiter='\t')}
vc=list(csv.DictReader(open(R+'etude-w20/travail/ecrans-vagues/vague-c-table.tsv',encoding='utf-8'),delimiter='\t'))
MOTS=re.compile(r'images-module-[0-9a-z]+(?:-exemples)?/[^\s;,|]+?\.html')
rev={}; garde=set(); corr={}
for r in vc:
    vs=MOTS.findall(r['page_vivante']+' ; '+(r['variantes_a_corriger'] or '')+' ; '+(r['variantes_figees'] or ''))
    m=re.search(r'Lien à porter vers : ([^\s]+?\.html)',r['quoi_faire'])
    if r['sorte']=='retirer':
        for v in vs:
            if v in pres: rev[v]=(r['page_vivante'],m[1] if m else '',r['lot'])
    elif r['sorte'] in('corriger','nouvelle'):
        # la version corrigée est la page vivante ; une variante figée ne doit pas être en vigueur
        for v in MOTS.findall(r['variantes_figees'] or ''):
            if v in pres and v!=r['page_vivante']: corr[v]=(r['page_vivante'],r['page_vivante'] in pres)
if __name__=='__main__':
    print(len(vc),'lignes ; retirées encore en vigueur :',len(rev),'; figées en vigueur d’une page corrigée :',len(corr))
    for v,(p,c,l) in sorted(rev.items()): print(l,part.get(v),v,'->',c.split('/')[-1], 'OK' if c in pres else 'cible absente')
    for v,x in sorted(corr.items())[:20]: print('corr',v,x)
    json.dump({v:c for v,(p,c,l) in rev.items()},open('/dev/shm/ed/revenues.json','w'),ensure_ascii=False,indent=1)
