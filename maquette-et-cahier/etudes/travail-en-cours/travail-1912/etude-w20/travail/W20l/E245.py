import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20l')
from obs import *
LIST=[('E245','Clients','images-module-04/E4.1-clients-exporter-importer-et-statut.html','Clients · vu par un observateur · PILIQI','la liste des clients de l’établissement, avec ses filtres et ses recherches, sans « Nouveau client », sans importer ni exporter, sans sélection, sans « Modifier » ni autres gestes d’une ligne','catalogue.md l. 28',
   'les gestes qui écrivent (« Nouveau client », « Importer des clients », « Exporter », cases de sélection, « Modifier », « Autres actions ») ne se montrent pas : un observateur lit la liste, et ne modifie un client que si la case « Clients : modifier » de son établissement est cochée (catalogue.md l. 28).'),
 ('E246','Factures','images-module-06/depart-E6.2-factures.html','Factures · vu par un observateur · PILIQI','la liste des factures et des tickets de l’établissement, filtres, recherche et colonnes seuls, sans « Nouvelle facture »','tableau-de-bord.md l. 13',
   '« Nouvelle facture » ne se montre pas : un observateur ne vend que si on lui a coché les autorisations de vente (tableau-de-bord.md l. 13) ; chaque ligne garde « Voir ».'),
 ('E247','Avoirs','images-module-06/depart-E6.4-avoirs.html','Avoirs · vu par un observateur · PILIQI','la liste des avoirs de l’établissement, filtres, recherche et colonnes seuls, sans « Nouvel avoir »','tableau-de-bord.md l. 13',
   '« Nouvel avoir » ne se montre pas : un observateur n’émet un avoir que si on lui a coché l’autorisation qui le permet (tableau-de-bord.md l. 13) ; chaque ligne garde « Voir ».')]
for I,ent,src,t,quoi,regle,aj in LIST:
    s=base(t,ent)
    s=remplacer_main(s,lecture_seule(main_de(src)))
    fin(I,s,ent,[nouveau(ent+' · vu par un observateur',quoi,regle),ajout(aj)])
sauver_liens(); print('ok')
