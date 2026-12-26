import html,re,sys
src,dst=sys.argv[1],sys.argv[2]
t=open(src,encoding='utf-8',errors='replace').read()
t=re.sub(r'<script.*?</script>','',t,flags=re.S)
t=re.sub(r'<style.*?</style>','',t,flags=re.S)
t=re.sub(r'<(br|p|div|h[1-6]|li|tr)[^>]*>','\n',t)
t=re.sub(r'<[^>]+>','',t)
t=html.unescape(t)
t=re.sub(r'[ \t]+',' ',t)
t=re.sub(r'\n\s*\n+','\n',t)
open(dst,'w').write(t)
print(len(t))
