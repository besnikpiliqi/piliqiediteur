import re,sys
def rules(s):
    out=[];d=0;cur=''
    for ch in s:
        cur+=ch
        if ch=='{': d+=1
        elif ch=='}':
            d-=1
            if d==0: out.append(cur.strip());cur=''
    return out
def allcss(s):
    return ''.join(m.group(1) for m in re.finditer(r'<style[^>]*>(.*?)</style>',s,re.S))
if __name__=='__main__':
    f=sys.argv[1]; pat=sys.argv[2]
    s=open(f,encoding='utf-8').read()
    for r in rules(allcss(s)):
        if re.search(pat,r.split('{')[0]): print(r[:400])
