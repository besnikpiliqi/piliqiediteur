"""QM183 : pages de SAS Mobile Express qui comptent ou listent ses établissements ouverts (texte d'écran, hors annotation)."""
import re,html,glob,os,json,sys
EC='maquette/maquette-et-cahier/en-cours/'
def ecran(f):
    t=open(f,encoding='utf-8').read()
    t=re.sub(r'<aside\b[^>]*class="annotation.*?</aside>',' ',t,flags=re.S)
    t=re.sub(r'<(script|style)\b.*?</\1>',' ',t,flags=re.S)
    return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t)))
ME=re.compile(r'Mobile Express|MOBILE EXPRESS|005 569 900')
COMPTE=re.compile(r'(?:\b(?:4|quatre|5|cinq|3|trois)\s+établissements?\b|Établissements(?: comptés| ouverts)?\s+[3-5]\b|établissements? (?:ouverts|comptés)\s*:?\s*[3-5]\b)',re.I)
res=[]
for f in sorted(glob.glob(EC+'**/*.html',recursive=True)):
    pg=f[len(EC):]
    if '/depart-' in pg or os.path.basename(pg).startswith('depart-'): continue
    x=ecran(f)
    if not ME.search(x): continue
    cay='Cayenne · Centre' in x; sde='Saint-Denis · Centre' in x
    cpt=[m.group(0) for m in COMPTE.finditer(x)]
    if cay or sde or cpt:
        res.append((pg,cay,sde,cpt))
for r in res: print(r[0],'| CAY' if r[1] else '|','SDE' if r[2] else '',r[3][:6])
print(len(res))
