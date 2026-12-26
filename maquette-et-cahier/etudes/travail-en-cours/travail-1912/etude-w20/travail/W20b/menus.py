import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20b')
from lst import *
LF=('L. Fontaine','administrateur'); SH=('S. Haddad','propriétaire')
def ex(*lignes):
    def f(regle): return [li_ajout(t,r) for t,r in lignes]
    return f
def aj(compte,h1,*lignes):
    return aj_base(compte,h1,ex(*lignes))
NOSELL=('un administrateur ne vend pas sans les autorisations de vente que le propriétaire lui coche, et L. Fontaine ne les a pas : la liste n’a pas ce bouton de vente','comptes-et-equipe.md l. 38')
PLAN=[
 ('E375','clients','Clients',LF,['Exporter'],[('« Exporter » n’y est pas : « Clients : exporter la liste » n’est jamais précochée pour un administrateur','comptes-et-equipe.md l. 61')]),
 ('E377','factures','Factures',LF,['Nouvelle facture'],[('pas de « Nouvelle facture » : '+NOSELL[0][:-1].split(' : ',1)[0],NOSELL[1])]),
 ('E379','paiements','Paiements',LF,['Nouveau paiement'],[('pas de « Nouveau paiement » : un administrateur n’enregistre aucun encaissement sans les autorisations de vente, que L. Fontaine n’a pas','comptes-et-equipe.md l. 38')]),
 ('E381','clotures','Clôtures de caisse',LF,['Clôturer la journée'],[('pas de « Clôturer la journée » : ce geste est au propriétaire, au responsable et à qui y est autorisé','caisse-et-clotures.md l. 39')]),
 ('E383','registre','Caisse sécurisée',LF,[],[]),
 ('E385','services','Services',LF,[],[]),
 ('E387','achats','Factures d’achat',LF,[],[]),
 ('E389','inventaire','Inventaire d’ouverture',LF,[],[]),
 ('E393','clients','Clients',SH,[],[]),
 ('E395','avoirs','Avoirs',SH,[],[]),
 ('E397','clotures','Clôtures de caisse',SH,[],[]),
 ('E399','registre','Caisse sécurisée',SH,[],[]),
 ('E401','services','Services',SH,[],[]),
 ('E403','inventaire','Inventaire d’ouverture',SH,[],[]),
]
for id_,cle,nav,(compte,role),retr,extra in PLAN:
    h1=MOD[cle][1]
    nomp=construire(id_,cle,nav,compte,role,retr,aj(compte,h1,*extra),h1)
    print(id_,nomp)
sauver_liens('menus')
