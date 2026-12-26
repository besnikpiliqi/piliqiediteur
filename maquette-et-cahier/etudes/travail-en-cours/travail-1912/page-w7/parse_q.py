import re, json, sys
t = open(sys.argv[1], encoding='utf-8').read()
blocs = re.split(r'^### ', t, flags=re.M)[1:]
out = []
for b in blocs:
    tete, _, corps = b.partition('\n')
    m = re.match(r'(QM\d+)\s*·\s*(.*)', tete.strip())
    if not m:
        continue
    qid, titre = m.groups()
    ctx, opts, plan = [], [], ''
    for ligne in corps.split('\n'):
        l = ligne.strip()
        mo = re.match(r'- \*\*([a-d])(?: \(([^)]*)\))?\*\* ?: ?(.*)', l)
        if mo:
            opts.append({'l': mo.group(1), 'texte': mo.group(3)})
        elif l.startswith('Dans le plan'):
            plan = l
        elif l and not opts:
            ctx.append(l)
    out.append({'id': qid, 'titre': titre.strip(), 'contexte': ' '.join(ctx), 'opts': opts})
json.dump(out, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for q in out:
    print(q['id'], len(q['opts']), len(q['contexte']), q['titre'][:70])
