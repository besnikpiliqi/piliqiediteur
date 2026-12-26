import sys,re
f=sys.argv[1]; a=int(sys.argv[2]) if len(sys.argv)>2 else 0; n=int(sys.argv[3]) if len(sys.argv)>3 else 6000
s=open(f,encoding='utf-8').read()
i=s.index('</head>')
print(len(s)-i)
print(s[i+a:i+a+n])
