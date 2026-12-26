import sys,re
# texte visible d'une page, une cellule par ligne (menu et bande ôtés)
for f in sys.argv[1:]:
    s=open(f,encoding='utf8').read()
    b=re.sub(r'<(script|style|svg)\b.*?</\1>','',s,flags=re.S)
    b=re.sub(r'<nav\b[^>]*id="side".*?</nav>','',b,flags=re.S)
    b=re.sub(r'<aside class="annotation".*?</aside>','',b,flags=re.S)
    b=re.sub(r'</(div|p|li|tr|h1|h2|h3|h4|a|button|td|th|span|summary|label)>','\n',b)
    b=re.sub('<[^>]*>','',b)
    for l in b.split('\n'):
        l=' '.join(l.split())
        if l: print(l)
