import re,os,csv,sys
D='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/2-base-de-donnees/'
def fiche(t):
    f=D+t+'.md'
    if not os.path.exists(f): return None
    s=open(f).read()
    def sect(name):
        m=re.search(r'- '+name+r' : ?\n((?:  - .*\n)+)',s)
        if m: return [x.strip()[2:] for x in m.group(1).splitlines()]
        m=re.search(r'- '+name+r' : (.*)',s)
        return [m.group(1)] if m else []
    cols=re.findall(r'^\| `([a-z_0-9]+)` \|',s,re.M)
    return dict(cols=cols,uniq=sect('Unicités'),fk=sect('Clés étrangères'),trig=sect('Déclencheurs'),role=(re.search(r'- Rôle : (.*)',s) or [None,''])[1] if re.search(r'- Rôle : (.*)',s) else '')
if __name__=='__main__':
    for t in sys.argv[1:]:
        F=fiche(t)
        if not F: print('##',t,'SANS FICHE');continue
        print('##',t,'COLS:',' '.join(F['cols']))
        print('  U:',' ; '.join(F['uniq']))
        print('  FK:',' ; '.join(F['fk'])[:400])
        print('  TR:',' '.join(x.replace(t+'_','') for x in F['trig']))
