import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20l')
from lib import *
I='E240'
s=lire(dep(I)); s=titre(s,'Fiche d’un ticket · annulation du bordereau notée · PILIQI'); s=strip_marques(s); s=marque_css(s)
i=s.index('<div id="modal" class="modal-fige">'); s=sans_inert(s[:i]+'</body></html>')
s=rempl(s,'<div><dt>Bordereau</dt><dd>PABLO-2027-1182</dd></div>','<div><dt>Bordereau</dt><dd>PABLO-2027-1182 · annulé</dd></div>')
s=rempl(s,'<div><dt>Visa à obtenir au plus tard le</dt><dd>29/02/2028</dd></div>','<div><dt>Annulation notée le</dt><dd>03/12/2027 par H. Perrin</dd></div><div><dt>Nouveau bordereau</dt><dd>PABLO-2027-1195</dd></div>')
s=regsub(s,r'<p class="pg-gris" style="margin:10px 0 0">En attente du visa.*?</p><div class="pg-btns pg-mt">.*?</div>','<p class="pg-gris" style="margin:10px 0 0">Le bordereau PABLO-2027-1182 est annulé ; un bordereau ne se modifie pas, le nouveau couvre les articles restants.</p>',1)
s=flash_dans_main(s,flash('Annulation du bordereau notée','Le ticket indique le bordereau annulé et son remplaçant. Le geste est inscrit au journal d’audit.'))
s=bande(s,[nouveau('Fiche d’un ticket · annulation du bordereau notée','la fiche du ticket TK-MTR-2027-008124 après la note de l’annulation : bordereau annulé, date, auteur et n° du nouveau bordereau','territoires-et-ventes-hors-de-france.md l. 109'),
 ajout('le ticket indique le bordereau à annuler jusqu’à ce que l’annulation soit notée sur sa fiche (date, auteur, n° du nouveau bordereau s’il y en a un), en ajout seul (territoires-et-ventes-hors-de-france.md l. 109).'),
 ajout('la note de l’annulation porte son jeton de demande répétée (demandes-repetees.md l. 16).')])
ecrire(dos(I),nom(I),s); sauver_liens(); print('ok')
