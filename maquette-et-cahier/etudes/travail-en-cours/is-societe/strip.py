import re,sys
s=open(sys.argv[1]).read()
s=re.sub(r'<style.*?</style>','<style/>',s,flags=re.S)
s=re.sub(r'<script.*?</script>','<script/>',s,flags=re.S)
s=re.sub(r'<svg.*?</svg>','<svg/>',s,flags=re.S)
s=re.sub(r'data:[^"\')]{100,}','data:…',s)
print(s)
