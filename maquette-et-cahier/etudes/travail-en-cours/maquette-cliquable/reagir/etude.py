import sys, os, re, json, collections
from html.parser import HTMLParser
BASE = sys.argv[1]
VOID = {'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}
class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True); s.stack=[]; s.found=[]; s.cur=None
    def handle_starttag(s, tag, attrs):
        a = dict(attrs)
        s.stack.append((tag,a))
        if a.get('data-essai')=='affichage':
            dial = any((x[1].get('role')=='dialog') or ('voile' in (x[1].get('class') or '')) or (x[1].get('class') or '').split().count('ov') for x in s.stack[:-1])
            rec = {'tag':tag,'da':a.get('data-a',''),'role':a.get('role',''),'cls':(a.get('class') or '')[:40],'aria':' '.join(k for k in a if k.startswith('aria-')),'dial':dial,'txt':'', 'type':a.get('type','')}
            s.found.append([rec, len(s.stack)])
        if tag in VOID: s.stack.pop()
    def handle_startendtag(s, tag, attrs):
        s.handle_starttag(tag, attrs)
        if tag not in VOID: s.stack.pop()
    def handle_endtag(s, tag):
        for i in range(len(s.stack)-1,-1,-1):
            if s.stack[i][0]==tag:
                del s.stack[i:]; break
    def handle_data(s, d):
        for r,depth in s.found:
            if len(s.stack)>=depth and len(r['txt'])<40: r['txt'] += d.strip()+' ' if d.strip() else ''
tot=collections.Counter(); ex={}
pages=0
for nn in sorted(os.listdir(BASE)):
    so=os.path.join(BASE,nn,'sortie')
    if not os.path.isdir(so): continue
    for f in os.listdir(so):
        if not f.endswith('.html'): continue
        pages+=1
        p=P(); p.feed(open(os.path.join(so,f),encoding='utf-8').read())
        for r,_ in p.found:
            k=(r['tag'], r['da'], r['role'], 'dial' if r['dial'] else '')
            tot[k]+=1
            ex.setdefault(k, (nn,f,r['txt'][:40],r['cls'],r['aria'],r['type']))
print('pages',pages,'affichage',sum(tot.values()))
for k,v in tot.most_common(120):
    print(v, k, ex[k])
