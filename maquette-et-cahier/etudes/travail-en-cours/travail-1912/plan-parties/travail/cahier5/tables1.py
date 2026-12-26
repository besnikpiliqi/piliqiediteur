import csv,json,re,collections
R='/tmp/claude-0/s/776445562285/scratchpad/'; T=R+'etude-w20/travail/tri-des-tables/'; PP=R+'plan-parties/'
tri={}
for f in 'ABC':
    for r in csv.DictReader(open(T+f'tri-{f}.tsv',encoding='utf-8'),delimiter='\t'): tri[r['table']]=r
rp={l.split('\t')[0]:l.split('\t')[1:3] for l in open(PP+'donnees/regles-par-partie.tsv',encoding='utf-8').read().split('\n')[1:] if l.strip()}
E,S,I='Établissement','Société','Site'
P={ # table: (partie, niveau, ligne de règle)
'attestations_assurance_etablissements':('etablissement/attestations-d-assurance',E,'hebergement-chantiers-location.md:92'),
'chantiers':('etablissement/chantiers',E,'hebergement-chantiers-location.md:66'),
'commandes_fournisseur':('etablissement/commandes-aux-fournisseurs',E,'achats-et-stock.md:113'),
'lignes_commande':('etablissement/commandes-aux-fournisseurs',E,'achats-et-stock.md:113'),
'contrats_depot':('etablissement/livre-de-police',E,'livre-de-police-et-occasion.md:82'),
'contrats_location':('etablissement/contrats-de-location',E,'hebergement-chantiers-location.md:111'),
'engagements_clients':('etablissement/clients',E,'catalogue.md:30'),
'hebergements':('etablissement/taxe-de-sejour',E,'hebergement-chantiers-location.md:38'),
'lignes_sejour':('etablissement/sejours-en-cours',E,'hebergement-chantiers-location.md:55'),
'sejours':('etablissement/sejours-en-cours',E,'hebergement-chantiers-location.md:54'),
'periodes_taxe_sejour':('etablissement/taxe-de-sejour',E,'hebergement-chantiers-location.md:44'),
'tarifs_taxe_sejour':('etablissement/taxe-de-sejour',E,'hebergement-chantiers-location.md:24'),
'prix_de_vente':('etablissement/produits',E,'catalogue.md:54'),
'reglages_dates':('etablissement/reglages-de-la-caisse',E,'caisse-et-clotures.md:26'),
'commissions_paiement_en_ligne':('etablissement/lien-de-paiement',E,'commission-paiement-en-ligne.md:29'),
'commissions_mois':('editeur/abonnements',S,'commission-paiement-en-ligne.md:29'),
'remboursements_commissions':('editeur/abonnements',S,'commission-paiement-en-ligne.md:30'),
'consultations_livre':('etablissement/livre-de-police',E,'livre-de-police-et-occasion.md:21'),
'actions_traitees_societe':('commun/demandes-repetees',S,'demandes-repetees.md:19'),
'appareils_de_confiance':('acces/connexion',S,'connexion-et-securite.md:47'),
'bilans_ouverture':('societe/tenue-de-l-exercice',S,'comptabilite-cloture-banque-et-tresorerie.md:24'),
'calendrier_fiscal':('societe/impots-et-taxes',I,'outillage.md:59'),
'codes_du_site':('commun/veille-et-mises-a-jour',I,'outillage.md:58'),
'modeles_de_mentions':('etablissement/chantiers',I,'hebergement-chantiers-location.md:81'),
'taxe_de_sejour_du_site':('etablissement/taxe-de-sejour',I,'hebergement-chantiers-location.md:26'),
'comptes_annuels':('societe/cloture-de-l-exercice',S,'comptabilite-cloture-banque-et-tresorerie.md:12'),
'designations_comptes':('societe/comptabilite',S,'comptabilite-cloture-banque-et-tresorerie.md:59'),
'documentation_comptable':('societe/comptabilite',S,'comptabilite.md:77'),
'pieces_internes':('societe/ecritures',S,'comptabilite.md:30'),
'inscriptions_oss':('societe/guichet-unique-oss',S,'guichet-unique-oss.md:19'),
'prorata_deduction':('societe/credit-de-tva-et-prorata',S,'prorata-et-credit-de-tva.md:18'),
'attestations_assurance':('etablissement/attestations-d-assurance',S,'hebergement-chantiers-location.md:92'),
'qualites_membres_cabinet':('cabinet/membres-et-equipes',S,'equipe-du-cabinet.md:23'),
'modeles_lettre_mission':('cabinet/methodes-du-cabinet',S,'methodes-du-cabinet.md:57'),
'reglages_cabinet':('cabinet/methodes-du-cabinet',S,'equipe-du-cabinet.md:51'),
'etablissements_facturation_dossier':('cabinet/mission',S,'equipe-du-cabinet.md:64')}
aj={t for t,r in tri.items() if r['sort']=='ajouter'}; assert aj==set(P),(aj^set(P))
D={f:json.load(open(PP+f'decoupage/{f}.json',encoding='utf-8')) for f in('autres','cabinet','societe','etablissement')}
A=D['autres']; parts={p['id']:p for d in D.values() for p in d['parties']}
for t,(q,_,_) in P.items(): assert q in parts,q
mig=lambda n:f'database/migrations/*_create_{n}_table.php'
dej={x['table'] for d in D.values() for x in d.get('tables_proposees',[])}
for t,(q,niv,ref) in P.items():
    x=rp[ref][1].strip(); x=re.sub(r'^[-*] ','',x); ex=x[:80].rsplit(' ',1)[0]
    if t not in dej: A['tables_proposees'].append({'table':t,'niveau':niv,'regle':ref,'raison':tri[t]['raison'],'extrait':ex})
    p=parts[q]
    if t not in p['tables']: p['tables']=sorted(p['tables']+[t]); p['paths'].append(mig(t))
RE=[]
for t,r in tri.items():
    if r['sort'] in('fondre','colonne','retirer'):
        own=[p for p in parts.values() if t in p.get('tables',[])]
        tech=[x for x in A['tables_techniques'] if x['table']==t]
        reti=[x for d in D.values() for x in d.get('tables_retirees',[]) if x['table']==t]
        if reti: continue
        for p in own: p['tables']=[n for n in p['tables'] if n!=t]; p['paths']=[x for x in p['paths'] if x!=mig(t)]
        if tech: A['tables_techniques']=[x for x in A['tables_techniques'] if x['table']!=t]
        RE.append({'table':t,'sort':r['sort'],'cible':r['cible'],'raison':r['raison'],'effet':r['effet']})
if 'tables_reunies' not in A: A['tables_reunies']=RE
print('réunies',len(RE),'proposées',len(A['tables_proposees']))
for f,d in D.items():
    t=open(PP+f'decoupage/{f}.json',encoding='utf-8').read(); ind=2 if t.startswith('{\n  "') else (1 if t.startswith('{\n "') else None)
    open(PP+f'decoupage/{f}.json','w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+('\n' if t.endswith('\n') else ''))
# outil
o=PP+'outils/appliquer_decoupage.py'; s=open(o,encoding='utf-8').read()
if 'reunies = {}' not in s:
    s=s.replace("""    'actions_traitees_editeur': 'commun/demandes-repetees',\n""","""    'actions_traitees_editeur': 'commun/demandes-repetees',\n    'actions_traitees_societe': 'commun/demandes-repetees',\n    'codes_du_site': 'commun/veille-et-mises-a-jour',\n""",1)
    s=s.replace("lignes_tables = []\nfor n in sorted(toutes):","""# tables réunies (decoupage/autres.json, « tables_reunies », tri des tables) : leurs lignes ou leurs colonnes vont dans la
# table « cible », qui a sa partie ; sort « retirer » : rien à garder, la raison dit pourquoi
reunies = {}
for g, d in groupes.items():
    for x in d.get('tables_reunies', []):
        n = x.get('table')
        if n in reunies:
            pb(f'table réunie en double : {n}')
        reunies[n] = x
        if n not in toutes:
            pb(f'table réunie inconnue : {n}')
        if not x.get('raison', '').strip():
            pb(f'table réunie sans raison : {n}')
        if x.get('sort') not in ('fondre', 'colonne', 'retirer'):
            pb(f"table réunie au sort inconnu : {n} · {x.get('sort')}")
for n, x in sorted(reunies.items()):
    c = x.get('cible', '')
    if c and not (proprietaires.get(c) or c in techniques):
        pb(f'table réunie dans une table sans partie : {n} → {c}')
    if not c and x.get('sort') != 'retirer':
        pb(f'table réunie sans table cible : {n}')
lignes_tables = []
for n in sorted(toutes):""",1)
    s=s.replace("""        places.append('retirée')\n""","""        places.append('retirée')\n    if n in reunies:\n        places.append('réunie')\n""",1)
    s=s.replace("""    elif n in retirees:\n        partie = 'retirée'\n""","""    elif n in retirees:\n        partie = 'retirée'\n    elif n in reunies:\n        partie = f"réunie ({reunies[n].get('cible') or 'aucune donnée à garder'})"\n""",1)
    s=s.replace("""f"{len(techniques)} techniques, {len(retirees)} retirées\\n")""","""f"{len(techniques)} techniques, {len(reunies)} réunies, {len(retirees)} retirées\\n")""",1)
    open(o,'w',encoding='utf-8').write(s)
