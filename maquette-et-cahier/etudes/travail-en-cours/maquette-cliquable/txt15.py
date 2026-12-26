import re,html,sys,os
B='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def src(n):
    a=B+'images-module-1d/images-module-15-%s.html'%n
    return a if os.path.exists(a) else B+'images-module-15/%s.html'%n
def txt(n,dialog=False,maxc=4000):
    s=open(src(n)).read()
    m=s.find('role="dialog"') if dialog else s.find('<main')
    if m<0: m=s.find('<main')
    t=s[m:]
    t=re.sub(r'<style.*?</style>','',t,flags=re.S)
    t=re.sub(r'<(a|button|summary)\b[^>]*>','[[',t)
    t=re.sub(r'</(a|button|summary)>',']]',t)
    t=re.sub(r'<[^>]+>','|',t)
    t=html.unescape(re.sub(r'\|+','|',re.sub(r'\s+',' ',t)))
    return t[:maxc]
if __name__=='__main__':
    for n in sys.argv[2:]:
        print('==',n); print(txt(n,sys.argv[1]=='d'))
