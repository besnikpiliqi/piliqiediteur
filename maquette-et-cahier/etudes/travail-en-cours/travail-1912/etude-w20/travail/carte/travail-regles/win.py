import json,sys,re,unicodedata
import os
hits=json.load(open(os.environ.get("H","hits.json")))
sel=sys.argv[1]; start=int(sys.argv[2]); W=int(sys.argv[3]); budget=int(sys.argv[4]) if len(sys.argv)>4 else 24000
R='/home/user/piliqiediteur/'; M='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/'
hs=[h for h in hits if re.search(sel,h[0])]
used=0; i=start
while i<len(hs):
    f,n,l,ms=hs[i]
    spans=[]
    for s,w in ms:
        a,b=max(0,s-W),min(len(l),s+len(w)+W)
        if spans and a<=spans[-1][1]: spans[-1][1]=max(spans[-1][1],b)
        else: spans.append([a,b])
    txt=' […] '.join(l[a:b] for a,b in spans)
    out=f"#{i} {f.replace(R,'').replace(M,'c/')}:{n} | {txt}\n"
    if used+len(out.encode())>budget: break
    print(out,end=''); used+=len(out.encode()); i+=1
print('NEXT',i,'/',len(hs))
