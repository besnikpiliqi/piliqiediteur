import sys,json,re,html; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20l')
from lib import *
d=json.load(open(W+'lots/W20l.json')); L=d if isinstance(d,list) else d['ecrans']
SORTE={'E001':'fenêtre','E002':'fenêtre','E021':'fenêtre','E068':'fenêtre','E113':'fenêtre','E152':'après','E153':'après','E253':'fenêtre','E254':'fenêtre','E110':'aperçu','E240':'après','E241':'après','E242':'après'}
rows=[]
for e in L:
    I=e['id']
    for suf in ('','-apres'):
        n=e['page_nouvelle']+suf
        p=EC+e['dossier']+'/'+n+'.html'
        if not os.path.exists(p): continue
        s=open(p,encoding='utf-8').read()
        t=re.search(r'<title>(.*?)</title>',s).group(1).replace(' · PILIQI','')
        a=ASIDE_RE.search(s).group(0)
        li=re.findall(r'<li>(.*?)</li>',a,re.S)
        nv=[x for x in li if 'marque--nouveau' in x][0]
        txt=html.unescape(re.sub(r'<[^>]+>','',nv)).replace('Nouvel écran · ','',1).strip()
        m=re.match(r'(.*) \(([^()]*)\)\.?$',txt,re.S)
        quoi,regle=(m.group(1),m.group(2)) if m else (txt,'')
        sorte='après' if suf else SORTE.get(I,'menu')
        c=e['depart']['compte']
        rows.append((I,e['dossier'],n,t,c,sorte,quoi.replace('|','/'),regle))
out=['# Lot W20l · Fenêtres, états suivants et écrans de menu manquants (charges, devis, observateur de l’établissement)','',
'Pages nouvelles dessinées pour que chaque bouton mène à un écran : fenêtres et états « après » du module 10 (charges, crédit de TVA, nomination d’un administrateur), fiches et aperçu du module 07 (devis refusé ou transformé, PDF d’un avoir, guichet unique) et sept écrans de menu du compte Observateur C. Morel, en lecture seule. Chaque page est une copie de sa page de départ, jamais modifiée ; le bandeau d’annotation dit ce qui est nouveau. Les données d’exemple inventées restent cohérentes dans chaque écran.','',
'| Id | Dossier | Page | Titre | Compte | Sorte | Ce qui se montre | Règles |','|---|---|---|---|---|---|---|---|']
for r in rows:
    out.append('| '+' | '.join([r[0],r[1],r[2],r[3],r[4],r[5],r[6],r[7]])+' |')
open(EC+'images-module-1d/LISEZMOI-ECH-W20l.md','w',encoding='utf-8').write('\n'.join(out)+'\n')
print(len(rows))
