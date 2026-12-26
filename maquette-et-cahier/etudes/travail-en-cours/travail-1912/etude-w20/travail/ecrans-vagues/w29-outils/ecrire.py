import json, re, collections, os
OUT='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/ecrans-vagues/w29-releve'
rows=json.load(open('rows.json'))
MEN={d['f']:d for d in json.load(open('menus.json'))}
for x in rows:
    n=x['name']; ch=x['ch']
    if x['control'] and (n.startswith('C4-') or (x['orig']=='images-remises-p1-p2' and n.startswith('A-creation'))) and not x['retire']:
        ch=ch.replace("case ôtée : interrupteur « Je vends moi-même ici » de la carte du propriétaire, sa bulle, son mot de passe et l'état « Vous ne vendez pas ici » ; la carte garde « Tous les droits »",
                      "case ôtée : bloc « Votre vente » du formulaire (case « Je vends moi-même ici », explication « Sans elle, vous supervisez sans vendre », mot de passe qui ne sert qu'à la case)")
        if n=='A-creation-etape-4': ch+=" ; cet état ne montrait que la case cochée : à retirer s'il répète « A-creation »"
    if (n.startswith('PR5-lecture-seule-') or n.startswith('N23.1-compte-societe-suspendue')) and x['sc']:
        ch+=" ; À VÉRIFIER : société suspendue ou établissement cédé, garder « Caisse » seulement si le menu d'un vendeur la garde en lecture seule"
    if n.startswith('N22.2-') : ch+=" ; écran d'une API refusée (api-et-webhooks.md) : sans objet, à retirer plutôt qu'à redessiner"
    if re.search(r"Retiré · « Caisse »",open('texte/'+x['f']+'.txt',encoding='utf-8').read()) and x['copie']:
        v=x['f'].replace('/','/depart-',1)
        if 'Caisse' in (MEN.get(v,{}).get('nav') or []):
            ch+=" ; modèle : la copie « depart-… » voisine, pour l'entrée « Caisse » seule (ne pas reprendre son entrée « Charges de l'établissement », retirée à dessein)"
    if x['dep']:
        ch="copie « Tel qu'il est » (état de départ) : ne pas redessiner ; à retirer si la règle sans historique la vise. Elle montre : "+ch
    x['ch']=ch
rows.append(dict(f='images-module-1b/index.html',nature='b',ch="index : ôter le lien vers ../images-remises-p1-p2/A-creation-etape-3.html (écran « Votre vente » à retirer)",dep=False,copie=False,orig='images-module-1b',name='index',cab=False,moi=False,control=False,stepper=False,recap=False,sc=False,retire=False,h1='',who=''))
rows.sort(key=lambda x:(x['dep'],x['nature'],x['f']))
with open(OUT+'/releve-maquette.tsv','w',encoding='utf-8') as o:
    o.write('chemin\tnature\tchangement\n')
    for x in rows: o.write('%s\t%s\t%s\n'%(x['f'],x['nature'],x['ch'].replace('\t',' ')))
main=[x for x in rows if not x['dep']]; dep=[x for x in rows if x['dep']]
def cnt(s): return {n:sum(1 for x in s if x['nature']==n) for n in 'abc'}
def dist(s): return len({(x['orig'],x['name']) for x in s})
stats=dict(total=len(rows),main=len(main),dep=len(dep),cm=cnt(main),cd=cnt(dep),dm=dist(main),
 da={n:dist([x for x in main if x['nature']==n]) for n in 'abc'},
 ret=sum(1 for x in main if x['retire']), retn=sorted({x['f'] for x in main if x['retire']}),
 sc=sum(1 for x in main if x['sc']), steps=sum(1 for x in main if x['stepper']), idx=sum(1 for x in main if x['name']=='index'),
 gestes=sum(1 for x in main if 'ajoutés comme' in x['ch'] or 'Nouveau paiement » ajouté' in x['ch'] or '« Avoir » ajouté' in x['ch'] or 'ajouter le geste de facturation' in x['ch']),
 retire_maisbande=sum(1 for x in main if 'Retiré · « Caisse »' in x['ch']),
 sauf=sum(1 for x in main if 'sauf celui de vendre' in x['ch']),
 mods=dict(sorted(collections.Counter(x['f'].split('/')[0] for x in main).items())))
print(json.dumps(stats,ensure_ascii=False,indent=1))
# annexe W28 : pages de cabinet avec « Caisse », hors relevé
r=json.load(open('menus.json'))
inrows={x['f'] for x in rows}
w28=[d['f'] for d in r if d['bctx']==['Établissement'] and d['who'] and 'Cabinet' in d['who'][1] and 'Caisse' in (d.get('nav') or []) and d['f'] not in inrows and not d['f'].split('/')[1].startswith('depart-')]
print(len(w28)); print('\n'.join(w28))
