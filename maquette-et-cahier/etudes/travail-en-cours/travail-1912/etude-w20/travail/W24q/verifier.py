import re,os
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-module-14/'
AV='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24q/avant/'
PAGES=['R14.1-journal-ventes','R14.1-fenetre-cloture-de-caisse','R14.1-fenetre-facture','R14.1-fenetre-poser-une-question-cloture','R14.1-fenetre-ticket','R14.1-fenetre-ventes-au-comptoir','R14.1-societe-suspendue']
pb=0
def pbl(n,m):
    global pb; pb+=1; print('  PROBLÈME [%s] : %s'%(n,m))
for n in PAGES:
    a=open(AV+n+'.html',encoding='utf-8').read(); b=open(EC+n+'.html',encoding='utf-8').read()
    if b.count('<style id="w24q">')!=1: pbl(n,'style w24q absent ou en double'); continue
    r=re.sub(r'<style id="w24q">.*?</style>','',b,flags=re.S)
    if r!=a: pbl(n,'hors style w24q, la page diffère de sa copie avant')
    if not b.rstrip().endswith('</html>'): pbl(n,'page tronquée')
    pg=os.path.getmtime(EC+n+'.html')
    for v in ['clair','sombre']:
        for w in ['1280','390']:
            f=EC+f'{n}-{v}-{w}.webp'
            if not os.path.exists(f) or os.path.getmtime(f)<pg or os.path.getsize(f)<2000: pbl(n,'image absente, vide ou plus ancienne : '+os.path.basename(f))
            else:
                from PIL import Image
                try: Image.open(f).load()
                except Exception as e: pbl(n,'image illisible '+f)
print('FIN :',pb,'problème'+('s' if pb>1 else ''))
