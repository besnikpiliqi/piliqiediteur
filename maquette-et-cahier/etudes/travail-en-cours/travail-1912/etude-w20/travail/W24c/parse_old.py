import re, html as H
def T(x): return re.sub(r'\s+',' ',H.unescape(re.sub(r'<[^>]+>',' ',x))).strip()
def parse(s):
    j=s.index('</p>',s.index('<p class="roles-ici13">'))+4
    c=s[j:s.rindex('</div></main>')]
    d={}
    # bandeau
    m=re.search(r'<div class="bandeau">.*?</div></div>',c,re.S)
    d['bandeau']=m.group(0) if m else None
    # tiles
    tiles=[]
    for m in re.finditer(r'<span class="chiffre__libelle">(.*?)</span><span class="chiffre__valeur">(.*?)</span><span class="chiffre__detail">(.*?)</span>',c):
        tiles.append(tuple(T(x) for x in m.groups()))
    d['tuiles']=tiles
    # grid
    g=[]
    for m in re.finditer(r'<div class="gc14__l"><b>(.*?)</b>(.*?)</div>(?=<div class="gc14__l"|<div class="gc14__leg|</div>)',c,re.S):
        cells=re.findall(r'<span class="gc14__c([^"]*)">(.*?)</span>',m.group(2))
        if len(cells)==12:
            g.append((T(m.group(1)),[x[1] for x in cells]))
    d['grille']=g
    # rows
    rows=[]
    for m in re.finditer(r'<div class="tab13__ligne" role="row">(.*?)</div></div>(?=<div class="tab13__ligne"|</div><div class="total14")',c,re.S):
        r=m.group(1)
        cells=re.findall(r'<div data-l="([^"]*)" role="cell">(.*?)(?=<div data-l=|$)',r,re.S)
        rows.append({k:v for k,v in cells})
    d['rows_raw']=rows
    m=re.search(r'<div class="total14">(.*?)</div>',c,re.S); d['total']=T(m.group(1)) if m else None
    d['content']=c
    return d
if __name__=='__main__':
    import sys,pprint
    s=open(sys.argv[1],encoding='utf-8').read()
    d=parse(s)
    pprint.pprint({k:v for k,v in d.items() if k not in('content','rows_raw')},width=200)
    for r in d['rows_raw']:
        print({k:T(v) for k,v in r.items()}, '| gestes:',re.findall(r'<a class="bouton[^>]*>(?:<svg.*?</svg>)?(.*?)</a>|<span class="geste-refuse13">(?:<svg.*?</svg>)?(.*?)</span>',r['Gestes'],re.S))
