import re,sys
p=sys.argv[1]
s=open(p,encoding='utf-8').read()
for st in re.findall(r'<style\b[^>]*>(.*?)</style>',s,flags=re.S):
    if len(st)>200000: continue
    for rule in st.split('}'):
        if ('ajout' in rule or 'dashed' in rule or 'etiquette' in rule or 'correction' in rule) and len(rule)<500:
            print(rule.strip()[:300]+'}')
