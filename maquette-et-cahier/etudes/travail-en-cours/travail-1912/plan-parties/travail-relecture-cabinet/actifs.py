import csv, json, re, html, sys
M='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/'
H='/tmp/claude-0/s/776445562285/scratchpad/historique/parties'
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
d=json.load(open(f'{P}/decoupage/cabinet.json'))
E={e['chemin']:e for e in csv.DictReader(open(H+'/ecrans-par-partie.tsv'),delimiter='\t')}
def info(ch):
    try: t=open(M+ch,encoding='utf-8').read()
    except Exception as ex: return ('ERR','','','')
    bars=re.findall(r'<div class="filtres">(.*?)</div>',t,re.S)
    dos='';sub=''
    for b in bars:
        btns=re.findall(r'<button class="filtre( filtre--actif)?"[^>]*>(.*?)</button>',b,re.S)
        labs=[re.sub('<[^>]+>','',x[1]).strip() for x in btns]
        act=[re.sub('<[^>]+>','',x[1]).strip() for x in btns if x[0]]
        if 'Synthèse' in labs and 'Fiche' in labs:
            dos=act[0] if act else '(aucun)'
        elif not sub and act:
            sub=act[0]+' ['+'/'.join(labs[:4])+']'
    h1=re.findall(r'<h1[^>]*>(.*?)</h1>',t,re.S)
    h1=html.unescape(re.sub('<[^>]+>','',h1[0]).strip()) if h1 else ''
    nav=re.findall(r'aria-current="page"[^>]*>(.*?)</a>',t,re.S)
    nav=html.unescape(re.sub('<[^>]+>','',nav[0]).strip())[:40] if nav else ''
    return (dos,sub[:70],h1[:60],nav)
out=[]
for e in d['ecrans']:
    x=E[e['chemin']]
    i=info(e['chemin'])
    out.append((x['partie proposée'],e['partie'],x['code'],x['titre'][:60])+i+(e['chemin'].split('/')[-1][:60],))
out.sort()
for o in out: print(' | '.join(o))
