import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20l')
from obs import *
def tableau():
    m=strip_marques(main_de('images-module-07/depart-E7.9-tableau-de-bord.html'))
    m=rempl(m,'title="H. Perrin · Responsable de l’établissement Montreuil · Croix-de-Chavaux">HP','title="C. Morel · Observateur de l’établissement Montreuil · Croix-de-Chavaux">CM')
    m=rempl(m,'Bonjour H. Perrin','Bonjour C. Morel')
    m=rempl(m,'<p class="db-role">Responsable de l’établissement','<p class="db-role">Observateur de l’établissement')
    m=regsub(m,r'<div aria-label="Raccourcis" class="db-rac" role="group">.*?</div>','')
    m=regsub(m,r'<section aria-labelledby="db-afaire-t".*?</section>','')
    m=regsub(m,r'<section aria-labelledby="db-enc-t".*?</section>','')
    return m
BANDE=lambda t:[nouveau(t,'le tableau de bord d’un observateur : ses ventes du jour, le chiffre d’affaires, les dernières ventes et le stock à surveiller, sans raccourci d’écriture, sans « À faire » ni « À surveiller », sans graphique ni chiffre clé','tableau-de-bord.md l. 84'),
 ajout('aucun raccourci (« Caisse », « Nouvelle facture », « Nouveau devis », « Facture d’achat ») : ils ne se montrent qu’avec les droits qui les permettent (tableau-de-bord.md l. 26).'),
 ajout('« À faire » ne montre que ce que la personne peut faire elle-même, « À surveiller » que ce que l’équipe doit faire pour le propriétaire, les responsables et les administrateurs ; un observateur n’a ni l’un ni l’autre (tableau-de-bord.md l. 17-18).'),
 ajout('ni les graphiques ni les chiffres clés ne se montrent à un observateur (tableau-de-bord.md l. 84) ; « Factures à encaisser » n’est que pour qui peut encaisser (tableau-de-bord.md l. 34 et 36).')]
for I,t in (('E243','Tableau de bord de l’établissement · vu par un observateur · PILIQI'),('E244','Tableau de bord · vu par un observateur · PILIQI')):
    s=base(t,'Tableau de bord')
    s=remplacer_main(s,tableau())
    fin(I,s,'Tableau de bord',BANDE('Tableau de bord de l’établissement' if I=='E243' else 'Tableau de bord'))
sauver_liens(); print('ok')
