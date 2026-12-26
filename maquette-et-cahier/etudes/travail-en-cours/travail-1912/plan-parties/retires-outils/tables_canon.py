import csv,json,re,collections,os,glob
R='/tmp/claude-0/s/776445562285/scratchpad/'; T=R+'etude-w20/travail/tri-des-tables/'; PP=R+'plan-parties/'
NOM={'comptes_dossier':'comptes','journaux_dossier':'journaux','tiers_dossier':'tiers','exercices_dossier':'exercices','echeances_dossier':'echeances'}
tri={}
for f in 'ABC':
    for r in csv.DictReader(open(T+f'tri-{f}.tsv',encoding='utf-8'),delimiter='\t'): tri[r['table']]=r
tp={r['table']:r for r in csv.DictReader(open(PP+'donnees/tables-par-partie.tsv',encoding='utf-8'),delimiter='\t')}
G=json.load(open(PP+'donnees/groupes-des-tables.json',encoding='utf-8')); gp={}
for g in G:
    for q in g['parties']: assert q not in gp,q; gp[q]=g['groupe']
C2=R+'maquette/maquette-et-cahier/cahier/2-base-de-donnees/'
fi={os.path.basename(q)[:-3]:os.path.basename(q) for q in glob.glob(C2+'*.md')}
reunit=collections.defaultdict(list); out=[]; mixtes=[]; ann=json.load(open(PP+'donnees/tables.json',encoding='utf-8'))
for t,x in tp.items():
    m=re.match(r'réunie \((\w+)\)',x['partie'])
    if m: reunit[m[1]].append(t)
for t in sorted(tp):
    x=tp[t]; p=x['partie']
    if p.startswith(('réunie','retirée')): continue
    q=re.sub(r'^technique \((.*)\)$',r'\1',p); g='technique' if p.startswith('technique') else gp.get(q,'?')
    e=tri[t]['effet']; n=x['niveau']
    if re.search(r'passe à la société \(W31\)|Niveau Société \(W31\)',e): n='Société'
    elif 'niveau Lien' in e: n='Lien (société cliente)'
    n={'Site':'Site (globale)'}.get(n,n)
    if t in ('qualites_membres_cabinet','modeles_lettre_mission','reglages_cabinet','etablissements_facturation_dossier'): n='Cabinet (société du cabinet)'
    n={'etablissements_cabinet':'Lien et établissement (société cliente)','lignes_a_lettrer':'Société','autorisations_affectations':'Société','evenements_transmission_pdp':'Établissement'}.get(t,n)
    fic=open(C2+fi[t],encoding='utf-8').read() if t in fi else ''
    if n=='Société' and '| `etablissement_id` |' in fic: n='Société et établissement'; mixtes.append(NOM.get(t,t))
    if g=='editeur' and n.startswith('Site'): n='Éditeur'
    out.append([NOM.get(t,t),q,n,g,t if t in NOM else '',fi.get(t,''),','.join(sorted(reunit.get(t,[]))),tri[t].get('regles',''),e])
out.sort()
with open(PP+'donnees/tables-canon.tsv','w',encoding='utf-8',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n'); w.writerow(['table','partie','niveau','groupe','ancien_nom','fiche','reunit','regles','effet']); w.writerows(out)
c=collections.Counter(o[3] for o in out)
for g in G: g['tables']=c[g['groupe']]
json.dump(G,open(PP+'donnees/groupes-des-tables.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(out),len({o[0] for o in out}),dict(c)); print(collections.Counter(o[2] for o in out))
for o in out:
    s=o[1].split('/')[0]; n=o[2]
    if (n.startswith('Cabinet') and s!='cabinet') or (n.startswith('Société') and s in('cabinet','etablissement')) or (n=='Établissement' and s!='etablissement') or n in('?','Dérivée') or 'ou' in n.split(): print('  ',o[:4])
print('société et établissement', mixtes)
