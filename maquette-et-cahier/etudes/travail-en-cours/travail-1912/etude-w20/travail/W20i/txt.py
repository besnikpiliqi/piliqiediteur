import re,sys,html
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
s=open(EC+sys.argv[1],encoding='utf-8').read()
s=re.sub(r'data:[^")\']{200,}','DATA',s)
i=s.find('<body'); s=s[i:]
s=re.sub(r'<aside class="annotation".*?</aside>','[BANDE]',s,flags=re.S)
s=re.sub(r'<svg.*?</svg>','',s,flags=re.S)
s=re.sub(r'<(button|a|input|textarea|select|label|h1|h2|h3|th|td|tr|li|p|div|section|main|nav|header|dt|dd|option|small|b)\b[^>]*?(class="[^"]*")?[^>]*>',lambda m:'\n<'+m.group(1)+'>',s)
s=re.sub(r'</?(span|b|small|em|i|strong|svg|path)[^>]*>','',s)
s=re.sub(r'<[^>]+>',' ',s)
s=html.unescape(s)
s=re.sub(r'[ \t]+',' ',s); s=re.sub(r'\n\s*\n+','\n',s)
print(s)
