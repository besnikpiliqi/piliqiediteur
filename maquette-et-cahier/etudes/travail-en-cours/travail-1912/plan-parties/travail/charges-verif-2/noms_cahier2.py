import re
C='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/2-base-de-donnees/'
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/societe/'
apres=''.join(open(P+f,encoding='utf-8').read() for f in ['charges.md','charges.ecrans.md','charges.ecrans-2.md','charges.donnees.md','charges.donnees-2.md','charges.donnees-3.md','charges.donnees-4.md'])
for t in ['charges','pieces_de_charge','lignes_de_charge','fichiers_en_controle_societe','types_de_charge_de_la_societe']:
    try: s=open(C+t+'.md',encoding='utf-8').read()
    except FileNotFoundError: print(t,'absent du cahier/2'); continue
    noms=sorted(set(re.findall(r'`((?:'+t.split('_de_')[0][:6]+r'|charges|pieces|lignes|fichiers|types)[a-z_]*_[a-z_]+)`',s)))
    noms=[n for n in noms if not re.search(r'_(id|le|par|nom|ttc|ht|tva)$',n) and n not in (t,)]
    manq=[n for n in noms if n not in apres]
    print(t,len(noms),'absents :',manq)
