import sys,re,html,json
d=json.load(open('parties/22/inventaire.json'))
src=json.load(open('parties/22/sources.json')) if False else None
import os
base='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
nom=sys.argv[1]
for dossier,pref in (('images-module-1d/images-module-22-',''),('images-module-22/','')):
    f=base+dossier+nom+'.html'
    if os.path.exists(f): break
t=open(f).read()
i=t.find('<body'); t=t[i:]
t=re.sub(r'<style.*?</style>|<script.*?</script>|<svg.*?</svg>','',t,flags=re.S)
n=[0]
def rep(m):
    return ' ⟦'
t=re.sub(r'<(button|a|summary)\b[^>]*>',' ⟦',t)
t=re.sub(r'</(button|a|summary)>','⟧ ',t)
t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(re.sub(r'\s+',' ',t))
k=t.find('P PILIQI'); t=t[k:] if k>0 else t
print(t[:int(sys.argv[2]) if len(sys.argv)>2 else 4000])
