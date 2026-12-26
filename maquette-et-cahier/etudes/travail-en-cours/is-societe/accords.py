import re,sys
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-module-18/'
P='R18.1-conseil-et-is-dispense-du-4e-acompte R18.1-conseil-et-is-estimation-preparee R18.1-conseil-et-is-estimation-remise R18.1-conseil-et-is-hotel-des-tilleuls-collaboratrice R18.1-conseil-et-is-taux-normal-conditions-non-cochees R18.1-onglets-societe-suspendue N18.1-notes-conseil-cours-modification N18.1-notes-conseil-cours-modification-apres'.split()
S='[ \u00a0]'
for p in P:
    s0=s=open(EC+p+'.html',encoding='utf-8').read(); r=[]
    def f(a,b,nom):
        global s
        s,n=re.subn(a,b,s); r.append(f'{nom} {n}')
    f(r"Si l[’']impôt définitif dépasse l[’']estimation, la différence","Si un acompte est limité ou n’est pas versé et que l’impôt définitif dépasse l’estimation, la différence",'bulle')
    f(r"(par des personnes physiques)(?=\s*<)",r"\1, ou par une société qui remplit les mêmes conditions",'condition')
    if any(k in p for k in('tilleuls','suspendue','taux-normal')): f(r"\s*Si l[’']impôt définitif dépasse cette estimation, la différence non versée supporte l[’']intérêt de retard et la majoration prévus par la loi\.","",'message')
    if any(k in p for k in('tilleuls','suspendue')): f(r"15([ \u00a0\u202f])551,89",r"15\g<1>551,74",'décembre')
    if not any(k in p for k in('tilleuls','suspendue','taux-normal')): f(r"Constituer une réserve de trésorerie pour le solde du 15/05/2028",r"Garder en trésorerie les quatre acomptes de 2028",'note')
    if 'dispense' in p: f(r"Les acomptes versés couvrent l[’']impôt estimé : le 4","Le 4",'répétition')
    print(p,'·',', '.join(r))
    if '--ecrit' in sys.argv and s!=s0: open(EC+p+'.html','w',encoding='utf-8').write(s)
