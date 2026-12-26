import re, glob, sys, json, os
R='/home/user/piliqiediteur'
M='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier'
files=sorted(glob.glob(R+'/.claude/rules/**/*.md',recursive=True))+[R+'/CLAUDE.md',R+'/.claude/feuille-de-route.md',M+'/1-cahier-des-charges.md',M+'/3-realisation.md',M+'/5-plan-de-construction.md']+sorted(glob.glob(M+'/2-base-de-donnees/*'))+sorted(glob.glob(M+'/9-site-public/*'))
strong=re.compile(r"(?i:formule)|\bEssentielle\b|[ÉE]tendue\b|\bSimple\b|\bComplète\b|Ce qu[\x27’]il vous faut")
_old=re.compile(r"formules?\b|Formules?\b|\bEssentielle\b|[ÉEé]tendue\b|\bEtendue\b|\bSimple\b|\bComplète\b|\bComplete\b|Ce qu.il vous faut|abonnements?[_-]formules|formule_|_formule|Formule|FORMULE", )
out=[]
for f in files:
    for i,l in enumerate(open(f,encoding='utf-8'),1):
        import unicodedata
        l=unicodedata.normalize('NFC',l)
        ms=list(strong.finditer(l))
        if ms: out.append((f,i,l.rstrip('\n'),[(m.start(),m.group()) for m in ms]))
print(len(files),'files',len(out),'lines')
from collections import Counter
c=Counter(o[0] for o in out)
for f,n in c.most_common(): print(n, f.replace(R+'/','').replace(M+'/','cahier/'), sum(len(o[3]) for o in out if o[0]==f), sum(len(o[2]) for o in out if o[0]==f))
json.dump(out,open(sys.argv[1],'w'),ensure_ascii=False)
