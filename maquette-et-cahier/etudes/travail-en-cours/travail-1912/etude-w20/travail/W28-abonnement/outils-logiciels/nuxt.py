import json,sys
a=json.load(open(sys.argv[1],encoding='utf-8'))
seen={}
def res(i,depth=0):
    if depth>40: return None
    v=a[i]
    if isinstance(v,dict): return {k:res(x,depth+1) for k,x in v.items()}
    if isinstance(v,list):
        if v and isinstance(v[0],str) and v[0] in ('Reactive','ShallowReactive','Ref','ShallowRef','Set','Map','Date'):
            return res(v[1],depth+1) if len(v)>1 and isinstance(v[1],int) else v
        return [res(x,depth+1) for x in v]
    return v
def walk(o,out):
    if isinstance(o,str): out.append(o)
    elif isinstance(o,dict):
        for x in o.values(): walk(x,out)
    elif isinstance(o,list):
        for x in o: walk(x,out)
# find containers that mention the remise
for i,v in enumerate(a):
    if isinstance(v,dict):
        s=json.dumps(res(i),ensure_ascii=False)
        if 'Remises cabinet' in s and len(s)<9000:
            print(s); break
