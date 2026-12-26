import sys, re, glob
# usage: ctx.py PATTERN WIDTH files...
pat = re.compile(sys.argv[1], re.I)
w = int(sys.argv[2])
for f in sys.argv[3:]:
    with open(f, encoding='utf-8') as fh:
        for n, line in enumerate(fh, 1):
            for m in pat.finditer(line):
                a = max(0, m.start()-w); b = min(len(line), m.end()+w)
                print(f"{f.replace('/home/user/piliqiediteur/','')}:{n}: …{line[a:b].strip()}…")
