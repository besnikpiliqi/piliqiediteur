"""Version 24 : liens des pages de retour de Stripe (N23.4-retour-*) : facture et liens légaux."""
import sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-c-dessin/integration')
from commun_v24 import *
LEGAUX={'Mentions légales':'2b:N9-mentions-legales','Politique de confidentialité':'2b:N10-politique-de-confidentialite',
        'Conditions générales d’utilisation':'2b:N11-conditions-generales','Aide':'2b:N13-aide-et-contact'}
FACTURE={'N23.4-retour-reussi':'N23.3-page-publique-payee','N23.4-retour-en-attente':'N23.3-page-publique-en-attente',
         'N23.4-retour-refuse':'N23.3-page-publique-a-payer'}
inv,dec=decisions.charger('23'); P={p['page']:p for p in inv['pages']}; neuves=[]
for pg,f in FACTURE.items():
    for e in P[pg]['elements']:
        lib=commun.norm(e['libelle'])
        if e['zone']!='contenu': continue
        if lib in LEGAUX: d={'decision':'hors','cible_hors':LEGAUX[lib],'raison':'Vague C : lien légal du pied de page'}
        elif lib=='Revenir à la facture': d={'decision':'page','cible':f,'raison':'Vague C : la page publique de la facture'}
        else: continue
        d.update(page=pg,index=e['i'],libelle=e['libelle'],w20='vagueC',w16='nouveau'); neuves.append(d)
cles={(x['page'],x['index']) for x in neuves}
dec['elements']=[x for x in dec['elements'] if (x['page'],x['index']) not in cles]+neuves
assert not decisions.fusionner(inv,dec)[1]
ecrire(MOT+'parties/23/decisions.json',dec)
w=lire(MOT+'parties/23/w20.json'); w['entrees']=[x for x in w['entrees'] if (x['page'],x['index']) not in cles]+neuves
ecrire(MOT+'parties/23/w20.json',w)
print(len(neuves),'liens posés')
