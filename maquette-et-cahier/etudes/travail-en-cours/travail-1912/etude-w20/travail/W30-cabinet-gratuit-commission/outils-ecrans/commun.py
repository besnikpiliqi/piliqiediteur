import json,re
BASE="/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/"
d={}
for l in open(BASE+"W30-cabinet-gratuit-commission/outils-ecrans/textes.jsonl"):
    r=json.loads(l)
    if r["f"].startswith("en-cours/"): d[r["f"][9:]]=r
old={}
for f in d:
    a=f.split("/")
    if len(a)!=2: continue
    m=re.match(r"m([0-9]+[a-z]?)-(.*)",a[1]) or re.match(r"images-module-([0-9a-z]+?)-(.*)",a[1])
    if m and a[0] in ("images-module-1d","images-module-1c"):
        for c in ("images-module-"+m.group(1),"images-module-0"+m.group(1)):
            if c+"/"+m.group(2) in d: old[c+"/"+m.group(2)]=f
    m=re.match(r"images-remises-p1-p2-(.*)",a[1])
    if m and a[0]=="images-module-1d" and "images-remises-p1-p2/"+m.group(1) in d: old["images-remises-p1-p2/"+m.group(1)]=f
    m=re.match(r"F[0-9]+\.[0-9]+[a-z]?-(.*)",a[1])
    if m:
        for g in d:
            if g!=f and g.split("/")[-1]==m.group(1): old[g]=f
for f in d:
    if f.startswith("images-module-2d/") and "images-module-2c/"+f.split("/")[1] in d: old["images-module-2c/"+f.split("/")[1]]=f
    if f.startswith("images-module-1d/m2d-") and "images-module-1d/m2c-"+f.split("/m2d-")[1] in d: old["images-module-1d/m2c-"+f.split("/m2d-")[1]]=f
cur={f:r for f,r in d.items() if f not in old and "/depart-" not in f and not f.endswith("index.html") and not f.startswith("essai-") and "page-de-revue" not in f}
def base(f):
    b=f.split("/")[-1][:-5]
    while True:
        n=re.sub(r"^(images-module-[0-9a-z]+-|images-remises-p1-p2-|m[0-9]+[a-z]?-|F[0-9]+\.[0-9]+[a-z]?-)","",b,count=1)
        if n==b: return b
        b=n
def T(r): return re.sub(r"\s+"," ",r["v"]+" "+r["c"])
