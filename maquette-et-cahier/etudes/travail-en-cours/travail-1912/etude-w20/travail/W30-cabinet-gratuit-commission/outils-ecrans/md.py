import pickle,re,collections
from an import *
T='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail'
W30=T+'/W30-cabinet-gratuit-commission'
lignes,titres,w29=pickle.load(open('lignes.pkl','rb'))
def montre(f):
    t=(titres.get(f) or '').replace('· PILIQI','').replace('PILIQI ·','').strip(' ·')
    if not t:
        if 'v9-stockage' in f: t='Page de la carte avec « Stockage » (proposition)'
        elif 'SP17' in f: t='Proposition de page « Abonnement des cabinets »'
    return t.replace('|','/')
def court(f):
    return f.replace('images-module-','m') if not f.startswith('/') else f
NOMS={'a':'(a) Carte et abonnement d’une société','b':'(b) Paiement par lien dans un établissement (et ce que le cabinet voit des versements)','c':'(c) Cabinet et son abonnement','d':'(d) Espace de l’éditeur','e':'(e) Site public'}
out=[]
def p(x=''): out.append(x)
c=collections.Counter(v[2] for v in lignes.values()); g=collections.Counter(v[0] for v in lignes.values())
p('# W30 : relevé des écrans (cabinet gratuit, commission de 0,20 € HT par paiement, paiement par lien au forfait)')
p()
p('Décision de l’éditeur du 23/12 (`../W28-abonnement/decision-editeur-23-12-gratuit-et-commission.md`). Relevé seulement : rien n’est dessiné ni modifié. Les prix (0,20 € HT, gratuité) sont ceux de l’éditeur.')
p()
p('## Comment lire')
p()
p('- Chemins : relatifs à `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`, « m » valant « images-module- » (le TSV `releve-ecrans.tsv` les écrit en entier). Seule la version courante de chaque page compte (la copie de `images-module-1d/` quand elle existe) ; les « depart-… » et les anciennes versions sont écartées.')
p('- La maquette montre encore les quatre formules : le passage à la carte (`../carte/`) n’est pas dessiné. Chaque changement ci-dessous s’ajoute à la carte et s’écrit par rapport à elle.')
p('- Nature : **image** (l’écran change), **bande** (annotation seule), **conditionnel** (change selon un point ouvert).')
p(f'- {len(lignes)} pages : {c["image"]} à l’image, {c["bande"]} à la bande seule, {c["conditionnel"]} conditionnelles. Par groupe : '+', '.join(f'({k}) {g[k]}' for k in 'abcde')+'.')
p('- Faits qui commandent le reste : (1) l’en-tête « PILIQI ne le touche jamais et ne prend rien dessus » devient faux sur toutes les pages du compte Stripe ; (2) dans la maquette le cabinet paie comme une entreprise (« Étendue », 86,00 € HT) ; (3) le retrait des 20 € ne change aucun total d’une société aux neuf fonctions (plafond de 79 € toujours atteint : 82,00 € au lieu de 102,00 €), mais change les lignes, et les totaux des seules sociétés qui ont le paiement par lien et restent sous le plafond (EI Studio Marchal dans les données de la carte).')
p()
for k in 'abcde':
    p('## '+NOMS[k]); p()
    fams=collections.OrderedDict()
    for f,v in lignes.items():
        if v[0]==k: fams.setdefault((v[1],v[2],v[3]),[]).append(f)
    deja=None
    for (fam,nature,txt),fs in sorted(fams.items(),key=lambda x:list(dict.fromkeys(v[1] for v in lignes.values() if v[0]==k)).index(x[0][0])):
        if fam!=deja: p('### '+fam); p(); deja=fam
        p(f'**{nature}** ({len(fs)}) : {txt}.')
        p()
        for f in fs:
            p(f'- `{court(f)}` : {montre(f)}'+(f' **[aussi W29 : {w29[f]}]**' if f in w29 else ''))
        p()
open('corps.md','w',encoding='utf-8').write('\n'.join(out)+'\n')
