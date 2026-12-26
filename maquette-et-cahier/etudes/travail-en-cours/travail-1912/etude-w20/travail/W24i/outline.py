import sys, os, re, json
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24h')
from lib import *
T='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24i/'
for p in json.load(open(T+'liste.json')):
    s=open(T+'avant/'+p,encoding='utf-8').read()
    tete,tail,queue=coupe(s)
    sp=soup_of(tail)
    print('=====',p, len(tail))
    m=re.search(r'<p class="roles-ici13">(.*?)</p>',s,re.S); print(' roles:',re.sub(r'<[^>]+>','',m.group(1))[:200])
    for ch in sp.children:
        if not getattr(ch,'name',None): continue
        cls=ch.get('class')
        txt=re.sub(r'\s+',' ',ch.get_text(' ')).strip()
        print('  -',ch.name,cls,txt[:260])
    print(' queue fenetre:', re.findall(r'class="(?:fenetre__titre|menu|cloche|palette|bandeau)[^"]*"[^>]*>([^<]{0,80})',queue)[:3], queue[:120])
