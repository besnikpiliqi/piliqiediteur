import sys,re,html
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail')
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def txt(part,name,n=1500):
    s=open(EC+'images-module-'+part+'/'+name+'.html',encoding='utf8').read()
    s=re.sub(r'<(script|style)[^>]*>.*?</\1>','',s,flags=re.S)
    s=re.sub(r'<[^>]+>',' ',s); s=html.unescape(s); s=re.sub(r'\s+',' ',s)
    return s[:n]
if __name__=='__main__':
    for a in sys.argv[2:]: print(a,'::',txt(sys.argv[1],a,int(1200)),'\n')
