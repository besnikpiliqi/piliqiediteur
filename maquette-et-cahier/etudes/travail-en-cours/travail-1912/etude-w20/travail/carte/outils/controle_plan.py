import re, json
from collections import Counter
base="/tmp/claude-0/s/776445562285/scratchpad/"
R=open(base+"etude-w20/travail/carte/releve-plan-et-tables.md").read()
L=open(base+"maquette/maquette-et-cahier/cahier/5-plan-de-construction.md").read().split("\n")
cur=None;B={}
for l in L:
    m=re.match(r"#### (L\d+|CT\d+)",l)
    if m: cur=m.group(1);B[cur]=[]
    elif re.match(r"#{1,3} ",l): cur=None
    if cur: B[cur].append(l)
nommes=set(re.findall(r"\b(?:L\d+|CT\d+)\b",R))
kw=r"formule|abonnement|\bSimple\b|Essentielle|Étendue|Complète|[Cc]aisse"
print("lots absents:",[k for k,v in B.items() if any(re.search(kw,x) for x in v) and k not in nommes])
T=json.load(open(base+"plan-parties/donnees/tables.json"))["tables"]
print("tables absentes:",[t["table"] for t in T if re.search(r"formules?_|abonnement|facture(s)?_editeur",json.dumps(t,ensure_ascii=False),re.I) and t["table"] not in R])
P=json.load(open(base+"plan-parties/donnees/parties.json"))["parties"]
print("parties absentes:",[k for k,v in P.items() if re.search(r"formule|abonnement",json.dumps([v.get(x) for x in("titre","description","boutons","tables","paths")],ensure_ascii=False),re.I) and k not in R and k.split("/")[1] not in R])
ids=re.findall(r"^(?:- |\| )\*\*([DFTLPEQX]-\d\d)",R,re.M)
print(len(ids),len(set(ids)),Counter(i[0] for i in ids))
