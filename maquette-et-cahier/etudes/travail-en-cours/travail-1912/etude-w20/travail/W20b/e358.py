import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20b')
from lib import *
e=ecran('E358'); d=e['depart']; nomp=e['page_nouvelle']
R='documents-de-vente.md l. 116'
p=Page(d['chemin'])
p.titre('Modèles de factures répétées · H. Perrin')
p.retirer_pop().nettoyer().css_marque()
mod=lire('images-module-04/E4.1-clients-exporter-importer-et-statut.html')
bc=re.search(r'<nav aria-label="Fil d’Ariane" class="fi-bc">.*?</nav>',mod,re.S).group(0)
chev=re.search(r'<svg.*?</svg>',bc,re.S).group(0)
seg=re.search(r'<div aria-label="Type" class="cx-seg".*?</div>',mod,re.S).group(0)
p.css_manquant('images-module-04/E4.1-clients-exporter-importer-et-statut.html','w20b-css-modeles')
p.css_manquant('images-module-06/E6.2-factures-nature-et-recherche.html','w20b-css-modeles2')
def seg_html():
    items=[('Tous','3',True),('Actifs','2',False),('Suspendus','1',False),('Arrêtés','0',False)]
    return '<div aria-label="État" class="cx-seg" role="group">'+''.join('<button aria-pressed="%s" class="%s" type="button">%s<span class="n">%s</span></button>'%('true' if on else 'false','on' if on else '',t,n) for t,n,on in items)+'</div>'
cols=['Client','Lignes du modèle','Rythme','Prochaine date','Fin','Période proposée','État','Auteur']
def ligne(client,lignes,rythme,prochaine,fin,periode,etat,cls,auteur):
    cells=[client,lignes,rythme,prochaine,fin,periode,'<span class="fi-badge %s">%s</span>'%(cls,etat),auteur]
    return '<tr>'+''.join('<td class="" data-l="%s"><div class="lx-v">%s</div></td>'%(c,v) for c,v in zip(cols,cells))+'</tr>'
rows=[
 ligne('SAS Nettoyage Pro Est','Forfait d’entretien du parc de téléphones','Chaque mois, le 5','05/01/2028','Aucune','À échoir','Actif','success','H. Perrin'),
 ligne('Opérateur Mobile Exemple','Abonnement de maintenance des bornes de caisse','Chaque trimestre, le 1er','01/01/2028','Après 8 factures','À échoir','Actif','success','H. Perrin'),
 ligne('Place de marché en ligne','Forfait de reconditionnement','Chaque mois, le dernier jour','31/12/2027','Le 31/03/2028','Échue','Suspendu','warning','R. Diallo'),
]
table=('<div class="cx-tw deb-a"><table class="cx-t lx-t"><thead><tr>'+''.join('<th class="">%s</th>'%c for c in cols)+'</tr></thead><tbody>'+''.join(rows)+'</tbody></table></div>')
interne=('<header class="fi-hd"><div class="tt"><nav aria-label="Fil d’Ariane" class="fi-bc"><span>Factures</span>'+chev+'<span>Modèles répétés</span></nav><h1>Modèles répétés</h1></div></header>'
 '<div class="fi-stack"><section class="cx-panel"><div class="cx-tb">'+seg_html()+'</div><div class="lx-liste">'+table+
 '<div class="cx-ft"><span>Affichage de 1 à 3 sur 3 résultats</span></div></div></section></div>')
p.main_remplacer(interne)
p.nav_on('Factures')
p.bande([
 li_nouveau('Modèles de factures répétées','la liste des modèles répétés de Montreuil · Croix-de-Chavaux, vue par H. Perrin : chacun prépare à sa date prévue le brouillon d’une facture qui revient',R),
 li_ajout('chaque modèle montre son client, ses lignes, son rythme et son jour, sa prochaine date, sa fin (aucune, une date ou un nombre de factures) et la période de prestation qu’il propose, à échoir ou échue',R),
 li_ajout('un modèle se suspend, reprend ou s’arrête et ne se supprime jamais : la liste ne montre que son état, « Actif » ou « Suspendu » ; aucune facture ne s’émet d’elle-même',R),
])
p.ecrire(e['dossier'],nomp)
for t in ['Tous','Actifs','Suspendus','Arrêtés']: lien(nomp,t,'affichage')
sauver_liens('e358')
print(nomp)
