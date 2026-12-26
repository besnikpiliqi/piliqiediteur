import re,glob
pages=[p for p in glob.glob('images-module-*/*.html') if 'depart-' not in p]
n=0
for p in pages:
    s=open(p,encoding='utf-8').read()
    if 'title="R. Diallo · Vendeur' not in s: continue
    if '"g":"MTR"' not in s: continue
    w=re.search(r'<button aria-label="Menu du compte".*?</button>',s,re.S)
    bell=re.search(r'<button aria-label="Notifications".*?</button>',s,re.S)
    ten=re.search(r'<button class="fi-ten"[^>]*>',s)
    navm=re.search(r'<nav aria-label="Menu principal".*?</nav>',s,re.S)
    if not navm: continue
    ts=re.findall(r'data-r=\'\{[^}]*"t":"(\w+)"\}\'><svg.*?</svg><span class="nl">(.*?)</span>',navm.group(0),re.S)
    hb='badge' in (bell.group(0) if bell else '')
    print(p, hb, ten.group(0) if ten else None, [x for x in ts if x[1] in ('Caisse','Ma caisse','Mes notes de frais')])
    n+=1
    if n>14: break
