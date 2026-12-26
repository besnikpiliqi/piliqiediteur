import json,os
R='/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/'
S=R+'sauvegardes-moteur/vague-a/apres-reindex/'
for nn,cles in {'14':[('R14.2-apercu-piece-charge',197),('R14.2-apercu-piece-charge',203)],'16':[('N16.7-plan-standard-du-cabinet',29),('N16.7-plan-standard-du-cabinet',30)],
                '06':[('N6.15-ecran-ly-lyon-3e-guillotiere-lebrun-mobile-lyn-m',4)],'26':[('N26.1-panneau-etablissement-cabinet-ou-il-facture-ses',20)]}.items():
    a={(x['page'],x['index']):x for x in json.load(open(S+nn+'/w20.json'))['entrees']}
    f=R+'moteur/parties/%s/w20.json'%nn
    d=json.load(open(f))
    d['entrees']=[a[(x['page'],x['index'])] if (x['page'],x['index']) in cles else x for x in d['entrees']]
    json.dump(d,open(f,'w'),ensure_ascii=False,indent=1)
    print(nn,'restauré',len(cles))
