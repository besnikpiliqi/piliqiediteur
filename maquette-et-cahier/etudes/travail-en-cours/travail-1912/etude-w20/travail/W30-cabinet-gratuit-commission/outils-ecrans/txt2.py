import sys,re,html
s=open(sys.argv[1],encoding='utf-8').read()
s2=re.sub(r'(?is)<(script|style|svg)[^>]*>.*?</\1>','',s)
s2=re.sub(r'(?i)</(p|li|h[1-6]|div|tr|button|label|summary)>|<br\s*/?>','\n',s2)
s2=html.unescape(re.sub(r'<[^>]+>','',s2)).replace('\xa0',' ').replace('\u202f',' ')
s2=re.sub(r'\n\s*\n+','\n',re.sub(r'[ \t]+',' ',s2))
for i,l in enumerate(s2.split('\n')):
    if len(sys.argv)>2 and not re.search(sys.argv[2],l,re.I): continue
    print(l[:300])
if len(sys.argv)>3:
    for sc in re.findall(r'(?is)<script[^>]*>(.*?)</script>',s):
        for m in re.finditer(sys.argv[3],sc): print('JS:',sc[max(0,m.start()-120):m.end()+120].replace('\n',' '))
