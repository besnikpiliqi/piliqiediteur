import json
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
d=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/lots/W20e.json'))
E={e['id']:e for e in d['ecrans']}
RL={
'E040':('Écritures · aperçu du PDF du livre-journal','aperçu','Fenêtre de lecture du livre-journal de décembre 2027, centralisé par journal et par compte, au-dessus de « Écritures »','comptabilite.md l. 35, l. 31'),
'E057':('Balance · lue par un administrateur','menu','Balance de SAS Mobile Express lue par L. Fontaine, avec l’avis de lecture et sans geste d’écriture','comptabilite.md l. 19, l. 67'),
'E069':('Télécharger les documents · micro-entrepreneur','menu','Téléchargement des documents de novembre 2027 d’EI Atelier Lemoine, avec le livre des recettes et le registre des achats, sans carte « Comptabilité »','emails-audit-fichiers.md l. 55, l. 63 ; comptabilite.md l. 38'),
'E093':('Immobilisations · aperçu du PDF du tableau','aperçu','Fenêtre de lecture du tableau des immobilisations et des amortissements de SAS Mobile Express au 03/12/2027','comptabilite-cloture-banque-et-tresorerie.md l. 33 ; comptabilite.md l. 98'),
'E114':('Fichier des écritures · aperçu du FEC','aperçu','Fenêtre de lecture du début du fichier 005569900FEC20271231.txt : dix-huit champs séparés par une tabulation','comptabilite.md l. 72 ; comptabilite-cloture-banque-et-tresorerie.md l. 16'),
'E154':('Livre des recettes · aperçu du PDF','aperçu','Fenêtre de lecture du livre des recettes de novembre 2027 d’EI Atelier Lemoine','emails-audit-fichiers.md l. 63, l. 64, l. 65'),
'E156':('Banque · vue par l’expert-comptable déclaré','menu','Banque de SAS Mobile Express vue et affectée par C. Martin, sans import de relevé','comptabilite-cloture-banque-et-tresorerie.md l. 35, l. 39, l. 40 ; comptabilite.md l. 19'),
'E158':('Grand livre · fenêtre Télécharger (expert-comptable déclaré)','fenêtre','Fenêtre « Télécharger le grand livre » du compte 411 : PDF, CSV ou XLSX, ouverte par C. Martin','comptabilite.md l. 35, l. 14'),
'E160':('Comptes annuels · aperçu du PDF','aperçu','Fenêtre de lecture du bilan, du compte de résultat et de l’annexe de 2027 arrêtés, avec le pied « Établi dans PILIQI par … »','comptabilite-cloture-banque-et-tresorerie.md l. 14, l. 16'),
'E192':('Tableau de bord · SARL Atelier Rey','menu','Tableau de bord de la société de M. Rey : « Bonjour », « À faire », quatre chiffres clés, un graphique, vérification et établissement','tableau-de-bord.md l. 14, l. 16, l. 32, l. 84'),
'E194':('Télécharger les documents · entrepreneur individuel au BNC','menu','Téléchargement des documents de novembre 2027 d’EI Studio Marchal, avec la carte « Comptabilité »','emails-audit-fichiers.md l. 55, l. 57, l. 60, l. 69 ; comptabilite.md l. 72'),
'E259':('Registre des achats · aperçu du PDF','aperçu','Fenêtre de lecture du registre des achats de novembre 2027 d’EI Atelier Lemoine, récapitulé par année','emails-audit-fichiers.md l. 63, l. 64, l. 65'),
'E261':('Immobilisation · aperçu du PDF du plan d’amortissement','aperçu','Fenêtre de lecture du plan d’amortissement de la fiche « Serveur et sauvegarde »','comptabilite-cloture-banque-et-tresorerie.md l. 33'),
'E263':('Liasse fiscale · aperçu du PDF','aperçu','Fenêtre de lecture de la liasse de 2027 préparée, case par case avec ses comptes','comptabilite-cloture-banque-et-tresorerie.md l. 21, l. 16'),
'E265':('Télécharger les documents · entrepreneur individuel','menu','Téléchargement des documents de novembre 2027 d’EI Atelier Colin, avec la carte « Comptabilité »','emails-audit-fichiers.md l. 55, l. 60, l. 69'),
'E267':('Livre-journal des recettes et des dépenses · aperçu du PDF','aperçu','Fenêtre de lecture du livre-journal de novembre 2027 d’EI Studio Marchal','comptabilite.md l. 98'),
'E275':('Registre des immobilisations · aperçu du PDF','aperçu','Fenêtre de lecture du registre des immobilisations et des amortissements de 2027 d’EI Studio Marchal','comptabilite.md l. 98'),
'E269':('Écritures · entrepreneur individuel au BNC','menu','Écritures validées de novembre 2027 d’EI Studio Marchal, la première dépliée sur ses lignes','comptabilite.md l. 19, l. 32, l. 35, l. 98'),
'E271':('Balance · entrepreneur individuel au BNC','menu','Balance d’EI Studio Marchal au 03/12/2027, totaux égaux colonne à colonne','comptabilite.md l. 19, l. 67 ; comptabilite-cloture-banque-et-tresorerie.md l. 28'),
'E273':('Clôture de l’exercice · entrepreneur individuel au BNC','menu','Les six étapes de la clôture de 2027 d’EI Studio Marchal ; décembre n’est pas figé','comptabilite.md l. 19 ; comptabilite-cloture-banque-et-tresorerie.md l. 29, l. 40'),
}
out=['# Lot W20e · écrans manquants de la partie 11','','Vingt pages nouvelles de la partie 11 (comptabilité de la société), dessinées d’après les règles de `comptabilite.md`, `comptabilite-cloture-banque-et-tresorerie.md`, `emails-audit-fichiers.md` et `tableau-de-bord.md` : neuf aperçus de PDF et un aperçu de fichier, une fenêtre, neuf pages de menu pour le compte qui les ouvre. Aucune page d’après : les boutons de téléchargement ne changent pas l’écran. Les pages `-apres` n’existent pas dans ce lot.','',
'| Id | Dossier | Page | Titre | Compte | Sorte | Ce qui se montre | Règles |','|---|---|---|---|---|---|---|---|']
for i,e in E.items():
    t,k,c,r=RL[i]
    out.append('| %s | %s | %s | %s | %s | %s | %s | %s |'%(i,e['dossier'],e['page_nouvelle'],t,e['depart']['compte'],k,c,r))
open(EC+'images-module-1d/LISEZMOI-ECH-W20e.md','w',encoding='utf-8').write('\n'.join(out)+'\n')
print(len(E),len(RL))
