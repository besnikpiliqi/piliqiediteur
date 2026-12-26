"""Met les titres et les phrases du registre dans les pages déjà fabriquées, sans refaire les images."""
import csv,json,os
R='/tmp/claude-0/s/776445562285/scratchpad/'; D='/dev/shm/d/'; g={}
for x in csv.DictReader(open(R+'plan-parties/donnees/dossiers-ecrans.tsv',encoding='utf-8'),delimiter='\t'): g[(x['dossier'],int(x['numero']))]=x
for d in sorted(os.listdir(D)):
    f=D+d+'/ecrans.json'
    if not os.path.isfile(f): continue
    E=json.load(open(f,encoding='utf-8')); n=0
    for e in E:
        x=g[(d,e['n'])]; a=(e['t'],e.get('p','')); e['t']=x['titre']; e.pop('p',None)
        if x['phrase']: e['p']=x['phrase']
        n+=a!=(e['t'],e.get('p',''))
    open(f,'w',encoding='utf-8').write('[\n'+',\n'.join(json.dumps(r,ensure_ascii=False,separators=(',',':')) for r in E)+'\n]\n'); print(d,len(E),n)
