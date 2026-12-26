import re, html, sys, json
RAC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/'
MENU_FIN='Relances\n'
def texte(chemin):
    t=open(RAC+chemin,encoding='utf-8').read()
    t=re.sub(r'<(script|style|svg)[^>]*>.*?</\1>','',t,flags=re.S)
    t=re.sub(r'<br\s*/?>','\n',t)
    t=re.sub(r'</(p|div|li|tr|h[1-6]|td|th|button|a|label|option|summary)>','\n',t)
    t=re.sub(r'<[^>]+>',' ',t)
    t=html.unescape(t)
    lines=[re.sub(r'\s+',' ',l).strip() for l in t.split('\n')]
    lines=[l for l in lines if l]
    # retire le menu latéral : de 'Tableau de bord' jusqu'à 'Relances' (premier)
    out=[]; skip=False
    for i,l in enumerate(lines):
        if l=='Tableau de bord' and not skip and i<40: skip=True; continue
        if skip:
            if l=='Relances': skip=False
            continue
        out.append(l)
    return '\n'.join(out)
d=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/plan-parties/donnees/parties/etablissement/factures.ecrans.json'))
codes=sys.argv[1:]
for e in d['ecrans']:
    if codes and e['code'] not in codes: continue
    for p in e['pages']:
        print('#####', e['code'], p['chemin'].split('/')[-1])
        print(texte(p['chemin'])[:int(4000)])
