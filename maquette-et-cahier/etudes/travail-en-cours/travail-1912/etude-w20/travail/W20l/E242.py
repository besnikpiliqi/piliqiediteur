import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20l')
from lib import *
I='E242'
s=lire(dep(I)); s=titre(s,'Déclaration du guichet unique · paiement noté · PILIQI'); s=strip_marques(s); s=marque_css(s)
s=retirer_voile(s)
s=rempl(s,'<span class="pastille pastille--attention pastille--petite"><span class="pastille__point"></span>Déposée · reste à payer 842,41 €</span>','<span class="pastille pastille--ok pastille--petite"><span class="pastille__point"></span>Payée</span>')
s=regsub(s,r'<span class="phrase-grise" style="display:inline">Date limite le 31/01/2028</span>','<span class="phrase-grise" style="display:inline">Date limite le 31/01/2028 · payée le 25/01/2028</span>',1)
s=rempl(s,'<div class="lecture"><span class="lecture__libelle">Notée</span><span class="lecture__valeur">le 24/01/2028 par S. Haddad</span></div>','<div class="lecture"><span class="lecture__libelle">Notée</span><span class="lecture__valeur">le 24/01/2028 par S. Haddad</span></div><div class="lecture"><span class="lecture__libelle">Payée le</span><span class="lecture__valeur">25/01/2028 · 842,41 €</span></div><div class="lecture"><span class="lecture__libelle">Référence du virement</span><span class="lecture__valeur">FR/FR07005569900/Q4.2027</span></div><div class="lecture"><span class="lecture__libelle">Paiement noté</span><span class="lecture__valeur">le 25/01/2028 par S. Haddad</span></div>')
s=rempl(s,'<p class="phrase-grise">Le paiement se fait par virement, hors de PILIQI, avec pour référence le numéro de la déclaration ; il se note ici une fois fait.</p>','<p class="phrase-grise">Paiement noté : il ne s’efface jamais.</p>')
s=rempl(s,'<a class="bouton bouton--principal" href="#">Noter le paiement</a>','')
s=flash_dans_main(s,flash('Paiement noté','La déclaration du 4e trimestre 2027 est déposée et payée : 842,41 € le 25/01/2028.'))
s=bande(s,[nouveau('Guichet unique · paiement noté','la déclaration du 4e trimestre 2027 après la note de son paiement : déposée et payée, date, montant et référence du virement','guichet-unique-oss.md l. 63'),
 ajout('le paiement se fait par virement, hors de PILIQI, avec pour référence le numéro de la déclaration ; il se note sur la déclaration et ne s’efface jamais (guichet-unique-oss.md l. 68).')])
ecrire(dos(I),nom(I),s); sauver_liens(); print('ok')
