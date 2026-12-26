import json,sys,re
T=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W27/outils/textes.json'))
def corps(p):
    t=T[p]
    k=t.find('\nP\nPILIQI\n')
    if k<0: k=t.find('\nPILIQI\n')
    s=t[k:] if k>=0 else t
    a=s.find('Annotation de maquette')
    if a>0: s=s[:a]
    return s
def apres_menu(s, marque):
    k=s.find(marque)
    return s[k:] if k>=0 else s
if __name__=='__main__':
    lim=int(sys.argv[1]); marque=sys.argv[2]
    for p in sys.argv[3:]:
        s=apres_menu(corps(p),marque) if marque else corps(p)
        print('=====',p); print(re.sub(r'\n',' | ',s[:lim]))
