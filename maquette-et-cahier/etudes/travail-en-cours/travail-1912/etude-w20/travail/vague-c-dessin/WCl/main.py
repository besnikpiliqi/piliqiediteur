import sys,re
s=open(sys.argv[1]).read()
i=s.find('<main'); j=s.find('</main>')
m=s[i:j+7]
m=re.sub(r'<svg\b.*?</svg>','<svg/>',m,flags=re.S)
print(m)
k=s[j+7:]
k=re.sub(r'<(svg|script|style)\b.*?</\1>','<\\1/>',k,flags=re.S)
print('---APRES---',k[:3000])
