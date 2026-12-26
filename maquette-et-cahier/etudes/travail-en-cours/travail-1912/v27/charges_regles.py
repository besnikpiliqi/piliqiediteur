"""Écrans des charges et de l'e-reporting accordés à CHT17, CHT46 et FEL108. python3 -I charges_regles.py (une seule fois)."""
import re,json
S='/tmp/claude-0/s/776445562285/scratchpad/'; EC=S+'maquette/maquette-et-cahier/en-cours/'; T=[]
def un(f,*R):
    s=open(EC+f,encoding='utf-8').read()
    for a,b,n in R:
        s,c=re.subn(a,b,s,flags=re.S); assert c==n or n<0 and c,(f,a[:60],c)
    open(EC+f,'w',encoding='utf-8').write(s); T.append(f)
BT=r'<button(?:(?!<button).)*?</svg>Corriger avec un motif</button>'
for f in ('images-module-10/E10.1-charges-menu-reprendre-et-avoir.html','images-module-1d/images-module-10-E10.1-charges-menu-reprendre-et-avoir.html','images-module-10/N10.1-choix-mois-reprendre-ce-mois-ci-nouvelle-charge-apres.html','images-module-10/N10.1-choix-mois-reprendre-ce-mois-ci-nouvelle-charge.html'): un(f,(BT,'',1))
V=(r'Validée par le cabinet','Validée par S. Haddad',-1)
un('images-module-10/N10.1-fenetre-corriger-avec-motif-charge-validee-extou.html',V)
un('images-module-10/N10.1-fenetre-corriger-avec-motif-charge-validee-extou-apres.html',V,(r'piliqi-charges__case--a_valider">!</span>À valider</span><small>Correction du loyer','piliqi-charges__case--validee">✓</span>Validée</span><small>Correction du loyer',1))
un('images-module-09/N9.6-rectifier-la-periode.html',(r'pastille pastille--ok pastille--petite"><span class="pastille__point"></span>Rectifiée','pastille pastille--danger pastille--petite"><span class="pastille__point"></span>Rejetée',1),(r'Une journée close après la transmission de sa période fait transmettre une rectification de toute la période du SIREN\. Les totaux','La dernière transmission de cette période a été rejetée : la rectification renvoie toute la période du SIREN. Les totaux',1))
json.dump(T,open(S+'v27/charges.json','w')); print(len(T),'pages')
