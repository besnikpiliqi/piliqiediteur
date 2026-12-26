import json,sys
a=json.load(open(sys.argv[1],encoding='utf-8'))
def res(i,depth=0):
    if depth>14: return '…'
    v=a[i]
    if isinstance(v,dict): return {k:res(x,depth+1) for k,x in v.items()}
    if isinstance(v,list):
        if v and isinstance(v[0],str) and v[0] in ('Reactive','ShallowReactive','Ref','ShallowRef','Set','Map','Date'):
            return res(v[1],depth+1) if len(v)>1 and isinstance(v[1],int) else v
        return [res(x,depth+1) for x in v]
    return v
# chain of parents of the dict titled 'Remises cabinet'
target=None
for i,v in enumerate(a):
    if isinstance(v,dict) and 'title' in v and a[v['title']]=='Remises cabinet':
        target=i;break
print('target',target,list(a[target].keys()))
cur=target
for step in range(7):
    par=None
    for i,v in enumerate(a):
        refs = v.values() if isinstance(v,dict) else (v if isinstance(v,list) else [])
        if cur in [x for x in refs if isinstance(x,int)] and i!=cur:
            par=i;break
    if par is None: break
    v=a[par]
    if isinstance(v,dict):
        print('parent',par,{k:(res(x) if not isinstance(a[x],(dict,list)) else '…') for k,x in v.items()})
    else:
        print('parent',par,'list',len(v))
    cur=par
print('--- prices page sections')
p=a[4102]
for k,x in p.items():
    v=a[x]
    if isinstance(v,dict):
        print(k,x,list(v.keys()), {kk:res(xx) for kk,xx in v.items() if not isinstance(a[xx],(dict,list))})
        print('   contains remise:', 'Remises cabinet' in json.dumps(res(x),ensure_ascii=False))
