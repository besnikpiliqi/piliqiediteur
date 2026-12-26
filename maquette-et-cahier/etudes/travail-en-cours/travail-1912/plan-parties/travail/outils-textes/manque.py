import json,sys,glob,os,io,contextlib
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties/'
sys.argv=['x','zzz'] 
src=open(P+'outils/partie_controle.py',encoding='utf-8').read().split("\nids = sys.argv")[0]
g={'__file__':P+'outils/partie_controle.py'}; exec(compile(src,'c','exec'),g)
tot=0; tous={}
for f in sorted(glob.glob(P+'plan/*/*.md')):
    pid=os.path.relpath(f,P+'plan')[:-3]; d=g['controle'](pid)
    if not d: continue
    ec=json.load(open(P+'donnees/parties/'+pid+'.ecrans.json',encoding='utf-8'))['ecrans'] if os.path.exists(P+'donnees/parties/'+pid+'.ecrans.json') else {}
    ge=g['B'].gestes_et_liens(ec,pid)[0] if ec else {}
    print('\n##',pid)
    for x in d:
        if x.startswith('bouton sans ligne : '):
            b=x[20:]; print('  B',b,'|',str(ge[b])[:170]); tous.setdefault(b,[]).append(pid); tot+=1
        else: print('  !',x[:200])
print(tot,'boutons,',len(tous),'libellés')
