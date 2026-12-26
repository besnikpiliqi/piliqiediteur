import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20l')
from lib import *
I='E113'; NOM=nom(I); DEP=dep(I)
MOD='images-module-10/N10.8-ajouter-un-trajet.html'
m=lire(MOD); v=strip_marques(voile(m)); v=v[:v.rindex('</body>')] if '</body>' in v else v
v=regsub(v,r'<div class="alerte alerte--info" role="status">.*?</div></div>(?=</div><div class="fenetre__pied">)','',1) if False else v
# remplacer l'estimation chiffrée par la phrase de la règle
v=rempl(v,'<p><b>Estimation 170,04 €</b> · calculée à la validation</p>','<p><b>Estimation, calculée à la validation</b></p>')
s=lire(DEP)
s=titre(s,'Ajouter un trajet · PILIQI'); s=strip_marques(s); s=marque_css(s)
a=poser_voile(s,v.rstrip())
a=bande(a,[nouveau('Mes notes de frais · ajouter un trajet','fenêtre « Ajouter un trajet » : véhicule, date, kilomètres, départ, arrivée, motif, aller et retour, kilomètres déjà indemnisés cette année hors de PILIQI','charges-et-tva.md l. 50–54'),
 ajout('le trajet se dépose comme une note de frais, avec le véhicule de « Mes véhicules » ; avant son premier trajet de l’année, le compte saisit les kilomètres déjà indemnisés hors de PILIQI, figés ensuite (charges-et-tva.md l. 50 et l. 52).'),
 ajout('avant sa validation, le trajet ne montre aucun montant, seulement « Estimation, calculée à la validation » (charges-et-tva.md l. 53).')])
ecrire(dos(I),NOM,a)
lien(NOM,'Déposer le trajet',dos(I)[-2:]+':'+NOM+'-apres'); lien(NOM,'Annuler','depart'); lien(NOM,'Fermer','depart')
for t in ['Véhicule','Date du trajet','Kilomètres','Départ','Arrivée','Motif','Aller et retour','Kilomètres déjà indemnisés cette année hors de PILIQI']: lien(NOM,t,'affichage')
# après
b=s
b=titre(b,"Trajet déposé · PILIQI"); b=strip_marques(b); b=marque_css(b)
ligne=('<tr class=""><td class="" data-l="Date">02/12/2027</td><td class="" data-l="Objet"><b>Trajet Montreuil – Reims</b><br><span class="apercu__raison">320 km, aller et retour · Peugeot 208 · GE-418-KT</span></td>'
 '<td class="num" data-l="Montant TTC">Estimation, calculée à la validation</td><td class="" data-l="Pièce"><span class="nombre-fixe">État du trajet</span></td>'
 '<td class="" data-l="État"><span style="display:inline-flex;flex-wrap:wrap;gap:8px;justify-content:flex-end"><span class="pastille pastille--attention pastille--petite"><span class="pastille__point"></span>À valider</span></span></td></tr>')
b=rempl(b,'<tbody><tr>','<tbody>'+ligne+'<tr>')
b=flash_dans_main(b,flash('Trajet déposé','Il naît « à valider » dans les charges de l’établissement ; son montant se calcule à la validation.'))
b=bande(b,[nouveau('Mes notes de frais · trajet déposé','la liste des notes après le dépôt d’un trajet : une ligne « à valider », sans montant avant la validation','charges-et-tva.md l. 50 et l. 53'),
 ajout('la pièce du trajet est l’état du trajet établi par PILIQI (charges-et-tva.md l. 52).')])
ecrire(dos(I),NOM+'-apres',b)
sauver_liens(); print('ok')
