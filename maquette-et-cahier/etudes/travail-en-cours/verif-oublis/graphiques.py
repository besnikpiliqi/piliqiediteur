"""Graphiques choisis par l'éditeur : règles et plan. Une fois."""
R='/home/user/piliqiediteur/.claude/rules/'; CA='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/'
def ed(p,*xs):
    s=open(p,encoding='utf-8').read()
    for a,b in xs:
        assert s.count(a)==1,(p,s.count(a),a[:80]); s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s); print(p[-50:],len(xs))
ed(R+'etablissement/tableau-de-bord.md',
 ("    - [TDB77] l'établissement :","""    - [TDB92] « Découper par » : mois par défaut, trimestre, ou année ; par année, une barre pour chacune des dix dernières années, sans les années vides d'avant la première donnée, une année vide au milieu restant à 0 ; quand l'exercice ne finit pas en décembre, les trimestres et les années sont ceux de l'exercice (décision de l'éditeur) ; par année, « Période », « Comparer avec l'année précédente » et le cumul se grisent (décision de Claude) ;
    - [TDB93] « Cumul depuis le début de l'année », ou de l'exercice : chaque point ajoute les précédents, l'année précédente cumulée en pointillés quand on compare (décision de l'éditeur) ;
    - [TDB77] l'établissement :"""),
 ("parmi dix-neuf graphiques : ventes, achats,","parmi vingt graphiques : ventes, ventes par vendeur, achats,"),
 ("    - [TDB80] La marge brute","""    - [TDB94] Le menu du type d'une carte par période offre aussi « Écart en % sur un an », une barre par période, verte au-dessus de 0, rouge en dessous, « – » quand l'année précédente vaut 0, et « Ajouter la tendance », une ligne par-dessus les barres : moyenne de la période et des deux précédentes, en centimes, sans point pour les deux premières (décision de l'éditeur).
    - [TDB95] « Ventes par vendeur » : barres couchées, chiffre d'affaires HT net des avoirs de chaque vendeur sur la période, lu dans `totaux_ventes_jour`, avec son nom (décision de l'éditeur).
    - [TDB96] Cliquer sur une barre d'un graphique par période montre son détail dans la même carte : une année ou un trimestre par mois, un mois par jours, « Revenir » ramenant au graphique ; cliquer sur un jour ouvre la liste des documents de ce jour, à qui peut les voir (décision de l'éditeur). Les jours se montrent pour les mois de l'année en cours et de la précédente (décision de Claude).
    - [TDB97] Cartes ouvertes au départ, tant que le compte n'a rien choisi : ventes et achats, TVA à payer, chiffre d'affaires par mois, factures à encaisser par ancienneté et, avec plusieurs établissements comptés, chiffre d'affaires par établissement, chacune à qui peut la voir ; dans la démonstration, toutes les cartes permises au compte (décision de l'éditeur).
    - [TDB80] La marge brute"""),
 ("[TDB81] Le dix-neuvième, « Écart des prix d'achat », n'existe","[TDB81] « Écart des prix d'achat » n'existe"),
 ("chaque période du menu, la comparaison","chaque période et chaque découpage du menu, le cumul, la comparaison"),
 ("changer le type, la période, l'établissement ou la comparaison,","changer le type, la période, le découpage, le cumul, la tendance, l'établissement ou la comparaison,"),
 ("sans que l'écran les attende.","sans que l'écran les attende. Les dix années se lisent dans une seconde lecture, une fois l'écran affiché, qui ne le retarde pas (décision de Claude)."))
ed(R+'commun/a-faire.md',("ses dix-neuf graphiques ;","ses vingt graphiques ;"))
p=CA+'5-plan-de-construction.md'; s=open(p,encoding='utf-8').read(); s=s.replace('ses dix-neuf graphiques','ses vingt graphiques').replace('les dix-neuf graphiques','les vingt graphiques')
a="changer de forme : zéro requête ; changer la période ou l'établissement : appel au serveur, qui retient le choix du compte (protocole, point 8) et que le compte rendu du lot nomme ; changer l'ordre ou retirer un graphique : préférence retenue ;"
assert s.count(a)==1
s=s.replace(a,"changer de forme, de période, de découpage, d'établissement ou de comparaison, cumuler, ajouter la tendance, cliquer sur une barre puis « Revenir » : zéro requête, la préférence s'enregistrant en arrière-plan ; par trimestre et par année, exercice décalé compris ; années vides du début cachées, une année vide au milieu à 0 ; dix années au plus ; écart « – » quand l'année précédente vaut 0 ; tendance sans point pour les deux premières périodes ; « Ventes par vendeur » d'un établissement dont la personne ne voit pas tous les documents absentes ; cartes du départ d'une société, d'un établissement et de la démonstration ; changer l'ordre ou retirer un graphique : préférence retenue ;")
open(p,'w',encoding='utf-8').write(s)
