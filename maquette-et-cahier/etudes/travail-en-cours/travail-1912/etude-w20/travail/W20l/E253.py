import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20l')
from lib import *
def base(I,t):
    s=lire(dep(I)); s=titre(s,t); s=strip_marques(s); s=marque_css(s)
    s=rempl(s,'<details class="menu-gestes" open="">','<details class="menu-gestes">')
    return s
# ---------- E253 : choix du mois de « Reprendre ce mois-ci »
I='E253'; NOM=nom(I)
s=base(I,'Reprendre ce mois-ci · PILIQI')
corps=('<p class="fi-desc">La charge « Loyer » de Foncière de l’Est (Montreuil · Croix-de-Chavaux, 3 480,00 € TTC) donne une nouvelle charge « à valider », avec son type, son fournisseur, son établissement et ses lignes, sans pièce ni numéro : la pièce du mois la complétera.</p>'
 '<div class="fi-form"><label class="fi-fld full"><span class="lb">Mois de la nouvelle charge</span><span class="fi-in"><select name="mois"><option>Novembre 2027</option><option selected="">Décembre 2027</option></select></span></label>'
 '<div class="alerte alerte--info" role="status">'+ICO_INFO.replace('height="22"','height="20"').replace('width="22"','width="20"')+'<div class="alerte__texte"><p>Aucune charge « Loyer » de Foncière de l’Est n’est encore saisie pour décembre 2027.</p></div></div></div>')
pied='<button class="fi-btn" type="button">Reprendre</button><button class="fi-btn gray" data-a="mclose" type="button">Annuler</button>'
a=poser_voile(s,fenetre('Reprendre ce mois-ci',corps,pied,'w2'))
a=bande(a,[nouveau('Charges · reprendre ce mois-ci','fenêtre du choix du mois : la charge validée se reprend en une nouvelle charge « à valider », au mois choisi, sans pièce ni numéro','charges-et-tva.md l. 40'),
 ajout('« Reprendre ce mois-ci » crée, pour qui peut ajouter une charge, une charge « à valider » avec son type, son fournisseur, son établissement et ses lignes, que la pièce du mois complète (charges-et-tva.md l. 40).'),
 ajout('la fenêtre dit si une charge du même type est déjà saisie pour ce mois (charges-et-tva.md l. 39).')])
ecrire(dos(I),NOM,a)
lien(NOM,'Reprendre','10:'+NOM+'-apres'); lien(NOM,'Annuler','depart'); lien(NOM,'Fermer','depart'); lien(NOM,'Mois de la nouvelle charge','affichage')
b=base(I,'Charge reprise · PILIQI')
b=rempl(b,'<dd class="v pc-wa">5</dd>','<dd class="v pc-wa">6</dd>')
b=regsub(b,r'<button aria-label="Loyer, décembre 2027 : rien de saisi[^"]*"[^>]*data-ym="2027-12"[^>]*>·</button>',
 '<button aria-label="Loyer, décembre 2027 : À valider" class="piliqi-charges__case piliqi-charges__case--a_valider" data-a="chcase" data-case="a_valider" data-d="0641" data-m="soc" data-ty="loyer" data-ym="2027-12" title="À valider" type="button">!</button>',1)
b=rempl(b,'class="pc-mois-b vide" data-a="chlm" data-d="0641" data-ym="2027-12" title="Décembre 2027 : aucune charge"','class="pc-mois-b" data-a="chlm" data-d="0641" data-ym="2027-12" title="Décembre 2027"')
b=rempl(b,'aria-label="Décembre 2027, aucune charge"','aria-label="Décembre 2027"')
b=flash_dans_main(b,flash('Charge reprise','Le loyer de Foncière de l’Est est repris en décembre 2027 : une charge « à valider », sans pièce ni numéro, attend la pièce du mois.'))
b=bande(b,[nouveau('Charges · charge reprise','la page des charges après « Reprendre ce mois-ci » : la case de décembre 2027 passe « à valider », le compteur « À valider » monte d’une','charges-et-tva.md l. 40')])
ecrire(dos(I),NOM+'-apres',b)
sauver_liens(); print('ok')
