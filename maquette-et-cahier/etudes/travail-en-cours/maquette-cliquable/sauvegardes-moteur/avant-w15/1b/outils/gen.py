"""Génère parties/1b/decisions.json."""
import json
inv = json.load(open('parties/1b/inventaire.json'))
SH='SH S. Haddad Propriétaire · SAS Mobile Express'; CF='CF C. Ferrand Propriétaire · SAS Maison Ferrand'; CL='CL C. Lemoine Administrateur · SAS Mobile Express'
regles=[
 {"cle":f"menu|{SH}|établissements","decision":"hors","cible_hors":"09:E9.12-etablissements-adresse-de-reception","raison":"liste des établissements de SAS Mobile Express : dessinée en partie 09 (même compte S. Haddad)"},
 {"cle":f"menu|{CL}|établissements","decision":"hors","cible_hors":"09:E9.12-etablissements-adresse-de-reception","raison":"liste des établissements de SAS Mobile Express : dessinée en partie 09 (compte de S. Haddad ; aucune page pour C. Lemoine)"},
 {"cle":f"menu|{SH}|identité","decision":"page","cible":"E1.2-identite-societe-en-liquidation","raison":"Identité de la société de S. Haddad : l'état de départ de la page de la partie (case « Société en liquidation » décochée)"},
 {"cle":f"menu|{SH}|journal d’audit","decision":"page","cible":"E1.1-journal-d-audit-periode-et-export","raison":"Journal d'audit de S. Haddad : l'état de départ (période et export, menu fermé)"},
 {"cle":f"menu|{CF}|identité","decision":"hors","cible_hors":"07:E7.9-identite-de-la-societe-mediateur","raison":"Identité de la société : aucune page de C. Ferrand dans la partie ; écran dessiné en partie 07 pour S. Haddad"},
 {"cle":f"menu|{CF}|journal d’audit","decision":"hors","cible_hors":"09:E9.11-journal-d-audit-facture-electronique","raison":"Journal d'audit : aucune page de C. Ferrand dans la partie ; écran dessiné en partie 09 pour S. Haddad (le journal de la partie 1b est celui de S. Haddad)"},
 {"cle":"contenu|changer de siret|etabsiret","decision":"a_dessiner","ecran":"Changer le SIRET d'un établissement (déménagement), contrôlé au répertoire Sirene","raison":"aucune page d'aucune partie ne montre ce geste (même écran à dessiner qu'en partie 1)"},
 {"cle":"contenu|ne plus l’indiquer comme établissement principal|etabprinc","decision":"a_dessiner","ecran":"Ne plus indiquer l'établissement comme principal (confirmation)","raison":"aucune page ne montre ce geste ni son résultat"},
 {"cle":"contenu|fermer l’établissement|etabferme","decision":"hors","cible_hors":"24:E24.5-fermer-un-etablissement-fenetre","raison":"fenêtre « Fermer un établissement » de la Maison Ferrand, partie 24"},
 {"cle":"contenu|céder l’établissement|etabcede","decision":"hors","cible_hors":"19:E19.9-ceder-etablissement","raison":"fenêtre « Céder l'établissement », partie 19 (autre société d'exemple)"},
 {"cle":"contenu|annuler|go","decision":"hors","cible_hors":"1:A-etablissements","raison":"Annuler la modification de la fiche : la liste des établissements, dessinée en partie 1 (même compte)"},
 {"cle":"contenu|enregistrer|","decision":"page","cible":"E1.2-identite-societe-en-liquidation","raison":"Enregistrer la case « Société en liquidation » : on reste sur l'Identité (message de confirmation non dessiné)"},
 {"cle":"contenu|enregistrer les activités|","decision":"affichage","raison":"remplacé par entrée par élément"},
]
regles=[r for r in regles if r['decision']!='affichage']
els=[]
def P(page,i,lib,cible,raison,**kw):
    d={"page":page,"index":i,"libelle":lib,"decision":"page","cible":cible,"raison":raison};d.update(kw);els.append(d)
def H(page,i,lib,cible,raison): els.append({"page":page,"index":i,"libelle":lib,"decision":"hors","cible_hors":cible,"raison":raison})
def A(page,i,lib,raison): els.append({"page":page,"index":i,"libelle":lib,"decision":"affichage","raison":raison})
E11=['E1.1-journal-d-audit-periode-et-export','E1.1-journal-d-audit-menu-d-export','E1.1-journal-d-audit-export-en-preparation']
for pg in E11:
    P(pg,28,'CSV','E1.1-journal-d-audit-export-en-preparation',"export CSV de la période : « En préparation », fichier préparé en file, lien de sept jours") if pg!=E11[2] else P(pg,28,'CSV',pg,"export déjà en préparation : on reste sur cet état")
    P(pg,29,'XLSX','E1.1-journal-d-audit-export-en-preparation',"export XLSX de la période : « En préparation »") if pg!=E11[2] else P(pg,29,'XLSX',pg,"export déjà en préparation : on reste sur cet état")
    H(pg,35,'Afficher',"09:E9.3-fiche-facture-rejetee","ligne « Facture rejetée redéposée » (Montreuil, L. Fontaine) : la fiche de la facture rejetée, partie 09 (l'« Afficher » est au bout de sa ligne)")
    H(pg,37,'Afficher',"09:N9.6-e-reporting-detail-de-la-periode","ligne « Période d'e-reporting rectifiée » : le détail de la période d'e-reporting, partie 09")
    for i,t in ((41,"Connexion depuis « Qui regarde » (09:12)"),(43,"Connexion depuis « Qui regarde » (08:58)"),(44,"Connexion · Ordinateur · Windows (08:15)")):
        P(pg,i,'Afficher',pg,"ligne « %s » : l'entrée visée est dans ce même journal (route d'audit avec identifiant), sa vue détaillée n'est pas dessinée à part"%t)
    H(pg,45,'Afficher',"09:N9.4-facture-recue-en-litige","ligne « Facture reçue contestée » : la fiche de la facture reçue en litige, partie 09")
    H(pg,51,'Afficher',"09:N9.4-facture-recue-refusee","ligne « Facture reçue refusée » : la fiche de la facture reçue refusée, partie 09")
for pg in ('E1.3-fiche-etablissement-exploitation-du-fonds','F1.4-a-modification'):
    P(pg,32,'Enregistrer les activités',pg,"Enregistrer les activités : on reste sur la fiche (message de confirmation non dessiné)")
    P(pg,33,'Sauvegarder les modifications',pg,"Sauvegarder les modifications de la fiche : on reste sur la fiche (message non dessiné)")
pg='E1.2-facture-mention-liquidation'
H(pg,33,"Retour d’un ticket","06:E6.10-avoir-motif-en-liste","« Retour d'un ticket » ouvre un nouvel avoir : écran dessiné en partie 06")
A(pg,34,"Client comptoir","liste de choix du client : change l'affichage de la caisse")
H(pg,35,"Nouveau client","04:E4.2-creer-client-particulier","création d'un client depuis la caisse : écran dessiné en partie 04")
A(pg,36,"Chercher un client","champ de recherche d'un client : change l'affichage")
A(pg,37,"Ajouter un produit","ajoute une ligne de saisie à la caisse : affichage")
A(pg,38,"Ajouter un service","ajoute une ligne de saisie à la caisse : affichage")
A(pg,39,"Ajouter un mode de paiement","ajoute une ligne de règlement : affichage")
H(pg,41,"Fermer","05:E5.10-caisse-contributions-et-avertissements","fermer l'aperçu du ticket : la caisse, dessinée sous la fenêtre en partie 05 (aucune page de la partie ne la montre sans fenêtre)")
H(pg,42,"Fermer","05:E5.10-caisse-contributions-et-avertissements","fermer l'aperçu du ticket : la caisse, partie 05")
A(pg,43,"Imprimer","impression du ticket par le navigateur : aucun écran de PILIQI")
pg='D1.2-premier-mot-de-passe-journal-d-audit'
A(pg,3,"Afficher le mot de passe","œil du champ : affichage")
A(pg,4,"Afficher le mot de passe","œil du champ : affichage")
H(pg,6,"politique de confidentialité","21:E21.6-n10-politique-de-confidentialite-donnees-personnelles","lien vers la politique de confidentialité, dessinée en partie 21")
H(pg,7,"Choisir mon mot de passe","11:E11.1-tableau-de-bord-de-lyon","mot de passe choisi : le tableau de bord de Lyon de M. Joseph, partie 11 (même compte)")
H(pg,8,"Me déconnecter","2:C1-connexion","déconnexion : la page de connexion, partie 2")
H('F1.1-menu-espace-client-administrateur',19,"Préparer les pièces d’un salarié","21:E21.3-084-remunerations-pieces-d-un-salarie-fenetre","fenêtre « Pièces d'un salarié », dessinée en partie 21 pour une autre société d'exemple")
json.dump({"partie":"1b","commencer":"E1.1-journal-d-audit-periode-et-export","regles":regles,"elements":els},open('parties/1b/decisions.json','w'),ensure_ascii=False,indent=1)
print(len(regles),len(els))
