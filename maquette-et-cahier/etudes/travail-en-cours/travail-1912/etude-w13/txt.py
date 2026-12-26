import re,html,sys
for p in sys.argv[1:]:
    t=open(p,encoding='utf-8').read()
    t=re.sub(r'<style.*?</style>','',t,flags=re.S)
    t=re.sub(r'<script.*?</script>','',t,flags=re.S)
    t=re.sub(r'<(br|/p|/li|/tr|/h\d|/div|/section|/aside)[^>]*>','\n',t)
    t=re.sub(r'<[^>]+>',' ',t)
    t=html.unescape(t)
    t=re.sub(r'[ \t]+',' ',t)
    t=re.sub(r'\n\s*\n+','\n',t)
    print('#####',p); print(t)
