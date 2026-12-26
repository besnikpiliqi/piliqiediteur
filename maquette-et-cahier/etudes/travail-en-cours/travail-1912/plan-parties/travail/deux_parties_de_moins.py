import json,re,os,shutil,glob
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties/'; D=P+'decoupage/'
def J(f): return json.load(open(D+f,encoding='utf-8'))
def W(f,d): open(D+f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=1)+'\n')
VERS={'societe/vue-d-ensemble':'societe/cabinet-comptable','societe/comptabilite':'societe/tenue-de-l-exercice'}
s=J('societe.json'); par={x['id']:x for x in s['parties']}
for a,z in VERS.items():
    x,y=par[a],par[z]
    for k in ('vient_de','paths','communs','lots'):
        for v in x[k]:
            if v not in y[k] and 'VueDEnsemble' not in v: y[k].append(v)
    s['parties'].remove(x)
t=par['societe/tenue-de-l-exercice']; t['boutons']+=[b for b in par['societe/comptabilite']['boutons'] if b['sorte']!='sous-menu']
for b in t['boutons']: b['libelle']=b['libelle'].replace('Cadre rouge d’une ouverture : Comptabilité','Cadre rouge d’une ouverture : Tenue de l’exercice')
t['description']=t['description'].rstrip('.')+", téléchargement de la documentation « Comptabilité tenue par PILIQI · description » (comptabilite.md:77) ; comptes, journaux et tiers de la société."
m=par['societe/cabinet-comptable']; m['titre']='Mon expert-comptable'
b=[x for x in m['boutons'] if not x['libelle'].startswith('Liaison et partage')]; b[0]['libelle']='Mon expert-comptable'; b[0]['comptes']=b[0]['comptes'].replace('Propriétaire seul : ','Propriétaire : ').replace(' (ecrans.md, menu « Cabinet comptable »)',' ; administrateur de tous les établissements en lecture seule'); m['boutons']=b
m['paths']=[p for p in m['paths'] if 'LiaisonEtPartage' not in p]
W('societe.json',s)
c=J('cabinet.json')
for x in c['parties']:
    n=[]
    for b in x['boutons']:
        l=b['libelle']
        if l.startswith(('Juridique (« Mon','Déclarations (« Mon','Paie (« Mon')): continue
        if l.startswith('« À faire » de « Mon'): b['libelle']='« Demandes » et « Questions » de « Échanges » (espace de la société)'; b['sorte']='onglet'
        if l.startswith('Mission et honoraires (« Mon'): b['libelle']='Lettre de mission, dans « Mon expert-comptable » (espace de la société)'; b['sorte']='page hors menu'
        n.append(b)
    x['boutons']=n
c=json.loads(json.dumps(c,ensure_ascii=False).replace('la société lit celles de son dossier dans « Mon expert-comptable »','la société lit les siennes dans « TVA » et « Impôts et taxes »').replace('La société lit et dépose les mêmes données dans « Échanges » et « Mon expert-comptable »','La société lit les mêmes données dans « Rémunérations » et répond dans « Échanges »').replace('la société lit les mêmes données dans « Mon expert-comptable »','la société lit les mêmes données dans « Associés et dividendes »'))
W('cabinet.json',c)
for f in ('societe.json','cabinet.json','autres.json','etablissement.json'):
    t=open(D+f,encoding='utf-8').read()
    for a,z in VERS.items(): t=re.sub(re.escape(a)+r'(?![-a-z])',z,t)
    json.loads(t); open(D+f,'w',encoding='utf-8').write(t)
for f in ['donnees/tables-canon.tsv','donnees/lots-tables-base.tsv']+['tables/'+x+'.md' for x in ('comptes','documentation_comptable','tiers','designations_comptes','journaux')]+['plan/editeur/ouvertures.md','plan/societe/cabinet-comptable.md','plan/societe/tableau-de-bord.md']:
    t=open(P+f,encoding='utf-8').read(); u=t
    for a,z in VERS.items(): u=re.sub(re.escape(a)+r'(?![-a-z])',z,u)
    if u!=t: open(P+f,'w',encoding='utf-8').write(u); print(f)
g=json.load(open(P+'donnees/groupes-des-tables.json',encoding='utf-8'))
def nett(o):
    if isinstance(o,list):
        r=[]
        for x in o:
            x=VERS.get(x,x) if isinstance(x,str) else nett(x)
            if not (isinstance(x,str) and x in r): r.append(x)
        return r
    return {k:nett(v) for k,v in o.items()} if isinstance(o,dict) else VERS.get(o,o) if isinstance(o,str) else o
open(P+'donnees/groupes-des-tables.json','w',encoding='utf-8').write(json.dumps(nett(g),ensure_ascii=False,indent=1)+'\n')
ch=D+'ecrans-choisis.json'; e=json.load(open(ch,encoding='utf-8'))
e.update({'images-module-18/F18.14-E17.1-declarations-*':'societe/tva','images-module-1d/images-module-18-E18.2-apercu-document-juridique-depose-societe':'societe/associes-et-dividendes','images-module-18/E18.2-apercu-document-juridique-depose-societe':'societe/associes-et-dividendes','images-module-18/N18.2-fenetre-noter-formalite-cote-societe*':'societe/associes-et-dividendes'})
json.dump(e,open(ch,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
