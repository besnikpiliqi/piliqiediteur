import json, sys, os, re
B='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W27/'
T=json.load(open(B+'outils/textes.json'))
r=json.load(open(B+'outils2/inv.json'))
parties=sys.argv[1].split(',')
out=sys.argv[2]
with open(out,'w') as f:
    for p,v in sorted(r.items()):
        if v['partie'] in parties:
            t=T[p]
            f.write('\n\n######## '+p+' | '+v['partie']+' | '+v['titre']+'\n')
            f.write(re.sub(r'\n',' ¶ ',t))
print(out, os.path.getsize(out))
