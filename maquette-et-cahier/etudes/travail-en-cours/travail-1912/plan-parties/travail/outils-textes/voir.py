import re,sys,glob,os
E='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def txt(h):
    h=re.sub(r'<svg.*?</svg>','',h,flags=re.S); h=re.sub(r'<(style|script)\b.*?</\1>','',h,flags=re.S)
    h=re.sub(r'<(button|a)\b[^>]*>','[',h); h=re.sub(r'</(button|a)>','] ¶',h)
    h=re.sub(r'</(div|p|li|tr|section|h\d|td|dt|dd|label|summary)>','¶',h); h=re.sub(r'<[^>]+>',' ',h); h=re.sub(r'\s+',' ',h); return re.sub(r'(\s*¶\s*)+',' ¶ ',h)
g,rx=sys.argv[1:3]; av=int(sys.argv[3]) if len(sys.argv)>3 else 150; ap=int(sys.argv[4]) if len(sys.argv)>4 else 150
for p in sorted(glob.glob(E+g)):
    if 'depart-' in p or p.endswith('index.html'): continue
    t=open(p,encoding='utf8',errors='replace').read(); b=txt(t[t.find('<body'):]); ms=list(re.finditer(rx,b))
    if ms: print('==',p[len(E):])
    for m in ms[:int(os.environ.get('N','3'))]: print('   …',b[max(0,m.start()-av):m.end()+ap])
