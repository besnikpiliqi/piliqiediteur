import sys,re,html
s=open(sys.argv[1],encoding='utf-8').read()
s=re.sub(r'<(script|style)[^>]*>.*?</\1>','',s,flags=re.S)
s=re.sub(r'<(br|/p|/div|/tr|/li|/h\d|/section|/button|/a|/td)[^>]*>','\n',s)
s=re.sub(r'<[^>]+>',' ',s)
s=html.unescape(s)
s=re.sub(r'[ \t]+',' ',s)
s=re.sub(r'\n\s*\n+','\n',s)
print(s[:int(sys.argv[2]) if len(sys.argv)>2 else 3000])
