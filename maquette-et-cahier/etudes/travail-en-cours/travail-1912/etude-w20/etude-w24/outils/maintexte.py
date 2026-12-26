import re,sys,html
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def txt(x): return html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',x))).strip()
n=int(sys.argv[1]); a0=sys.argv[2]
for p in sys.argv[3:]:
    s=open(EC+p,encoding='utf-8').read()
    a=re.search(r'<aside class="annotation".*?</aside>',s,re.S)
    if a: s=s[:a.start()]+s[a.end():]
    mm=re.search(r'<main[^>]*>(.*)</main>',s,re.S)
    t=txt(mm.group(1) if mm else s)
    i=t.find(a0) if a0!='-' else 0
    print('=====',p,len(t)); print(t[max(i,0):max(i,0)+n])
