import json, sys
R='/tmp/claude-0/s/776445562285/scratchpad/consolidation/'
f=sys.argv[1]
j=json.load(open(R+'journal/'+f+'.json'))
old=open('/home/user/piliqiediteur/.claude/rules/'+f).read().split('\n')
def nl(fn):
    return open(R+'nouveau/'+fn).read().split('\n')
cache={}
for e in j['anciennes']:
    if e['etat']=='inchangée': continue
    print('---- ANC l.%d [%s] S=%s -> %s'%(e['ligne'],e['etat'],e.get('S'),e.get('nouvelle')))
    print('  OLD:',old[e['ligne']-1])
    if e.get('nouvelle'):
        fn,l=e['nouvelle'].rsplit(':',1)
        cache.setdefault(fn,nl(fn))
        print('  NEW:',cache[fn][int(l)-1])
    if e.get('disparait'): print('  DISP:',e['disparait'])
for e in j.get('nouvelles_sans_ancienne',[]):
    fn,l=e['nouvelle'].rsplit(':',1)
    cache.setdefault(fn,nl(fn))
    print('++++ NEW %s S=%s'%(e['nouvelle'],e.get('S')))
    print('  ',cache[fn][int(l)-1])
