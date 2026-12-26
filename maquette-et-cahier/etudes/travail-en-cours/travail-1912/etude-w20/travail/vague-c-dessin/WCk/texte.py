import re,sys,html
for p in sys.argv[1:]:
    s=open(p,encoding='utf8').read()
    m=re.search(r'<title>(.*?)</title>',s,re.S)
    print('=====',p.split('/')[-1],'| TITLE:',m[1] if m else None)
    b=re.search(r'<aside class="annotation".*?</aside>',s,re.S)
    if b: print('BANDE:',' / '.join(html.unescape(re.sub('<[^>]*>','',x)) for x in re.findall(r'<li>(.*?)</li>',b[0],re.S)))
    s=re.sub(r'<(script|style|svg)\b.*?</\1>|<aside class="annotation".*?</aside>','',s,flags=re.S)
    i=s.find('<body')
    s=s[i:]
    s=re.sub(r'<nav\b[^>]*id="side".*?</nav>','[NAV]',s,flags=re.S)
    s=re.sub(r'</(div|p|h1|h2|h3|h4|li|tr|section|header|label|button|a|td|th|form|fieldset|legend)>','\n',s)
    s=html.unescape(re.sub(r'<[^>]*>',' ',s))
    L=[re.sub(r'\s+',' ',x).strip() for x in s.split('\n')]
    print(' | '.join(x for x in L if x))
