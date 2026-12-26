"""Version 24 : liens posés à la main après relevé (pages légales, recherche de Jean P., menus de la partie 17 vers le
même écran d'un autre membre, facture refusée du cabinet)."""
import sys, json
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-c-dessin/integration')
from commun_v24 import *
LEGALES={'P PILIQI':'2b:C1-connexion-v2','Aide et contact':'2b:N13-aide-et-contact',
         'Télécharger (PDF)':'2b:N24.9-apercu-pdf-conditions-generales-version-03-12-2027'}
CUMUL={}
def poser(nn, choisir):
    inv,dec=decisions.charger(nn); fin=decisions.fusionner(inv,dec)[0]; neuves=[]
    for p in inv['pages']:
        for e in p['elements']:
            d=choisir(p,e,fin[p['page']][e['i']],inv)
            if d is None: continue
            d.update(page=p['page'],index=e['i'],libelle=e['libelle'],w20='vagueC',w16='nouveau'); neuves.append(d)
    cles={(x['page'],x['index']) for x in neuves}
    dec['elements']=[x for x in dec['elements'] if (x['page'],x['index']) not in cles]+neuves
    err=decisions.fusionner(inv,dec)[1]
    assert not err,(nn,err[:3])
    ecrire(MOT+'parties/%s/decisions.json'%nn,dec)
    w=lire(MOT+'parties/%s/w20.json'%nn); w['entrees']=[x for x in w['entrees'] if (x['page'],x['index']) not in cles]+neuves
    ecrire(MOT+'parties/%s/w20.json'%nn,w)
    print(nn,len(neuves))

def hors(c,r): return {'decision':'hors','cible_hors':c,'raison':'Vague C : '+r}
def page(c,r): return {'decision':'page','cible':c,'raison':'Vague C : '+r}

apercu=[p for p in lire(MOT+'parties/2b/inventaire.json')['pages'] if p['page'].startswith('N24.9-apercu-pdf-conditions-generales-version-03-12')]
LEGALES['Télécharger (PDF)']='2b:'+apercu[0]['page']
def legales(p,e,x,inv):
    if e['zone']!='contenu' or not p['page'].startswith(('N9-','N10-','N11-','N12-')): return None
    lib=commun.norm(e['libelle'])
    if x.get('action')!='a_dessiner': return None
    if lib in LEGALES: return page(LEGALES[lib].split(':',1)[1],'page du pied de page')
    return {'decision':'sans_effet','raison':'Vague C : lien vers le site public'}

def jean(p,e,x,inv):
    if e['zone']=='entete' and commun.norm(e['libelle']).startswith('Rechercher') and p['page'].startswith(('E14','N14','P10-profil-expert')) and x.get('action')=='hors' and p['compte'].startswith(('JP','SM')):
        return hors('26:N26.2-palette-ctrl-k-ouverte-vue-paul-r-membre-cabinet','la recherche, vue d’un compte du cabinet')

def menus17(p,e,x,inv):
    lib=commun.norm(e['libelle'])
    if e['zone']=='menu' and x.get('action')=='hors' and lib in ('Mon temps','Honoraires à facturer'):
        for c in inv['pages']:
            if lib in c['menu_actif'] and not c['a_fenetre'] and c['page']!=p['page'] and commun.menu_autre_exemple(p['compte'],c['compte']):
                return page(c['page'],'le même écran, dessiné pour un autre membre du cabinet')
    if p['page'].startswith('WC7-') and lib=='Émettre les 5 factures prêtes':
        return page('N17.5-honoraires-facturer-apres-emission-cinq-factures','les factures sont émises')

ENTETE={'Rechercher Ctrl K':'E26.11-palette-ouverte','Notifications':'N26.5-carte-de-notification-etablissement-ouverture-de-session'}
def refus(p,e,x,inv):
    lib=commun.norm(e['libelle'])
    if p['page']=='WC4-facture-refusee-client-non-lie' and e['zone']=='entete':
        if lib in ENTETE: return hors('26:'+ENTETE[lib],'en-tête du panneau du cabinet')
        if lib.startswith('CD Claire'): return hors('26:F26.20-menu-du-compte-panneau-proprietaire','menu du compte')

poser('2b',legales); poser('14',jean); poser('17',menus17); poser('26',refus); poser('2',jean)
