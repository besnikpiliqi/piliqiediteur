import sys,re,html
s=open(sys.argv[1],encoding='utf-8',errors='replace').read()
s=re.sub(r'(?is)<(script|style|svg|noscript)\b.*?</\1>',' ',s)
s=re.sub(r'(?i)</(p|div|li|h\d|tr|section)>|<br\s*/?>','\n',s)
s=re.sub(r'<[^>]+>',' ',s)
s=html.unescape(s)
s=re.sub(r'[ \t\xa0]+',' ',s)
s=re.sub(r'\n\s*\n+','\n',s)
print(s)
