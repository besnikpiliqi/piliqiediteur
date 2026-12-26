import sys,uuid; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20m')
from lib import *
from comptes import *
def U(x): return str(uuid.uuid5(uuid.NAMESPACE_URL,'w20m-'+x))
def C(nom,ident,role,etabs,paie=False,statut='actif',surv=None):
    return dict(nom=nom,ident=ident,role=role,etabs=etabs,paie=paie,statut=statut,surv=surv,uuid=U(nom+etabs))
RP='comptes-et-equipe.md l. 65 et l. 70'
def b_prop(titre_court,qui,societe_txt):
    return [nouveau(titre_court,'liste « Comptes » de '+societe_txt+' lue par '+qui+', propriétaire : tous ses comptes, avec les colonnes « Paie » et « À surveiller » et la case « Mot de passe encore l’identifiant »','comptes-et-equipe.md l. 32 et l. 37'),
      ajout('le propriétaire voit tous les comptes de sa société et crée seul les administrateurs : le bouton « Créer un administrateur » lui reste (comptes-et-equipe.md l. 37).'),
      ajout('colonne « Paie » : « Oui » pour le propriétaire et l’administrateur coché « Paie » ('+RP+').'),
      ajout('colonne « À surveiller » et case « Mot de passe encore l’identifiant » : tant que le mot de passe d’un compte est son identifiant, la liste le dit au propriétaire seul (connexion-et-securite.md l. 71 et l. 72).')]
def b_admin(titre_court,qui,societe_txt,portee):
    return [nouveau(titre_court,'liste « Comptes » de '+societe_txt+' lue par '+qui+', administrateur '+portee+' : son propre compte et les comptes de membre de sa portée','comptes-et-equipe.md l. 37 et l. 47'),
      ajout('un administrateur ne voit ni la fiche du propriétaire ni celle d’un autre administrateur (comptes-et-equipe.md l. 47).'),
      ajout('pas de « Créer un administrateur » : seul le propriétaire crée et gère les administrateurs ; ni colonne « À surveiller » ni case « Mot de passe encore l’identifiant », réservées au propriétaire (comptes-et-equipe.md l. 37 ; connexion-et-securite.md l. 71 et l. 72).'),
      ajout('l’identifiant d’un autre compte ne se lit pas dans la liste : il ne se montre à un administrateur que par un geste inscrit au journal d’audit ; le sien seul s’y lit (connexion-et-securite.md l. 16 et l. 17).'),
      ajout('colonne « Paie » : « Oui » pour l’administrateur coché « Paie » ('+RP+').')]
PAGES=[]
# E054
def e054():
    cs=[C('J. Masson','60471398','proprietaire','Tous les établissements',True,surv=None),
        C('C. Guérin','38926401','vendeur','Nantes · Talensac'),
        C('C. Perrin','54716293','administrateur','Tous les établissements',True),
        C('L. Robin','72150843','observateur','Nantes · Talensac',surv=['Mot de passe : l’identifiant','Jamais connecté'])]
    cs=[cs[0]]+sorted(cs[1:],key=lambda c:c['nom'])
    s=page_comptes(dep('E054'),nom('E054'),dos('E054'),'Comptes · PILIQI','SARL Troc Multimédia',cs,True,['proprietaire','vendeur','observateur','administrateur'],b_prop('Comptes · vue de J. Masson','J. Masson','SARL Troc Multimédia'))
    return s
def e215():
    cs=[C('A. Morin',None,'vendeur','Paris 11e · Oberkampf'),
        C('B. Lemaire',None,'vendeur','Paris 11e · Oberkampf',statut='retire'),
        C('C. Lemoine','20481376','administrateur','Montreuil · Croix-de-Chavaux, Paris 11e · Oberkampf',True),
        C('H. Perrin',None,'responsable','Montreuil · Croix-de-Chavaux'),
        C('K. Benali',None,'responsable','Paris 11e · Oberkampf'),
        C('R. Diallo',None,'vendeur','Montreuil · Croix-de-Chavaux')]
    return page_comptes(dep('E215'),nom('E215'),dos('E215'),'Comptes · PILIQI','SAS Mobile Express',cs,False,['vendeur','responsable','administrateur'],b_admin('Comptes · vue de C. Lemoine','C. Lemoine','SAS Mobile Express','d’une sélection d’établissements (Paris 11e · Oberkampf et Montreuil · Croix-de-Chavaux)'))
def e331():
    cs=[C('N. Lebrun','52048617','proprietaire','Tous les établissements',True),
        C('S. Petit','14692073','vendeur','Lyon 3e · Guillotière'),
        C('Y. Bernard','78310264','responsable','Lyon 3e · Guillotière')]
    s=lire(dep('E331'))
    pg=page_comptes(dep('E331'),nom('E331'),dos('E331'),'Comptes · PILIQI','SAS Lebrun Mobile',cs,True,['proprietaire','responsable','vendeur'],b_prop('Comptes · vue de N. Lebrun','N. Lebrun','SAS Lebrun Mobile'))
    # retirer la fenêtre « Compléter la pièce d'identité » (fond de la page de départ)
    k=pg.index('<div class="ov" data-a="mclose-bg">')
    pg=pg[:k]+'</body></html>'
    return pg
def e333():
    cs=[C('J. Morel',None,'proprietaire','Tous les établissements',True),
        C('A. Roux','61830927','administrateur','Tous les établissements'),
        C('N. Bernard','27194608','administrateur','Tous les établissements'),
        C('R. Lambert','39052847','administrateur','Tous les établissements',True)]
    cs=[c for c in cs]
    for c in cs:
        if c['nom']=='J. Morel': c['ident']='80315462'
    return page_comptes(dep('E333'),nom('E333'),dos('E333'),'Comptes · PILIQI','SAS Atelier Morel',cs,True,['proprietaire','administrateur'],b_prop('Comptes · vue de J. Morel','J. Morel','SAS Atelier Morel'))
def e335():
    cs=[C('N. Bernard','27194608','administrateur','Tous les établissements')]
    return page_comptes(dep('E335'),nom('E335'),dos('E335'),'Comptes · PILIQI','SAS Atelier Morel',cs,False,['administrateur'],b_admin('Comptes · vue de N. Bernard','N. Bernard','SAS Atelier Morel','de tous les établissements, sans l’autorisation « Paie »'))
for fn,i in [(e054,'E054'),(e215,'E215'),(e331,'E331'),(e333,'E333'),(e335,'E335')]:
    s=fn()
    ecrire(dos(i),nom(i),s)
    n=nom(i)
    lien(n,'Fiche',FICHE)
    for l in ('Rôle','Statut','Rechercher','Par page'): lien(n,l,'affichage')
    if i in ('E054','E331','E333'):
        lien(n,'Mot de passe encore l’identifiant','affichage')
        lien(n,'Créer un administrateur','09:E9.10-comptes-autorisations-facture-electronique')
sauver_liens()
print('ok')
