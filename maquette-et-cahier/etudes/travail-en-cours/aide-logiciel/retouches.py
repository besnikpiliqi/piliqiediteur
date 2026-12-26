"""Ce que les règles demandent encore à l'aide de dire, ajouté aux réponses relues (se rejoue sans doubler)."""
import json,os
A='/tmp/claude-0/s/776445562285/scratchpad/aide-logiciel/relu/'
AJ={'bon-de-livraison':('La facture d’une livraison s’émet dès que la livraison est faite. Le stock, lui, ne sort qu’à l’émission de la facture.',None),
 'code-routage':('PILIQI ne crée pas d’adresse à suffixe : une facture arrive au SIREN de la société, au SIRET d’un établissement ou à un code de routage.',None)}
MOTS={'suspendre-compte-retirer':['supprimer un vendeur','enlever un compte','effacer un compte'],'salarie-part':['supprimer un vendeur','enlever un compte'],
 'relancer':['ne paie pas','client en retard'],'bon-de-livraison':['livrer un client']}
TITRES={'accord-avec-plateforme-arrive-fin':'« En attente de l’accord formel » : que faire ?'}
ENTIER={'periodes-reporting-retard':{'r':['Une période regroupe les ventes aux particuliers et les encaissements déclarés à l’État. Elle est « En retard » quand la société s’est connectée après sa date d’obligation : envoyez-la depuis « À rattraper ». Les autres partent d’elles-mêmes.','Une journée corrigée après l’envoi se rectifie aussi d’elle-même. Si la plateforme rejette une période, « À faire » vous le dit : ouvrez cette période et confirmez « Transmettre la rectification ».'],'regles':['FEL100','FEL101','FEL107','FEL108','FEL122','TDB63'],'doute':''}}
vus=set()
for g in sorted(os.listdir(A)):
    if 'ecartes' in g: continue
    d=json.load(open(A+g,encoding='utf-8'))
    for x in d:
        if x['id'] in AJ:
            vus.add(x['id']); t=AJ[x['id']][0]
            if t not in x['r']: x['r'].append(t)
        x.update(ENTIER.get(x['id'],{}))
        x['q']=TITRES.get(x['id'],x['q'])
        for m in MOTS.get(x['id'],[]):
            vus.add(x['id'])
            if m not in x['mots']: x['mots'].append(m)
    json.dump(d,open(A+g,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('manquent :',(set(AJ)|set(MOTS))-vus)
