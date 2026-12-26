import re,html,sys
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read()
    s=re.sub(r'<style.*?</style>|<script.*?</script>|<svg.*?</svg>','',s,flags=re.S)
    s=re.sub(r'<(input|textarea|select)([^>]*)>',lambda m:' ['+m.group(1)+(' '+' '.join(re.findall(r'(?:type|value|placeholder)="[^"]*"',m.group(2))))+(' checked' if 'checked' in m.group(2) else '')+'] ',s)
    t=html.unescape(re.sub(r'<(?!\[)[^>]+>','|',s)); t=re.sub(r'[|\s]*\|[|\s]*',' | ',t)
    print('=====',f.split('/')[-1]); print(t)
