import re, sys, collections
t = open(sys.argv[1], encoding='utf-8').read()
cat, ecr = t.split('\n### ', 1)
rel = collections.Counter(); hors = collections.Counter()
for l in ('### ' + ecr).split('\n'):
    m = re.match(r'- ([A-Z]\d*[a-z]?|X\S*) \((\d+)\) : ', l)
    if m and not l.startswith('- Pages'):
        rel[m.group(1)] += int(m.group(2))
    if l.startswith('- Dessinés hors du relevé'):
        for n, c in re.findall(r'×(\d+) \(([A-Z]\d*[a-z]?)', l):
            hors[c] += int(n)
print('relevé', sum(rel.values()), 'hors', sum(hors.values()))
# catalogue
for l in cat.split('\n'):
    m = re.match(r'\| ([A-Z]\S*(?: à [A-Z]\S*)?) \| (.*?) \|', l)
    if not m: continue
    nums = re.findall(r' (\d+)(?: \+ (\d+))?$', m.group(2))
    print(m.group(1), m.group(2)[-25:], nums)
print(sorted(rel.items())); print(sorted(hors.items()))
