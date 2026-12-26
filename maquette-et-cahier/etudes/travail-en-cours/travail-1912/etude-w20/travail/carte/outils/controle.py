import re,sys,json,importlib
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte/outils')
from charger import pages, norm
B='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte'
P={p['f'][9:]:p for p in pages()}
d=json.load(open(B+'/releve-ecrans.json'))
FORM=re.compile(r'(?i:formules?\b)|\bSimple\b(?= ·| 13)|\bEssentielle\b|\bÉtendue\b|\bComplète\b')
AMT=re.compile(r'(?<![\d ])(308,12|261,20|256,77|245,00|287,70|294,00|270,00|303,08|245,28|100,80|143,08|58,80|103,20|199,70|846,60|1 015,92|805,80|70,55|948,00|235,00|250,00|84,00|79,00|99,00|118,80|65,00|54,51|320,00|190,00|49,00|54,00|20,00) ?€')
def extraits(ch):
    p=P[ch]; t=norm(p['v']).replace('\u202f',' ').replace('\xa0',' ')
    f=[l.strip()[:150] for l in t.split('\n') if FORM.search(l)]
    a=sorted(set(m.group(1) for m in AMT.finditer(t)))
    return f,a
mode=sys.argv[1]
seen=set()
for e in d['ecrans']:
    if e['zone']=='site public' : continue
    f,a=extraits(e['chemin'])
    court=e['chemin'].replace('images-module-','m')[:75]
    if mode=='a' and e['action']=='modifier' and not f and not a:
        other=[l.strip()[:110] for l in P[e['chemin']]['v'].split('\n') if re.search(r'€ HT|TTC|[Aa]bonnement|forfait|PILIQI',l)][:3]
        print(court,'|',e['famille'],'|',other)
    if mode=='b' and e['action']=='aucun changement' and (f or a):
        print(court,'|',f[:2],a[:6])
