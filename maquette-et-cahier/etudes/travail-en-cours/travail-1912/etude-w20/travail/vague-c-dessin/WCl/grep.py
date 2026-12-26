import sys,re,html
for f in open(sys.argv[1]).read().split():
    s=open(f).read()
    v=re.sub(r'<(script|style|svg)\b.*?</\1>','',s,flags=re.S)
    attrs=' '.join(re.findall(r'(?:aria-label|title|content|placeholder|alt|data-l)="([^"]*)"',v))
    t=html.unescape(re.sub(r'\s+',' ',re.sub('<[^>]*>',' ',v)+' §ATTR§ '+attrs)).replace('\xa0',' ')
    for m in re.finditer(r'Mon cabinet|Votre équipe|[Cc]opié|[Pp]ublié|[Rr]emis|[Gg]estionnaire de paie|[Jj]uriste|Martin &|dossier de votre cabinet|votre cabinet|même écran|[Ss]ignataire|Claire D|Paul R|Inès B|Sarah V|Marc L|Chef de mission|collaborat',t):
        print(f.split('/')[-1][:40],'|',t[max(0,m.start()-60):m.end()+40])
