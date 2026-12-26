import sys, re, os, glob, collections
EC = sys.argv[1]
# toute suite de boutons/liens dont les libellés contiennent Synthèse ... Contrôles ... Échanges
sets = collections.Counter(); ex = {}; sans = collections.defaultdict(list)
tagre = re.compile(r'<(nav|div|ul)\b([^>]*)>', re.S)
for f in sorted(glob.glob(EC + 'images-module-*/*.html')):
    b = os.path.basename(f)
    if b.startswith('depart-'): continue
    t = open(f, encoding='utf-8').read()
    if 'Contrôles' not in t or 'Synthèse' not in t: continue
    # repère les blocs qui contiennent à la fois Synthèse et Contrôles en libellés d'onglets
    for m in re.finditer(r'(<(?:nav|div|ul)\b[^>]*>)((?:(?!<(?:nav|div|ul)\b).)*?Synthèse(?:(?!</(?:nav|div|ul)>).)*?Contrôles.*?)</(?:nav|div|ul)>', t, re.S):
        labs = [re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',x)).strip() for x in re.findall(r'<(?:button|a|li|span)\b[^>]*>(.*?)</(?:button|a|li|span)>', m.group(2), re.S)]
        labs = [x for x in labs if x]
        if 'Échanges' not in ' '.join(labs) and 'Mission' not in ' '.join(labs): continue
        k = ' | '.join(re.sub(r'\d+$','',x) for x in labs)
        sets[(m.group(1)[:70], k)] += 1; ex.setdefault((m.group(1)[:70], k), f.replace(EC,''))
        if not any(x.startswith('Paie') for x in labs):
            sans[k].append(f.replace(EC,''))
        break
print('pages avec une barre d’onglets du dossier :', sum(sets.values()))
for (tag,k), n in sets.most_common():
    print(n, '·', tag, '·', k, '·', ex[(tag,k)])
print()
print('sans Paie :', sum(len(v) for v in sans.values()))
for k, v in sans.items():
    print(len(v), k); print('   ', v[:12])
