import sys,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26')
import barres as B
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read()
    hors=re.sub(r'<aside\b[^>]*\bclass="annotation.*?</aside>','',s,flags=re.S)
    _,bs,_=B.barres_src(hors)
    bs=[b for b in bs if not b['note']]
    m=re.search(r'<main[^>]*>',hors)
    print('=====',f,len(s))
    print('TITLE',re.search(r'<title>(.*?)</title>',s,re.S).group(1))
    a=hors[m.start():bs[0]['start']]
    print('--AVANT BARRE--',len(a)); print(a[:3000])
    print('--BARRE--'); print(hors[bs[0]['start']:bs[0]['end']])
    ap=hors[bs[0]['end']:].split('</main>',1)[0]
    print('--APRES--',len(ap)); print(ap[:int(__import__('os').environ.get('NAP','6000'))])
    fin=hors[hors.index('</main>'):]
    print('--APRES MAIN--',len(fin)); print(fin[:1500])
