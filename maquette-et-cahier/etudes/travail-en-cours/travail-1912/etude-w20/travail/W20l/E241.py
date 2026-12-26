import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20l')
from lib import *
I='E241'
s=lire(dep(I)); s=titre(s,'Ventes à distance · fin de l’inscription notée · PILIQI'); s=strip_marques(s); s=marque_css(s)
s=retirer_voile(s)
s=rempl(s,'<span class="pastille pastille--ok pastille--petite">Inscrite</span>','<span class="pastille pastille--attention pastille--petite">Fin notée</span>')
s=rempl(s,'<div class="lecture"><span class="lecture__libelle">Numéro de TVA</span><span class="lecture__valeur">FR07005569900</span></div>','<div class="lecture"><span class="lecture__libelle">Numéro de TVA</span><span class="lecture__valeur">FR07005569900</span></div><div class="lecture"><span class="lecture__libelle">Fin</span><span class="lecture__valeur">Sortie demandée le 03/12/2027</span></div><div class="lecture"><span class="lecture__libelle">Fin effective</span><span class="lecture__valeur">01/01/2028</span></div><div class="lecture"><span class="lecture__libelle">Fin notée</span><span class="lecture__valeur">le 03/12/2027 par S. Haddad</span></div>')
s=rempl(s,'La société vend à distance au taux du pays du client ; PILIQI prépare la déclaration de chaque trimestre, que la société dépose sur impots.gouv.fr.','Jusqu’au 31/12/2027, la société vend à distance au taux du pays du client ; dès le 01/01/2028, la vente à distance ne se fait plus dans PILIQI. La déclaration du 4e trimestre 2027 reste due : PILIQI la prépare, la société la dépose sur impots.gouv.fr.')
s=rempl(s,'<a class="bouton bouton--secondaire" href="#">Noter la fin de l’inscription</a>','')
s=flash_dans_main(s,flash('Fin de l’inscription notée','La sortie du guichet unique prend effet le 01/12/2028 un trimestre civil complet plus tard.'.replace('le 01/12/2028 un trimestre civil complet plus tard','le 01/01/2028')+' La note ne s’efface jamais.'))
s=bande(s,[nouveau('Ventes à distance · fin de l’inscription notée','la page de la société après la note de la fin de son inscription : état « Fin notée », motif, date d’effet, déclaration du dernier trimestre encore due','guichet-unique-oss.md l. 28'),
 ajout('le propriétaire note la fin : « Sortie demandée » ou « Exclusion par l’administration », avec sa date d’effet, toujours le premier jour d’un trimestre civil (guichet-unique-oss.md l. 28).'),
 ajout('la société sortie dépose aussi la déclaration de son dernier trimestre (guichet-unique-oss.md l. 63).')])
ecrire(dos(I),nom(I),s)
lien(nom(I),'Déclarations du guichet unique','07:N7.15-guichet-unique-oss')
sauver_liens(); print('ok')
