import csv,json,re,collections,os,glob
R='/tmp/claude-0/s/776445562285/scratchpad/'; T=R+'etude-w20/travail/tri-des-tables/'; PP=R+'plan-parties/'
mig=lambda n:f'database/migrations/*_create_{n}_table.php'
MV={'societe/ecritures':['ecritures','lignes_ecriture','periodes_comptables','imports_ecritures'],
'societe/cloture-de-l-exercice':['travaux_inventaire'],'societe/fichier-des-ecritures':['fec_generes'],
'societe/comptabilite':['comptes_dossier','journaux_dossier','tiers_dossier'],'societe/lettrage':['lettrages','lignes_lettrage'],
'societe/banque':['releves_bancaires','rapprochements_bancaires'],'societe/tenue-de-l-exercice':['exercices_dossier'],
'societe/declaration-ca3':['declarations_fiscales','valeurs_declaration'],'societe/impots-et-taxes':['echeances_dossier','estimations_is'],
'societe/associes-et-dividendes':['formalites']}
D={}; F={}
for f in('autres','cabinet','societe','etablissement'):
    F[f]=open(PP+f'decoupage/{f}.json',encoding='utf-8').read(); D[f]=json.loads(F[f])
parts={p['id']:p for d in D.values() for p in d['parties']}
for q,ts in MV.items():
    for t in ts:
        for p in parts.values():
            if t in p.get('tables',[]) and p['id']!=q:
                p['tables']=[n for n in p['tables'] if n!=t]; p['paths']=[x for x in p['paths'] if x!=mig(t)]
        if t not in parts[q]['tables']: parts[q]['tables']=sorted(parts[q]['tables']+[t]); parts[q]['paths'].append(mig(t))
for f,d in D.items():
    t=F[f]; ind=2 if t.startswith('{\n  "') else (1 if t.startswith('{\n "') else None)
    open(PP+f'decoupage/{f}.json','w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+('\n' if t.endswith('\n') else ''))
G=json.load(open(PP+'donnees/groupes-des-tables.json',encoding='utf-8')); g={x['groupe']:x for x in G}
def add(n,*q):
    for x in q:
        if x not in g[n]['parties']: g[n]['parties'].append(x)
def new(n,t,q):
    if n not in g: g[n]={'groupe':n,'titre':t,'parties':q,'tables':0}; G.append(g[n])
new('factures','Factures et totaux des ventes',['etablissement/factures','etablissement/tableau-de-bord'])
new('charges','Charges et indemnités kilométriques',['societe/charges'])
new('activites','Hébergement, chantiers, location, attestations d’assurance',['etablissement/taxe-de-sejour','etablissement/sejours-en-cours','etablissement/chantiers','etablissement/attestations-d-assurance','etablissement/contrats-de-location'])
new('exercice-et-tva','Exercice, clôture, impôts et TVA de la société',['societe/tenue-de-l-exercice','societe/cloture-de-l-exercice','societe/immobilisations','societe/impots-et-taxes','societe/declaration-ca3','societe/credit-de-tva-et-prorata','societe/guichet-unique-oss'])
g['comptabilite-societe']['titre']='Écritures, plan de comptes, banque et lettrage de la société'
g['comptabilite-societe']['parties']=['societe/ecritures','societe/comptabilite','societe/grand-livre-et-balance','societe/banque','societe/lettrage','societe/fichier-des-ecritures','societe/tableau-de-bord']
add('achats-et-occasion','etablissement/commandes-aux-fournisseurs'); add('encaissements','etablissement/reglages-de-la-caisse')
json.dump(G,open(PP+'donnees/groupes-des-tables.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
