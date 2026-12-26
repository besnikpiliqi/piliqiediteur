import json, re, sys, pathlib
regles = pathlib.Path("/home/user/piliqiediteur/.claude/rules")
j = json.load(open(sys.argv[1], encoding="utf-8"))
md = open(sys.argv[2], encoding="utf-8").read()
refs = set()
for f in j["fonctions"]:
    for r in f["regles"]:
        refs.add(r)
for m in re.finditer(r"([a-z0-9-]+\.md):(\d+)", md):
    refs.add(m.group(0))
for r in sorted(refs):
    fn, ln = r.split(":")
    p = regles / fn
    if not p.exists():
        print("ABSENT", r); continue
    lines = p.read_text(encoding="utf-8").split("\n")
    n = int(ln)
    if n > len(lines):
        print("HORS", r); continue
    print(r, "|", lines[n-1].strip()[:150])
