"""Version 28 : donne son écran à chaque bouton ajouté depuis la version 27. Se passe après v27/relier.py --ecrit.
Ne touche qu'un bouton encore « à décider » ; se relance sans effet de plus. Sans « --ecrit », ne fait que montrer."""
import sys,collections
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/v25/integration')
from commun_v25 import *
n=commun.norm; ECRIT='--ecrit' in sys.argv
D={nn:decisions.charger(nn) for nn in PARTS}; P={(nn,p['page']):p for nn in PARTS for p in D[nn][0]['pages']}; F={nn:decisions.fusionner(*D[nn])[0] for nn in PARTS}
C={}
def pose(pages,**t):
    for q in pages: C.setdefault(q,{}).update({k.replace('_',' '):v for k,v in t.items()})
etapes={'Voir les écritures':'11:N11.2-ecritures','Voir la banque':'11:N11.7-banque-operations-a-affecter','Voir les travaux':'11:N11.9-tout-valide','Voir la balance':'11:N11.5-balance','Voir les comptes annuels':'11:N11.11-comptes-arretes'}
admin={'Voir les écritures':'MENU:Écritures','Voir la banque':'11:N11.7-banque-lecture-seule','Voir les travaux':'11:N11.9-lecture-seule','Voir la balance':'11:N11.12-balance-lue-administrateur-fontaine-sas-mobile-e','Voir les comptes annuels':'11:N11.11-comptes-annuels'}
for q in ('11:N11.10-cloture-etapes','11:N11.10-cloturer-l-exercice','11:N11.10-exercice-clos','16:F16.17-cloture-compte-4711-et-etats'): C[q]=dict(etapes)
for q in ('11:N11.10-lecture-seule','1c:images-module-11-N11.10-lecture-seule'): C[q]=dict(admin)
for q in ('tenue-dans-piliqi','changer-la-tenue','conditions-manquantes'): C['11:N11.1-'+q]={'Bilan d’ouverture':'11:N11.14-bilan-d-ouverture-vide'}
C['11:N11.7-affecter-a-classer']={'Mettre en attente':'16:F16.12-affecter-mettre-en-attente'}
for q in ('immobilisations','apercu-pdf-tableau-immobilisations-amortissement','ajouter-une-immobilisation','ajouter-sans-date','sortir-ou-ceder','immobilisations-administrateur'): C['11:N11.8-'+q]={'Comptoirs et mobilier de Vincennes':'11:N11.8-immobilisation-fiche'}
C['11:N11.17-page-ecritures-menu-entrepreneur-individuel-bnc']={'Livre-journal des recettes et des dépenses':'11:N11.16-livre-journal-des-recettes-et-des-depenses'}
for q,c in (('','N10.8-ajouter-un-trajet'),('-refus-carte-grise','N10.8-ajouter-un-trajet'),('-sans-trajet','N10.8-ajouter-un-trajet-premier-trajet')): C['10:N10.11-trajet-dans-les-charges'+q]={'Ajouter un trajet':'10:'+c}
m={'Achats et dépenses':'10:E10.6-achats-et-depenses-sans-cabinet','Trésorerie':'10:E10.4-tresorerie','Noter un dépôt':'17:N17.10-impots-et-taxes-noter-un-depot-proprietaire'}; I='10:N10.12-impots-et-taxes-'
C['10:N10.12-estimer-l-impot']=m|{'Impôts et taxes':I+'a-estimer','Annuler':I+'a-estimer','Enregistrer l’estimation':I+'estimation-enregistree'}
C[I+'a-estimer']=m|{'Estimer l’impôt':'10:N10.12-estimer-l-impot'}; C[I+'estimation-enregistree']=m|{'Préparer une nouvelle estimation':'10:N10.12-estimer-l-impot'}
DESSIN={'Valider':'Fenêtre « Valider » de l’impôt sur les sociétés, aux travaux d’inventaire'}
change=collections.defaultdict(list)
for (nn,page),p in P.items():
    for e in p['elements']:
        x=F[nn][page][e['i']]
        if x['source']!='a_decider': continue
        l=n(e['libelle']); c={n(k):v for k,v in C.get(nn+':'+page,{}).items()}.get(l); y=None
        if c and c.startswith('MENU:'):
            z=next(F[nn][page][k['i']] for k in p['elements'] if k['zone']=='menu' and n(k['libelle'])==n(c[5:])); c=nn+':'+z['cible'] if z.get('cible') else z.get('cible_hors')
        if c:
            a,q=c.split(':',1); assert (a,q) in P,c; y={'decision':'page','cible':q} if a==nn else {'decision':'hors','cible_hors':c}; y['raison']='écran déjà dessiné : '+l[:50]
        elif nn=='11' and page.startswith('N11.9-') and l in DESSIN: y={'decision':'a_dessiner','ecran':DESSIN[l],'raison':'les fenêtres dessinées valident un autre travail'}
        if y is None: print('RESTE',nn,page,e['i'],e['zone'],l); continue
        change[nn].append({'page':page,'index':e['i'],'libelle':e['libelle'],**y}); print(nn,page,l,'->',y.get('cible') or y.get('cible_hors') or y['decision'])
for nn,L in change.items():
    inv,d=D[nn]; k={(z['page'],z['index']) for z in L}; d['elements']=[z for z in d.get('elements',[]) if (z.get('page'),z.get('index')) not in k]+L
    err=decisions.fusionner(inv,d)[1]; print(nn,len(L),'erreurs',len(err),err[:2])
    if ECRIT and not err: ecrire('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/%s/decisions.json'%nn,d)
