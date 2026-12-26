# Porte de la vague C. Usage : python3 -I porte_c.py <lot…> ; code 1 tant qu'il reste un défaut
import re, csv, os, sys, subprocess
SC='/tmp/claude-0/s/776445562285/scratchpad/'; MQ=SC+'maquette/'; EC=MQ+'maquette-et-cahier/en-cours/'; RG='/home/user/piliqiediteur/.claude/rules/'
REF='406e1970'
T=list(csv.DictReader(open(SC+'etude-w20/travail/ecrans-vagues/vague-c-table.tsv',encoding='utf8'),delimiter='\t'))
RET={r['page_vivante'] for r in T if r['sorte']=='retirer'}
regles={}
def ligne(f,n):
    if f not in regles:
        try: regles[f]=open(RG+f,encoding='utf8').read().split('\n')
        except OSError: regles[f]=[]
    return 0<n<=len(regles[f]) and regles[f][n-1].strip()!=''
MOTS=['Mon cabinet','Cabinet comptable','Nouveau dossier','Non relié','Espace relié','API et webhooks','À traiter','dossiers non liés','magasin','Magasin','Proposé · cahier des charges']
def nav(s):
    m=re.search(r'<nav\b[^>]*id="side".*?</nav>',s,re.S); return m[0] if m else ''
tot=0
for lot in sys.argv[1:]:
    D=[]; L=[r for r in T if r['lot']==lot and r['sorte']!='retirer']
    if not L: print('lot inconnu',lot); tot+=1
    for r in L:
        ps=[r['page_vivante']]+r['variantes_a_corriger'].split()
        for p in ps:
            c=EC+p
            if not os.path.exists(c): D.append((p,'à dessiner')); continue
            s=open(c,encoding='utf8').read()
            if r['sorte']!='nouvelle':
                a=subprocess.run(['git','-C',MQ,'show',REF+':maquette-et-cahier/en-cours/'+p],capture_output=True).stdout.decode('utf8')
                if a==s: D.append((p,'à dessiner')); continue
            if r['sorte']=='index':
                for q in RET:
                    if os.path.basename(q) in s: D.append((p,'cite une page retirée : '+q))
                for x in re.findall(r'(?:href|src)="([^"#:]+\.(?:html|webp|png))"',s):
                    if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(c),x))): D.append((p,'lien mort : '+x))
                continue
            for sf in ('-clair-1280','-clair-390','-sombre-1280','-sombre-390'):
                w=c[:-5]+sf+'.webp'
                if not os.path.exists(w): D.append((p,'image absente '+sf))
                elif os.path.getmtime(w)<os.path.getmtime(c): D.append((p,'image plus ancienne que la page '+sf))
            b=re.search(r'<aside class="annotation".*?</aside>',s,re.S)
            v=re.sub(r'<(script|style|svg)\b.*?</\1>|<aside class="annotation".*?</aside>','',s,flags=re.S)
            v=re.sub(r'\s+',' ',re.sub('<[^>]*>',' ',v)).replace('\u00a0',' ')
            for m in MOTS:
                if m in v and '« '+m+' »' not in r['quoi_faire'] and not (m=='À traiter' and re.search(r'/(NC3-|X9\.|.*-X9\.)',p)): D.append((p,'mot à ôter : '+m+' … '+v[max(0,v.find(m)-40):v.find(m)+50]))
            if re.search(r'\b[\w-]+\.md\b',v): D.append((p,'règle citée hors de la bande'))
            if not b: D.append((p,'sans bande'))
            else:
                t=re.sub(r'\s+',' ',re.sub('<[^>]*>','',b[0])).replace('\u00a0',' ')
                for m in re.findall(r'<b>\s*(Changé|Ajout|Ajouté|Nouveau|Retiré|Ôté)\b',b[0]): D.append((p,'bande : ligne « %s »'%m))
                cit=re.findall(r'([\w-]+\.md)\s*(?:l\.|ligne|:)\s*(\d+)',t)
                if not cit: D.append((p,'bande sans règle'))
                for f,n in cit:
                    if not ligne(f,int(n)): D.append((p,'citation morte : %s l. %s'%(f,n)))
            if 'Espace du cabinet' in v or 'Expert-comptable déclaré</span>' in s[:20000]: D.append((p,'ancien en-tête'))
            if re.search(r'(?<![\w.])[\w.+-]+@(?!exemple|example|[\w-]+\.example|[\w-]+\.exemple)[\w-]+\.(?:fr|com|net|org)\b',v): D.append((p,'adresse e-mail réelle'))
    reste=[d for d in D if d[1]=='à dessiner']; faux=[d for d in D if d[1]!='à dessiner']
    print('==',lot,':',len(faux),'défaut(s),',len(reste),'à dessiner'); tot+=len(D)
    for d in faux+reste: print('-',d[0],'|',d[1])
sys.exit(1 if tot else 0)
