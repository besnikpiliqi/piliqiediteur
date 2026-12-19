# usage: python3 -I liste_lot.py <plan.json> <lot> [<lot>...] --lisez <LISEZMOI...> -o <sortie>
import json, subprocess, sys, os
args=sys.argv[1:]
out=args[args.index('-o')+1]; args=args[:args.index('-o')]
lis=[]
if '--lisez' in args:
    i=args.index('--lisez'); lis=args[i+1:]; args=args[:i]
plan=json.load(open(args[0])); lots=args[1:]
W='/tmp/claude-0/s/776445562285/scratchpad/maquette'
EC='maquette-et-cahier/en-cours/'
st=subprocess.run(['git','-C',W,'status','--porcelain','-uall','--',EC],capture_output=True,text=True).stdout.splitlines()
chg={l[3:] for l in st}
pages=[]
for lot in lots: pages+= [e['page'] for e in plan['lots'][lot]]
paths=[]; manque=[]; inchange=[]
for p in pages:
    stem=EC+p[:-5]
    for f in [EC+p]+[f'{stem}-{t}-{w}.webp' for t in ('clair','sombre') for w in (1280,390)]:
        if not os.path.exists(os.path.join(W,f)): manque.append(f)
        elif f not in chg: inchange.append(f)
        else: paths.append(f)
for l in lis:
    f=EC+l
    if f in chg: paths.append(f)
    else: manque.append(f+' (LISEZMOI pas changé ou absent)')
print('pages',len(pages),'chemins',len(paths),'manquants',len(manque),'inchangés',len(inchange))
for m in manque: print('MANQUE',m)
for m in inchange: print('INCHANGE',m)
open(out,'w').write('\n'.join(paths)+'\n')
