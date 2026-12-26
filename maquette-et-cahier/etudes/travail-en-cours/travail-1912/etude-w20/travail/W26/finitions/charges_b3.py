import re,html,sys
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def txt(h): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<svg.*?</svg>','',h,flags=re.S)))).strip()
def lignes(f):
    s=open(EC+f,encoding='utf-8').read()
    b=s[s.find('<body'):]
    m=re.search(r'<aside class="annotation".*?</aside>',b,re.S)
    if m: b=b.replace(m.group(0),'')
    out=[]
    for tr in re.findall(r'<tr\b[^>]*>(.*?)</tr>',b,re.S):
        cells=[txt(c) for c in re.findall(r'<t[dh]\b[^>]*>(.*?)</t[dh]>',tr,re.S)]
        j=' | '.join(cells)
        if 'Pièce du' in j or 'N°' in j:
            out.append(cells)
    return out
for f in sys.argv[1:]:
    L=lignes(f)
    av=[c for c in L if any(x.startswith('! À valider') or x=='! À valider' or 'À valider' in x[:14] for x in c)]
    def tva(c):
        nums=[x for x in c if re.fullmatch(r'-?[\d ]+,\d\d €',x)]
        return nums
    print('==',f.split('/')[-1],'lignes',len(L),'à valider',len(av))
    for c in av: print('   ',[x[:40] for x in c][:9])
