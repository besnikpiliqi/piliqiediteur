import re,sys
s=open(sys.argv[1],encoding='utf-8').read()
t=re.sub(r'<style.*?</style>','<STYLE/>',s,flags=re.S)
t=re.sub(r'<svg.*?</svg>','<SVG/>',t,flags=re.S)
t=re.sub(r'<script.*?</script>','<SCRIPT/>',t,flags=re.S)
t=re.sub(r'<aside.*?</aside>','<ASIDE/>',t,flags=re.S)
print(t)
