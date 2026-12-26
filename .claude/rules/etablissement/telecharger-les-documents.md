---
paths:
  - "app/Domain/Facturation/**/*{Telechargement,Telechargeable,DocumentsDeLaPeriode,RecapitulatifDesDocuments,ChoixDesCharges,AucunePieceDeCharge,OrigineDesAchats}*"
  - "app/Filament/App/**/*{Telechargement,Telechargeable,DocumentsDeLaPeriode,RecapitulatifDesDocuments,ChoixDesCharges,AucunePieceDeCharge,OrigineDesAchats}*"
  - "app/Policies/*{Telechargement,Telechargeable,DocumentsDeLaPeriode,RecapitulatifDesDocuments,ChoixDesCharges,AucunePieceDeCharge,OrigineDesAchats}*"
  - "tests/**/*{Telechargement,Telechargeable,DocumentsDeLaPeriode,RecapitulatifDesDocuments,ChoixDesCharges,AucunePieceDeCharge,OrigineDesAchats}*"
  - "app/Filament/Societe/**/*Telechargement*"
  - "app/Filament/Cabinet/**/*Telechargement*"
  - "database/migrations/*_create_telechargements_documents_table.php"
  - "app/Http/Controllers/TelechargerLesDocuments*"
---

# Télécharger les documents

Téléchargement des documents par période (route `telechargements`), une seule partie pour ses trois vues (établissement, société, espace comptable) : choix des documents, préparation en file, lien valable 7 jours.

## Boutons qui l’ouvrent

- « Télécharger les documents » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, observateur, propriétaire d’un cabinet (établissement du cabinet). Accès : selon les autorisations d’établissement cochées (« Comptes et équipe »).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Télécharger | E11.3, E11.4, E19.6, E20.9, E5.12, E8.11, E9.13, F11.7, F11.8, F11.9, N11.1, N11.11, N11.12, N11.16, N11.4, N5.12, R14.4 | Prépare en arrière-plan le fichier des documents cochés ; sur un fichier prêt, le donne après relecture des droits. | `telechargements_documents` | `EAF55`, `EAF74` |
| Préparer le téléchargement | R14.4 | Prépare en arrière-plan le fichier des documents choisis. | `telechargements_documents` | `EAF55` |

### Sans effet

- Télécharger l’état du stock
- Télécharger le PDF
- Télécharger (PDF)
- Télécharger (tableur)

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E11.3 | `images-module-1d/images-module-11-E11.3-telecharger-les-documents-lyon`, `images-module-1d/images-module-11-E11.3-telecharger-les-documents-montreuil` | Télécharger les documents ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Documents trouvés : 722 ; Format et téléchargement ; Vos té… |
| E11.4 | `images-module-1d/images-module-11-E11.4-telecharger-les-documents-de-la-societe` | Télécharger les documents ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Établissements ; Documents trouvés : 1482 ; Format et téléc… |
| E19.6 | `images-module-1d/images-module-19-E19.6-telecharger-les-documents-etablissement`, `images-module-1d/images-module-19-E19.6-telecharger-les-documents-societe` | Télécharger les documents ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Documents trouvés : 448 ; Format et téléchargement ; Vos té… |
| E20.9 | `images-module-1d/images-module-20-E20.9-telecharger-les-documents-documents-joints-et-piece-bloquee` | Télécharger les documents ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Établissements ; Documents trouvés : 1482 ; Format et téléc… |
| E5.12 | `images-module-1d/images-module-05-E5.12-pdf-etat-du-stock`, `images-module-1d/images-module-05-E5.12-telecharger-etat-du-stock`, `images-module-1d/images-module-05-E5.12-telecharger-pieces-originales` | Télécharger les documents ; État du stock à une date ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Documents trouvés : 448 ; Format… |
| E8.11 | `images-module-1d/images-module-08-E8.11-telecharger-chantiers`, `images-module-1d/images-module-08-E8.11-telecharger-hebergement`, `images-module-1d/images-module-08-E8.11-telecharger-location` | Télécharger les documents ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Documents trouvés : 448 ; Format et téléchargement ; Vos té… |
| E9.13 | `images-module-1d/images-module-09-E9.13-telecharger-les-documents-etablissement`, `images-module-1d/images-module-09-E9.13-telecharger-les-documents-societe` | Télécharger les documents ; Période et documents ; Types de documents ; Facture électronique et e-reporting ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Documents trouvés : 4… |
| F11.7 | `images-module-11/F11.7-exercice-en-cours-borne-par-la-date-de-fin` | Télécharger les documents ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Documents trouvés : 448 ; Format et téléchargement ; Vos té… |
| F11.8 | `images-module-11/F11.8-piece-manquante-d-une-charge-validee` | Télécharger les documents ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Documents trouvés : 448 ; Format et téléchargement ; Vos té… |
| F11.9 | `images-module-11/F11.9-dates-jj-mm-aaaa` | Télécharger les documents ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Établissements ; Documents trouvés : 1482 ; Format et téléc… |
| N11.1 | `images-module-11/N11.1-telecharger-documents-societe-micro-entrepreneur` | Télécharger les documents ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Établissements ; Documents trouvés : 23 ; Format et télécha… |
| N11.11 | `images-module-11/N11.11-page-telecharger-documents-societe-entrepreneur`, `images-module-11/N11.11-page-telecharger-documents-societe-micro-entrepr` | Télécharger les documents ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Établissements ; Documents trouvés : 6 ; Format et téléchar… |
| N11.12 | `images-module-11/N11.12-telecharger-documents-societe-lu-administrateur` | Télécharger les documents ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Établissements ; Documents trouvés : 1482 ; Format et téléc… |
| N11.16 | `images-module-11/N11.16-page-telecharger-documents-menu-entrepreneur-ind` | Télécharger les documents ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Établissements ; Documents trouvés : 5 ; Format et téléchar… |
| N11.4 | `images-module-11/N11.4-telecharger-documents-societe-lu-administrateur` | Télécharger les documents ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Établissements ; Documents trouvés : 815 ; Format et téléch… |
| N5.12 | `images-module-05/N5.12-fichier-pdf-etat-stock-date-telecharge-piece-joi` | Télécharger les documents ; État du stock à une date ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Documents trouvés : 448 ; Format… |
| R14.4 | `images-module-26b/F26.22-R14.4-clients-du-membre`, `images-module-14/R14.4-aucun-dossier`, `images-module-14/R14.4-clients-du-membre`, `images-module-14/R14.4-telechargement-pret-et-expire`, `images-module-14/R14.4-telecharger-les-documents` | Télécharger les documents ; Période et documents ; Types de documents ; Origine des factures d’achat et des avoirs fournisseurs ; Charges ; Établissements ; Documents trouvés : 1 482 ; Format et télé… |

## Boutons qui ouvrent

- « Ce mois » (E11.3)
- « Mois dernier » (E11.3)
- « Trimestre en cours » (E11.3)
- « Trimestre dernier » (E11.3)
- « Exercice en cours » (E11.3)
- « Exercice précédent » (E11.3)
- « Tout sélectionner » (E11.3)
- « Page suivante » (E11.3)
- « Fichier des écritures » (E19.6) : E11.3 · Télécharger les documents
- « Description de la comptabilité (PDF) » (E19.6)
- « Tout désélectionner » (N11.1)
- « Page précédente » (N11.1)
- « Toutes » (R14.4)
- « Rachat » (R14.4)
- « Dépôt-vente » (R14.4)

## Mène à

- `societe/fichier-des-ecritures` : « Description de la comptabilité (PDF) », « Fichier des écritures »
- `societe/livres-du-micro-entrepreneur` : « Télécharger (PDF) »

## Tables

- `telechargements_documents` : un fichier préparé en arrière-plan pour qui le demande : documents d'une période, ZIP du mois de « Ventes et achats » ou export du journal d'audit.

## Lot

- L28, L105

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/isolation-espace-de-la-societe`, `commun/isolation-cabinets`, `commun/stock`, `commun/lecture-seule-et-fermeture`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### E-mails, journal d'audit, téléchargements, fichiers reçus

- [EAF55] Téléchargement des documents par période : dans chaque établissement, dans l'espace de la société (établissements de sa portée) et dans l'espace du cabinet (clients liés), un calendrier et des cases par type listent les documents, qu'on coche un à un ou tous d'un bouton, puis qu'on télécharge en PDF dans un ZIP ou en récapitulatif CSV.
  - [EAF56] Le calendrier propose aussi le raccourci « Exercice en cours », borné par la date de fin de l'exercice en cours que garde la société (voir « Caisse et clôtures », « Exercice »), jamais par le seul mois (décision de Claude).
  - [EAF57] Les types sont : ventes, avoirs des clients, factures d'achat et avoirs fournisseurs (avec le choix de leur origine), clôtures du jour, relevé des encaissements, charges et leurs pièces, et, dans un établissement « Hébergement », états de la taxe de séjour.
    - [EAF58] L'état de la taxe de séjour se télécharge en PDF et en tableur et se garde dix ans (voir « Hébergement, chantiers et location », « État de la taxe de séjour et reversement ») (décision de Claude).
    - [EAF59] Le relevé des encaissements et son récapitulatif CSV portent une ligne par remboursement noté (date, établissement, avoir, reçu « RR » s'il y en a un, client tel qu'il est écrit sur l'avoir, mode, référence, montant en négatif, « À rapprocher » ou « Rapproché ») ; le reçu de remboursement se télécharge avec son avoir, parmi les avoirs des clients (décision de Claude).
    - [EAF60] Ni le FEC ni les écritures de la société ne passent par ce téléchargement : ils se produisent dans sa comptabilité (voir « Comptabilité de la société ») (décision de Claude).
    - [EAF61] Dans un établissement qui a coché « Revente d'articles », la page ouvre aussi l'état du stock à une date (voir « Achats et stock ») ; comme l'état des charges, il ne contient aucun document et ne demande que « Produits : voir la valeur totale du stock », sans l'autorisation « télécharger les documents par période » (décision de Claude).
    - [EAF62] Pour un tel établissement, le téléchargement, dans l'établissement comme dans l'espace de la société, propose aussi la case « Fiches de stock » : chaque fiche de comptage et de casse validée de la période, en PDF avec ses pièces jointes, jamais un brouillon ; elle ne se montre qu'à qui voit la valeur du stock, le PDF d'une fiche portant coûts et TVA (voir « Achats et stock ») (décision de Claude, option recommandée).
  - [EAF63] Pour une entreprise individuelle au régime micro, pour les jours où elle y est, PILIQI produit de lui-même, depuis ses ventes et ses achats, son livre des recettes (chronologique, les ventes au détail et services à des particuliers de moins de 76 € regroupés par jour) et, s'il vend des marchandises ou de l'hébergement ou s'il est en franchise en base, son registre des achats, par période, en PDF et en tableur ; une période qui chevauche le début d'un régime réel finit la veille (voir « Régime micro et régime réel ») (décision de Claude, option recommandée ; régime micro : décision de l'éditeur).
    - [EAF64] Le livre des recettes distingue les règlements en espèces des autres règlements et donne la référence de chaque pièce ; chaque montant est celui encaissé et, quand l'entreprise facture la TVA, le livre donne aussi sa base hors taxes et celle de ses totaux, qu'elle déclare à l'Urssaf (décision de Claude, option recommandée) ; il distingue les ventes des prestations de services quand l'entreprise fait les deux, et se totalise à la fin de chaque trimestre et de l'année (BOI-BIC-DECLA-30-30, § 20 et 30 ; BOI-CF-CPF-10, § 130) ; au micro-BNC, chaque recette porte aussi l'identité du client telle qu'écrite sur le document (BOI-BNC-DECLA-10-20, § 10 à 30) ; le registre des achats reprend, dans l'ordre chronologique et récapitulé par année, les factures d'achat validées et leurs avoirs fournisseur, avec la date, le fournisseur, la référence de la pièce (numéro du fournisseur) et le montant (Code de commerce, L. 123-28 et D. 123-205-1) (décision de Claude) (trimestre, ventes et services, identité du client : décision de Claude, option recommandée).
    - [EAF65] Le livre des recettes porte chaque remboursement noté en négatif, à sa date, avec son mode, les espèces distinguées ; le registre des achats reprend aussi les charges validées dont le type est un achat de marchandises, de denrées ou de fournitures (types de charge marqués « achat »), avec les mêmes colonnes et le mode de règlement quand PILIQI le connaît (Code de commerce, L. 123-28) (décision de Claude). En franchise en base de TVA, le registre reprend aussi toutes les autres charges validées et leurs avoirs, biens et services, avec les mêmes colonnes (CGI, art. 286, II, 1 ; BOI-TVA-DECLA-40-10-20, § 290) (décision de Claude, option recommandée).
  - [EAF66] Les charges se choisissent par leur mois de TVA, validées seulement par défaut ou toutes :
    - [EAF67] celles d'un établissement pour qui y voit les charges ;
    - [EAF68] celles de « Toute la société » pour qui les voit dans l'espace de la société ou dans l'espace comptable ; jamais dans le panneau d'un établissement (décision de Claude, option recommandée).
  - [EAF69] Les pièces des charges vont, telles qu'enregistrées, dans le dossier « Charges » du ZIP ; une charge sans pièce est dite « Manquante » dans le récapitulatif.
  - [EAF70] La liste de ses téléchargements se relit d'elle-même tant que l'un d'eux est en préparation, et dit, au bout de deux minutes, que le service des tâches en arrière-plan doit tourner.
  - [EAF71] Le bouton du ZIP du mois de l'écran « Ventes et achats » passe par la même préparation : en arrière-plan, lien valable 7 jours, même récapitulatif.
  - [EAF72] L'autorisation « télécharger les documents par période » n'appartient d'office qu'au propriétaire, qui la coche compte par compte (jamais précochée, même pour un responsable), et, pour le cabinet lié et l'expert-comptable déclaré, par le propriétaire du client.
  - [EAF73] Chacun ne reçoit que les documents qu'il peut voir ; chaque téléchargement s'inscrit au journal d'audit.
    - [EAF74] Droits relus au clic (décision de Claude) : au clic sur un téléchargement prêt, PILIQI relit les droits de qui l'a préparé comme à sa préparation (compte actif, autorisation, portée et, pour un comptable, lien actif ou déclaration en cours, case « Documents » et établissements que le lien ou la déclaration ouvre) ; s'il en manque un : « Ce téléchargement n'est plus disponible : vos accès ont changé. », sans dire lequel ; tout retrait de ces droits (fin du lien ou de la déclaration, case ou autorisation retirée, établissement retiré, compte suspendu ou retiré) rend « Expiré », dans sa transaction, chaque téléchargement prêt qu'il touche, dont le fichier s'efface ; la liste des téléchargements le montre « Expiré », sans lien ; la préparation et chaque téléchargement du fichier s'inscrivent au journal d'audit de la société qui le sert (qui, quand, quoi, jamais le contenu), où son propriétaire retrouve ceux de son comptable par le filtre « Exports de mon expert-comptable » (RGPD, art. 5, 1, c et e, et art. 28, 3, a et g) (décision de Claude, option recommandée).
  - [EAF75] Les originaux des pièces reçues entrent dans le téléchargement, pour que la société puisse les présenter lors d'un contrôle ; les documents joints aux achats et aux avoirs fournisseur y entrent avec eux, jamais les documents d'une fiche de fournisseur (décision de Claude).

### Lois à relire avant leur lot · [LOI87] L28 · Téléchargement des documents par période

- [LOI89] **S286** · BOI-CF-COM-10-10-30, § 260 : ce paragraphe, qui traite du droit de communication de l'administration, fonde-t-il la relecture des droits à chaque téléchargement ? Règle : « Développement », « un fichier reçu se range sous ».
- [LOI90] **S161** (source non officielle) · Code de commerce, L. 123-28 et D. 123-205-1, que citent les règles, quand la page de service-public.gouv.fr (F23266) cite le CGI, art. 286, et le code de commerce, R. 123-203 à D. 123-208-01 : références du livre des recettes et du registre des achats du micro-entrepreneur ; aussi, d'après la même page : regroupement par jour des ventes de moins de 76 € seulement pour les ventes au détail et les services rendus à des particuliers, registre des achats dû en franchise en base. Règles : « E-mails, journal d'audit, téléchargements, fichiers reçus », « Pour une entreprise individuelle au régime micro », « Le livre des recettes distingue » et « Le livre des recettes porte ».
- [LOI91] **S067** · BOI-BNC-DECLA-20-30 (bofip.impots.gouv.fr) : livre des recettes du micro-BNC d'un professionnel tenu au secret, un renvoi à la place du nom du client ; le trimestre, la distinction des ventes et des services et l'identité du client sont lus sur le BOFiP (BOI-BIC-DECLA-30-30, § 20 et 30 ; BOI-CF-CPF-10, § 130 ; BOI-BNC-DECLA-10-20, § 10 à 30). Règle : « E-mails, journal d'audit, téléchargements, fichiers reçus », « Le livre des recettes distingue ».
