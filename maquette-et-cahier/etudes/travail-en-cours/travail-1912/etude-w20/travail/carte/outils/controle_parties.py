import re
from collections import defaultdict
base="/tmp/claude-0/s/776445562285/scratchpad/"
kw=re.compile(r"\bformules?\b|\babonnements?\b|\bSimple\b|Essentielle|Étendue|Complète")
hit=defaultdict(list)
for f in ("regles-par-partie.tsv","ecrans-par-partie.tsv"):
    for l in open(base+"plan-parties/donnees/"+f):
        c=l.rstrip("\n").split("\t")
        parts=[x for x in c if re.match(r"^(acces|commun|cabinet|societe|etablissement|editeur|site-public)/[a-z0-9-]+$",x)]
        if parts and kw.search(l) and "abonnements" not in c[0]:
            m=kw.search(l)
            hit[parts[0]].append((f[:6],l[max(0,m.start()-60):m.end()+60].strip().replace("\t"," | ")))
R=open(base+"etude-w20/travail/carte/releve-plan-et-tables.md").read()
lignes="\n".join(x for x in R.split("\n") if re.match(r"^- \*\*[PFX]-",x) or re.match(r"^\| \*\*F-",x))
for k in sorted(hit):
    if k not in lignes and not re.search(r"(?<![a-z-])"+re.escape(k.split("/")[1])+r"(?![a-z-])",lignes):
        print("##",k,len(hit[k]))
        for a,t in hit[k][:2]: print("    ",a,t[:200])
