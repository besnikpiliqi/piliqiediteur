import re, sys, unicodedata
R='/tmp/claude-0/s/776445562285/scratchpad/consolidation/'
old=[open('/home/user/piliqiediteur/.claude/rules/'+f,encoding='utf-8').read() for f in ('abonnements.md','abonnements-formules.md')]
new=[open(R+'nouveau/'+f,encoding='utf-8').read() for f in ('abonnements.md','abonnements-formules.md')]
def norm(t):
    t=unicodedata.normalize('NFC',t).replace('\u2019',"'")
    return re.sub(r'\s+',' ',t).strip().lower()
N=norm('\n'.join(new))
seen=set()
for oi,o in enumerate(old):
    for ln,line in enumerate(o.split('\n'),1):
        for c in re.split(r' ; |\. |: ', line):
            c=norm(c.strip(' -.'))
            c=re.sub(r'\(décision[^)]*\)','',c).strip(' .')
            c=re.sub(r'elle remplace.*','',c).strip(' .')
            if len(c)<25 or c in seen: continue
            seen.add(c)
            if c not in N:
                print(['ab','fo'][oi], ln, '|', c[:220])
