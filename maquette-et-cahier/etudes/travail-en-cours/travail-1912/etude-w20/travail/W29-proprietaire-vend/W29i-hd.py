import re,sys
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read()
    m=re.search(r'<main\b[^>]*>',s)
    body=s[m.end():m.end()+2500]
    body=re.sub(r'<svg\b.*?</svg>','<svg/>',body,flags=re.S)
    print('=====',f); print(body)
