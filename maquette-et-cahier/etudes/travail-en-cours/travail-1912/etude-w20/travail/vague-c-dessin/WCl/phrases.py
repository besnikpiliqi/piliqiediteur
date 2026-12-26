# chaque phrase « … » des quoi_faire doit se lire sur sa page (apostrophes et espaces normalisées)
import re,html,csv
SC='/tmp/claude-0/s/776445562285/scratchpad/'
lignes=open(SC+'etude-w20/travail/ecrans-vagues/vague-c-table.tsv',encoding='utf8').read().split('\n')
h=lignes[0].split('\t'); print(h)
def norm(t): return re.sub(r'\s+',' ',html.unescape(t).replace('’',"'").replace('\xa0',' ').replace('\u202f',' ')).strip()
for l in lignes[1:]:
    c=dict(zip(h,l.split('\t')))
    if c.get('lot')!='WCl' or 'retirer' in l.split('\t')[:6]: continue
    q=c['quoi_faire']
    f=[x for x in l.split('\t') if x.endswith('.html')]
    for p in f[:1]:
        import os
        path=SC+'maquette/maquette-et-cahier/en-cours/'+p
        if not os.path.exists(path): print('?',p); continue
        s=open(path).read()
        s=re.sub(r'<(script|style|svg)\b.*?</\1>','',s,flags=re.S)
        t=norm(re.sub(r'<[^>]+>',' ',s))
        for ph in re.findall(r'«\s*((?:[^«»]|«[^«»]*»)+?)\s*»',q):
            n=norm(ph)
            if n not in t and norm(re.sub(r'<[^>]+>','',s)).find(n)<0: print(p.split('/')[-1][:50],'| absente :',n)
