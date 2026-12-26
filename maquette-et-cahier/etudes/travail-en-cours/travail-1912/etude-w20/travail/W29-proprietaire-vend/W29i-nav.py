import re,sys
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read()
    print('=====',f)
    for m in re.finditer(r'<nav\b[^>]*>.*?</nav>',s,re.S):
        n=m.group(0)
        n=re.sub(r'<svg\b.*?</svg>','<svg/>',n,flags=re.S)
        print(n)
        print('@@',m.start(),m.end())
    b=s.find('<body')
    body=s[b:]
    body=re.sub(r'<svg\b.*?</svg>','<svg/>',body,flags=re.S)
    body=re.sub(r'<script\b.*?</script>','<script/>',body,flags=re.S)
    body=re.sub(r'<nav\b.*?</nav>','<nav/>',body,flags=re.S)
    print(body[:7000])
