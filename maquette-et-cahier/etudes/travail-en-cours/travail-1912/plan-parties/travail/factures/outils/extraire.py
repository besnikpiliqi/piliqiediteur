"""Relève les boutons de chaque page des écrans de la partie, hors menu et en-tête."""
import json, re, sys, collections
import lxml.html
R='/tmp/claude-0/s/776445562285/scratchpad'
BASE=f'{R}/maquette/maquette-et-cahier/'
E=json.load(open(f'{R}/plan-parties/donnees/parties/etablissement/factures.ecrans.json',encoding='utf-8'))
ESP=re.compile(r'\s+')
def lab(b):
    t=ESP.sub(' ',b.text_content()).strip()
    a=b.get('aria-label') or ''
    ti=b.get('title') or ''
    if b.tag=='input': t=b.get('value') or ''
    return t,a,ti
def norm(s):
    s=re.sub(r'\b(TK|FAC|AV|DV|RP|BL|AC|FA|BD|PD)-[A-Z0-9]+-\d{4}-\d+','<n°>',s)
    s=re.sub(r'\d[\d  ,.]*\s?€','<montant>',s)
    s=re.sub(r'(?<=[A-Za-zéû])\d[\d  ]*$','',s)
    return s.strip()
out=collections.OrderedDict()
for ec in E['ecrans']:
    code=ec['code']; res=collections.OrderedDict()
    for p in ec['pages']:
        ch=p['chemin']
        r=lxml.html.parse(BASE+ch).getroot()
        for x in r.xpath('//script|//style|//template|//aside[contains(@class,"annotation")]'): x.drop_tree()
        for b in r.xpath('//button|//a|//summary|//*[@role="button"]|//input[@type="submit" or @type="button"]'):
            anc=[a for a in b.iterancestors()]
            if any(a.tag=='nav' and 'side' in (a.get('class') or '') for a in anc): continue
            if any(a.tag=='header' and 'top' in (a.get('class') or '') for a in anc): continue
            fen=any(a.tag=='dialog' or a.get('role') in ('dialog','alertdialog') for a in anc)
            t,a,ti=lab(b)
            l=norm(t or a or ti) or '(sans libellé)'
            if t and a and a!=t: l=norm(t)+' ['+norm(a)+']'
            if not t and a: l=norm(a)
            key=(l,'fenêtre' if fen else 'contenu')
            if key not in res: res[key]=[]
            if ch not in res[key]: res[key].append(ch)
    out[code]=res
json.dump({k:[[l,z,v] for (l,z),v in d.items()] for k,d in out.items()},open(f'{R}/plan-parties/travail/factures/extraits.json','w'),ensure_ascii=False,indent=0)
n=sum(len(d) for d in out.values())
print('total extrait (libellé x zone, par écran):',n)
