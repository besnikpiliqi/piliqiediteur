import re,sys
s=open(sys.argv[1],encoding='utf-8').read()
css=''.join(re.findall(r'<style[^>]*>(.*?)</style>',s,re.S))
# naive rule splitter (ignores nesting of @media: flatten)
out=[]
depth=0;cur=''
i=0
rules=[]
buf=''
for ch in css:
    if ch=='{':
        depth+=1; buf+=ch
    elif ch=='}':
        depth-=1; buf+=ch
        if depth==0: rules.append(buf); buf=''
    else: buf+=ch
pats=sys.argv[2:]
for r in rules:
    head=r.split('{',1)[0]
    for p in pats:
        if re.search(p,head if not head.strip().startswith('@') else r):
            print(r.strip()[:400]); break
