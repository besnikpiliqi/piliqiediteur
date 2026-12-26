"""Rassemble les réponses relues dans ../src/questions.json et contrôle les mots interdits. Une seule fois ; ensuite on corrige src/questions.json. python3 -I assemble.py [brut|relu]"""
import json,os,re,sys,glob,subprocess
D=os.path.dirname(os.path.abspath(__file__))+'/'; T=json.load(open(D+'titres.json',encoding='utf-8')); d=sys.argv[1] if len(sys.argv)>1 else 'relu'
rep={}
for g in glob.glob(D+d+'/G*.json'):
    for x in json.load(open(g,encoding='utf-8')): rep[x['id']]=x
regles=set(re.findall(r'\[([A-Z]{3}\d+)\]',subprocess.run(['grep','-rhoE',r'\[[A-Z]{3}[0-9]+\]','/home/user/piliqiediteur/.claude/rules'],capture_output=True,text=True).stdout))
IDS={p:set(re.findall(r'\sid="([^"]+)"',open(p,encoding='utf-8').read())) for p in glob.glob(D+'../site/*.html')}
MAL=r'certifi|magasin|gagner|aucun autre logiciel|le seul logiciel|intelligence artificielle|Claude|Piliqi|démonstration|maquette|UTC|serveur|opérateur|\bjeton|\btable\b|Scaleway|isol[ée]|weinvoice|assistance (?:est )?(?:comprise|gratuite|payante)|\'|"| - | — '
VERB={'courrier-absent':('INS33','lettre recommandé pas reçu perdu poste délai retard'),'inscrite-sans-moi':('INS30 INS59','usurpation fraude volé quelqu’un SIREN pris lettre reçue'),
'prix':('AFO19 AFO33 AFO54 COP22','tarif prix coût cher forfait payer abonnement combien'),'depasser-factures':('AFO33 AFO41','dépassement plafond limite maximum quota trop'),'factures-comptees':('AFO39','nombre compter quota tickets'),
'comptes-comptes':('AFO37 AFO38','utilisateur salarié employé vendeur licence nombre'),'micro-entrepreneur':('RMR12 EAF63 AFO57','auto-entrepreneur autoentrepreneur entreprise individuelle livre'),'sans-devis-en-ligne':('DVS73 AFO21','imprimer papier signature accord'),
'acces-perdu':('ADM48 INS59','bloqué récupérer compte e-mail perdu téléphone plus accès'),'attestation-caisse':('CAC114 CAC115','certification certificat NF525 loi antifraude logiciel conforme contrôle'),'internet-coupe':('CAC29 DRE14','connexion panne réseau wifi hors ligne box'),
'recevoir-obligatoire':('FEL15','obligation loi 2026 PDP plateforme agréée'),'droits-donnees':('CEQ28','RGPD vie privée effacement suppression personnelles'),'partir':('OUT76 DPE49','quitter arrêter export récupérer logiciel changer'),'documents-apres-depart':('OUT76 DPE49 ABO74','factures anciennes conserver archives consulter quitter')}
PLUS={'sur-place-emporter':'resto restaurant café bar snack livraison repas','titres-restaurant':'resto ticket restaurant swile edenred ANCV','resilier':'arrêter quitter annuler désabonner stopper','corriger-facture':'annuler modifier erreur','salarie-part':'parti départ démission licencié employé quitte','cloturer-journee':'fermer Z fin de journée','partir':'arrêter'}
o=[]; mal=[]
for t in T['questions']:
    e={k:t[k] for k in ('id','rubrique','q')}
    if 'html' in t: e['html']=t['html']; e['regles'],e['mots']=[v.split() for v in VERB[t['id']]]; mal+=[(t['id'],'règle absente',r) for r in e['regles'] if r not in regles]; o.append(e); continue
    x=rep.get(t['id'])
    if not x: mal.append((t['id'],'absente')); continue
    e.update(r=x['r'],pas=x['pas'],mots=x['mots'],lien=x['lien'],regles=x['regles']); o.append(e)
    s=' '.join(x['r']+x['pas']+([x['lien']['texte']] if x['lien'] else [])); n=len(s.split())
    if n>95 or n<12: mal.append((t['id'],f'{n} mots'))
    for m in re.finditer(MAL,s): mal.append((t['id'],'mot',s[max(0,m.start()-40):m.end()+30]))
    for r in x['regles']:
        if r not in regles: mal.append((t['id'],'règle absente',r))
    if not x['regles']: mal.append((t['id'],'sans règle'))
    if s.count('«')!=s.count('»'): mal.append((t['id'],'guillemets'))
    if x['lien']:
        f,_,a=x['lien']['href'].partition('#'); p=D+'../site/'+f
        if p not in IDS or (a and a not in IDS[p]): mal.append((t['id'],'lien',x['lien']['href']))
json.dump({'rubriques':T['rubriques'],'questions':o},open(D+'../src/questions.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
for e in o: e['mots']=list(dict.fromkeys(e['mots']+PLUS.get(e['id'],'').split()))
json.dump({'rubriques':T['rubriques'],'questions':o},open(D+'../src/questions.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(o),'réponses,',len(mal),'à voir'); [print(*m) for m in mal]
