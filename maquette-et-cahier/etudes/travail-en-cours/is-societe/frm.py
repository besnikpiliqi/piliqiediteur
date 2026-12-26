import sys,re
s=open(sys.argv[1]).read()
s=re.sub(r'data:[^;"\')]+;base64,[A-Za-z0-9+/=]+','DATA',s)
s=re.sub(r'<(style|script)[^>]*>.*?</\1>','',s,flags=re.S)
s=re.sub(r"<svg.*?</svg>","<svg/>",s,flags=re.S)
a=s.find(sys.argv[2])
b=s.find('</ul></div>',a)
if a<0: print("NONE"); sys.exit()
print(s[max(0,a-300):(b+600 if b>0 else a+4000)])
