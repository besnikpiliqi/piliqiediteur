import sys,re
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
p=sys.argv[1]
s=open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24j/avant/images-module-18/'+p+'.html',encoding='utf-8').read()
m=re.search(r'<p class="roles-ici13">.*?</p>',s,re.S)
k=s.rindex('</div></main>')
print(s[m.end():k+13])
