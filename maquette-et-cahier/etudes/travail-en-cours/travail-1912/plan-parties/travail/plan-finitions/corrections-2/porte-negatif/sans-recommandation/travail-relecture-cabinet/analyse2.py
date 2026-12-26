import csv, json
from collections import defaultdict, Counter
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
H='/tmp/claude-0/s/776445562285/scratchpad/historique/parties'
d=json.load(open(f'{P}/decoupage/cabinet.json'))
ecr={e['chemin']:e for e in csv.DictReader(open(f'{H}/ecrans-par-partie.tsv'),delimiter='\t')}
c=Counter()
for e in d['ecrans']:
    c[(ecr[e['chemin']]['partie proposée'], e['partie'])]+=1
for k,v in sorted(c.items()): print(k,v)
