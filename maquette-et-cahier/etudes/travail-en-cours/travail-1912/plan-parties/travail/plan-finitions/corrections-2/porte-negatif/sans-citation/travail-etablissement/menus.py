import re, json, collections
P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
txt = open(f'{P}/donnees/menus-par-compte.txt', encoding='utf-8').read().split('\n')
lab = collections.defaultdict(set)
cur = None
for i, l in enumerate(txt):
    m = re.match(r"== \('(\w+)', '([^']*)'\)", l)
    if m:
        cur = (m.group(1), m.group(2)); continue
    if cur and l.strip() and ' | ' in l:
        items = [x.strip() for x in l.split(' | ')]
        if cur[0] == 'etab':
            for x in items[1:]:
                lab[x].add(cur[1])
        cur = None
out = {k: sorted(v) for k, v in lab.items()}
json.dump(out, open('labels-etab.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for k, v in sorted(out.items(), key=lambda kv: -len(kv[1])):
    print(len(v), k)
