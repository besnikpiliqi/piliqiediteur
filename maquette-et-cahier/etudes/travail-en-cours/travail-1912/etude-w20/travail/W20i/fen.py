import re,sys
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
s=open(EC+sys.argv[1],encoding='utf-8').read()
s=re.sub(r'data:[^")\']{200,}','DATA',s)
s=re.sub(r'<svg.*?</svg>','<svg/>',s,flags=re.S)
m=re.search(r'<div class="(voile|pile-m__voile)',s) or re.search(r'class="[^"]*voile',s)
a=s.find('<aside'); b=s.find('</aside>')
print(re.sub(r'<li>','\n<li>',s[a:b]))
print('=====TITLE', re.search(r'<title>(.*?)</title>',s).group(1))
print(s[m.start()-200:] if m else 'NO VOILE')
