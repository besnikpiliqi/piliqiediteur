import re,glob,html
doc=open('recherche-droit-et-deontologie.md',encoding='utf-8').read()
def norm(s):
    s=s.replace('’',"'").replace('\xa0',' ').replace('“','"').replace('”','"')
    s=re.sub(r'\s+',' ',s)
    s=s.replace('- ','-') 
    s=re.sub(r"\s*'\s*","'",s)
    s=re.sub(r'\s+([,.;:)\]»])',r'\1',s)
    s=re.sub(r'([(«])\s+',r'\1',s)
    return s.lower()
corp=''
for f in glob.glob('dl/*.txt'):
    t=open(f,encoding='utf-8',errors='replace').read()
    if f.endswith('reg.txt') or f.endswith('extr1.txt'):
        # drop margin notes and page footers of two-column layout
        lines=[]
        for l in t.split('\n'):
            if 'Réglementation de l' in l or 'Référentiel normatif OEC' in l or re.match(r'^\s*(Ordonnance n|Décret n)',l): continue
            l=re.sub(r'^(>> ?[^ ]+( ; [^ ]+)*|[A-ZÉ>][^ ]*( [^ ]+){0,3}?)\s{4,}','',l)
            lines.append(l.strip())
        t='\n'.join(l for l in lines if l)
    corp+=norm(t)+'\n'
quotes=re.findall(r'«\s*(.*?)\s*»',doc,flags=re.S)
for q in quotes:
    if len(q)<25: continue
    q2=re.sub(r'(^|\n)>\s?',' ',q)
    parts=[p.strip(' .') for p in re.split(r'\[\.\.\.\]',q2)]
    bad=[p for p in parts if len(p)>12 and norm(p).strip(' .') not in corp]
    if bad: print('NON TROUVE:',bad[0][:200])
