import re, json, sys
s = open(sys.argv[1], encoding='utf-8').read()
a = s.index('## 5. Questions pour l')
b = s.index('## 6. ')
sec = s[a:b]
SURCHARGE = {}
qs = []
for m in re.finditer(r'^### (Q12\.\d+) · (.+?)\n(.*?)(?=^### Q|\Z)', sec, re.S | re.M):
    qid, titre, body = m.group(1), m.group(2).strip(), m.group(3)
    if '**Les options.**' not in body:
        continue
    ctx = body.split('**Les options.**')[0].replace('**Le contexte.**', '').strip()
    opts_txt = body.split('**Les options.**')[1]
    opts = []
    cur = None
    for line in opts_txt.split('\n'):
        mo = re.match(r'^- \*\*([a-z])\. (.*)$', line)
        if mo:
            lettre = mo.group(1)
            reste = mo.group(2)
            rec = reste.startswith('Recommandée')
            tete = re.sub(r'^Recommandée\s*:\s*', '', reste.replace('**', '')).strip()
            tete = tete[:1].upper() + tete[1:]
            if not tete:
                tete = SURCHARGE[(qid, lettre)]
            cur = dict(lettre=lettre, recommandee=rec, tete=tete, detail=[])
            opts.append(cur)
        elif cur is not None and line.strip():
            cur['detail'].append(line)
    for o in opts:
        o['detail'] = '\n'.join(o['detail'])
    qs.append(dict(id=qid, titre=titre, contexte=ctx, options=opts))
json.dump(qs, open('questions.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for q in qs:
    print(q['id'], q['titre'][:50], [(o['lettre'], o['tete'][:60]) for o in q['options']])
