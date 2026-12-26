import re,sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-c-dessin/WCg')
from regles import *
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
s=open(EC+'images-module-15/R15.1-echanges-du-dossier.html',encoding='utf8').read()
css=feuille(s)
names=sorted({c for c in re.findall(r'\.([A-Za-z][\w-]*)',css) if re.match(r'(seg|bascul|choix|onglet|sous|vue|tabs|pills|ajout|chips|filtre)',c)})
print(names)
for n in ['ajout','chips14','segments','seg','sous-onglets13','segments13']:
    if n in names: print(n, regles(css,[n])[:700])
def m(p):
    s=open(EC+p,encoding='utf8').read()
    return re.sub(r'<svg\b.*?</svg>','<svg/>',s[s.index('<main'):s.index('</main>')],flags=re.S)
for p in ['images-module-16/N16.1-justificatifs-expert-comptable-declare.html','images-module-11/N11.1-fenetre-contre-passer-l-affectation-expert-comptable.html']:
    print('=====',p); print(m(p)[:3500])
