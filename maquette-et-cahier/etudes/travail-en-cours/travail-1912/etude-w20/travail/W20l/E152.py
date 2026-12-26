import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20l')
from lib import *
for I,tt,fl,ft,quoi in [('E152','Nomination annulée','Nomination annulée','K. Benali redevient vendeur, avec ses autorisations d’avant. Votre choix est inscrit au journal d’audit.','annulation de la nomination : le compte reprend son rôle et ses autorisations d’avant, la carte quitte l’« À faire »'),
  ('E153','Nomination gardée','Nomination gardée','K. Benali reste responsable de Paris 11e · Oberkampf. Votre choix est inscrit au journal d’audit.','nomination gardée : elle reste en vigueur, la carte quitte l’« À faire »')]:
    s=lire(dep(I))
    s=titre(s,tt+' · PILIQI'); s=strip_marques(s); s=marque_css(s)
    s=regsub(s,r'<li data-a-faire="nomination".*?</li>(?=<li data-a-faire=)','',1)
    s=flash_dans_main(s,flash(fl,ft))
    s=bande(s,[nouveau('Tableau de bord · '+tt.lower(),quoi,'comptes-et-equipe.md l. 43–44'),
      ajout('chaque geste s’inscrit au journal d’audit, et la nomination reste dans l’« À faire » de l’espace de la société jusqu’à l’un d’eux (comptes-et-equipe.md l. 43).')])
    ecrire(dos(I),nom(I),s)
sauver_liens(); print('ok')
