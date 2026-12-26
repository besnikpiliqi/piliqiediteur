import re,os,glob,json,sys
from html.parser import HTMLParser
B='/tmp/claude-0/s/776445562285/scratchpad/maquette-f6f8/maquette-et-cahier/en-cours'
def current():
    d={}
    for f in sorted(glob.glob(B+'/images-module-23/*.html')):
        n=os.path.basename(f)
        if n.startswith('depart-') or n=='index.html': continue
        p=B+'/images-module-1d/images-module-23-'+n
        d[n]=(p if os.path.exists(p) else f, os.path.exists(p))
    return d
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.items=[]; s.stack=[]; s.cur=None; s.title='';s.int=False; s.ann=0; s.depth=0
    def handle_starttag(s,t,a):
        a=dict(a)
        if t=='title': s.int=True
        if t in('button','a') and s.cur is None:
            s.cur={'tag':t,'attrs':a,'text':'','ann':s.ann>0}
        elif s.cur is not None and t=='svg': pass
    def handle_endtag(s,t):
        if t=='title': s.int=False
        if s.cur and t==s.cur['tag']:
            s.cur['text']=' '.join(s.cur['text'].split()); s.items.append(s.cur); s.cur=None
    def handle_data(s,d):
        if s.int: s.title+=d
        if s.cur is not None: s.cur['text']+=d
if __name__=='__main__':
    cur=current(); print(len(cur), sum(1 for v in cur.values() if v[1]))
    out={}
    for n,(p,ap) in cur.items():
        s=open(p,encoding='utf8').read()
        q=P(); q.feed(s)
        out[n]={'title':q.title,'items':[(i['tag'],i['text'],{k:v for k,v in i['attrs'].items() if k in('href','aria-label','class','type','data-ouvre','id','title','aria-current')}) for i in q.items]}
    json.dump(out,open('items.json','w'),ensure_ascii=False,indent=0)
    for n,v in out.items():
        print('##',n,'|',v['title'],len(v['items']))
