import re,sys,collections
def regles(f):
    s=open(f,encoding='utf-8').read()
    css=''.join(re.findall(r'<style[^>]*>(.*?)</style>',s,re.S))
    # découpe en règles de premier niveau
    out=[];d=0;cur=''
    for ch in css:
        cur+=ch
        if ch=='{':d+=1
        elif ch=='}':
            d-=1
            if d==0: out.append(cur.strip());cur=''
    return out
a,b=sys.argv[1:3]
A=regles(a);B=regles(b)
ca=collections.Counter(A);cb=collections.Counter(B)
print('## dans 1d seulement')
for r in (cb-ca): print(r[:500])
print('## dans la variante seulement')
for r in (ca-cb): print(r[:200])
