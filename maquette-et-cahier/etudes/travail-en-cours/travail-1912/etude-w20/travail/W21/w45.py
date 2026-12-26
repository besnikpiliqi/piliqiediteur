import sys; sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W21")
from h import *
import w3
D='images-module-11/'
base=w3.nom
# icône et bouton fermer de la fenêtre du plan standard
f=lire('images-module-16/N16.7-fenetre-ajouter-subdivision-plan-standard')
j=f.rfind('</style>')
i=f.index('<span class="fenetre__icone">',j); ICONE=f[i:f.index('</span>',i)+7]
i=f.index('<button aria-label="Fermer"',j); FERMER=f[i:f.index('</button>',i)+9]
CHECK='<svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m4.5 12.75 6 6 9-13.5"/></svg>'
def fenetre(titre,sous,corps,pied):
    return ('<div class="voile voile--centre"><section aria-labelledby="titre-fenetre" aria-modal="true" class="fenetre fenetre--large" role="dialog"><div class="fenetre__tete">'+ICONE+'<div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">'+titre+'</h2><p class="fenetre__sous-titre">'+sous+'</p></div>'+FERMER+'</div><div class="fenetre__corps">'+corps+'</div><div class="fenetre__pied">'+pied+'</div></section></div>')
def ok(txt): return '<div class="alerte alerte--ok" role="status">'+OK+'<div class="alerte__texte"><p>'+txt+'</p></div></div>'
def page(rows,bandeau='',fen=''):
    s=lire(D+base)
    a=s.index('<main class="main" id="main">',s.rfind('</style>')); b=s.index('</main>',a)+len('</main>')
    s=s[:a]+w3.main(rows,bandeau)+s[b:]
    if fen:
        k=s.index('</main></div>',a)+len('</main></div>')
        s=s[:k]+fen+s[k:]
    return s
def finir(s,nom,titre_p,lis):
    s=titre(s,titre_p); s=sans_marques(s); s=vide_liste(s,''.join(lis))
    open(EC+D+nom+'.html','w',encoding='utf-8').write(s)
R='comptabilite-cloture-banque-et-tresorerie.md'
# ---- W21-4
n4='N11.4-fenetre-ouvrir-une-subdivision'
corps4=('<div class="champ"><label class="champ__libelle" for="numero">Numéro</label><input class="champ__saisie" id="numero" name="numero" type="text" value="512400" inputmode="numeric" autocomplete="off" aria-describedby="numero-aide"><p class="champ__aide" id="numero-aide">Chiffres seulement, 12 au plus. Une subdivision commence par le numéro d’un compte d’au moins trois chiffres.</p></div>'
 '<div class="lectures"><div class="lecture"><span class="lecture__libelle">Compte parent</span><span class="lecture__valeur">512 · Banques</span></div></div>'
 '<div class="champ"><label class="champ__libelle" for="intitule">Intitulé</label><input class="champ__saisie" id="intitule" name="intitule" type="text" value="Banque du deuxième établissement" maxlength="100" autocomplete="off" aria-describedby="intitule-aide"><p class="champ__aide" id="intitule-aide">100 caractères au plus.</p></div>'
 '<p class="phrase-grise">Chaque geste de cette fenêtre porte un jeton unique, lié à son contenu : un envoi répété n’ouvre jamais deux fois le même compte.</p>')
pied4='<a class="bouton bouton--secondaire" href="#">Annuler</a><a class="bouton bouton--principal" href="#">'+CHECK+'Ouvrir ce compte</a>'
s=page(w3.corps(),'',fenetre('Ouvrir une subdivision','Plan de comptes · SAS Mobile Express',corps4,pied4))
finir(s,n4,'Plan de comptes · ouvrir une subdivision · PILIQI',[
 nouveau_li('Ouvrir une subdivision','fenêtre ouverte du bouton « Ouvrir une subdivision » du plan de comptes : le numéro, le compte parent lu du numéro (le plus long compte du plan, d’au moins trois chiffres, par lequel il commence) et l’intitulé','%s l. 56'%R),
 ajout_li('refus à l’enregistrement : « Ce numéro ne prolonge aucun compte du plan comptable : une subdivision commence par le numéro d’un compte d’au moins trois chiffres. » et « Ce numéro est déjà un compte de votre plan. »','%s l. 56'%R),
 ajout_li('le geste porte son jeton de demande répétée et s’inscrit au journal d’audit de la société (catégorie « opérations »)','%s l. 61'%R),
 '<li><b>Données fixes</b> · le numéro 512400 et l’intitulé « Banque du deuxième établissement » sont inventés.</li>'])
# ---- W21-4 après
rows=w3.corps()
rows=[r for r in rows]
rows[2]=w3.compte('512','Banques','3 subdivisions',w3.mono('512100'),'01/01/2027',w3.BTN)
rows.insert(5,w3.sous('512400','Banque du deuxième établissement',w3.AUCUNE,['Changer l’intitulé','Supprimer']))
s=page(rows,ok('Compte 512400 ouvert dans votre plan.'))
finir(s,n4+'-apres','Plan de comptes · subdivision ouverte · PILIQI',[
 nouveau_li('Plan de comptes · subdivision ouverte','la ligne 512400 s’ajoute sous 512 « Banques » avec son intitulé, sans écriture, et un bandeau dit « Compte 512400 ouvert dans votre plan. »','%s l. 56 et 57'%R),
 ajout_li('la subdivision suit son parent 512 dans la table de passage de la liasse et les comptes annuels ; le FEC porte son numéro et son intitulé','%s l. 57'%R)])
# ---- W21-5
n5='N11.4-fenetre-designer-une-subdivision'
corps5=('<div class="lectures"><div class="lecture"><span class="lecture__libelle">Compte de PILIQI</span><span class="lecture__valeur">401 · Fournisseurs</span></div><div class="lecture"><span class="lecture__libelle">Compte des écritures générées</span><span class="lecture__valeur">401 · compte de PILIQI</span></div></div>'
 '<div class="champ"><label class="champ__libelle" for="subdivision">Subdivision</label><select class="champ__saisie champ__saisie--liste" id="subdivision" name="subdivision"><option selected>401100 · Fournisseurs de marchandises</option></select></div>'
 '<div class="champ"><label class="champ__libelle" for="depuis">À partir du</label><input class="champ__saisie" id="depuis" name="depuis" type="text" value="01/02/2028" autocomplete="off"></div>'
 '<p class="phrase-grise">La désignation s’ajoute, datée : elle vaut pour les écritures générées depuis sa date et ne change aucune écriture enregistrée.</p>')
pied5='<a class="bouton bouton--secondaire" href="#">Annuler</a><a class="bouton bouton--principal" href="#">'+CHECK+'Désigner</a>'
s=page(w3.corps(),'',fenetre('Désigner une subdivision','Plan de comptes · SAS Mobile Express',corps5,pied5))
finir(s,n5,'Plan de comptes · désigner une subdivision · PILIQI',[
 nouveau_li('Désigner une subdivision','fenêtre ouverte de la ligne 401 « Fournisseurs » : la subdivision de la société qui reçoit les écritures générées de ce compte de PILIQI, à partir d’une date','%s l. 59'%R),
 ajout_li('la désignation s’ajoute à une table datée de la société, en ajout seul ; elle vaut pour les écritures générées depuis sa date, jamais pour une écriture enregistrée ; sans désignation, elles prennent le compte de PILIQI','%s l. 59'%R),
 ajout_li('le geste porte son jeton de demande répétée et s’inscrit au journal d’audit de la société (catégorie « opérations »)','%s l. 61'%R),
 '<li><b>Données fixes</b> · la date du 01/02/2028 est inventée ; 401100 est la subdivision de 401 du plan de comptes.</li>'])
rows=w3.corps()
rows[0]=w3.compte('401','Fournisseurs','1 subdivision',w3.mono('401100'),'À venir · 01/02/2028',w3.BTN)
s=page(rows,ok('Compte 401100 désigné pour les écritures générées de 401, à partir du 01/02/2028.'))
finir(s,n5+'-apres','Plan de comptes · subdivision désignée · PILIQI',[
 nouveau_li('Plan de comptes · désignation ajoutée','la ligne 401 montre 401100 comme compte des écritures générées, « À venir · 01/02/2028 », et un bandeau le dit','%s l. 59'%R)])
liens_ajoute('W21',[
 {"page":n4,"libelle":"Numéro","cible":"affichage"},{"page":n4,"libelle":"Intitulé","cible":"affichage"},
 {"page":n4,"libelle":"Ouvrir ce compte","cible":"11:"+n4+"-apres"},
 {"page":n5,"libelle":"Subdivision","cible":"affichage"},{"page":n5,"libelle":"À partir du","cible":"affichage"},
 {"page":n5,"libelle":"Désigner","cible":"11:"+n5+"-apres"}])
print('ok')
