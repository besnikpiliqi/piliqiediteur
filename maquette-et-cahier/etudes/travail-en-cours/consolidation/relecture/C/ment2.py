import json,re
R='/tmp/claude-0/s/776445562285/scratchpad/consolidation/'
D='/home/user/piliqiediteur/.claude/rules/'
F="cabinets.md cabinet-hors-des-etablissements.md equipe-du-cabinet.md isolation-cabinets.md isolation-et-lectures.md isolation-espace-de-la-societe.md missions-du-cabinet.md production-comptable-du-cabinet.md echanges-cabinet-client.md".split()
pat=re.compile(r"(décision[^()]*?(?:du \d\d/\d\d/\d{4}|\d\d/\d\d/\d{4}[^)]*))")
def nl(dest):
    df,dl=dest.rsplit(':',1)
    return open(R+'nouveau/'+df,encoding='utf-8').read().split('\n')[int(dl)-1]
alltext={f:open(R+'nouveau/'+f,encoding='utf-8').read() for f in F}
for f in F:
    old=open(D+f,encoding='utf-8').read().split('\n')
    j=json.load(open(R+'journal/'+f+'.json'))
    for e in j['anciennes']:
        if e['etat'] in ('inchangée','déplacée'): continue
        o=old[e['ligne']-1]
        n=nl(e['nouvelle']) if e.get('nouvelle') else ''
        for m in pat.findall(o):
            if m not in n:
                where=[g for g in F if m in alltext[g]]
                print(f,e['ligne'],'->',e.get('nouvelle'),'| MENTION absente:',m[:90],'| ailleurs:',where[:3])
