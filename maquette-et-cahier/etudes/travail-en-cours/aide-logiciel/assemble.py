"""Réunit les réponses relues en une source : python3 -I assemble.py [brut|relu] → questions.json (cahier/10-aide-du-logiciel). Dit les doublons."""
import json,glob,sys,re,collections
D='/tmp/claude-0/s/776445562285/scratchpad/aide-logiciel/'; src=sys.argv[1] if len(sys.argv)>1 else 'relu'
REGLES={'etablissement/charges-de-l-etablissement':'societe/charges','etablissement/fournisseurs-etablissement':'societe/fournisseurs','etablissement/coordonnees':'societe/etablissements','etablissement/donnees-personnelles-etablissement':'societe/donnees-personnelles','societe/les-caisses-de-la-societe':'etablissement/les-caisses','societe/telecharger-de-la-societe':'etablissement/telecharger-les-documents','societe/echanges-avec-le-comptable':'societe/cabinet-comptable'}
OU={('acces/inscription'):'societe'}; T={(x['partie'],x['id']):x for x in json.load(open(D+'titres.json'))}
out=[];ec={};vus={};dbl=[]
for f in sorted(glob.glob(D+src+'/G*[0-9].json')):
    for x in json.load(open(f,encoding='utf-8')):
        p=x['partie']; ou='tous' if p in('acces/connexion','acces/profil') else 'societe' if p=='acces/inscription' else p.split('/')[0]; i=x['id']
        if i.startswith('plus-'): i=i[5:]
        if i in vus: i=p.split('/')[-1]+'-'+i
        if i in vus: dbl.append(i)
        vus[i]=x
        y={'id':i,'espace':ou,'page':p.split('/')[-1],'partie':REGLES.get(p,p),'question':x['q'],'reponse':x['r'],'etapes':x['pas'],'mots':x['mots'],'boutons':x['gestes'],'fonction':x.get('fonction'),'regles':x['regles']}
        out.append(y)
for f in glob.glob(D+src+'/G*-ecartes.json'):
    for p,m in json.load(open(f,encoding='utf-8')).items(): ec.setdefault(REGLES.get(p,p),{}).update(m)
PLUS={'etablissement/telecharger-les-documents':{'Préparer le téléchargement':'bouton de l’espace du comptable (R14.4)'},
 'acces/connexion':{b:'expliqué par les réponses de acces/profil' for b in ('Enregistrer','Changer le mot de passe','Générer de nouveaux codes','Retirer')},
 'etablissement/lien-de-paiement':{'Payer 177,06 €':'geste du client, sur la page de son lien'},
 'etablissement/lien-du-devis':{b:'geste du client, sur la page de son lien' for b in ('Refuser le devis','Accepter le devis avec obligation de paiement','Confirmer la rétractation')}}
for p,m in PLUS.items(): ec.setdefault(p,{}).update({b:r for b,r in m.items() if not any(y['partie']==p and b in y['boutons'] for y in out)})
q=collections.defaultdict(list)
for y in out: q[(y['espace'],re.sub(r'\W+',' ',y['question'].lower()))].append(y['id'])
print(len(out),'réponses',dict(collections.Counter(y['espace'] for y in out)),'| identifiants en double',dbl,'| questions en double',[v for v in q.values() if len(v)>1],'| boutons écartés',sum(map(len,ec.values())))
json.dump({'questions':out,'boutons_sans_reponse':ec},open(D+'questions.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
