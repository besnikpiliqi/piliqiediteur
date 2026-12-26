import re,sys
s=open(sys.argv[1],encoding='utf-8').read()
i=s.index('<main'); j=s.index('</main>')
m=s[i:j+7]
m=re.sub(r'<svg.*?</svg>','<svg/>',m,flags=re.S)
m=re.sub(r'<div class="tab13__ligne"','\n<div class="tab13__ligne"',m)
print(m)
a=re.search(r'<aside[^>]*class="annotation".*?</aside>',s,re.S).group(0)
print('--ASIDE'); print(re.sub(r'<svg.*?</svg>','',a,flags=re.S))
print('--TITLE',re.search(r'<title>(.*?)</title>',s).group(1))
