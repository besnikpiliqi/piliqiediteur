import csv, re, os, glob, collections
S='/tmp/claude-0/s/776445562285/scratchpad'
FICHES=S+'/maquette/maquette-et-cahier/cahier/2-base-de-donnees/'
REPO='/home/user/piliqiediteur/'
OUT=S+'/etude-w20/travail/tri-des-tables/inventaire.tsv'

rows=list(csv.DictReader(open(S+'/plan-parties/donnees/tables-par-partie.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
live=[r for r in rows if r['partie']!='retirée']
names={r['table'] for r in live}
retirees={r['table'] for r in rows}-names

# Décisions W31 (conception.md, section (d)), indexées par le nom du TSV
dec={}
def pose(t,v):
    assert t in names, t
    assert t not in dec, t
    dec[t]=v
fondues={'fils_declaration':'fils_messages','messages_declaration':'messages','demandes_declaration':'demandes_documents',
 'questions_dossier_declaration':'questions_dossier','ca3_societe':'declarations_fiscales','estimations_is_societe':'estimations_is'}
for a,b in fondues.items(): pose(a,'fondue dans '+b)
for t in 'comptes_bancaires_dossier operations_bancaires_dossier soldes_comptes_dossier_jour propositions_ecriture parametres_fiscaux_dossier'.split():
    pose(t,'retirée')
renom={'journaux_dossier':'journaux','comptes_dossier':'comptes','tiers_dossier':'tiers','exercices_dossier':'exercices',
 'clotures_exercice_dossier':'clotures_exercice','echeances_dossier':'echeances'}
societe='''ecritures lignes_ecriture periodes_comptables journaux_dossier comptes_dossier tiers_dossier lettrages lignes_lettrage
releves_bancaires rapprochements_bancaires exercices_dossier clotures_exercice_dossier fec_generes imports_ecritures travaux_inventaire
immobilisations annuites_amortissement declarations_fiscales valeurs_declaration echeances_dossier estimations_is formalites'''.split()
absorbe={'declarations_fiscales':'ca3_societe','estimations_is':'estimations_is_societe'}
for t in societe:
    v='passe à la société'
    if t in renom: v+=', devient '+renom[t]
    if t in absorbe: v+=' ; absorbe '+absorbe[t]
    pose(t,v)
lien='fils_messages messages demandes_documents questions_dossier pieces_jointes_cabinet lectures_fils'.split()
inv={'fils_messages':'fils_declaration','messages':'messages_declaration','demandes_documents':'demandes_declaration','questions_dossier':'questions_dossier_declaration'}
for t in lien: pose(t,'au lien (société cliente)'+(' ; absorbe '+inv[t] if t in inv else ''))
outils='''revisions_cycle visas_revision feuilles_travail points_en_suspens controles_revision
cycles_revision modeles_ecriture regles_affectation correspondances_liasse_cabinet
plaquettes attestations lettres_mission transmissions_edi paiements_sous_mandat
operations_juridiques travaux_conseil chronologies_controle foyers_fiscaux membres_foyer
dossiers_cabinet equipes_dossier missions_dossier taches_dossier temps_passes totaux_temps_jour honoraires_dossier honoraires_a_facturer
vigilances_lcbft beneficiaires_effectifs invitations_cabinet invitations_cabinet_etablissements pieces_dossier'''.split()
for t in outils: pose(t,'outil interne (reste au cabinet)'+(', réduite à ses fichiers propres' if t=='pieces_dossier' else ''))
pose('lignes_a_lettrer','reste au niveau Société seul')
assert len(fondues)+5==11 and len(societe)==22 and len(lien)==6 and len(outils)==32

def groupe(p):
    if p.startswith('etablissement/'): return 'A'
    if p.startswith(('societe/','commun/','technique','acces','site-public/')): return 'B'
    if p.startswith(('cabinet/','editeur/')): return 'C'
    raise ValueError(p)

# Fiches : colonnes et clés
cols, vise, sans_fiche, sans_bloc, non_lues = {}, {}, [], [], []
for t in sorted(names):
    f=FICHES+t+'.md'
    if not os.path.exists(f): sans_fiche.append(t); continue
    L=open(f,encoding='utf-8').read().split('\n')
    c=[]; dans=False
    for l in L:
        if l.startswith('| Colonne |'): dans=True; continue
        if dans:
            if not l.startswith('|'): dans=False; continue
            if re.match(r'^\|[\s:|-]+\|$',l): continue
            c+=re.findall(r'`([a-z0-9_]+)`',l.split('|')[1]) or [l.split('|')[1].strip()]
    cols[t]=c
    bloc=[]; dans=False; vu=False
    for l in L:
        if re.match(r'^- Clés étrangères',l): dans=vu=True; bloc.append(l); continue
        if dans:
            if l.startswith('- ') or l.startswith('#'): dans=False; continue
            bloc.append(l)
    if not vu: sans_bloc.append(t)
    cibles=[]
    for l in bloc:
        m=re.findall(r'→\s*`?([a-z0-9_.]+)`?\s*\(',l)
        if l.count('→')!=len(m): non_lues.append((t,l.strip()))
        cibles+=m
    vise[t]=sorted(set(cibles))
visee=collections.defaultdict(set)
for a,cs in vise.items():
    for b in cs: visee[b].add(a)

# Règles
sources=[('CLAUDE.md',REPO+'CLAUDE.md')]+[(os.path.basename(p),p) for p in sorted(glob.glob(REPO+'.claude/rules/*.md'))]
textes=[(n,open(p,encoding='utf-8').read().split('\n')) for n,p in sources]
def fmt(d): return '; '.join(f"{f}:{','.join(map(str,l))}" for f,l in d.items())
def cherche(nom, colonnes):
    mot_courant='_' not in nom
    base=r'(?<![\w./-])'+re.escape(nom)+r'(?![\w-]|\.md)'
    rx=re.compile(base)
    trouve, nu = {}, {}
    for f,L in textes:
        for i,l in enumerate(L,1):
            ok=False
            if mot_courant:
                for span in re.findall(r'`([^`]+)`',l):
                    for m in rx.finditer(span):
                        suite=re.match(r'\.(\w+)',span[m.end():])
                        # « nom.xxx » ne compte que si xxx est une colonne (sinon code d'autorisation)
                        if not suite or suite.group(1) in colonnes: ok=True
                if not ok and rx.search(re.sub(r'`[^`]*`','',l)): nu.setdefault(f,[]).append(i)
            else:
                ok=bool(rx.search(l))
            if ok: trouve.setdefault(f,[]).append(i)
    return trouve, nu
def regles(t):
    parts=[]
    tr,nu=cherche(t, set(cols.get(t,[])))
    if tr: parts.append(fmt(tr))
    if nu: parts.append('[nom nu, mot courant, à trier] '+fmt(nu))
    if t in renom:
        tr2,nu2=cherche(renom[t], set(cols.get(t,[])))
        if tr2: parts.append(f'[sous le nom {renom[t]}] '+fmt(tr2))
        if nu2: parts.append(f'[sous le nom {renom[t]}, nom nu, mot courant, à trier] '+fmt(nu2))
    return ' | '.join(parts) or 'nom jamais cité (ne veut pas dire sans règle)'

ent=['table','partie','niveau','etat','groupe','colonnes','vise_par_cle','visee_par','regles','decision_W31']
out=[]
for r in live:
    t=r['table']; fiche=t in cols
    out.append([t,r['partie'],r['niveau'],r['état'],groupe(r['partie']),
      str(len(cols[t])) if fiche else 'sans fiche',
      (', '.join(vise[t]) or 'aucune') if fiche else 'sans fiche',
      ', '.join(sorted(visee[t])) or 'aucune',
      regles(t), dec.get(t,'')])

# Tables absentes du plan que W31 demande (conception.md (d) ; releve-D.tsv l. 42)
PARTIES='societe/cloture-de-l-exercice | societe/tenue-de-l-exercice | societe/grand-livre-et-balance (à placer)'
def terme(rx, fichiers=None):
    d={}
    for f,L in textes:
        if fichiers and not f.startswith(fichiers): continue
        for i,l in enumerate(L,1):
            if re.search(rx,l,re.I): d.setdefault(f,[]).append(i)
    return '[terme français] '+fmt(d)
nouvelles=[('comptes_annuels',terme(r'comptes annuels')),
 ('liasses_preparees',terme(r'liasses? préparées?')),
 ('bilans_ouverture',terme(r'bilans? d.ouverture')),
 ('pieces_internes',terme(r'pièces? internes?')),
 ('documentation_comptable',terme(r'\bdocumentation\b',('comptabilite','isolation','conservation','production')))]
for t,reg in nouvelles:
    assert t not in names and not os.path.exists(FICHES+t+'.md')
    out.append([t,PARTIES,'Société','à ajouter','B','sans fiche','sans fiche','aucune',reg,'à ajouter au plan (nom proposé)'])

# Contrôles
assert len(live)==291 and len(names)==291 and len(out)==296
g=collections.Counter(o[4] for o in out); assert sum(g.values())==296
assert all(len(o)==len(ent) and not any('\t' in c or '\n' in c for c in o) for o in out)
with open(OUT,'w',encoding='utf-8') as f:
    for o in [ent]+out: f.write('\t'.join(o)+'\n')
par={o[0]:o for o in out}
for t in ('affectations','abonnements'): print(t, par[t][5], par[t][6])
print('groupes',dict(g))
print('sans fiche',len(sans_fiche))
print('sans bloc de clés',sans_bloc)
print('flèches non lues',non_lues)
print('cibles hors des vivantes',{b:sorted(a) for b,a in visee.items() if b not in names})
print('colonnes à 0',[t for t,c in cols.items() if not c])
print('doublons de colonnes',[t for t,c in cols.items() if len(c)!=len(set(c))])
for t in ('messages','comptes_dossier','factures','journaux_dossier'): print(t, par[t][8][:600])
for o in out[-5:]: print(o[0], o[8][:300])
sources_regles={r['table'] for r in live if r['source'].startswith('règles :')}
print('source règles sans ligne',[t for t in sources_regles if par[t][8].startswith('nom jamais')])
print('jamais cité',sum(o[8].startswith('nom jamais') for o in out))
print('connexions_bancaires/formules_abonnement retirées',[t in retirees for t in ('connexions_bancaires','formules_abonnement')])
