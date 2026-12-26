import json,re,unicodedata
out=json.load(open('out_tmp.json'))
def norm(s): return unicodedata.normalize('NFC',s)
cov={(o['fichier'],o['ligne']) for o in out}
R='/home/user/piliqiediteur'; C='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier'
def key(f):
    if f.startswith('/'): return f
    for b in (R+'/',R+'/.claude/rules/',R+'/.claude/',C+'/'):
        import os
        if os.path.exists(b+f): return b+f
    return f
h=json.load(open('hits.json'))
miss=[x for x in h if (key(x[0]),x[1]) not in cov]
print(len(h),len(miss))
import collections
print(collections.Counter(x[0] for x in miss))
json.dump(miss,open('miss.json','w'),ensure_ascii=False)
