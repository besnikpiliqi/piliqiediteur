import sys
def apply(path, reps):
    t=open(path,encoding='utf-8').read()
    for a,b in reps:
        n=t.count(a)
        assert n==1,(path,n,a[:90])
        t=t.replace(a,b)
    open(path,'w',encoding='utf-8').write(t)
    print('ok',path,len(t))
d=sys.argv[1]
apply(d+'/ecrans-a-dessiner.md',[
("Après le 60e jour : « Votre espace du cabinet se lit et s'exporte seulement jusqu'à votre vérification. Votre société paie le forfait (13 € HT par mois) et ses options ; vos fonctions restent lisibles et peuvent se reprendre. »",
 "Après le 60e jour : « Votre espace du cabinet se lit et s'exporte seulement jusqu'à votre vérification. Votre société paie comme une entreprise : le forfait (13 € HT par mois, 1 compte compris), vos autres comptes (5 € HT chacun) et les fonctions que vous reprenez ; vos fonctions restent lisibles ; votre place reste de 20 Go et rien ne s'efface. »"),
("bandeau « Lecture et export seulement : faites vérifier votre inscription à l'Ordre » (ou « … : votre radiation de l'Ordre a été constatée le … ») ;",
 "bandeau « Lecture et export seulement : faites vérifier votre inscription à l'Ordre » (ou, dès le jour de la radiation constatée, « … : votre radiation de l'Ordre a été constatée le … ») ;"),
("E-mail au propriétaire : fin de l'offre (60 jours sans vérification, ou radiation constatée), la date, l'espace du cabinet en lecture et export seulement, ce qui se paiera ensuite (le forfait et ses options), les fonctions lisibles, la vérification qui rend l'offre le jour même, la résiliation sans frais",
 "E-mail au propriétaire : au 60e jour sans vérification, ou le jour où la radiation est constatée, l'espace du cabinet en lecture et export seulement dès ce jour ; la date de fin de l'offre (ce jour, ou la fin du mois suivant après une radiation) ; ce qui se paiera ensuite, comme une entreprise (le forfait avec 1 compte compris, les autres comptes, les fonctions reprises) ; les fonctions lisibles ; la vérification qui rend l'offre le jour même ; la résiliation sans frais"),
("Page « Cabinet comptable » du client (fonction « Votre comptable ») :","Page « Mon cabinet » du client (fonction « Votre comptable » ; fichier nommé « cabinet-comptable » dans la maquette) :"),
])
apply(d+'/proposition.md',[
("(une ligne de tarif par type de société, les fonctions comprises ou refusées au cabinet,","(une ligne de tarif pour la carte et une pour l'Offre cabinet, les fonctions comprises ou refusées au cabinet,"),
])
# régénérer le § 4
p=d+'/proposition.md'
t=open(p,encoding='utf-8').read()
i=t.index('**QCAB1')
q=open(d+'/questions.md',encoding='utf-8').read()
j=q.index('**QCAB1')
open(p,'w',encoding='utf-8').write(t[:i]+q[j:])
print('regen', len(t[:i]+q[j:]))
