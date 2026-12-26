import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20l')
from lib import *
I='E190'
s=lire(dep(I))
s=titre(s,'Charges · vues par A. Morel · PILIQI'); s=strip_marques(s); s=marque_css(s)
s=allumer(s,'Charges')
lignes=[('validee','Validée par le cabinet','Loyer','01/11/2027','Foncière de l’Est','LOY-11-MTR','','Montreuil · Croix-de-Chavaux','3 480,00 €','580,00 €'),
 ('validee','Validée par le cabinet','Électricité','06/11/2027','Énergie Locale','EL-11-MTR','','Montreuil · Croix-de-Chavaux','246,00 €','41,00 €'),
 ('renvoyee','Mot du comptable : demandez au vendeur une facture au nom de la société, puis déposez-la.','Fournitures','23/11/2027','Boutique en ligne','BL-77120','Saisie du client · L. Fontaine','Vincennes · Château','129,90 €','21,65 €'),
 ('a_valider','','Carburant','27/11/2027','Station du Canal','SC-0091877','Saisie du client · H. Perrin','Montreuil · Croix-de-Chavaux','84,00 €','11,20 €'),
 ('sans','','Transport de personnes','30/11/2027','Fournisseur non renseigné','—','Saisie du client · S. Haddad','Vincennes · Château','—','—')]
inner=page_charges('Charges','Les charges des établissements de votre accès. Vous les déposez et les saisissez ; la validation revient au comptable, jamais à vous.',
 [('Validées en novembre 2027','2','3 726,00 € TTC',''),('TVA déductible de vos charges','621,00 €','charges validées de novembre 2027','ok'),('À valider','2','dont 1 pièce sans chiffres','attention'),('Renvoyées','1','en attente d’une correction','danger')],
 lignes,('Total des charges validées du mois','3 726,00 €','621,00 €'),
 filtre='Établissements de votre accès : Montreuil · Croix-de-Chavaux, Vincennes · Château')
s=remplacer_main(s,inner)
s=bande(s,[nouveau('Charges · vues par A. Morel','la page « Charges » d’un administrateur d’une sélection d’établissements : seules les charges de ses établissements, sans « Toute la société », avec la TVA déductible de ses seules charges','comptes-et-equipe.md l. 64–65'),
 ajout('« Charges » s’ouvre à tout administrateur coché « Charges : ajouter », dans sa portée ; il dépose et saisit, sans jamais valider (comptes-et-equipe.md l. 65 ; charges-et-tva.md l. 18).'),
 ajout('qui ne voit pas la TVA de la société ne voit que la TVA déductible de ses seules charges (comptes-et-equipe.md l. 64 ; charges-et-tva.md l. 124).')])
ecrire(dos(I),nom(I),s); sauver_liens(); print('ok')
