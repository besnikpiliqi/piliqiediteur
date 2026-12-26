import sys,re,html
t=open(sys.argv[1],encoding='utf-8').read()
t2=re.sub(r'<aside\b[^>]*class="annotation.*?</aside>',' ',t,flags=re.S)
t2=re.sub(r'<(script|style)\b.*?</\1>',' ',t2,flags=re.S)
x=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t2)))
rows=re.findall(r'(\d\d/\d\d/\d{4} \d\d:\d\d(?: \(heure d’(?:été|hiver)\))?) (.*?) Afficher',x)
print(len(rows))
for r in rows: print(r[0],'|',r[1][:100])
for m in re.finditer(r'Affichage de[^.]{0,80}|\d+ entrées',x): print(m.group(0))
