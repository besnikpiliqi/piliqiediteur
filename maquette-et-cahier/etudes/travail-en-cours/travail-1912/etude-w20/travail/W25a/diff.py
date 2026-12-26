import sys,re,difflib
sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W25a")
from lib import *
a=rd(D14+sys.argv[1]+'.html'); b=rd(D14+sys.argv[2]+'.html')
def parts(s):
    s=re.sub(r'<svg.*?</svg>','<svg/>',s,flags=re.S)
    return re.split(r'(?<=>)',s)
A,B=parts(a),parts(b)
sm=difflib.SequenceMatcher(None,A,B,autojunk=False)
lim=int(sys.argv[3]) if len(sys.argv)>3 else 700
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag=='equal': continue
    x=''.join(A[i1:i2]);y=''.join(B[j1:j2])
    if 'annotation__liste' in x or 'annotation__liste' in y: print('[annotation]'); continue
    print('###',tag); 
    if x: print('-',x[:lim])
    if y: print('+',y[:lim])
