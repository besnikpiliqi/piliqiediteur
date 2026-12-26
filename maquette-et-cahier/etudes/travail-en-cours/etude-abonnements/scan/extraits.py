import sys,re,html
"""usage : extraits.py motif fichier... : texte d'écran (hors annotation, styles, scripts) autour de chaque motif"""
motif=re.compile(sys.argv[1])
for f in sys.argv[2:]:
    t=open(f,encoding='utf-8').read()
    t=re.sub(r'<aside\b[^>]*class="annotation.*?</aside>',' ',t,flags=re.S)
    t=re.sub(r'<(script|style)\b.*?</\1>',' ',t,flags=re.S)
    x=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t)))
    print('==',f.split('en-cours/')[-1])
    vus=[]
    for m in motif.finditer(x):
        if vus and m.start()-vus[-1]<150: continue
        vus.append(m.start())
        print('   …'+x[max(0,m.start()-170):m.end()+170]+'…')
