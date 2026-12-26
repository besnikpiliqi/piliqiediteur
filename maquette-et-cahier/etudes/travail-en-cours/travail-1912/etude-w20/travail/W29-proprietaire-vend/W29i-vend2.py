import re,glob,json
cible=['Tableau de bord','La société','#Ventes','Caisse','Clients','Devis','Factures','Avoirs','Paiements','Ma caisse','#Catalogue','Produits','Services','Mes notes de frais']
out=[]
for p in sorted(glob.glob('images-module-*/*.html')):
    if 'depart-' in p: continue
    s=open(p,encoding='utf-8').read()
    if 'title="R. Diallo · Vendeur' not in s or '"g":"MTR"' not in s: continue
    navm=re.search(r'<nav aria-label="Menu principal".*?</nav>',s,re.S)
    if not navm: continue
    m=[('#'+b) if b else a for a,b in re.findall(r'class="nl"[^>]*>(.*?)</span>|class="ng"[^>]*>(.*?)</div>',navm.group(0),re.S)]
    if m==cible and 'data-r=' in navm.group(0):
        out.append(p)
print(len(out)); print(out[:10])
if out:
    s=open(out[0],encoding='utf-8').read()
    navm=re.search(r'<nav aria-label="Menu principal".*?</nav>',s,re.S)
    print(re.sub(r'<svg\b.*?</svg>','<svg/>',navm.group(0),flags=re.S))
