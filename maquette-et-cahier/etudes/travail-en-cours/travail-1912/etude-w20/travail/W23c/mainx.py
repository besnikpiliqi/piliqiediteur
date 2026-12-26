import re,sys
p=sys.argv[1]; out=sys.argv[2]
s=open(p).read()
i=s.find('<main')
t=s[i:]
t=re.sub(r'<svg.*?</svg>','<svg/>',t,flags=re.S)
t=re.sub(r'>\s*<','>\n<',t)
open(out,'w').write(t)
print(len(t.split('\n')))
