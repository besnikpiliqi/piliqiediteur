import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20l')
from lib import *
# --- E255 : Ferme du Val, remboursement forfaitaire agricole
I='E255'
s=lire(dep(I))
s=titre(s,'Charges · M. Brunet, Ferme du Val · PILIQI'); s=strip_marques(s); s=marque_css(s)
s=allumer(s,'Charges')
L=[('validee','Validée par le propriétaire','Électricité','05/11/2027','Énergie Locale','EL-11-FDV','','Toute la société','312,00 €','Aucune'),
 ('validee','Validée par le propriétaire','Assurances','02/11/2027','Assurance Commerce Plus','AC-11-FDV','','Toute la société','540,00 €','Aucune'),
 ('validee','Validée par le propriétaire','Entretien et réparations','14/11/2027','Garage du Val','GV-2027-0317','','Toute la société','360,00 €','Aucune'),
 ('validee','Validée par le propriétaire','Fournitures','20/11/2027','Semences et Engrais du Val','SE-77120','','Toute la société','144,00 €','Aucune')]
inner=page_charges('Charges','Les charges de la société, avec leurs montants tels que l’écrit la pièce du fournisseur. Vous les validez vous-même, aucun comptable ne le faisant.',
 [('Validées en novembre 2027','4','1 356,00 € TTC',''),('TVA déductible','Aucune','remboursement forfaitaire agricole','')," ".join([]) and None or ('À valider','0','rien en attente',''),('Renvoyées','0','rien à corriger','')],
 L,('Total des charges validées du mois','1 356,00 €','Aucune'),
 phrase='Aucune TVA de vos charges ne se déduit : elle reste dans leur coût.')
s=remplacer_main(s,inner)
s=bande(s,[nouveau('Charges · M. Brunet, Ferme du Val','la page « Charges » d’une société au remboursement forfaitaire agricole : les montants des pièces, aucune TVA déductible, aucune TVA du mois','charges-et-tva.md l. 79'),
 ajout('au remboursement forfaitaire agricole, aucune charge n’a de TVA déductible : elle garde les montants de sa pièce, leur TVA restant dans son coût, et une phrase grise le dit (charges-et-tva.md l. 79).'),
 ajout('le propriétaire valide les charges tant qu’aucun comptable ne le fait : « Validée par le propriétaire » (charges-et-tva.md l. 17).')])
ecrire(dos(I),nom(I),s)
# --- E256 : Domaine des Cèdres, simplifié agricole
I='E256'
s=lire(dep(I))
s=titre(s,'Charges · S. Carpentier, Domaine des Cèdres · PILIQI'); s=strip_marques(s); s=marque_css(s)
s=allumer(s,'Charges')
L=[('validee','Validée par le propriétaire','Électricité','05/11/2027','Énergie Locale','EL-11-DDC','','Toute la société','480,00 €','80,00 €'),
 ('validee','Validée par le propriétaire','Assurances','02/11/2027','Assurance Commerce Plus','AC-11-DDC','','Toute la société','540,00 €','0,00 €'),
 ('validee','Validée par le propriétaire','Entretien et réparations','14/11/2027','Garage du Domaine','GD-2027-0317','','Toute la société','360,00 €','60,00 €'),
 ('validee','Validée par le propriétaire','Fournitures','20/11/2027','Distri Agri','DA-77120','','Toute la société','144,00 €','24,00 €')]
inner=page_charges('Charges','Les charges de la société, avec leur TVA déductible. Vous les validez vous-même, aucun comptable ne le faisant.',
 [('Validées en novembre 2027','4','1 524,00 € TTC',''),('TVA déductible','164,00 €','charges validées de novembre 2027','ok'),('À valider','0','rien en attente',''),('Renvoyées','0','rien à corriger','')],
 L,('Total des charges validées du mois','1 524,00 €','164,00 €'))
s=remplacer_main(s,inner)
s=bande(s,[nouveau('Charges · S. Carpentier, Domaine des Cèdres','la page « Charges » d’une société au régime simplifié agricole : charges validées par le propriétaire, avec leur TVA déductible','charges-et-tva.md l. 17'),
 ajout('le propriétaire valide les charges tant qu’aucun comptable ne le fait : « Validée par le propriétaire » (charges-et-tva.md l. 17).'),
 ajout('la TVA déductible d’une ligne est sa TVA × le pourcentage de sa nature, arrondie une seule fois au centime ; une prime d’assurance se propose sans TVA (charges-et-tva.md l. 70 et l. 132).')])
ecrire(dos(I),nom(I),s)
sauver_liens(); print('ok')
