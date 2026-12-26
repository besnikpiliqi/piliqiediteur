import re,glob
for f in sorted(glob.glob('is-societe/*.html')):
    s=open(f).read()
    for t in ['style','script','svg']: s=re.sub(rf'<{t}\b.*?</{t}>','',s,flags=re.S)
    txt=re.sub(r'<[^>]*>','\n',s)
    print(f, re.findall(r'<title>.*?</title>',s), {k:len(re.findall(k,s)) for k in ['[Cc]abinet','annotation','ajout','aria-current="page"','class="ni on"','data-ai','expert','Échanges']}, "apost:",re.findall(r".{10}'.{5}",txt)[:5], "esp:",re.findall(r".{12} [€:;?%].{3}",txt)[:5])
