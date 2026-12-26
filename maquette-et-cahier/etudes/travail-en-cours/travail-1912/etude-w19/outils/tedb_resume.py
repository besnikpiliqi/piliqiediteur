import sys,re,collections
t=open(sys.argv[1],encoding='utf-8').read()
res=re.findall(r'<vatRateResults>(.*?)</vatRateResults>',t,re.S)
std={}
cats=collections.defaultdict(set)
for r in res:
    ms=re.search(r'<memberState>(.*?)</memberState>',r).group(1)
    ty=re.search(r'<type>(.*?)</type>',r).group(1)
    rt=re.search(r'<rate><type>(.*?)</type>(?:<value>(.*?)</value>)?</rate>',r)
    so=re.search(r'<situationOn>(.*?)</situationOn>',r).group(1)
    cat=re.search(r'<category><identifier>(.*?)</identifier>',r)
    cat=cat.group(1) if cat else '-'
    if ty=='STANDARD':
        std[ms]=(rt.group(2),so)
    else:
        cats[(ms,cat)].add((rt.group(1),rt.group(2),so[:10]))
for ms,v in sorted(std.items()): print('STANDARD',ms,v)
want=sys.argv[2:] or ['BOOKS','FOODSTUFFS','CHILDREN_CAR_SEATS','PHARMACEUTICAL_PRODUCTS','NEWSPAPERS','BICYCLES','REPAIR','DOMESTIC_CARE']
for (ms,cat),s in sorted(cats.items()):
    if cat in want: print(ms,cat,sorted(s))
