import re
p="/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte/releve-plan-et-tables.md"
s=open(p).read()
s=s.replace("- **L-33 Plan lui-même.**","- **L-TMP Plan lui-même.**")
s=s.replace("- **L-34 L53 à L66","- **L-33 L53 à L66").replace("(L-34)","(L-33)")
s=s.replace("- **L-TMP Plan lui-même.**","- **L-34 Plan lui-même.**")
m=re.search(r"- \*\*X-10\*\*.*\n- \*\*X-11\*\*.*\n",s); bloc=m.group(0); s=s.replace(bloc,"")
s=s.rstrip("\n")+"\n"+bloc
old="- **P-06 commun/espace-de-l-editeur** : fiche de la société (fonctions au lieu de formule), geste à deux."
assert old in s
s=s.replace(old,"- **P-06 commun/espace-de-l-editeur et commun/ouvertures-de-l-editeur** : fiche de la société (fonctions et caisses au lieu de formule), geste à deux.")
open(p,"w").write(s)
