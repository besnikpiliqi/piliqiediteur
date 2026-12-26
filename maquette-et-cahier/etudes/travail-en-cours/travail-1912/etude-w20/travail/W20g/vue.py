import re,sys
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def vue(path,maxn=100000,start=0):
    s=open(EC+path,encoding='utf-8').read()
    b=re.sub(r'<style.*?</style>','',s,flags=re.S)
    b=re.sub(r'<script.*?</script>','<SCRIPT/>',b,flags=re.S)
    b=re.sub(r'<aside class="annotation".*?</aside>','<ANNOT/>',b,flags=re.S)
    b=re.sub(r'<svg.*?</svg>','<svg/>',b,flags=re.S)
    b=re.sub(r'\n\s*\n','\n',b)
    return b[start:start+maxn]
if __name__=='__main__':
    print(vue(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 100000,int(sys.argv[3]) if len(sys.argv)>3 else 0))
