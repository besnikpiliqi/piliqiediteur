"""Petites corrections de texte des écrans. Une fois (--ecrit)."""
import re,sys
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
W='--ecrit' in sys.argv
def ed(p,*xs):
    s=open(EC+p,encoding='utf-8').read(); o=s
    for a,b in xs:
        n=len(re.findall(a,s)); assert n==1,(p,n,a[:90]); s=re.sub(a,lambda m:m.expand(b) if '\\g' in b else b,s)
    if W and s!=o: open(EC+p,'w',encoding='utf-8').write(s)
    print('ok',p)
ed('images-module-06/F6.15-cloturer-la-journee-confirmation.html',
 (r'la journée ne se rouvre pas\.</p>','la journée ne se rouvre pas.</p><p><b>Ensuite, plus aucune vente n’est possible aujourd’hui :</b> les ventes reprennent après minuit.</p>'))
ed('images-module-13/R13.1-credit-de-tva-de-depart-societe-du-cabinet-apres.html',
 (r'<div class="piliqi-credit__message piliqi-credit__message--info" data-message-de-la-tva="non_verifie" role="status">(?:(?!</div>).)*?<div class="piliqi-credit__actions">(?:(?!</div>).)*?</div></div>',''))
ed('images-module-1d/images-module-10-E10.5-impots-et-taxes.html',
 (r'PILIQI ne montre ici que les échéances qu’il tient : celles que la société note et celles que son cabinet lié remet\.','PILIQI crée les échéances de votre société d’après ses régimes ; vous pouvez en noter d’autres.'))
ed('images-module-1d/images-module-10-E10.5-impots-et-taxes-cabinet.html',
 (r'PILIQI montre ici les échéances de votre société, notées par vous ou par votre expert-comptable\.','PILIQI crée les échéances de votre société d’après ses régimes ; vous ou votre expert-comptable pouvez en noter d’autres.'))
for f in ['a-preparer','deposee-et-notee','preparee','noter-le-depot']:
    ed(f'images-module-17/R17.3-declaration-2035-{f}.html',(r'deuxième jour ouvré après le 1er avril, prorogée chaque année ; à confirmer','le deuxième jour ouvré qui suit le 1er mai, à confirmer'))
import csv
p=[r[-1] for r in csv.reader(open('/tmp/claude-0/s/776445562285/scratchpad/plan-parties/donnees/dossiers-ecrans.tsv',encoding='utf-8'),delimiter='\t') if r[:2]==['comptable','447']][0]
ed(p,(r'deuxième jour ouvré après le 1er avril, prorogée chaque année ; à confirmer','le deuxième jour ouvré qui suit le 1er mai, à confirmer'))
