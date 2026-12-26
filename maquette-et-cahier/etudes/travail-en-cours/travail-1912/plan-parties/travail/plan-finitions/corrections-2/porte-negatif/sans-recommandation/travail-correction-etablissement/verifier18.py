import json,csv,collections
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
H='/tmp/claude-0/s/776445562285/scratchpad/historique/parties'
d=json.load(open(f'{P}/decoupage/etablissement.json',encoding='utf-8'))
parts={p['id']:p for p in d['parties']}; com={c['id']:c for c in d['communs_proposes']}
anc=collections.defaultdict(set)
for p in d['parties']+d['communs_proposes']:
    for v in p.get('vient_de',[]): anc[v].add(p['id'])
re_e={e['chemin']:e['partie'] for e in d['ecrans']}; re_r={r['id']:r['partie'] for r in d['regles']}
def nouv(a,expl):
    if expl: return expl
    c=anc.get(a,set()); return next(iter(c)) if len(c)==1 else None
lig=list(csv.DictReader(open(f'{P}/donnees/lignes-regles.tsv',encoding='utf-8'),delimiter='\t'))
ecr=list(csv.DictReader(open(f'{H}/ecrans-par-partie.tsv',encoding='utf-8'),delimiter='\t'))
DL={}
for l in lig:
    DL[(l['fichier'].split('/')[-1],int(l['ligne']))]=nouv(l['partie_etude'],re_r.get(l['id']))
DE={}
for e in ecr:
    DE[e['chemin'].split('/')[-1].replace('.html','')]=nouv(e['partie proposée'],re_e.get(e['chemin']))
def L(f,a,b=None):
    b=b or a
    return {n:DL.get((f,n)) for n in range(a,b+1) if (f,n) in DL}
def same(f,a,b,want):
    got=L(f,a,b); bad={k:v for k,v in got.items() if v!=want}
    return 'OK' if not bad else f'ECART {bad}'
def ecr_pref(pref): return collections.Counter(v for k,v in DE.items() if k.startswith(pref))
def communs(pid): return set(parts[pid]['communs'])
def tables(pid): return [x.split('_create_')[1][:-10] for x in parts[pid]['paths'] if '_create_' in x]
IPL='integrations-et-paiement-en-ligne.md'; E='etablissement/'
print('1 lien-de-paiement', parts[E+'lien-de-paiement']['boutons'][0]['sorte'], tables(E+'lien-de-paiement'), parts[E+'lien-de-paiement']['lots'])
print('  N23.3', ecr_pref('N23.3-page'), ecr_pref('N23.4'), ecr_pref('N23.3-notice'))
print('  :32-:53 ', L(IPL,32,53)); print('  :57-:64', L(IPL,57,64))
for x in ('factures','lien-de-paiement','paiement-en-ligne'): print('  commun LDP dans',x,'commun/lien-de-paiement' in communs(E+x))
print('  paiement-en-ligne écrans', ecr_pref('E23.6'), ecr_pref('N23.1-compte'), ecr_pref('N23.9'), ecr_pref('EM23'))
print('  tables paiement-en-ligne', tables(E+'paiement-en-ligne'))
print('2 lien-du-devis', parts[E+'lien-du-devis']['boutons'], tables(E+'lien-du-devis'), parts[E+'lien-du-devis']['lots'])
print('  écrans', ecr_pref('N7.1-lien-devis'), ecr_pref('N7.1-pdf-des'), ecr_pref('N7.1-retractation'), ecr_pref('N7.1-fiche-devis'))
print('  devis.md:37-51', same('devis.md',37,51,'commun/lien-du-devis'))
print('  boutons devis', [b['libelle'] for b in parts[E+'devis']['boutons']], 'commun LDD dans devis', 'commun/lien-du-devis' in communs(E+'devis'))
print('3 tables comptes/fin', 'comptes_paiement_en_ligne' in tables(E+'paiement-en-ligne'), 'changements_fin_exercice' in tables(E+'clotures-de-caisse'))
LP='livre-de-police-et-occasion.md'
print('4 LP:15-24', same(LP,15,24,'commun/livre-de-police'), ':77-87', same(LP,77,87,'commun/livre-de-police'), 'LDPO dans LP', 'commun/livre-de-police' in communs(E+'livre-de-police'), 'tables LP', tables(E+'livre-de-police'))
print('  autres espaces', [x for x in d['parties_d_autres_espaces'] if 'stock' in json.dumps(x) or 'identite' in json.dumps(x)][:3])
HCL='hebergement-chantiers-location.md'
print('5/10 HCL:91-95', same(HCL,91,95,'commun/chantiers'), 'lois:106', L('lois-a-relire.md',106), ':68',L(HCL,68),':74',L(HCL,74),':80-90',same(HCL,80,90,'commun/chantiers'))
for x in ('attestations-d-assurance','devis','factures','chantiers','retenues-a-encaisser','avoirs'): print('   CHA dans',x,'commun/chantiers' in communs(E+x))
PA='paiements-et-avoirs.md'
print('6 PA:15-31', same(PA,15,31,'commun/encaissements'), ':41-51', same(PA,41,51,'commun/encaissements'), 'CC:19-22', same('caisse-et-clotures.md',19,22,'commun/encaissements'), 'lois:76', L('lois-a-relire.md',76), 'cat:29', L('catalogue.md',29), 'PA:14', L(PA,14))
print('   ENC dans', {x:'commun/encaissements' in communs(E+x) for x in ('caisse','factures','devis','paiements','avoirs','livre-de-police','contrats-de-location')})
print('7 CC:35-48', same('caisse-et-clotures.md',35,48,'commun/journee-de-caisse'))
print('   JDC dans', {x:'commun/journee-de-caisse' in communs(E+x) for x in ('clotures-de-caisse','les-caisses','caisse','factures','avoirs','paiements','devis','contrats-de-location','livre-de-police')})
print('8 TDB:13-14', L('tableau-de-bord.md',13,14), 'DDV dans', {x:'commun/documents-de-vente' in communs(E+x) for x in ('tableau-de-bord','equipe-de-l-etablissement')})
print('9 HCL:24-35', same(HCL,24,35,'commun/hebergement'), ':50-52', same(HCL,50,52,'commun/hebergement'))
print('   HEB dans', {x:'commun/hebergement' in communs(E+x) for x in ('caisse','factures','avoirs','devis','taxe-de-sejour','sejours-en-cours')})
AS='achats-et-stock.md'
print('11 AS:61-65', same(AS,61,65,'commun/stock-des-ventes'), ':67-71', same(AS,67,71,'commun/stock-des-ventes'))
print('   SDV dans', {x:'commun/stock-des-ventes' in communs(E+x) for x in ('produits','caisse','factures','avoirs','factures-d-achat','avoirs-fournisseur','inventaire-d-ouverture','livre-de-police')})
print('12 LP:55-60', same(LP,55,60,'commun/tva-sur-la-marge'), ':71-76', same(LP,71,76,'commun/tva-sur-la-marge'), {x:'commun/tva-sur-la-marge' in communs(E+x) for x in ('factures-d-achat','produits')})
print('13 cat:83', L('catalogue.md',83), 'CDV dans prix-de-vente', 'commun/calcul-des-ventes' in communs(E+'prix-de-vente'))
print('14 services', parts[E+'services']['paths'][:6]); print('   LP domaine', [x for x in parts[E+'livre-de-police']['paths'] if 'Domain' in x])
print('   clotures', [x for x in parts[E+'clotures-de-caisse']['paths'] if 'Facturation' in x]); print('   caisses', [x for x in parts[E+'les-caisses']['paths'] if 'Facturation' in x])
allp=[(p['id'],x) for p in d['parties']+d['communs_proposes'] for x in p['paths']]
print('15 domaines entiers', [(i,x) for i,x in allp if x.rstrip('*').rstrip('/') in ('app/Domain/Facturation','app/Domain/CaisseSecurisee','app/Domain/Catalogue','app/Domain/Achats','app/Domain/Stock')])
print('   DDV paths', com['commun/documents-de-vente']['paths'])
lots={'factures':['L82','L97','L24','L27','L95','L31','L39'],'avoirs':['L39','L97'],'paiements':['L82'],'les-caisses':['L31','L33'],'clotures-de-caisse':['L31','L33','L82'],'devis':['L32','L27','L82']}
print('16 lots manquants', {k:[l for l in v if l not in parts[E+k]['lots']] for k,v in lots.items()})
print('17 tables', 'attestations_editeur' in tables(E+'caisse-securisee'), 'fichiers_en_controle' in tables(E+'factures-d-achat'), 'actions_traitees' in tables(E+'caisse'), 'sequences_documents' in tables(E+'factures'), [x for x in com['commun/documents-de-vente']['paths'] if 'migrations' in x])
print('18 clotures communs', {x: x in communs(E+'clotures-de-caisse') for x in ('commun/ventes-hors-de-france','commun/tva-sur-la-marge')})
