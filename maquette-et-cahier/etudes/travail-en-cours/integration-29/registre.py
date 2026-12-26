"""Nouveaux écrans des six dossiers (idempotent) : python3 -I registre.py"""
import csv,os
R='/tmp/claude-0/s/776445562285/scratchpad/'; F=R+'plan-parties/donnees/dossiers-ecrans.tsv'; M=R+'maquette/maquette-et-cahier/en-cours/'
D=list(csv.DictReader(open(F,encoding='utf-8'),delimiter='\t')); C=list(D[0])
a='images-module-1d/images-module-'
D=[r for r in D if r['chemin']!=a+'17-WC9-repartir-une-provision-non-imputee.html']
N=[
('etablissement','etablissement/tableau-de-bord','E11.1','Tableau de bord · graphiques par trimestre','Les graphiques chargés avec la page se regroupent par trimestre sans rien redemander.',a+'11-E11.1-graphiques-par-trimestre.html'),
('etablissement','etablissement/tableau-de-bord','E11.1','Tableau de bord · graphiques par année, sur dix ans','Dix années côte à côte, depuis l’ouverture de l’établissement.',a+'11-E11.1-graphiques-par-annee.html'),
('etablissement','etablissement/tableau-de-bord','E11.1','Tableau de bord · cumul et écart sur un an','Le cumul depuis le début de l’année et l’écart en % avec l’année d’avant.',a+'11-E11.1-graphiques-ecart-et-tendance.html'),
('etablissement','etablissement/tableau-de-bord','E11.1','Tableau de bord · le détail d’un mois','Une barre touchée montre son détail sur place, lu des données déjà chargées.',a+'11-E11.1-graphiques-detail-d-un-mois.html'),
('societe','societe/cloture-de-l-exercice','N11.21','Déclaration 2035 · à préparer','Une société sans comptable prépare sa déclaration 2035 depuis « Comptes annuels et liasse ».',a+'11-N11.21-declaration-2035-a-preparer.html'),
('societe','societe/cloture-de-l-exercice','N11.21','Déclaration 2035 · préparée','La déclaration est prête : elle se télécharge, se dépose dans l’espace professionnel des impôts, puis son dépôt se note.',a+'11-N11.21-declaration-2035-preparee.html'),
('societe','societe/pieces','N11.22','Pièces de la comptabilité','Les pièces reçues, classées ou à traiter, quand la société tient elle-même sa comptabilité.',a+'11-N11.22-pieces-de-la-comptabilite.html'),
('societe','societe/ecritures','N11.23','Écritures · modèles d’écritures','Les écritures qui reviennent, gardées comme modèles.',a+'11-N11.23-modeles-d-ecritures.html'),
('societe','societe/ecritures','N11.23','Écritures · saisir depuis un modèle','Le modèle remplit les lignes ; les montants se vérifient avant d’enregistrer.',a+'11-N11.23-ecriture-depuis-un-modele.html'),
('societe','societe/banque','N11.24','Banque · règles d’affectation','Une règle propose le compte d’une opération qui revient, d’après son libellé.',a+'11-N11.24-regles-de-banque.html'),
('societe','societe/grand-livre-et-balance','N11.25','Éditions','Les livres et les états de la comptabilité, à télécharger pour une période.',a+'11-N11.25-editions.html'),
('societe','commun/aide-du-logiciel','N26.23','Faire sa comptabilité pas à pas','Le guide, en trente et un chapitres rangés par moment de l’année.',a+'26-N26.23-guide-comptabilite.html'),
('societe','commun/aide-du-logiciel','N26.23','Faire sa comptabilité pas à pas · ajouter une charge','Un chapitre ouvert : chaque champ, avec un exemple rempli.',a+'26-N26.23-guide-ajouter-une-charge.html'),
('societe','commun/aide-du-logiciel','N26.23','Faire sa comptabilité pas à pas · chercher un champ','La recherche mène au champ dans son chapitre.',a+'26-N26.23-guide-recherche-d-un-champ.html'),
('societe','societe/comptes','E21.2','Comptes · réactiver un compte','',a+'21-E21.2-fenetre-reactiver-un-compte.html'),
('societe','societe/comptes','E21.2','Comptes · réintégrer un compte','',a+'21-E21.2-fenetre-reintegrer-un-compte.html'),
('comptable','cabinet/foyer-fiscal','N18.7','Foyer fiscal · ajouter un membre','',a+'18-N18.7-fenetre-ajouter-un-membre-au-foyer.html'),
('comptable','cabinet/foyer-fiscal','N18.7','Foyer fiscal · changer un rôle','',a+'18-N18.7-fenetre-changer-le-role-dans-le-foyer.html'),
('comptable','cabinet/foyer-fiscal','N18.7','Foyer fiscal · retirer un membre','',a+'18-N18.7-fenetre-retirer-un-membre-du-foyer.html'),
('editeur','editeur/connexion','N26.21','Votre profil · Retirer une clé de sécurité','',a+'26-N26.21-fenetre-retirer-une-cle-de-securite.html'),
('editeur','editeur/a-traiter','N25.8','Annuler une cession','Deux opérateurs l’annulent ensemble, tant que rien n’a été fait depuis dans l’établissement.','images-module-25/N25.8-annuler-une-cession.html'),
('editeur','editeur/a-traiter','N25.8','Annuler une cession : refus','Cet établissement n’a pas été cédé : il n’y a rien à annuler.','images-module-25/N25.8-annuler-une-cession-refus.html'),
]
mx={}
for r in csv.DictReader(open('/dev/shm/dossiers-ecrans-avant.tsv',encoding='utf-8'),delimiter='\t'): mx[r['dossier']]=max(mx.get(r['dossier'],0),int(r['numero']))
ici={r['chemin']:r for r in D}
for d,s,c,t,p,ch in N:
    assert os.path.exists(M+ch),ch
    if ch in ici: ici[ch].update(titre=t,phrase=p,section=s); continue
    mx[d]+=1; r=dict(dossier=d,numero=str(mx[d]),section=s,code=c,titre=t,phrase=p,largeur='1280',chemin=ch); D.append(r); print(d,mx[d],t)
D.sort(key=lambda r:(['comptable','societe','etablissement','editeur','site-public','connexion'].index(r['dossier'])))
w=csv.DictWriter(open(F,'w',encoding='utf-8',newline=''),C,delimiter='\t',lineterminator='\n'); w.writeheader(); w.writerows(D)
e=R+'dossiers-ecrans/ecartes.tsv'; L=[l for l in open(e,encoding='utf-8') if 'N25.8-annuler-une-cession' not in l]; open(e,'w',encoding='utf-8').writelines(L)
print(len(D))
