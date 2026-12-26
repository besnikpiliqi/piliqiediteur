import json,re,sys,collections,unicodedata
d=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/plan-parties/donnees/parties/etablissement/factures.ecrans.json'))
ann=open('/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/etablissement/factures.ecrans.md',encoding='utf-8').read()
def norm(s):
    s=unicodedata.normalize('NFC',s).replace('’',"'").replace('\u00a0',' ').replace('\u202f',' ')
    s=re.sub(r'\s+',' ',s).strip()
    return s
for e in d['ecrans']:
    m=re.search(r'### '+re.escape(e['code'])+r'[ (].*?\n- Boutons \((\d+)\) : (.*?)\n', ann, re.S)
    if not m: print('NO', e['code']); continue
    txt=m.group(2)
    # split groups by ' ; '
    labels=collections.Counter()
    other=None
    for grp in txt.split(' ; '):
        grp=grp.strip().rstrip('.')
        if grp=='D1':
            labels['(sans libellé)']+=1; continue
        mm=re.match(r'pages d.une autre partie \((\d+)\) : (.*)', grp)
        if mm:
            other=(int(mm.group(1)), mm.group(2)); continue
        mm=re.match(r'([A-Z]\d+) : (.*)', grp)
        if not mm:
            if grp: print('?',e['code'],grp)
            continue
        fam=mm.group(1)
        for it in mm.group(2).split(', '):
            it=it.strip()
            n=1
            mx=re.search(r' ×(\d+)$',it)
            if mx: n=int(mx.group(1)); it=it[:mx.start()]
            star = '*' in it
            it=it.replace('*','')
            it=it.replace(' (fenêtre)','')
            labels[norm(it)+('*' if star else '')]+=n
    js=collections.Counter(norm(b['libelle']) for b in e['boutons'])
    # compare excluding starred
    ann_nostar=collections.Counter({k:v for k,v in labels.items() if not k.endswith('*')})
    star=collections.Counter({k[:-1]:v for k,v in labels.items() if k.endswith('*')})
    diff1=js-ann_nostar; diff2=ann_nostar-js
    if other:
        # remove other-part labels from diff1
        pass
    if diff1 or diff2:
        print('==',e['code'],'json-only:',dict(diff1),'| annexe-only:',dict(diff2), '| other:',other[0] if other else None)
