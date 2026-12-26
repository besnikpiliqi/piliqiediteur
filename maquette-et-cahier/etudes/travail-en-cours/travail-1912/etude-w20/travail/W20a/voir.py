import re,sys
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def lire(p):
    if not p.startswith('/'): p=EC+p
    return open(p,encoding='utf-8').read()
def corps(s, ann=False):
    i=s.find('<body')
    b=s[i:]
    if not ann: b=re.sub(r'<aside class="annotation".*?</aside>','<ASIDE/>',b,flags=re.S)
    b=re.sub(r'<svg.*?</svg>','<svg/>',b,flags=re.S)
    b=re.sub(r'<script.*?</script>','<SCRIPT/>',b,flags=re.S)
    return b
if __name__=='__main__':
    s=lire(sys.argv[1]); 
    b=corps(s, len(sys.argv)>3)
    a=int(sys.argv[2]) if len(sys.argv)>2 else 0
    print(len(b)); print(b[a:a+int(sys.argv[3]) if len(sys.argv)>3 and sys.argv[3].isdigit() else a+12000])
