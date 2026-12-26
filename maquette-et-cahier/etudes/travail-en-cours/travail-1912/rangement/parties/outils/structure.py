import sys, os, re, glob
rules = sys.argv[1]
out = []
tot = {0:0,1:0,2:0,3:0,'h':0,'p':0}
for f in sorted(glob.glob(os.path.join(rules, '*.md'))):
    fm = False
    for i, l in enumerate(open(f, encoding='utf-8').read().split('\n'), 1):
        if i == 1 and l.strip() == '---': fm = True; continue
        if fm:
            if l.strip() == '---': fm = False
            continue
        if not l.strip(): continue
        if l.startswith('#'): tot['h'] += 1; continue
        m = re.match(r'^( *)[-*] ', l)
        if m:
            d = len(m.group(1)) // 2
            tot[min(d,3)] += 1
        else:
            tot['p'] += 1
print(tot)
