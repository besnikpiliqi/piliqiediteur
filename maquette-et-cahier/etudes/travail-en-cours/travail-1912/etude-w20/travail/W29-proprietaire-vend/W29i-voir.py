import re,sys,html
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read()
    print('=====',f,len(s))
    m=re.search(r'<aside\b[^>]*class="annotation"[^>]*>.*?</aside>',s,re.S)
    for li in re.findall(r'<li\b[^>]*>.*?</li>',m.group(0),re.S) if m else []:
        print(' ',li)
