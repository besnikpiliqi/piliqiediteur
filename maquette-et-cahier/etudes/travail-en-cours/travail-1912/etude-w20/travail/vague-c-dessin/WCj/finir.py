import re
E='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-module-2d/'
def r(p,rx,b):
    s=open(E+p,encoding='utf-8').read(); s,n=re.subn(rx,b,s); assert n==1,(p,rx[:50],n); open(E+p,'w',encoding='utf-8').write(s)
r('VC1-verification-cabinet-v2.html',r"Votre cabinet invitera et liera ses clients une fois validé, son code d’activité contrôlé et son inscription au tableau de l’Ordre vérifiée\.","Votre cabinet est vérifié : il invite et lie ses clients.")
r('VC3-nouveau-courrier.html',r"<span>Gérante de Cabinet Exemple</span><span>12 rue des Archives</span><span>69003 Lyon</span>","<span>Présidente de Cabinet Exemple</span><span>18 rue de la République</span><span>69002 Lyon</span>")
r('VC3-depot-de-pieces.html',r"PDF, JPG, PNG, 10 Mo au plus","PDF, JPG, PNG, HEIC (photo d’iPhone, convertie en JPEG), 10 Mo au plus")
for p in ('VC4-ordre-radiee','VC6-cabinet-revoque','VC6-cabinet-suspendu','VC6-cabinet-resilie'):
    r(p+'.html',r'<button class="ni"><span aria-hidden="true" class="dsq c-c"></span><span class="nl"><span class="nd">0388</span> Dr A\. K\.</span><span class="ld(?: on)?" title="[^"]*"></span></button>','')
