import re,sys
s=open(sys.argv[1],encoding='utf-8').read()
s=re.sub(r'<style\b.*?</style>','<style>…</style>',s,flags=re.S)
s=re.sub(r'<svg\b.*?</svg>','<svg/>',s,flags=re.S)
s=re.sub(r'data:[^"\')]{200,}','data:…',s)
print(len(s)); print(s)
