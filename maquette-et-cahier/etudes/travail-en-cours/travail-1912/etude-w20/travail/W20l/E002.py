import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20l')
from lib import *
DEP='images-module-1d/images-module-10-E10.1-ajouter-une-charge-service-hors-de-france.html'
NOM='N10.1-confirmation-supprimer-charge-charge-valider-cha'
# --- confirmation
s=lire(DEP)
s=titre(s,'Supprimer la charge · PILIQI'); s=strip_marques(s); s=marque_css(s)
txt=('La charge « Carburant » de Station du Canal (pièce N° SC-0091877 du 27/11/2027, 84,00 € TTC) n’est pas encore validée : elle et sa pièce s’effaceront, et rien ne sera compté dans la TVA du mois. '
     'Une charge validée ne s’efface jamais ; celle-ci peut encore l’être.')
extra='<p class="fi-desc">Ce geste s’inscrit au journal d’audit de la société.</p>'
s=poser_voile(s,confirmation('Supprimer la charge',txt,'Supprimer',True,ICO_TRASH,extra))
s=bande(s,[nouveau('Charges · supprimer la charge','confirmation de la suppression d’une charge « à valider » : la charge et sa pièce s’effacent, le geste s’inscrit au journal d’audit','charges-et-tva.md l. 46'),
  ajout('avant la validation, qui a déposé la charge ou qui valide la supprime ; validée, elle ne s’efface jamais, ni sa pièce (charges-et-tva.md l. 46).'),
  ajout('chaque geste s’inscrit au journal d’audit de la société, catégorie « opérations », avec les anciennes et les nouvelles valeurs (charges-et-tva.md l. 48).')])
ecrire('images-module-10',NOM,s)
lien(NOM,'Supprimer',  'apres'); lien(NOM,'Annuler','depart'); lien(NOM,'Fermer','depart')
LIENS[0]['cible']='10:'+NOM+'-apres'
# --- après
a=lire(DEP)
a=titre(a,'Charge supprimée · PILIQI'); a=strip_marques(a); a=marque_css(a)
a=retirer_voile(a)
# retirer la ligne pc33
a=regsub(a,r'<tr class="chx-r" data-charge="pc33">.*?</tr>','',1)
a=rempl(a,'<small>14 charges chiffrées sur 15</small></td><td class="r" data-l="TTC">16\u202f104,70 €</td><td class="r" data-l="TVA déductible">2\u202f508,29 €</td>','<small>13 charges chiffrées sur 14</small></td><td class="r" data-l="TTC">16\u202f020,70 €</td><td class="r" data-l="TVA déductible">2\u202f497,09 €</td>')
a=rempl(a,'<dd class="v pc-wa">5</dd><dd class="s">dont 1 pièce sans chiffres</dd>','<dd class="v pc-wa">4</dd><dd class="s">dont 1 pièce sans chiffres</dd>')
a=regsub(a,r'<button aria-label="Carburant, novembre 2027 : [^"]*"[^>]*data-ym="2027-11"[^>]*>.*?</button>',
 '<button aria-label="Carburant, novembre 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0641" data-m="soc" data-ty="carburant" data-ym="2027-11" title="Rien de saisi : ajouter une charge carburant, novembre 2027" type="button">·</button>',1)
a=rempl(a,'avec 19,84 € de TVA de charges à valider','avec 8,64 € de TVA de charges à valider')
a=rempl(a,'5\u202f376,64 €','5\u202f365,44 €',1)
a=rempl(a,'11\u202f242,73 €','11\u202f253,93 €',3)
a=flash_dans_main(a,flash('Charge supprimée','La charge « Carburant » de Station du Canal et sa pièce sont effacées. Le geste est inscrit au journal d’audit de la société.'))
a=bande(a,[nouveau('Charges · charge supprimée','la page des charges après la suppression : la ligne a disparu, les totaux du mois, le compteur « À valider » et la TVA estimée suivent','charges-et-tva.md l. 46'),
  ajout('la charge « à valider » supprimée ne figure plus dans la liste, ni dans le tableau (charges-et-tva.md l. 46).')])
ecrire('images-module-10',NOM+'-apres',a)
sauver_liens()
print('ok')
