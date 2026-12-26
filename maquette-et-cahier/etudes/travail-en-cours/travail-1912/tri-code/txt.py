import re,sys,html
def texte(p):
    t=open(p,encoding='utf-8').read()
    t=re.sub(r'<script.*?</script>','',t,flags=re.S); t=re.sub(r'<style.*?</style>','',t,flags=re.S)
    t=re.sub(r'<[^>]+>',' ',t); return html.unescape(re.sub(r'\s+',' ',t))
p=sys.argv[1]; mot=sys.argv[2]; n=int(sys.argv[3]) if len(sys.argv)>3 else 600
t=texte(p)
for m in re.finditer(re.escape(mot),t,flags=re.I):
    print('...',t[max(0,m.start()-n):m.end()+n],'...\n')
