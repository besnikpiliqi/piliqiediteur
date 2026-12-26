import re,sys,collections
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
s=open(EC+sys.argv[1],encoding='utf8').read()
m=re.search(r'<div class="carte15">.*?<ul class="liste13">(.*?)</ul>',s,re.S)
L=re.findall(r'<li.*?</li>',m[1],re.S)
print('lignes',len(L))
c=collections.Counter(); ic=collections.Counter()
for i,l in enumerate(L):
    k=re.search(r'liste13__icone(?: liste13__icone--(\w+))?',l); ic[k[1]]+=1
    t=re.sub('<[^>]+>',' ',l); t=re.sub(r'\s+',' ',t).strip()
    code=re.search(r'class="code13">(\d+)',l)
    c[code[1] if code else None]+=1
    print(i,k[1],code[1] if code else '-',t[:130], 'data' if 'data-' in l[:80] else '')
print(c,ic)
