"""Version 27 : relie les boutons « à dessiner » dont l'écran existe. Se passe après v26/neuves.py. Sans « --ecrit », ne fait que montrer.
Remplace la décision déjà notée du même bouton (page, index). Se relance sans effet de plus."""
import sys,json,collections
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/v25/integration')
from commun_v25 import *
MENU_AIDE={'SH':{'compte':{'vers':'26:E26.2-menu-du-compte-societe-ouvert'},'Les caisses':{'vers':'06:E6.13-caisses-de-la-societe-derniere-cloture'},'Fournisseurs':{'vers':'04:N4.1-fournisseurs-de-la-societe'},'Grand livre':{'vers':'11:N11.4-grand-livre'},'Clôture de l’exercice':{'vers':'11:N11.10-cloture-etapes'},'Données personnelles':{'vers':'21:N21.1-contrat-de-sous-traitance'}},
 'HP':{'compte':{'vers':'26:E26.1-menu-du-compte-etablissement-ouvert'},'Notifications':{'vers':'26:N26.5-carte-de-notification-etablissement-une-carte'},'Rechercher Ctrl K':{'vers':'26:E26.11-palette-ouverte'},'Factures':{'vers':'06:E6.2-factures-nature-et-recherche'},'La société':{'vers':'03:E3.3-la-societe-depuis-debits-type-et-activite'},'Tableau de bord':{'vers':'07:E7.9-tableau-de-bord-a-faire'}},
 'TG':{'compte':{'vers':'26:N26.8-menu-compte-ouvert-vu-t-girard-vendeur-vincennes'},'Factures':{'vers':'06:E6.2-factures-nature-et-recherche'},'La société':{'vers':'26:E26.8-la-societe-vincennes'}}}
n=commun.norm; ECRIT='--ecrit' in sys.argv
D={nn:decisions.charger(nn) for nn in PARTS}
P={(nn,p['page']):p for nn in PARTS for p in D[nn][0]['pages']}
F={nn:decisions.fusionner(*D[nn])[0] for nn in PARTS}
SITE='page du site public'
MENU_SITE={'Ce que fait PILIQI','Pour votre activité','Facture électronique','Caisse sécurisée','Abonnements','Cabinets','Cabinets d’expertise comptable','Sécurité et données','Avec votre comptable','Commencer'}
ASS=next('25:'+q for (m,q) in P if m=='25' and q.startswith('N25.2-assistance-piliqi-cabinet-vue-proprietaire'))
SUP='14:R14.2-fenetre-supprimer-une-charge'; CLA=next('16:'+q for (m,q) in P if m=='16' and q.startswith('N16.3-piece-classee-sans-ecriture-motif'))
def cpt(k): return str(P[tuple(k.split(':',1))]['compte'])[:12]
fait=collections.Counter(); change=collections.defaultdict(list)
for (nn,page),p in P.items():
    for e in p['elements']:
        x=F[nn][page][e['i']]
        # AIDE : la page « Aide et contact » du logiciel (N26.23) et ses propres gestes ; le cabinet et l'éditeur gardent celle du site
        l0=n(e['libelle']); qui=str(p['compte'] or ''); a=None
        if page.startswith('N26.23-') and e['zone']=='contenu': a={'decision':'affichage','raison':'geste de la page d’aide, fait par son propre programme'}
        elif page.startswith('N26.23-') and x['source']=='a_decider' and qui[:2] in MENU_AIDE: a=dict(MENU_AIDE[qui[:2]][l0 if l0 in MENU_AIDE[qui[:2]] else 'compte'])
        elif page=='N9.6-rectifier-la-periode' and l0 in ('Fermer','Annuler') and e['zone']=='fenetre': a={'decision':'page','cible_page':'N9.6-e-reporting-transactions','raison':'ferme la fenêtre'}
        elif l0=='Aide et contact' and ('Vendeur' in qui): a={'cible':'N26.23-aide-etablissement-vendeur'}
        elif l0=='Aide et contact' and ('Responsable' in qui or ('Propriétaire' in qui and 'cabinet' not in qui.lower() and 'cabinet' not in page and 'etablissement' in page)): a={'cible':'N26.23-aide-etablissement'}
        elif l0=='Aide et contact' and 'Haddad' in qui: a={'cible':'N26.23-aide-societe'}
        elif l0=='En savoir plus' and page.startswith('E6.11-'): a={'cible':'N26.23-aide-etablissement-reponse-date-d-un-paiement'}
        if a:
            if 'cible_page' in a: a['cible']=a.pop('cible_page')
            elif 'vers' in a:
                v=a.pop('vers'); m,q=v.split(':',1); assert (m,q) in P,v; a=({'decision':'page','cible':q} if m==nn else {'decision':'hors','cible_hors':v})|{'raison':'menu de la page d’aide'}
            elif 'cible' in a:
                assert ('26',a['cible']) in P,a; q=a.pop('cible'); a=({'decision':'page','cible':q} if nn=='26' else {'decision':'hors','cible_hors':'26:'+q})|{'raison':'aide du logiciel'}
            change[nn].append({'page':page,'index':e['i'],'libelle':e['libelle'],**a}); fait['AIDE '+l0[:40] if 'raison' in a and a['raison']=='aide du logiciel' else 'AIDE gestes']+=1; continue
        if x.get('action')!='a_dessiner' or (p['a_fenetre'] and e['zone']!='fenetre'): continue
        l=n(e['libelle']); c=None; y=None; public=not str(p['compte'] or '').strip()
        if public and l in MENU_SITE: y={'decision':'sans_effet','raison':SITE}
        elif public and l=='Aide et contact': c='2b:N13-aide-et-contact'
        elif public and l=='P PILIQI': c='2b:C1-connexion-v2'
        elif l=='Assistance de PILIQI': c=ASS
        elif l=='Supprimer' and page=='R14.2-apercu-piece-charge': c=SUP
        elif l=='Classer sans écriture': c=CLA
        if c:
            assert tuple(c.split(':',1)) in P,c
            if not public and cpt(c)!=str(p['compte'])[:12]: fait['autre compte, laissé : '+l]+=1; continue
            m,q=c.split(':',1); y={'decision':'page','cible':q} if m==nn else {'decision':'hors','cible_hors':c}; y['raison']='écran déjà dessiné : '+l[:50]
        if y: change[nn].append({'page':page,'index':e['i'],'libelle':e['libelle'],**y}); fait[l+' -> '+(c or 'sans effet')]+=1
for k,v in fait.items(): print(v,k)
for nn,L in change.items():
    inv,d=D[nn]; cles={(z['page'],z['index']) for z in L}
    d['elements']=[z for z in d.get('elements',[]) if (z.get('page'),z.get('index')) not in cles]+L
    _,err,_2=decisions.fusionner(inv,d); print(nn,len(L),'erreurs',len(err),err[:2])
    if ECRIT and not err: ecrire('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/%s/decisions.json'%nn,d)
print('écrit' if ECRIT else 'essai seulement')
