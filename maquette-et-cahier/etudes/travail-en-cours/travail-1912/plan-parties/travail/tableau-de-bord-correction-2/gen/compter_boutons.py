import re, sys
tot_rel = tot_hors = ecrans = 0
for f in sys.argv[1:]:
    t = open(f, encoding='utf-8').read()
    ecrans += len(re.findall(r'^### \S+ · ', t, re.M))
    for m in re.finditer(r'^- ([A-Z][0-9a-z]*(?:·[a-z/-]+)?) \((\d+)\) :', t, re.M):
        tot_rel += int(m.group(2))
    for m in re.finditer(r'^- Dessinés hors du relevé \((\d+)\)', t, re.M):
        tot_hors += int(m.group(1))
print(f'écrans {ecrans} ; boutons du relevé {tot_rel} ; dessinés hors du relevé {tot_hors}')
