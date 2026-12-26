import json
R='/tmp/claude-0/s/776445562285/scratchpad/plan-parties/decoupage/'
D={f:json.load(open(R+f+'.json',encoding='utf-8')) for f in('autres','cabinet','societe','etablissement')}
A=D['autres']; COM='commun/commission-du-paiement-en-ligne'
if not any(c['id']==COM for c in A['communs_proposes']):
    A['communs_proposes'].append({"id":COM,"sujet":"Commission de chaque paiement réussi par un lien : naissance, prix TTC et retenue par Stripe, HT et TVA tirés de la retenue, facture du mois et facture complémentaire, remboursement et contestation, annonce, tables et leur base, rapprochement de chaque nuit, lecture de l’éditeur, comptes de la société, cabinet, tests, lois à relire ; suit la connexion du compte Stripe, le lien de paiement, l’abonnement, l’espace de l’éditeur et les pages publiques des prix.","vient_de":[],"paths":["**/*{Commission,Commissions}*","**/*{Commission,Commissions}*/**"],"taille_estimee":19000})
val=[]
for n in list(range(15,24))+list(range(35,40))+list(range(47,54))+list(range(57,71)): val.append((f'cabinets-suite.md:{n}','commun/cabinets-et-liens'))
for n in range(27,31): val.append((f'cabinets-suite.md:{n}','cabinet/inviter-le-client'))
val.append(('cabinets-suite.md:31','commun/cabinets-et-liens')); val.append(('cabinets-suite.md:43','commun/dossiers-du-cabinet'))
for n in range(20,39): val.append((f'commission-paiement-en-ligne.md:{n}',COM))
val.append(('lois-a-relire-suite.md:12','commun/organisation'))
for n in range(16,23): val.append((f'lois-a-relire-suite.md:{n}',COM))
for n,p in((23,'commun/cabinets-et-liens'),(25,'commun/dossiers-du-cabinet'),(26,'cabinet/honoraires-a-facturer'),(27,'commun/dossiers-du-cabinet'),(28,'commun/cabinets-et-liens')): val.append((f'lois-a-relire-suite.md:{n}',p))
for n in range(14,28): val.append((f'tables-de-la-base-suite.md:{n}','commun/tables-de-la-base'))
val.append(('production-comptable-du-cabinet.md:42','cabinet/honoraires-a-facturer'))
dej={r['id'] for d in D.values() for r in d['regles']}
for i,p in val:
    if i not in dej: A['regles'].append({'id':i,'partie':p})
lect={'societe/integrations','etablissement/paiement-en-ligne','etablissement/lien-de-paiement','societe/abonnement','editeur/abonnements','editeur/a-traiter','site-public/abonnements','site-public/cabinets'}
for d in D.values():
    for p in d['parties']:
        if p['id'] in lect and COM not in p['communs']: p['communs'].append(COM); lect.discard(p['id'])
        if p['id']=='societe/abonnement' and 'commun/cabinets-et-liens' not in p['communs']: p['communs'].append('commun/cabinets-et-liens')
print('sans lecteur',lect)
s=json.dumps(A['tables_retirees'],ensure_ascii=False)
s=s.replace("demonstration.md:18 : la maquette « remplace le site de démonstration (copies, bases modèles, lien de chaque société, registre, messages signés, mode d'entraînement de la caisse), qui n'existe plus »","demonstration.md:18 : « le premier lot du code supprime du code existant le site de démonstration : copies, bases modèles, lien de chaque société, registre, messages signés, mode d'entraînement de la caisse »")
A['tables_retirees']=json.loads(s)
for f,d in D.items():
    t=open(R+f+'.json',encoding='utf-8').read(); ind=2 if t.startswith('{\n  "') else (1 if t.startswith('{\n "') else None)
    open(R+f+'.json','w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+('\n' if t.endswith('\n') else ''))
