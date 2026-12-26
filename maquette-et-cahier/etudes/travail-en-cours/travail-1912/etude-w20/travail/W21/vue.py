import re,sys
s=open(sys.argv[1],encoding='utf-8').read()
j=s.rfind('</style>')
b=s[j:]
b=re.sub(r'<svg.*?</svg>','<svg/>',b,flags=re.S)
a=int(sys.argv[2]) if len(sys.argv)>2 else 0
n=int(sys.argv[3]) if len(sys.argv)>3 else 12000
k=b.find('<main')
if len(sys.argv)>4 and sys.argv[4]=='all': k=0
print(b[k+a:k+a+n])
