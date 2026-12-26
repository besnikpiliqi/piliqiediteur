import re,shutil
S='/tmp/claude-0/s/776445562285/scratchpad'
D=S+'/maquette/maquette-et-cahier/en-cours/images-module-18/'
O=S+'/is-societe/orig-18/'
# page -> (impôt 2026, lecture seule)
P={
 'R18.1-conseil-et-is-dispense-du-4e-acompte':('12 000,00',False),
 'R18.1-conseil-et-is-estimation-preparee':('13 880,00',False),
 'R18.1-conseil-et-is-estimation-remise':('13 880,00',True),
 'R18.1-conseil-et-is-hotel-des-tilleuls-collaboratrice':('15 768,00',False),
 'R18.1-conseil-et-is-taux-normal-conditions-non-cochees':('13 880,00',False),
 'N18.1-notes-conseil-cours-modification':('13 880,00',False),
 'N18.1-notes-conseil-cours-modification-apres':('13 880,00',False),
 'R18.1-onglets-societe-suspendue':('15 768,00',True),
}
def un(s,pat,n):
    m=list(re.finditer(pat,s))
    assert len(m)==1,(n,pat,len(m))
    return m[0]
for p,(impot,ro) in P.items():
    f=D+p+'.html'
    shutil.copy2(f,O+p+'.html')
    s=open(f,'rb').read().decode('utf-8')
    for i in ('f4','f5'):
        assert not re.search(r'id="%s"'%i,s),(p,i)
    # espace employée dans les valeurs voisines
    sep=un(s,r'id="f1" type="text" value="\d+(\D)\d{3},\d\d"',p).group(1) if re.search(r'id="f1" type="text" value="\d+\D\d{3},\d\d"',s) else ' '
    r=' readonly' if ro else ''
    if p=='R18.1-conseil-et-is-estimation-remise':
        for i in ('f1','f2','f3'):
            m=un(s,r'<input id="%s" type="text" value="[^"]*"(?=>)'%i,p)
            s=s[:m.end()]+' readonly'+s[m.end():]
    new=('<label class="fl" for="f4"><span>Déductions fiscales (€)</span><input id="f4" type="text" value="0,00"%s><small class="muted">Ce que la loi permet de retirer</small></label>'
         '<label class="fl" for="f5" style="grid-column:1/-1"><span>Impôt de l’exercice 2026 (€)</span><input id="f5" type="text" value="%s"%s><small class="muted">Lu dans la comptabilité, compte 695 : chaque acompte en est le quart</small></label>')%(r,impot.replace(' ',sep),r)
    m=un(s,r'<input id="f3"[^>]*><small class="muted">[^<]*</small></label>',p)
    s=s[:m.end()]+new+s[m.end():]
    m=un(s,r'<li><span>\+ Réintégrations fiscales</span><b>[^<]*</b></li>',p)
    s=s[:m.end()]+'<li><span>− Déductions fiscales</span><b>0,00%s€</b></li>'%(m.group(0)[-12:-11] if m.group(0)[-12:-11] in '   ' else ' ')+s[m.end():]
    open(f,'wb').write(s.encode('utf-8'))
    print(p,impot,repr(sep),ro)
