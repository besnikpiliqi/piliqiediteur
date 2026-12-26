import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20c')
from listes import *
FON='L. Fontaine, administrateur de Montreuil · Croix-de-Chavaux'
HAD='S. Haddad, propriétaire, dans le panneau de Montreuil · Croix-de-Chavaux'
ADMR='comptes-et-equipe.md l. 37 à l. 39'
def sans_ce_navigateur(m): return m.replace('<span class="fi-badge info">Ce navigateur</span>','')
NO_VENTE_ADM=ajout('l’administrateur ne vend pas sans les autorisations de vente que le propriétaire lui coche, et n’a alors pas de caisse personnelle : les boutons de vente suivent cette garde (comptes-et-equipe.md l. 38 ; ecrans.md l. 80).')
LECT=ajout('l’établissement est celui de la session, Montreuil · Croix-de-Chavaux : la liste ne montre que ses lignes, jamais celles d’un autre établissement (isolation-et-lectures.md l. 28).')
def p(dep,nom,label,compte,main,regles,extra,L,titre=None):
    page_liste(dep,nom,label,titre or ('%s · %s'%(label,'administrateur' if dep==ADM else 'propriétaire')),compte,main,[regles]+[LECT]+extra,L)
# ---- L. Fontaine
p(ADM,'N26.20-devis-panneau-etablissement-vue-fontaine-adminis','Devis',FON,M('devis'),ADMR+' ; ecrans.md l. 73',[],
  [('Nouveau devis','07:E7.3-creer-devis-particulier-execution-et-validite'),('Voir DEV-MTR-2027-000075','07:E7.2-fiche-devis-envoye-envois')])
p(ADM,'N26.20-avoirs-panneau-etablissement-vue-fontaine-admini','Avoirs',FON,retire_bouton(M('avoirs'),'Nouvel avoir'),ADMR+' ; paiements-et-avoirs.md',[NO_VENTE_ADM,ajout('le bouton « Nouvel avoir » n’est pas montré : sans autorisation de vente, l’administrateur ne fait pas d’avoir (comptes-et-equipe.md l. 38).')],
  [('Voir AV-MTR-2027-000035','07:E7.7-fiche-avoir-envois')])
p(ADM,'N26.20-caisses-panneau-etablissement-vue-fontaine-admin','Les caisses',FON,retire_bouton(M('releves'),'Fermer ma caisse'),ADMR+' ; caisse-et-clotures.md l. 84',[ajout('« Fermer ma caisse » n’est pas montré : l’administrateur sans autorisation de vente n’a pas de caisse personnelle ; « Fermer la caisse d’un vendeur » reste, l’administrateur autorisé la fermant (comptes-et-equipe.md l. 38 et l. 39).'),ajout('le menu s’appelle « Les caisses » pour qui voit les relevés de toute l’équipe, avec les caisses encore ouvertes (caisse-et-clotures.md l. 84).')],
  [('Fermer la caisse d’un vendeur','06:F6.8-ma-caisse-fermer-ma-caisse')])
p(ADM,'N26.20-e-reporting-panneau-etablissement-vue-fontaine-a','E-reporting',FON,M('ereporting'),ADMR+' ; ecrans.md l. 101',[ajout('l’écran n’a aucun bouton d’écriture : les totaux préparés se lisent, sans transmission (ecrans.md l. 101).')],
  [('Voir l’aperçu du 02/12/2027','09:E9.2-fiche-d-une-journee')])
p(ADM,'N26.20-produits-panneau-etablissement-vue-fontaine-admi','Produits',FON,M('produits'),ADMR+' ; catalogue.md l. 74',[],
  [('Nouveau produit','03:E3.6-taux-a-une-date'),('Voir Batterie externe 10 000 mAh','05:E5.2-fiche-produit-prix'),('Modifier Batterie externe 10 000 mAh','05:F5.4-code-barres-avertissement')])
p(ADM,'N26.20-fournisseurs-panneau-etablissement-vue-fontaine','Fournisseurs',FON,M('fournisseurs'),ADMR+' ; catalogue.md l. 85 et l. 89',[ajout('« Fournisseurs » se montre à l’administrateur coché « Gérer les fournisseurs de la société » ; les fiches sont celles de la société, jamais d’un établissement (ecrans.md l. 92 ; catalogue.md l. 84).')],
  [('Nouveau fournisseur','04:N4.1-nouveau-fournisseur'),('Voir Accessoires Pro Distribution','04:E4.8-fiche-fournisseur-de-l-etablissement')])
p(ADM,'N26.20-avoirs-fournisseur-panneau-etablissement-vue-fon','Avoirs fournisseur',FON,M('avf'),ADMR+' ; achats-et-stock.md l. 48',[],
  [('Voir AVF-MTR-2027-000008','05:E5.7-fiche-avoir-a-recevoir')])
p(ADM,'N26.20-livre-police-panneau-etablissement-vue-fontaine','Livre de police',FON,M('police'),ADMR+' ; comptes-et-equipe.md l. 62',[ajout('l’administrateur de tous les établissements ouvre le livre, saisit ou change le récépissé et l’ancien livre papier, chaque saisie inscrite au journal d’audit ; inscrire un rachat demande son autorisation « Livre de police : inscrire un rachat » (comptes-et-equipe.md l. 62).')],
  [('Nouveau rachat','12:E12.1-nouveau-rachat-achat'),('Présenter le livre','12:E12.1-presenter-le-livre'),('Voir le récépissé','12:E12.2-livre-societe')])
# ---- S. Haddad
SOC=model_main('images-module-03/E3.3-la-societe-depuis-debits-type-et-activite.html')
p(PRO,'N26.20-societe-panneau-etablissement-vue-s-haddad-propr','La société',HAD,SOC,'societe-et-etablissements.md l. 65 ; ecrans.md l. 73',[ajout('dans le panneau d’un établissement, « La société » se lit en lecture seule, le propriétaire changeant l’identité et les réglages fiscaux dans l’espace de la société (societe-et-etablissements.md l. 65).')],[])
p(PRO,'N26.20-devis-panneau-etablissement-vue-s-haddad-proprie','Devis',HAD,M('devis'),'comptes-et-equipe.md l. 35 ; ecrans.md l. 73',[ajout('le propriétaire fait les devis, que « Je vends moi-même ici » soit cochée ou non (comptes-et-equipe.md l. 35).')],
  [('Nouveau devis','07:E7.3-creer-devis-particulier-execution-et-validite'),('Voir DEV-MTR-2027-000075','07:E7.2-fiche-devis-envoye-envois')])
p(PRO,'N26.20-paiements-panneau-etablissement-vue-s-haddad-pro','Paiements',HAD,retire_bouton(M('paiements'),'Nouveau paiement'),'comptes-et-equipe.md l. 34 et l. 35 ; paiements-et-avoirs.md',[ajout('« Nouveau paiement » n’est pas montré : dans un établissement où « Je vends moi-même ici » n’est pas cochée, le propriétaire n’y enregistre aucun encaissement ; il contre-passe un paiement saisi par erreur (comptes-et-equipe.md l. 34 et l. 35).')],
  [('Voir le paiement du 03/12/2027','06:E6.5-fiche-paiement-recu')])
p(PRO,'N26.20-e-reporting-panneau-etablissement-vue-s-haddad-p','E-reporting',HAD,M('ereporting'),'ecrans.md l. 101 ; ecrans.md l. 73',[ajout('l’écran n’a aucun bouton d’écriture : les totaux préparés se lisent, sans transmission (ecrans.md l. 101).')],
  [('Voir l’aperçu du 02/12/2027','09:E9.2-fiche-d-une-journee')])
p(PRO,'N26.20-produits-panneau-etablissement-vue-s-haddad-prop','Produits',HAD,M('produits'),'catalogue.md l. 74 ; ecrans.md l. 73',[],
  [('Nouveau produit','03:E3.6-taux-a-une-date'),('Voir Batterie externe 10 000 mAh','05:E5.2-fiche-produit-prix'),('Modifier Batterie externe 10 000 mAh','05:F5.4-code-barres-avertissement')])
p(PRO,'N26.20-avoirs-fournisseur-panneau-etablissement-vue-s-h','Avoirs fournisseur',HAD,M('avf'),'achats-et-stock.md l. 48 ; ecrans.md l. 73',[],
  [('Voir AVF-MTR-2027-000008','05:E5.7-fiche-avoir-a-recevoir')])
p(PRO,'N26.20-livre-police-panneau-etablissement-vue-s-haddad','Livre de police',HAD,M('police'),'comptes-et-equipe.md l. 62 ; livre-de-police-et-occasion.md l. 23',[ajout('le propriétaire ouvre le livre, saisit ou change le récépissé et l’ancien livre papier, et inscrit un rachat, chaque saisie inscrite au journal d’audit (comptes-et-equipe.md l. 62).')],
  [('Nouveau rachat','12:E12.1-nouveau-rachat-achat'),('Présenter le livre','12:E12.1-presenter-le-livre'),('Voir le récépissé','12:E12.2-livre-societe')])
p(PRO,'N26.20-postes-reconnus-panneau-etablissement-vue-s-hadd','Postes reconnus',HAD,sans_ce_navigateur(M('postes')),'connexion-et-securite.md l. 76 ; ecrans.md l. 73',[ajout('le propriétaire reconnaît et retire les postes d’un établissement ; « Retirer » n’est proposé que sur un poste encore reconnu (connexion-et-securite.md l. 76).')],
  [('Retirer','2c:PR1-postes-reconnus-proprietaire')])
