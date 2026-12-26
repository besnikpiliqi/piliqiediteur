import re,html,sys
base='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
for p in sys.argv[1:]:
    t=open(base+p,encoding='utf-8').read()
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S)
    t=html.unescape(re.sub(r'<[^>]+>',' ',t))
    t=re.sub(r'\s+',' ',t)
    print('=====',p,len(t)); print(t[:int(sys.argv[0:1] and 6000)])
