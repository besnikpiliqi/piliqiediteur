import re,html,sys
for n in sys.argv[1:]:
    s=open(n,errors='ignore').read()
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S)
    t=re.sub(r'</t[dh]>',' | ',t)
    t=re.sub(r'<[^>]+>','\n',t)
    t=html.unescape(t)
    t=re.sub(r'\n\s*\|\s*',' | ',t)
    t=re.sub(r'\n\s*\n+','\n',t)
    open(n.rsplit('.',1)[0]+'.txt','w').write(t)
    print(n,len(s),len(t))
