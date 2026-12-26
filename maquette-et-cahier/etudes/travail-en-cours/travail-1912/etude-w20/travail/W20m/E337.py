import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20m')
from lib import *
NOM=nom('E337'); DOS=dos('E337'); DEP=dep('E337')
RD='donnees-personnelles.md l. 18, l. 20 et l. 21'
mod=lire('images-module-21/N21.2-noter-une-demande-remplie.html')
v=mod[mod.index('<div class="voile'):]
v=v[:v.index('</div></div></body></html>')+len('</div></div>')]
# fenêtre : mêmes champs, sans les marques ; le cabinet note la demande reçue par courrier
assert v.count('<div class="voile')==1
def base():
    s=lire(DEP); s=strip_marques(s); s=marque_css(s)
    s=css_force(s,mod,[r'\.fenetre',r'\.bouton-fermer',r'\.voile',r'\.p21-'],'w20m-fen')
    return s
s=base()
s=titre(s,'Noter une demande · PILIQI')
s=inerter(s)
s=poser_voile(s,v)
s=bande(s,[nouveau('Noter une demande · espace du cabinet','fenêtre « Noter une demande » ouverte depuis « Données personnelles » du cabinet : personne, adresse, droits demandés, date de réception et canal, avec l’échéance au mois suivant',RD),
 ajout('la demande se note par le propriétaire du cabinet, pour les données du cabinet : personne, natures, date de réception, canal (donnees-personnelles.md l. 18 et l. 20).'),
 ajout('l’échéance est la réception plus un mois, au même quantième ; une prolongation de deux mois au plus se note avant l’échéance, avec son motif (donnees-personnelles.md l. 21).'),
 ajout('PILIQI ne demande aucune copie d’une pièce d’identité (donnees-personnelles.md l. 25).')])
ecrire(DOS,NOM,s)
lien(NOM,'Fermer','depart'); lien(NOM,'Annuler','depart'); lien(NOM,'Noter la demande','21:'+NOM+'-apres')
# après
a=base()
a=titre(a,'Demande notée · PILIQI')
tr=('<tr class="lx-clic"><td data-l="Personne"><div class="lx-v"><div class="lx-doc"><span class="lx-nom">Léa Fabre</span><div class="cx-sub"><span>Courrier</span></div></div></div></td>'
 '<td data-l="Demande"><div class="lx-v">Accès · Portabilité</div></td><td data-l="Reçue le"><div class="lx-v">02/12/2027</div></td>'
 '<td data-l="Échéance"><div class="lx-v"><div class="lx-doc"><span class="lx-nom">02/01/2028</span><div class="cx-sub"><span><span class="p21-chip p21-chip--n">Dans 30 jours</span></span></div></div></div></td>'
 '<td data-l="État"><div class="lx-v"><span class="pastille pastille--info"><span class="pastille__point"></span>Reçue</span></div></td></tr>')
a=rempl(a,'</tbody>',tr+'</tbody>')
a=flash_dans_main(a,flash('Demande notée.','Léa Fabre · accès et portabilité, reçue le 02/12/2027 : à répondre au plus tard le 02/01/2028.'))
a=bande(a,[nouveau('Demande notée · espace du cabinet','liste des demandes du cabinet après « Noter la demande » : la demande de Léa Fabre, « Reçue », avec son échéance',RD),
 ajout('état « Reçue » et échéance au mois suivant la réception, avec le nombre de jours restants (donnees-personnelles.md l. 21 et l. 22).')])
ecrire(DOS,NOM+'-apres',a)
sauver_liens()
print('ok')
