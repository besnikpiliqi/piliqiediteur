import re,sys
C='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/2-base-de-donnees'
S='/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/etablissement'
def cahier(t):
    cc={}
    for l in open(f'{C}/{t}.md',encoding='utf-8'):
        m=re.match(r'^\| `([a-z_0-9]+)` \| ([^|]+)\| ([^|]+)\| ([^|]+)\| (.*)\|$',l.rstrip('\n'))
        if m: cc[m.group(1)]=(m.group(2).strip(),m.group(3).strip(),m.group(4).strip())
    return cc
def fiche(t,fic):
    d=open(f'{S}/{fic}',encoding='utf-8').read()
    i=d.index(f'\n### {t}\n'); j=d.find('\n### ',i+5); f=d[i:j if j>0 else None]
    rows=[l for l in f.split('\n') if l.startswith('| ') and not l.startswith('| Colonne') and not l.startswith('|---')]
    return rows
for t,fic in [('factures','factures.donnees.md'),('lignes_facture','factures.donnees-2.md'),('preuves_operation','factures.donnees-2.md'),('bordereaux_detaxe','factures.donnees-2.md'),('sequences_documents','factures.donnees.md'),('visas_detaxe','factures.donnees-2.md'),('annulations_preuve_operation','factures.donnees-2.md'),('annulations_bordereau_detaxe','factures.donnees-2.md')]:
    try: cc=cahier(t)
    except FileNotFoundError: print('pas de fiche cahier',t); continue
    rows=fiche(t,fic)
    print(f'===== {t}')
    for n,(ty,nul,de) in cc.items():
        hit=[r for r in rows if re.search(r'(^\| |[ ,(])'+n+r'\b',r.split('|')[1]+' ') or re.search(r'\b'+n+r'\b',r.split('|')[1])]
        if not hit: print(f'  {n:32} cahier {ty} nul={nul} déf={de} | ABSENTE du tableau'); continue
        r=hit[0]; cells=[x.strip() for x in r.split('|')[1:-1]]
        m=re.search(n+r'\s*\(([^)]*)\)',cells[0])
        lng=m.group(1) if m else ''
        clen=re.search(r'\((\d+)\)',ty)
        plen=re.findall(r'≤ ?(\d[\d ]*)',lng+' '+(cells[3] if len(cells)>3 else ''))
        print(f'  {n:32} cahier {ty:18} nul={nul:3} déf={de:12} | plan {cells[1][:22]:22} | {cells[2][:40]:40} | {lng[:20]} | {" ".join(cells[3:4])[:90]}')
