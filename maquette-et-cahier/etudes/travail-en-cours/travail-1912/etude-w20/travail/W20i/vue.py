import re,sys
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
p=sys.argv[1]
s=open(EC+p,encoding='utf-8').read()
s=re.sub(r'data:[^")\']{200,}','DATA',s)
mode=sys.argv[2] if len(sys.argv)>2 else 'body'
if mode=='css':
    for m in re.finditer(r'<style[^>]*>(.*?)</style>',s,re.S): print(m.group(0)); print('=====')
else:
    i=s.find('<body')
    print(s[i:])
