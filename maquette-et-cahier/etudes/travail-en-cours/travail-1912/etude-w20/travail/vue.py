import sys,re
f=sys.argv[1]; a=int(sys.argv[2]) if len(sys.argv)>2 else 0; n=int(sys.argv[3]) if len(sys.argv)>3 else 8000
s=open(f,encoding='utf-8').read()
i=s.index('</head>')
b=s[i:]
b=re.sub(r'<svg.*?</svg>','<svg/>',b,flags=re.S)
b=re.sub(r'<aside aria-label="Annotation.*?</aside>','<ASIDE/>',b,flags=re.S)
print(len(b))
print(b[a:a+n])
