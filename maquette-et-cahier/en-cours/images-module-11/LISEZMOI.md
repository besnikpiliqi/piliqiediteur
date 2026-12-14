# Partie 11 : images des écrans, à faire accepter par l’éditeur

119 pages dessinées pour la partie 11 (tableaux de bord, graphiques, téléchargements par période, comptabilité de la société) : 92 pages d’écrans nouveaux (N11.1 à N11.14, et les deux pages C11.1), 12 pages d’ajouts à des écrans existants (E11.1 à E11.6, et la page C11.3), 13 pages de corrections proposées (F11.1 à F11.10) et 2 pages de contradiction (C11.5, C11.6), soit 476 images, plus 9 écrans de départ en mode clair (18 images). Aucun code de PILIQI n’est écrit : ce sont des images à faire accepter.

## Comment lire ce dossier

- `index.html` montre les images, en quatre groupes : « Écrans nouveaux », « Ajouts aux écrans existants », « Corrections proposées » et « Contradictions » (C11.5 et C11.6 seulement ; C11.1 et C11.3 sont tranchées et rangées dans les nouveaux et les ajouts) ; les images de départ viennent après, dans leur propre section. Chaque image est dans une section `<section class="ecran" id="<nom-de-la-page>">` avec son titre, son étiquette, une phrase, le lien « Ouvrir la page » et ses quatre images.
- Chaque page HTML est autonome, du même nom que ses images, sans script ni appel extérieur ; la police Inter est intégrée et les icônes sont en SVG dans la page. Les fenêtres sont dessinées ouvertes, la page derrière elles est `inert`.
- Chaque page existe en mode clair et sombre, à 1 280 et à 390 px, en WebP sans perte au facteur 2 : `<page>-<clair|sombre>-<1280|390>.webp`. Noms des pages : `N11.n-…` (nouveau), `E11.n-…` (ajout), `F11.n-…` (correction), `C11.n-…` (contradiction).
- Chaque page porte en tête une bande « Annotation de maquette · ne se code pas » : une ligne par point, qui commence par « Nouveau · », « Ajout · », « Correction proposée · », « D1 · » à « D10 · », « F11.n · » ou « C11.n · » ; une ligne « Q11.n, choix par défaut a : … » pour chaque question ouverte que la page touche ; une page de contradiction commence par « C11.n, proposition a : … Cette page va contre … Elle n’existe que si l’éditeur l’accepte. ».
- **D1 à D10 sont les entrées R94 à R103 du cahier 4** (D1 = R94, D2 = R95, D3 = R96, D4 = R97, D5 = R98, D6 = R99, D7 = R100, D8 = R101, D9 = R102, D10 = R103) : la bande les cite avec ce repère et leur texte. Cette ligne ne se répète pas sur chaque page.
- **Style (décision de l’éditeur du 12/12/2026).** La comptabilité de la société ne se modernise pas. Les écrans existants (001, 014, 028, 040, 053, 075, 093, 108) gardent l’aspect que la maquette actuelle leur donne et ne reçoivent que ce qui manque, entouré d’un liseré en tirets et marqué « Ajout » ; les écrans nouveaux (N11.1 à N11.14) sont dessinés dans le style des images acceptées de l’espace de la société : cartes avec icônes, chiffres mis en valeur, puces d’état, bulles « i » pour les explications, vert de l’espace de la société. Aucune page n’emprunte le style modernisé de l’espace du cabinet.
- **La règle installée d’abord.** Les textes et les comptes suivent `.claude/rules/` telle qu’elle est aujourd’hui (par exemple : un mois se fige de lui-même au plus tard le dernier jour du mois qui le suit, annoncé cinq jours avant ; les comptes `445711…`, `44585`, `4674`, `4711` ; le FEC aux dix-huit champs séparés par une tabulation, nommé `SIRENFECAAAAMMJJ` pour un exercice clos, « Écritures de l’exercice en cours » pour un exercice ouvert ; « Tenue hors de PILIQI par mon expert-comptable »). Quand l’étude dit autre chose, la règle l’emporte ; un texte qui ne vient d’aucune règle est dit « proposé » dans le tableau plus bas.
- Les montants sont calculés une seule fois, en centimes, d’un registre unique d’écritures fictives : le grand livre, la balance, le lettrage, les comptes annuels et le FEC se lisent des mêmes écritures et leurs totaux concordent (balance équilibrée à 7 660 707,17 € au débit comme au crédit, 3 975 écritures de l’exercice 2027 une fois l’inventaire validé).
- Aucun écran n’appelle le serveur pour un geste qui ne change que l’affichage ; le mot « magasin » n’apparaît nulle part : PILIQI parle d’établissements. Rien dans le panneau d’un établissement ne laisse deviner un autre établissement ni une autre société.

## Images de départ

Pour chaque écran existant touché par un ajout, `depart-<repère>-<écran>-clair-<1280|390>.webp` montre l’écran tel que la maquette actuelle le rend, sans bande, sans ajout et sans correction, en mode clair seulement. Chacun a sa page HTML du même nom.

| Image de départ | Écran existant |
|---|---|
| `depart-E11.1-tableau-de-bord-d-un-etablissement-clair-<1280|390>.webp` | Tableau de bord d’un établissement (responsable) |
| `depart-E11.1-tableau-de-bord-du-proprietaire-clair-<1280|390>.webp` | Tableau de bord d’un établissement (propriétaire) |
| `depart-E11.1-tableau-de-bord-de-lyon-clair-<1280|390>.webp` | Tableau de bord de Lyon (responsable) |
| `depart-E11.2-tableau-de-bord-d-un-vendeur-clair-<1280|390>.webp` | Tableau de bord d’un vendeur |
| `depart-E11.3-telecharger-les-documents-montreuil-clair-<1280|390>.webp` | Télécharger les documents (Montreuil) |
| `depart-E11.3-telecharger-les-documents-lyon-clair-<1280|390>.webp` | Télécharger les documents (Lyon) |
| `depart-E11.4-telecharger-les-documents-de-la-societe-clair-<1280|390>.webp` | Télécharger les documents (société) |
| `depart-E11.5-accueil-de-la-societe-clair-<1280|390>.webp` | Accueil de la société |
| `depart-E11.6-comptabilite-clair-<1280|390>.webp` | Comptabilité (vue du client) |

## Données fictives

Société « SAS Mobile Express » (SIREN 005 569 900), trois établissements : Paris 11e · Oberkampf (PAR), Montreuil · Croix-de-Chavaux (MTR), Vincennes · Château (VIN) ; propriétaire S. Haddad, administrateur de tous les établissements L. Fontaine, expert-comptable déclaré C. Martin. Exercice 2027 du 01/01/2027 au 31/12/2027, premier exercice tenu dans PILIQI, ouvert par un bilan d’ouverture repris du FEC de 2026 (écriture AN 000001). Dates : les pages de l’exercice en cours sont ancrées au vendredi 03/12/2027 (janvier à octobre figés, novembre et décembre ouverts) ; les pages de l’inventaire au 10/02/2028 ; la clôture, les comptes annuels et le FEC de 2027 au 15/04/2028 (comptes arrêtés le 12/04/2028) ; « Décembre n’est pas figé » au 20/01/2028 ; le bilan d’ouverture au 04/01/2027. Sociétés fictives en plus : Atelier Lemoine (entrepreneur individuel, micro-entrepreneur, SIREN 008 123 465), Atelier Rey (SARL, 005 123 450) et Atelier Colin (entrepreneur individuel, 005 123 468) ; tous les SIREN passent la clé de Luhn. Numéros de document de la forme FAC-MTR-2027-000123, écritures numérotées sans trou par journal.

## Les pages

### Écrans nouveaux

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| N11.12 | `N11.12-fec-exercice-clos.html` | Le FEC de l’exercice 2027, clos le 15/04/2028 : son nom (SIREN, FEC, date de clôture), ses dix-huit champs séparés par une tabulation, son empreinte, qui l’a produit et quand, les six contrôles réussis, un aperçu des premières lignes, le téléchargement, qui peut le produire à nouveau (le propriétaire et l’expert-comptable de la société, avec la double authentification exigée de l’un comme de l’autre) et ses productions, la description en PDF. | Nouveau |
| N11.12 | `N11.12-fec-controle-echoue.html` | Un contrôle échoue : la production s’arrête et le message dit quoi (« Le journal VT-MTR saute du numéro 812 au 814 »). Aucun fichier ne naît, « Produire le FEC » reste fermé ; la base garantit la numérotation, ce cas montre seulement le message de la règle. | Nouveau |
| N11.12 | `N11.12-fec-exercice-en-cours.html` | L’exercice 2027 encore ouvert, au 03/12/2027 : la page dit que le FEC se produit pour un exercice clos et propose « Écritures de l’exercice en cours », la même extraction sans le nom d’un FEC, avec ses lignes. | Nouveau |
| N11.12 | `N11.12-fec-tenue-par-mon-cabinet.html` | L’exercice 2028 en « Tenue par mon cabinet » : le FEC est celui que le cabinet remet, copié dans la société à la remise ; PILIQI le garde avec son empreinte, sa date et son auteur, sans le produire lui-même. | Nouveau |
| N11.12 | `N11.12-fec-tenue-hors-de-piliqi.html` | L’exercice 2028 en « Tenue hors de PILIQI par mon expert-comptable » : aucun FEC, mais les écritures de gestion de la société au format du FEC, sans son nom légal, pour l’expert-comptable. | Nouveau |
| N11.12 | `N11.12-fec-administrateur.html` | L’administrateur L. Fontaine n’a pas cette page : « Cette page n’est pas ouverte à votre compte. » ; son menu de la comptabilité ne propose pas « Fichier des écritures » et ne produit rien. | Nouveau |
| N11.4 | `N11.4-grand-livre.html` | Le grand livre du compte 411 pour un client (Opérateur Mobile Exemple), du 01/11/2027 au 03/12/2027, pour toute la société : solde d’ouverture, dix premières lignes avec leur solde progressif et leur lettre, totaux de la période. Page dessinée au 03/12/2027. | Nouveau |
| N11.4 | `N11.4-grand-livre-un-etablissement.html` | Le grand livre du compte 707 de Montreuil · Croix-de-Chavaux seul, du 22/11/2027 au 03/12/2027 : seules les écritures de cet établissement, chaque pièce menant à son document. | Nouveau |
| N11.4 | `N11.4-grand-livre-aucun-mouvement.html` | Le compte 6037 (variation des stocks), sans mouvement avant l’inventaire : le message de la règle dit qu’aucun mouvement n’a eu lieu pendant la période. | Nouveau |
| N11.4 | `N11.4-grand-livre-telecharger.html` | La fenêtre « Télécharger » : PDF, CSV ou XLSX ; le tableur désamorce les formules (aucune cellule ne commence par =, +, - ni @) ; le téléchargement s’inscrit au journal d’audit de la société. | Nouveau |
| N11.4 | `N11.4-grand-livre-administrateur.html` | Le grand livre vu par L. Fontaine, administrateur de tous les établissements : il lit et télécharge, comme le propriétaire. | Nouveau |
| N11.1 | `N11.1-tenue-dans-piliqi.html` | La page « Tenue de l’exercice » de la comptabilité de la société : l’exercice 2027 et le suivant, chacun avec sa tenue (« Tenue dans PILIQI » par défaut), le bandeau des douze mois (janvier à octobre figés, novembre et décembre ouverts) et la documentation de la comptabilité. Page dessinée au 03/12/2027. | Nouveau |
| N11.1 | `N11.1-changer-la-tenue.html` | La fenêtre « Changer la tenue » de l’exercice 2028 : les trois tenues en choix, « Choisir cette tenue » et la confirmation par mot de passe et code à six chiffres que la règle demande au propriétaire. | Nouveau |
| N11.1 | `N11.1-conditions-manquantes.html` | La fenêtre « Changer la tenue » avec « Tenue par mon cabinet » choisie alors que le lien du cabinet n’ouvre ni les avoirs fournisseur ni les charges : chaque condition cochée ou non, le message de la règle, « Choisir cette tenue » refusé. | Nouveau |
| N11.1 | `N11.1-tenue-par-mon-cabinet.html` | L’exercice 2028 choisi en « Tenue par mon cabinet » : toutes les conditions cochées, le FEC sera celui que le cabinet remet ; l’exercice 2027 reste tenu dans PILIQI. | Nouveau |
| N11.1 | `N11.1-tenue-hors-de-piliqi.html` | L’exercice 2028 choisi en « Tenue hors de PILIQI par mon expert-comptable » : PILIQI ne saisit ni ne clôture rien et ne produit aucun FEC ; il exporte ses écritures de gestion, au format du FEC, pour l’expert-comptable. | Nouveau |
| N11.1 | `N11.1-reprendre-l-exercice.html` | La fenêtre « Reprendre l’exercice dans PILIQI » depuis une tenue par le cabinet : le message de la règle dit que toute la comptabilité de l’exercice se reprend dans PILIQI, depuis son premier jour, et que le cabinet garde son dossier. | Nouveau |
| N11.1 | `N11.1-lien-termine.html` | Le lien avec le cabinet a pris fin avant la clôture de l’exercice 2028 : le message de la règle, l’exercice repris dans PILIQI, la tenue « Tenue dans PILIQI » rétablie. | Nouveau |
| N11.1 | `N11.1-exercice-clos.html` | L’exercice 2027 clos le 15/04/2028 : « Exercice clos : sa tenue ne change plus. », aucun geste de changement ; l’exercice 2028 est ouvert en « Tenue dans PILIQI ». Page dessinée au 15/04/2028. | Nouveau |
| N11.1 | `N11.1-lecture-seule.html` | La page vue par L. Fontaine, administrateur de tous les établissements : il lit la tenue de chaque exercice, sans « Changer la tenue ». | Nouveau |
| N11.1 | `N11.1-societe-suspendue.html` | La société suspendue : le bandeau dit pourquoi, la tenue se lit et rien ne se change. | Nouveau |
| N11.13 | `N11.13-livre-des-recettes.html` | Le livre des recettes d’un micro-entrepreneur pour novembre 2027 : date, pièce, client tel qu’il est écrit, nature, mode, montant et espèces à part ; les ventes de moins de 76 € regroupées par jour ; un remboursement noté en négatif, à sa date, en espèces ; le total de la période ; télécharger en PDF ou en tableur. | Nouveau |
| N11.13 | `N11.13-registre-des-achats.html` | Le registre des achats du même micro-entrepreneur, dans l’ordre chronologique : factures d’achat, avoir fournisseur en négatif, charge d’achat de fournitures ; le total de la période et le récapitulatif de l’année 2027. | Nouveau |
| N11.13 | `N11.13-registre-non-demande.html` | Une société micro-entrepreneur dont l’activité est de services seule : la loi ne lui demande pas de registre des achats, et la page le dit. | Nouveau |
| N11.13 | `N11.13-livre-sans-recette.html` | Le livre des recettes d’une période sans recette : le message le dit, les boutons de téléchargement restent ouverts. | Nouveau |
| N11.2 | `N11.2-ecritures.html` | La page « Écritures » : le bandeau des douze mois, les filtres (journal, état, établissement, mois), la liste des écritures validées de novembre dont la première est dépliée sur ses lignes, et les boutons « Saisir une écriture », « Figer novembre » et « Télécharger le livre-journal ». Page dessinée au 03/12/2027. | Nouveau |
| N11.2 | `N11.2-brouillards-a-valider.html` | Trois brouillards de novembre : le message de la règle dit de les valider ou de les supprimer avant de figer le mois ; chaque brouillard a « Valider » et « Supprimer », « Figer novembre » n’est pas proposé tant qu’il en reste. | Nouveau |
| N11.2 | `N11.2-figer-un-mois.html` | La fenêtre qui fige novembre, une fois ses trois brouillards validés ou supprimés : le message de la règle dit qu’aucune écriture n’y entrera plus et qu’une opération arrivée plus tard prendra le 1er décembre ; « Figer » porte un jeton unique. | Nouveau |
| N11.2 | `N11.2-mois-fige-de-lui-meme.html` | Octobre figé par PILIQI le 30/11 au plus tard : la liste d’octobre dit « Figé par PILIQI le 30/11 (au plus tard avant la fin du mois suivant) » ; une opération d’octobre saisie le 02/11 prend le 1er novembre, sa date de survenance dans le libellé « Opération du 28/10/2027 ». | Nouveau |
| N11.2 | `N11.2-extourner.html` | Le menu « ⋯ » d’une écriture saisie et validée propose « Extourner » : la fenêtre dit que l’écriture ne change plus et que l’extourne, liée à elle, annule ses lignes à la date choisie, dans un mois ouvert. | Nouveau |
| N11.2 | `N11.2-ecritures-vide.html` | Un filtre sur le journal « IN » (inventaire), encore vide en décembre : l’état vide dit qu’aucune écriture ne correspond aux filtres. | Nouveau |
| N11.2 | `N11.2-autre-tenue.html` | L’exercice 2028 tenu par le cabinet : le message de la règle dit que ce sont les écritures de gestion de la société, que la comptabilité est dans le dossier du cabinet ; ni saisie ni figer. | Nouveau |
| N11.2 | `N11.2-lecture-seule.html` | La liste vue par L. Fontaine, administrateur de tous les établissements : il lit, sans « Saisir une écriture » ni « Figer », avec le bouton de téléchargement du livre-journal. | Nouveau |
| N11.2 | `N11.2-societe-suspendue.html` | La société suspendue : le bandeau dit pourquoi ; les écritures se lisent et se téléchargent, aucune ne se saisit, aucun mois ne se fige. | Nouveau |
| N11.3 | `N11.3-saisie-vide.html` | La fenêtre « Saisir une écriture » ouverte : journal, date, pièce, deux lignes vides (compte, auxiliaire, libellé, débit, crédit), les totaux et l’écart à zéro calculés dans le navigateur ; « Valider » n’est pas permis tant que rien n’est saisi. | Nouveau |
| N11.3 | `N11.3-saisie-equilibree.html` | Deux lignes qui s’équilibrent (écart de caisse de Paris, 8,60 €) : les totaux sont égaux, l’écart est nul, « Enregistrer au brouillard » et « Valider » sont proposés. | Nouveau |
| N11.3 | `N11.3-saisie-non-equilibree.html` | Une ligne au débit sans contrepartie : l’écart apparaît en rouge, le message de la règle dit ce qu’il manque et de quel côté, « Valider » est refusé. | Nouveau |
| N11.3 | `N11.3-saisie-compte-hors-plan.html` | Un compte que le plan de comptes de PILIQI ne connaît pas (« 6999 ») : le champ est marqué, le message de la règle le dit ; aucun compte ne s’ajoute au plan (Q11.3, recommandation appliquée (a)). | Nouveau |
| N11.3 | `N11.3-saisie-mois-fige.html` | Une écriture datée du 28/10/2027, octobre étant figé : le message de la règle dit qu’elle prend le 1er novembre avec sa date de survenance ; la saisie reste permise. | Nouveau |
| N11.3 | `N11.3-saisie-validee.html` | L’écriture validée : le numéro OD attribué, le message de la règle dit qu’elle ne se modifie plus et qu’une erreur se corrige par une extourne ; la fenêtre ne propose plus que « Fermer ». | Nouveau |
| N11.5 | `N11.5-balance.html` | La balance de toute la société au 03/12/2027, niveau « Comptes » : solde d’ouverture (à-nouveaux), mouvements au débit et au crédit, solde ; les totaux sont égaux colonne à colonne et la puce « Équilibrée » le dit ; chaque numéro de compte mène à son grand livre. | Nouveau |
| N11.5 | `N11.5-balance-un-etablissement.html` | La balance de Montreuil · Croix-de-Chavaux seul : les seules écritures de cet établissement (jamais les à-nouveaux, la banque ni la TVA de la société), équilibrée comme toute balance. | Nouveau |
| N11.5 | `N11.5-balance-comptes-auxiliaires.html` | Le niveau « Comptes auxiliaires » : le compte 411 détaillé par client, avec ses soldes. | Nouveau |
| N11.5 | `N11.5-balance-ecart.html` | La vérification de la nuit trouve un écart de 12,00 € entre la balance et les écritures : le message de la règle le dit et prévient que l’éditeur est averti ; la puce « Équilibrée » est remplacée par « Contrôle échoué ». | Nouveau |
| N11.6 | `N11.6-lettrage.html` | La page « Lettrage » du compte 411 pour un client : deux factures que rien ne solde encore (non lettrées) et, en dessous, les lignes lettrées par PILIQI ; aucune ligne choisie, « Lettrer » et « Délettrer » ne sont pas permis, « Proposer » cherche les mêmes montants sur la même pièce. | Nouveau |
| N11.6 | `N11.6-lettrage-ecart.html` | Les deux factures non lettrées choisies : la somme n’est pas nulle, le message de la règle dit l’écart, « Lettrer » reste refusé. | Nouveau |
| N11.6 | `N11.6-lettrage-delettrer.html` | Une facture et son paiement, lettrés ensemble, choisis : la somme est nulle, « Délettrer » est proposé (les lignes redeviennent non lettrées, rien ne s’efface). | Nouveau |
| N11.6 | `N11.6-lettrage-tout-lettre.html` | Un client dont toutes les factures sont soldées : le message de la règle dit que tout est lettré sur ce compte, les lignes lettrées restent consultables. | Nouveau |
| N11.6 | `N11.6-lettrage-lecture-seule.html` | Le lettrage vu par L. Fontaine, administrateur de tous les établissements : il lit, sans « Lettrer », « Délettrer » ni « Proposer ». | Nouveau |
| N11.7 | `N11.7-banque-operations-a-affecter.html` | La page « Banque de la société » de la partie 10 (N10.5), à laquelle la partie 11 ajoute l’état de chaque opération (« À affecter », « Affectée », « À classer »), son document, le geste « Affecter » et la carte « Remboursements à rapprocher ». Page dessinée au 03/12/2027. | Nouveau |
| N11.7 | `N11.7-affecter-une-operation.html` | La fenêtre « Affecter » d’une opération de 4 353,20 € : PILIQI propose les deux factures dont le numéro se lit dans le libellé, chaque part est préremplie, le total des parts égale l’opération ; « Affecter » porte un jeton unique. | Nouveau |
| N11.7 | `N11.7-affecter-parts-differentes.html` | Une seule part de 1 353,20 € pour une opération de 4 353,20 € : le message dit les deux montants, « Affecter » est refusé tant que le reste n’est pas nul. | Nouveau |
| N11.7 | `N11.7-affecter-a-classer.html` | Une opération sans document (« CB Fournitures Bureau Express », 200,00 €) : la part va au compte 4711 « Opérations bancaires à classer », puce « À classer », jusqu’à ce qu’un document la solde. | Nouveau |
| N11.7 | `N11.7-contre-passer-l-affectation.html` | Le geste « Contre-passer l’affectation » d’une opération affectée : la fenêtre demande le motif et porte un jeton unique ; l’affectation n’est jamais effacée, une écriture inverse la liste. | Nouveau |
| N11.7 | `N11.7-aucune-banque.html` | Aucun relevé importé : le message dit d’importer un relevé de la banque pour affecter ses opérations ; ni « Affecter » ni liste d’opérations. | Nouveau |
| N11.7 | `N11.7-remboursements-a-rapprocher.html` | La carte « Remboursements à rapprocher » : les trois remboursements notés par chèque ou virement que la banque n’a pas encore soldés (compte 4674), avec leur âge ; au-delà de 30 jours, la phrase de la règle dit « toujours pas rapproché de la banque ». | Nouveau |
| N11.7 | `N11.7-banque-lecture-seule.html` | La banque vue par L. Fontaine, administrateur de tous les établissements : il lit les opérations, leur état et les remboursements à rapprocher, sans « Affecter » ni « Contre-passer ». | Nouveau |
| N11.8 | `N11.8-immobilisations.html` | La liste des immobilisations de la société au 03/12/2027 : libellé, établissement, date de mise en service, valeur HT, mode et durée, cumul des amortissements, valeur nette ; les trois chiffres du total ; « Dotations de 2027 : proposées dans les travaux d’inventaire. » | Nouveau |
| N11.8 | `N11.8-immobilisation-fiche.html` | La fiche d’une immobilisation (« Serveur et sauvegarde ») : ses lectures (compte, mise en service, valeur, durée), la charge d’origine, le plan d’amortissement année par année dont la dernière ligne, en gras, totalise les dotations, et les gestes « Sortir ou céder » et « Télécharger ». | Nouveau |
| N11.8 | `N11.8-immobilisation-imprimante.html` | La fiche de « Imprimante d’étiquettes », née d’une charge validée le 12/05/2027 (CHG-2027-00036) : la charge d’origine est nommée et ouvre la charge ; le plan commence en 2027 au prorata de la mise en service. | Nouveau |
| N11.8 | `N11.8-ajouter-une-immobilisation.html` | La fenêtre d’ajout : libellé, compte, date de mise en service, valeur HT, durée, mode linéaire ; l’amortissement part de la date de mise en service. | Nouveau |
| N11.8 | `N11.8-ajouter-sans-date.html` | La date de mise en service oubliée : le message dit de l’indiquer, « Enregistrer » est refusé. | Nouveau |
| N11.8 | `N11.8-sortir-ou-ceder.html` | La fenêtre « Sortir ou céder » d’une immobilisation : sortie sans prix ou cession avec un prix HT ; la cession se facture avec la ligne « Cession d’un bien d’investissement de la société » ; la valeur nette sort de l’actif. | Nouveau |
| N11.8 | `N11.8-immobilisations-administrateur.html` | La liste vue par L. Fontaine, administrateur de tous les établissements : il lit et télécharge, sans « Ajouter » ni « Sortir ou céder ». | Nouveau |
| N11.9 | `N11.9-travaux-d-inventaire.html` | La liste guidée des travaux de l’exercice 2027, une ligne par travail avec son montant proposé, sa pièce et son état (« À faire », « Validé », « Sans objet ») : le stock de chaque établissement (comptes 37 et 6037), les factures non parvenues et à établir, la charge constatée d’avance, les dotations aux amortissements ; page dessinée au 10/02/2028, exercice terminé le 31/12/2027. | Nouveau |
| N11.9 | `N11.9-valider-le-stock.html` | La fenêtre « Valider » du stock de Vincennes : l’écriture proposée (comptes 37 et 6037, journal IN, datée du 31/12/2027), le montant compté à corriger d’après le comptage, un jeton unique. | Nouveau |
| N11.9 | `N11.9-valider-une-charge-constatee-d-avance.html` | La charge constatée d’avance du logiciel de sauvegarde (facture du 06/12/2027, 12 mois) : la part qui couvre 2028 sort de la charge de 2027, au compte 486. | Nouveau |
| N11.9 | `N11.9-ajouter-un-travail.html` | La saisie à la main d’un travail non proposé, ici la dépréciation du stock de Vincennes (6817 au débit, 397 au crédit) : PILIQI ne calcule aucune dépréciation. | Nouveau |
| N11.9 | `N11.9-tout-valide.html` | Tous les travaux validés ou sans objet : « Passer à la clôture » est proposé, aucun geste ne reste sur les lignes. | Nouveau |
| N11.9 | `N11.9-lecture-seule.html` | La liste vue par L. Fontaine, administrateur de tous les établissements : il lit les travaux, leurs montants et leurs états, sans « Valider » ni « Ajouter ». | Nouveau |
| N11.10 | `N11.10-cloture-etapes.html` | Les six étapes de la clôture de l’exercice 2027 au 10/02/2028 : tous les mois sont figés (étape 1 faite) ; l’étape 2 est bloquée, trois opérations de banque restent à classer en 4711 pour 412,80 € ; les étapes 3 à 6 attendent ; « Étape suivante » n’est pas permis. | Nouveau |
| N11.10 | `N11.10-mois-non-figes.html` | À la première étape, décembre n’est pas encore figé : le message le dit et l’étape reste à faire (page dessinée au 20/01/2028). | Nouveau |
| N11.10 | `N11.10-cloturer-l-exercice.html` | La dernière étape, « Clôturer l’exercice » : la fenêtre exige le code à six chiffres de la double authentification, que la règle demande de tout compte qui clôture, dit que le FEC se produit et que les à-nouveaux de 2028 s’écrivent, un jeton unique. Page dessinée au 15/04/2028. | Nouveau |
| N11.10 | `N11.10-exercice-clos.html` | L’exercice 2027 clos le 15/04/2028 : le message dit qui l’a clos et que ses écritures, son FEC et ses comptes ne changent plus ; toutes les étapes sont faites, le FEC produit (« SIRENFEC… »), l’écriture d’à-nouveaux de 2028. | Nouveau |
| N11.10 | `N11.10-lecture-seule.html` | Les étapes vues par L. Fontaine, administrateur de tous les établissements : il lit l’avancement, sans « Étape suivante » ni « Clôturer ». | Nouveau |
| N11.11 | `N11.11-comptes-annuels.html` | Les comptes annuels de 2027 avant l’arrêté, page dessinée au 12/04/2028 : la taille proposée (petite entreprise, d’après le bilan et le chiffre d’affaires), le nombre de salariés à saisir, le bilan (actif, passif) et le compte de résultat de 2027 avec la colonne de 2026 « à saisir », l’annexe à compléter ; « Arrêter les comptes » et « Préparer la liasse ». | Nouveau |
| N11.11 | `N11.11-arreter-les-comptes.html` | La fenêtre « Arrêter les comptes » : ils ne changent plus ensuite, une correction passe par l’exercice suivant ; un jeton unique. | Nouveau |
| N11.11 | `N11.11-comptes-arretes.html` | Les comptes de 2027 arrêtés le 12/04/2028 : la puce « Arrêtés », le téléchargement du bilan, du compte de résultat et de l’annexe en PDF et en tableur, le rappel du dépôt au greffe dans le mois qui suit l’approbation. | Nouveau |
| N11.11 | `N11.11-liasse-preparee.html` | La liasse de 2027 préparée depuis la balance de clôture : une ligne par case (tableau, intitulé, comptes, montant, état), les cases que PILIQI ne sait pas remplir à saisir, et le message qui dit que PILIQI ne transmet jamais la liasse, qu’au réel normal un partenaire EDI la dépose seul (Q11.4, recommandation appliquée (a)). | Nouveau |
| N11.11 | `N11.11-lecture-seule.html` | Les comptes annuels vus par L. Fontaine, administrateur de tous les établissements : il lit et télécharge, sans « Arrêter » ni « Préparer la liasse ». | Nouveau |
| N11.11 | `N11.11-societe-micro-entreprise.html` | Une petite société (SARL fictive Atelier Rey) classée « Micro-entreprise » : la carte du dépôt dit qu’elle peut déclarer ses comptes non publics lors de leur dépôt ; PILIQI ne dépose rien. Les chiffres de la taille sont ceux de cette société fictive, non ceux des écritures de MOBILE EXPRESS. | Nouveau |
| N11.11 | `N11.11-entrepreneur-individuel.html` | Un entrepreneur individuel (fictif, Atelier Colin) : « Aucun dépôt au greffe pour un entrepreneur individuel. » ; PILIQI ne rappelle aucun dépôt. Les chiffres de la taille sont ceux de cette société fictive. | Nouveau |
| N11.14 | `N11.14-bilan-d-ouverture-vide.html` | Le bilan d’ouverture du premier exercice tenu dans PILIQI, avant tout import : trois sources (FEC de l’exercice précédent, balance, saisie), le fichier à déposer, le message à faire ; « Importer » et « Valider » sont fermés. | Nouveau |
| N11.14 | `N11.14-bilan-d-ouverture-apercu.html` | Le FEC de l’exercice 2026 importé : le fichier contrôlé, l’aperçu des vingt-quatre lignes (comptes, auxiliaires, soldes), le contrôle d’équilibre réussi et le résultat de l’exercice précédent en 120 ; « Valider le bilan d’ouverture » est ouvert. | Nouveau |
| N11.14 | `N11.14-bilan-d-ouverture-ecart.html` | Un fichier dont les débits dépassent les crédits de 85,00 € : le message dit l’écart, les totaux le montrent, « Valider » reste fermé. | Nouveau |
| N11.14 | `N11.14-bilan-d-ouverture-compte-inconnu.html` | Un compte du fichier, 4011002, n’est pas dans le plan : le message dit de choisir son compte, la ligne propose une liste du plan (Q11.3, recommandation appliquée (a)), « Valider » reste fermé. | Nouveau |
| N11.14 | `N11.14-bilan-d-ouverture-deja-importe.html` | Le même fichier déposé une seconde fois : le message dit qu’il est déjà importé, aucun nouvel aperçu ne se crée. | Nouveau |
| N11.14 | `N11.14-bilan-d-ouverture-valider.html` | La fenêtre de validation : l’écriture d’à-nouveaux du journal AN, premiers numéros, pièce « Bilan d’ouverture » ; une fois validée elle ne change plus ; un jeton unique. | Nouveau |
| N11.14 | `N11.14-bilan-d-ouverture-valide.html` | Le bilan d’ouverture validé : le message cite l’écriture AN 000001, le détail se lit sans « Valider » ni « Recommencer » ; les comptes de tiers gardent leurs comptes auxiliaires pour le lettrage des factures émises avant. | Nouveau |
| N11.14 | `N11.14-bilan-d-ouverture-sans.html` | Une société qui a ouvert son premier exercice dans PILIQI n’a pas de bilan d’ouverture : la page le dit et ne propose aucun import. | Nouveau |

### Ajouts aux écrans existants

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| E11.1 | `E11.1-tableau-de-bord-d-un-etablissement.html` | Le tableau de bord de Montreuil vu par H. Perrin (001) : sous « Encaissé » la ligne « Remboursé : 24,00 € · Espèces », comptée à part de l’encaissé ; « À faire » (le bouton du geste : « Émettre », « Facturer », « Valider ») séparé de « À surveiller » (« Voir » seul) ; une carte « Avoirs non utilisés ». | Ajout |
| E11.1 | `E11.1-tableau-de-bord-du-proprietaire.html` | Le même tableau de bord de Montreuil vu par S. Haddad, propriétaire qui y vend lui-même (001) : les mêmes ajouts, « Remboursé » par mode, « À faire » et « À surveiller » séparés, « Avoirs non utilisés ». | Ajout |
| E11.1 | `E11.1-tableau-de-bord-de-lyon.html` | Le tableau de bord de Lyon vu par M. Joseph (040) : « Remboursé : 13,00 € · Carte bancaire » sous l’encaissé, « À faire » et « À surveiller » séparés, « Avoirs non utilisés : 3 avoirs, 25,91 € ». | Ajout |
| E11.2 | `E11.2-tableau-de-bord-d-un-vendeur.html` | Le tableau de bord de T. Girard, vendeur à Vincennes (028) : « Remboursé : 22,41 € · Espèces » (l’avoir déduit du jour), « À faire » avec « Reprendre », « Relancer », « Facturer » et « Fermer ma caisse », puis « À surveiller » ; ses factures à encaisser ne s’affichent pas : il n’a pas l’autorisation de les encaisser. | Ajout |
| E11.3 | `E11.3-telecharger-les-documents-montreuil.html` | L’écran « Télécharger les documents » de Montreuil (014) : dans « Relevé des encaissements », une ligne par remboursement noté, en négatif, avec son mode et son état ; le type « État du stock à une date ». | Ajout |
| E11.3 | `E11.3-telecharger-les-documents-lyon.html` | L’écran « Télécharger les documents » de Lyon (053) : les mêmes ajouts que Montreuil, une ligne par remboursement dans le relevé des encaissements et l’état du stock à une date. | Ajout |
| E11.4 | `E11.4-telecharger-les-documents-de-la-societe.html` | L’écran « Télécharger les documents » de la société (108) : une carte « Comptabilité » qui mène au fichier des écritures et à la description, les types « État du stock à une date » et « État de la taxe de séjour », et la ligne par remboursement du relevé des encaissements. | Ajout |
| E11.5 | `E11.5-accueil-de-la-societe.html` | L’accueil de la société (075) vu par le propriétaire : l’« À faire » reçoit les lignes de la comptabilité, avec le bouton du geste (« Valider », « Affecter ») ou « Voir » seul pour ce qu’il surveille ; le nombre de remboursements non rapprochés depuis plus de 30 jours, jamais le détail d’un remboursement. | Ajout |
| E11.5 | `E11.5-accueil-de-la-societe-fin-d-annee.html` | Les lignes de la comptabilité qui n’apparaissent qu’à leur date, montrées ensemble sur l’accueil du 03/12/2027 : « Novembre se fige le 31/12 : validez ses brouillards d’ici là. » (cinq jours avant), « Exercice 2027 terminé : travaux d’inventaire et clôture à faire. », le bilan d’ouverture d’un premier exercice tenu dans PILIQI, la fin du lien avec le cabinet. | Ajout |
| E11.6 | `E11.6-comptabilite-tenue-dans-piliqi.html` | L’écran « Comptabilité » (093) avec la carte « Tenue de l’exercice » en tête, l’exercice 2027 « Tenue dans PILIQI » et ses deux gestes ; le sous-titre dit « Tenue dans PILIQI ». L’écran se range sous « Finances » dans l’espace de la société et non sous « Mon cabinet » ; son menu n’est pas redessiné ici. | Ajout |
| E11.6 | `E11.6-comptabilite-tenue-hors-de-piliqi.html` | L’écran « Comptabilité » (093) pour un exercice « Tenue hors de PILIQI par mon expert-comptable » : la seule carte « Tenue de l’exercice » avec le téléchargement des écritures de gestion ; les tuiles et les graphiques ne s’affichent pas, PILIQI n’ayant pas cette comptabilité. | Ajout |

### Corrections proposées

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| F11.1 | `F11.1-deconnexion-hors-des-raccourcis-montreuil.html` | Le tableau de bord de Montreuil (001) : les raccourcis ne sont plus que « Caisse », « Nouvelle facture », « Nouveau devis » (et « Facture d’achat » pour qui la crée) ; « Déconnexion » reste dans le menu du compte. | Correction proposée |
| F11.1 | `F11.1-deconnexion-hors-des-raccourcis-lyon.html` | Le tableau de bord de Lyon (040) : les raccourcis ne sont plus que « Caisse », « Nouvelle facture », « Nouveau devis » (et « Facture d’achat » pour qui la crée) ; « Déconnexion » reste dans le menu du compte. | Correction proposée |
| F11.1 | `F11.1-deconnexion-hors-des-raccourcis-vendeur.html` | Le tableau de bord de Vincennes, vendeur (028) : les raccourcis ne sont plus que « Caisse », « Nouvelle facture », « Nouveau devis » (et « Facture d’achat » pour qui la crée) ; « Déconnexion » reste dans le menu du compte. | Correction proposée |
| F11.2 | `F11.2-a-faire-et-a-surveiller-montreuil.html` | Le tableau de bord de Montreuil (001) : le bloc unique « À faire » devient deux parties ; « À faire » garde le bouton du geste (« Émettre », « Facturer », « Valider »), « À surveiller » n’a que « Voir ». | Correction proposée |
| F11.2 | `F11.2-a-faire-et-a-surveiller-vendeur.html` | Le tableau de bord de Vincennes, vendeur (028) : le bloc unique « À faire » devient deux parties ; « À faire » garde le bouton du geste (« Reprendre », « Relancer », « Facturer », « Fermer ma caisse »), « À surveiller » n’a que « Voir ». | Correction proposée |
| F11.3 | `F11.3-chiffres-lus-des-totaux-du-jour.html` | Le tableau de bord de Montreuil : « Aujourd’hui » et les chiffres de la semaine, du mois et de l’année se lisent des totaux de ventes et d’encaissements du jour, jamais de tous les documents ; l’image ne change rien à l’écran, le cadre désigne les deux blocs concernés. | Correction proposée |
| F11.4 | `F11.4-graphiques-et-tva-d-un-administrateur.html` | L’accueil de la société vu par L. Fontaine, administrateur de Paris 11e et de Vincennes avec la case « voir les graphiques » : les graphiques s’affichent, la carte « TVA à payer » ne s’affiche pas ; la TVA reste au propriétaire et à l’administrateur de tous les établissements. | Correction proposée |
| F11.5 | `F11.5-valeur-negative-des-graphiques.html` | Un mois dont les avoirs dépassent les ventes se dessine sous l’axe, et une TVA négative s’écrit « Crédit » ; la bulle de la TVA dit : « Estimation calculée comme la TVA de la période : livraisons au mois de leur livraison, services au mois de leurs encaissements. » | Correction proposée |
| F11.6 | `F11.6-achats-ht-du-mois.html` | Pour une société dont aucun établissement n’a coché « Revente d’articles », le chiffre clé « Achats HT du mois » ne s’affiche pas ; les trois autres restent. | Correction proposée |
| F11.7 | `F11.7-exercice-en-cours-borne-par-la-date-de-fin.html` | Pour un établissement dont l’exercice finit le 30/06, « Exercice en cours » donne du 01/07/2027 au 30/06/2028 et non l’année civile ; les bornes se lisent de la date de fin d’exercice gardée. | Correction proposée |
| F11.8 | `F11.8-piece-manquante-d-une-charge-validee.html` | Correction retirée : le libellé « Pièce manquante » reste dans la liste, comme dans la maquette ; aucune règle ne le retire d’une charge validée. | Correction retirée |
| F11.9 | `F11.9-dates-jj-mm-aaaa.html` | Les dates « Du » et « Au » s’affichent JJ/MM/AAAA : « Du 01/11/2027 » « Au 30/11/2027 ». | Correction proposée |
| F11.10 | `F11.10-sans-vue-du-cabinet-dans-un-etablissement.html` | Le tableau de bord d’un établissement tel qu’il reste : la vue qu’un compte du cabinet lié avait de ce tableau est retirée, aucun compte d’un cabinet n’entre dans l’établissement d’un client. L’écran de l’établissement est celui de la maquette actuelle, sans cette vue ; elle ne se dessine pas. | Correction proposée |

### Contradictions

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| C11.1 | `C11.1-fec-de-l-expert-comptable-declare.html` | L’expert-comptable déclaré (C. Martin) ouvre « Comptabilité » dans l’espace de la société : son menu n’a que « Ventes et achats », les charges, la TVA, l’identité, les réglages fiscaux et « Comptabilité » ; la page du fichier des écritures lui laisse télécharger le FEC de 2027 et le produire à nouveau, avec la double authentification. La page « Ventes et achats » de l’expert-comptable déclaré et la liste de ses pages se dessinent en partie 14 ; ici, seule l’entrée « Comptabilité » s’ajoute à son menu. | Nouveau, tranchée par la décision de l’éditeur du 12/12/2026 |
| C11.1 | `C11.1-grand-livre-de-l-expert-comptable-declare.html` | Le grand livre du compte 411 vu par l’expert-comptable déclaré dans l’espace de la société : les mêmes pages que le propriétaire, selon ce que sa déclaration lui ouvre. | Nouveau, tranchée par la décision de l’éditeur du 12/12/2026 |
| C11.3 | `C11.3-charges-de-toute-la-societe-expert-comptable-declare.html` | La page « Télécharger les documents » de l’espace de la société vue par l’expert-comptable déclaré : « Toute la société (charges sans établissement) » est cochée et se télécharge ; le panneau d’un établissement ne montre jamais ces charges. | Ajout, recommandation appliquée (a) |
| C11.5 | `C11.5-exercice-en-cours-a-l-arrivee.html` | La fenêtre « Changer la tenue » de l’exercice 2027, en cours quand la société arrive dans PILIQI : « Tenue dans PILIQI » n’est pas proposée, seulement « Tenue hors de PILIQI par mon expert-comptable » et « Tenue par mon cabinet ». Page dessinée au 04/01/2027. | Contradiction |
| C11.6 | `C11.6-micro-entrepreneur-livres-seulement.html` | La page d’un micro-entrepreneur (Atelier Lemoine) : son livre des recettes de novembre 2027, et dessous une carte grise « Clôture, comptes annuels et FEC : attendent la décision de l’éditeur » à la place des écrans que la loi lui épargne. | Contradiction |

## Questions tranchées par les règles

Q11.2 est tranchée par la décision de l’éditeur du 12/12/2026, Q11.3 et Q11.4 par la recommandation appliquée (a), C11.1 par la décision de l’éditeur du 12/12/2026 et C11.3 par la recommandation appliquée (a) : leurs pages ne dépendent plus d’une réponse, et la bande dit « Qn, décision de l’éditeur du … » ou « Qn, recommandation appliquée (a) » en première ligne. Q11.1 est tranchée et n’a pas de ligne.

| Question | Texte de la bande, mot pour mot | Où il se voit |
|---|---|---|
| Q11.2 | le propriétaire et l’expert-comptable de la société, déclaré ou cabinet lié, tiennent la comptabilité (saisir, valider, extourner, lettrer, affecter la banque, figer un mois, faire l’inventaire, arrêter les comptes, clôturer, produire le FEC) avec les mêmes droits ; le cabinet lié agit depuis le dossier de son client, dans l’espace de son cabinet, et l’expert-comptable déclaré dans l’espace de la société ; la double authentification est exigée des deux pour clôturer et pour produire le FEC ; l’administrateur de tous les établissements la lit ; jamais un responsable, un vendeur, un observateur ni un administrateur d’une sélection d’établissements. Cette page est dessinée pour le propriétaire ; l’expert-comptable déclaré figure sur les pages `C11.1` ; la comptabilité d’un client dans le dossier de son cabinet est dessinée en partie 13. (décision de l’éditeur du 12/12/2026) | le propriétaire et l’expert-comptable déclaré tiennent la comptabilité (saisir, valider, extourner, lettrer, affecter la banque, figer un mois, faire l’inventaire, arrêter les comptes, clôturer, produire le FEC, avec la double authentification pour la clôture et le FEC) ; l’administrateur de tous les établissements la lit ; jamais un responsable, un vendeur, un observateur, un administrateur d’une sélection ni un compte du cabinet lié. Cette page est dessinée pour le propriétaire ; l’expert-comptable déclaré n’y figure que sur les pages C11.1 . Cette page n’existe que si l’éditeur répond a.  |
| Q11.3 | aucun plan de comptes personnalisable : les comptes du plan comptable général en vigueur, les subdivisions de PILIQI et les comptes auxiliaires des clients et des fournisseurs. (recommandation appliquée (a)) | N11.14, N11.3 (14 page(s)) |
| Q11.4 | PILIQI prépare les tableaux de la liasse et ne la transmet jamais : au régime simplifié, la société la dépose dans son espace professionnel ou par un partenaire EDI ; au réel normal, par un partenaire EDI seulement, son expert-comptable par exemple. (recommandation appliquée (a)) | PILIQI prépare les tableaux de la liasse et ne transmet rien : la société les recopie dans son espace professionnel, ou son expert-comptable les dépose par son partenaire. Cette page n’existe que si l’éditeur répond a.  |

## Ce qui n’est pas dessiné, et pourquoi

- **« Tenue par le cabinet » sur l’écran 093 et la page « Ventes et achats » de l’expert-comptable déclaré** : rangés en partie 16 (l’écran 093 y garde son état « Tenue par le cabinet » ; la partie 11 n’y ajoute que « Tenue dans PILIQI » et « Tenue hors de PILIQI »).
- **C2 et C4** : pas de page ; l’étude ne propose qu’un texte de règle et une table de totaux, aucun écran ne change. **Q11.2 (autre réponse que a), Q11.3 (autre réponse) et Q11.4 (autre réponse)** : aucun écran des réponses b ou c.
- **Cases de la liasse** : la liasse montre une ligne par tableau et par intitulé avec ses comptes et ses montants, pas les codes de case des formulaires 2050 à 2059 ; la table de passage de chaque millésime est un référentiel du site, à écrire avec le lot.
- **Dans E11.1 et E11.2** : l’état du responsable à qui le propriétaire coche les graphiques, les factures à encaisser d’un vendeur qui peut encaisser, les états d’un établissement fermé ou cédé, d’une société suspendue et avant la validation de la société ne sont pas redessinés (la page existante n’a pas ces états et l’étude ne dit que ce qui manque) ; le tableau de bord d’un établissement n’a pas de mode « Tenue de l’exercice ».
- **E11.3, E11.4** : la phrase du service des tâches après deux minutes et l’état d’une société sans établissement « Revente d’articles » ne sont pas redessinés ; les types « livre des recettes » et « registre des achats » sont dessinés dans N11.13, pas dans les listes de 014, 053 et 108.
- **F11.3 et F11.10** : ces défauts ne se voient pas à l’écran. F11.3 montre l’écran avec les deux blocs encadrés ; **F11.10 est dessinée sans la vue du cabinet** (elle est retirée, l’image montre le tableau de bord de l’établissement tel qu’il reste). **F11.9** ne se voit qu’avec un navigateur réglé en anglais des États-Unis : l’image, prise en français, montre déjà 01/11/2027 ; la bande le dit.
- **F11.7** n’est visible que pour un exercice qui ne finit pas le 31/12 : l’image montre un exercice qui finit le 30/06, la bande le dit.

## Hypothèses à confirmer

- Contradiction C11.5 (décision D8) : N11.1 et N11.14 sont dessinées avec « Tenue dans PILIQI » possible pour tout exercice, comme la consigne le dit ; C11.5 montre l’autre lecture (l’exercice en cours à l’arrivée ne se tient pas dans PILIQI).
- Contradiction C11.6 (décision D10) : seuls les livres du micro-entrepreneur sont dessinés (N11.13) ; la page C11.6 ajoute une carte grise « Clôture, comptes annuels et FEC : attendent la décision de l’éditeur ».
- La règle dit qu’aucune écriture de l’exercice ne se valide avant le bilan d’ouverture, mais qu’une écriture générée naît validée dans la transaction de son document : les deux ne peuvent pas être vraies pour un premier exercice repris ; les écrans ne montrent que le bilan d’ouverture validé en premier (AN 000001) et les écritures générées après.
- Le journal de l’écriture de la clôture du jour est `CA-ESP-<établissement>` (caisse par mode, journal des espèces) : la règle ne dit pas lequel porte la clôture des tickets payés par plusieurs modes.
- Les seuils de taille des comptes annuels (micro-entreprise : bilan 450 000 €, chiffre d’affaires 900 000 €, 10 salariés ; petite entreprise : 7,5 M€, 15 M€, 50 salariés ; moyenne entreprise : 25 M€, 50 M€, 250 salariés) sont ceux de l’article D. 123-200 que citent l’étude et le cahier 4 (R99) ; la page N11.11 donne « Petite entreprise » à une société qui dépasse deux seuils de la micro-entreprise (chiffre d’affaires et salariés).
- La subdivision `44571120` (TVA collectée métropole continentale, taux 20 %) est ma convention de numérotation des subdivisions de `445711` par taux.
- L’écran 093 « Comptabilité » existant n’a pas de ligne « Impôts et taxes » (2 070,00 € dans le registre fictif) : le compte de résultat simplifié de la maquette est conservé tel quel, la ligne manque.
- Les chiffres des tableaux de bord de la maquette ne concordent avec le registre fictif que pour le chiffre d’affaires de Montreuil de janvier à novembre (431 372,84 € HT) ; les autres chiffres des écrans existants sont ceux de la maquette.
- Pages datées dans l’avenir (2028) : l’inventaire, la clôture, les comptes annuels et le FEC de 2027 ne peuvent exister qu’après le 31/12/2027, d’où des pages au 10/02/2028 et au 15/04/2028.

## Contrôles faits

- Chaque page, à 1 280 et à 390 px, clair et sombre : Inter chargée, aucun appel extérieur, aucun défilement de côté de la page (les grands tableaux défilent dans leur propre cadre à 390 px), contraste du texte d’au moins 4,5 et des bordures d’au moins 3 dans les parties dessinées (par script, y compris avec `data-theme`), aucune classe sans règle CSS dans les parties dessinées.
- Tous les SIREN des pages passent la clé de Luhn ; aucune page ne contient « magasin », de script ni d’adresse extérieure.
- Les textes copiés d’une règle le sont mot pour mot (vérifiés dans `.claude/rules/` à la construction) ; les textes que j’ai écrits sont recensés plus bas.
- Les images de départ et les parties figées des écrans existants montrent la maquette actuelle sans la corriger : leurs défauts de contraste (boutons verts et pastilles de statut, lien « Voir les chiffres », liste « Dernières écritures ») y sont laissés, comme en partie 9.

## Textes proposés par Claude (nouveaux, à faire accepter)

Les textes ci-dessous ne sont pas écrits mot pour mot dans une règle ; ils sont de moi ou viennent de la table des messages de l’étude. Chacun est suivi de la première page où il figure. Sont aussi de moi, sans figurer dans ce tableau : les phrases des bandes (résumé de chaque page, lignes D1 à D7, F9.n, C9.n, « Q9.n, choix par défaut a » et « Correction proposée »), les titres de blocs et les libellés ajoutés aux écrans nouveaux.

| Texte | Pages |
|---|---|
| Aucun mouvement sur ce compte pendant la période. | N11.4-grand-livre-aucun-mouvement |
| Votre activité ne demande pas de registre des achats. | N11.13-registre-non-demande |
| Aucune recette sur cette période. | N11.13-livre-sans-recette |
| Novembre se fige le 31/12 : validez ses brouillards d’ici là. | E11.5-accueil-de-la-societe-fin-d-annee |
| Exercice 2027 terminé : travaux d’inventaire et clôture à faire. | E11.5-accueil-de-la-societe-fin-d-annee |
| Il reste à classer en 4711 : 3 opérations, 412,80 €. | E11.5-accueil-de-la-societe et 3 autre(s) |
| 3 brouillons d’écriture à valider ou à supprimer. | E11.5-accueil-de-la-societe |
| 2 remboursements ne sont pas rapprochés de la banque depuis plus de 30 jours. | E11.5-accueil-de-la-societe |
| Premier exercice tenu dans PILIQI : indiquez votre bilan d’ouverture avant la première clôture. | E11.5-accueil-de-la-societe-fin-d-annee et 1 autre(s) |
| Le lien avec votre cabinet a pris fin : l’exercice du 01/01/2028 au 31/12/2028 se reprend dans PILIQI. | E11.5-accueil-de-la-societe-fin-d-annee et 1 autre(s) |
| Novembre se fige : aucune écriture n’y entrera plus. Une opération de novembre arrivée plus tard prendra le 1er décembre. | N11.2-figer-un-mois |
| Cet exercice est tenu par votre cabinet : voici vos écritures de gestion ; sa comptabilité est dans son dossier. | N11.2-autre-tenue |
| Ce compte n’est pas dans le plan de comptes. | N11.3-saisie-compte-hors-plan |
| Octobre est figé : l’écriture prend le 1er novembre, avec sa date de survenance. | N11.3-saisie-mois-fige |
| Tout est lettré sur ce compte. | N11.6-lettrage-tout-lettre |
| Importez un relevé de votre banque pour affecter ses opérations. | N11.7-aucune-banque |
| Indiquez la date de mise en service : l’amortissement commence à cette date. | N11.8-ajouter-sans-date |
| Dotations de 2027 : proposées dans les travaux d’inventaire. | N11.8-ajouter-sans-date et 4 autre(s) |
| Chaque écriture d’inventaire est datée du dernier jour de l’exercice et s’extourne d’elle-même au premier jour de l’exercice suivant. | N11.9-ajouter-un-travail et 5 autre(s) |
| Décembre n’est pas figé. | N11.10-mois-non-figes |
| Comptes 2027 arrêtés : déposez-les au greffe dans le mois qui suit leur approbation (deux mois par voie électronique). | N11.11-comptes-arretes |
| Votre société peut déclarer ses comptes non publics lors de leur dépôt (micro-entreprise). | N11.11-societe-micro-entreprise |
| Aucun dépôt au greffe pour un entrepreneur individuel. | N11.11-entrepreneur-individuel |
| Premier exercice tenu dans PILIQI : le compte de résultat de l’exercice précédent n’est pas repris. | N11.11-comptes-annuels |
| PILIQI ne transmet pas la liasse : déposez-la dans votre espace professionnel, ou par votre expert-comptable. | N11.11-liasse-preparee |
| Le bilan importé n’est pas équilibré : écart de 85,00 €. | N11.14-bilan-d-ouverture-ecart |
| Le compte 4011002 n’est pas dans le plan : choisissez son compte. | N11.14-bilan-d-ouverture-compte-inconnu |
| Ce fichier est déjà importé. | N11.14-bilan-d-ouverture-deja-importe |
| Bilan d’ouverture validé : écriture AN 000001. | N11.14-bilan-d-ouverture-valide |
| Le résultat de l’exercice précédent reste en 120 jusqu’à son affectation. | N11.14-bilan-d-ouverture-apercu |
| FEC de l’exercice 2027 produit : tous les contrôles ont réussi. | N11.12-fec-exercice-clos |
| Une nouvelle production du même exercice donne le même fichier, de même empreinte. | N11.12-fec-exercice-clos |
| Les champs, les journaux, les codes et les valeurs convenues, dans « Comptabilité tenue par PILIQI · description », version du 12/12/2026. | C11.1-fec-de-l-expert-comptable-declare et 3 autre(s) |
| Le FEC se produit pour un exercice clos. | N11.12-fec-exercice-en-cours |
| Exercice 2028 tenu par votre cabinet : PILIQI ne produit pas son FEC. | N11.12-fec-tenue-par-mon-cabinet |
| Exercice tenu hors de PILIQI : PILIQI ne produit aucun FEC de cet exercice. | N11.12-fec-tenue-hors-de-piliqi |
| Ce fichier a le format du FEC mais pas son nom légal : il n’est pas le livre-journal de la société. | N11.12-fec-tenue-hors-de-piliqi |
| Le solde d’ouverture est celui de la veille du premier jour de la période, à-nouveaux compris ; la lettre est celle du lettrage du compte. | C11.1-grand-livre-de-l-expert-comptable-declare et 4 autre(s) |
| Le fichier reprend la période et le compte choisis ; chaque téléchargement s’inscrit au journal d’audit. | N11.4-grand-livre-telecharger |
| Vous lisez la comptabilité de la société : seuls le propriétaire et l’expert-comptable de la société la tiennent. | N11.1-lecture-seule et 7 autre(s) |
| Un mois se fige d’un geste, ou de lui-même au plus tard le dernier jour du mois qui le suit. | C11.5-exercice-en-cours-a-l-arrivee et 9 autre(s) |
| Exercice 2028 · du 01/01/2028 au 31/12/2028 | N11.1-changer-la-tenue et 1 autre(s) |
| Code de votre application d’authentification | C11.5-exercice-en-cours-a-l-arrivee et 3 autre(s) |
| Confirmez l’enregistrement avec le code à 6 chiffres. Sans double authentification, PILIQI demande votre mot de passe. | C11.5-exercice-en-cours-a-l-arrivee et 3 autre(s) |
| Votre cabinet n’a pas accès à : avoirs fournisseur, charges. La tenue par votre cabinet demande tous ces accès. | N11.1-conditions-manquantes |
| Le dossier de votre cabinet bâtit ses écritures à partir des seules pièces que le lien lui ouvre ; la société ne saisit ni ne clôture rien de cet exercice. | N11.1-tenue-par-mon-cabinet |
| PILIQI ne produit aucun FEC de cet exercice : il exporte ses écritures de gestion, au format du FEC mais sans son nom légal, pour votre expert-comptable. | N11.1-tenue-hors-de-piliqi |
| Toute la comptabilité de cet exercice se reprend dans PILIQI, depuis son premier jour. Votre cabinet garde son dossier. | N11.1-reprendre-l-exercice |
| Exercice clos : sa tenue ne change plus. | N11.1-exercice-clos |
| La société est suspendue : tout se lit et se télécharge, rien ne s’écrit plus. Ses documents se conservent dix ans. | N11.1-societe-suspendue et 1 autre(s) |
| Les ventes de moins de 76 € d’un même jour se totalisent sur une ligne ; un remboursement noté réduit les recettes à sa date, avec son mode. | N11.13-livre-des-recettes |
| Le livre suit les recettes perçues et distingue les espèces ; un remboursement noté entre en négatif, à sa date. | N11.13-livre-des-recettes |
| Exercice 2027 · du 01/01/2027 au 31/12/2027 · exercice en cours à l’arrivée de la société dans PILIQI | C11.5-exercice-en-cours-a-l-arrivee |
| L’exercice en cours à l’arrivée de la société ne se tient pas dans PILIQI : il reste celui de votre expert-comptable ou de votre cabinet. | C11.5-exercice-en-cours-a-l-arrivee |
| 3 brouillards en novembre : validez-les ou supprimez-les avant de figer le mois. | N11.2-brouillards-a-valider |
| Un brouillard n’entre ni dans un état ni dans le FEC : il se valide pour devenir une écriture numérotée. | N11.2-brouillards-a-valider |
| Chaque geste de ce formulaire porte un jeton unique, lié à son contenu : un envoi répété ne crée jamais deux fois la même écriture. | N11.10-cloturer-l-exercice et 22 autre(s) |
| Figé par PILIQI le 30/11 (au plus tard avant la fin du mois suivant). | N11.2-mois-fige-de-lui-meme |
| Octobre est figé : l’opération du 28/10 saisie après coup prend le 1er novembre, premier jour du premier mois ouvert, avec sa date de survenance. | N11.2-mois-fige-de-lui-meme |
| Aucune écriture ne correspond à ces filtres. | N11.2-ecritures-vide |
| L’écriture n’est pas équilibrée : il manque 12,40 € au crédit. | N11.3-saisie-non-equilibree |
| Écriture OD 000016 validée. Elle ne se modifie plus : une erreur se corrige par une extourne. | N11.3-saisie-validee |
| Écart de 12,00 € entre la balance et les écritures : l’éditeur est prévenu. | N11.5-balance-ecart |
| PILIQI lettre de lui-même une facture et les paiements ou avoirs qui la soldent : ce qui reste ici est ce qu’aucun paiement ne solde encore. | N11.6-lettrage et 3 autre(s) |
| Les lignes choisies ne s’équilibrent pas : écart de 4 353,20 €. | N11.6-lettrage-ecart |
| Remboursement de 180,00 € par virement du 21/10 : toujours pas rapproché de la banque. | N11.7-affecter-a-classer et 6 autre(s) |
| Remboursement de 312,00 € par chèque du 26/10 : toujours pas rapproché de la banque. | N11.7-affecter-a-classer et 6 autre(s) |
| Remboursements notés par chèque ou par virement que la banque n’a pas encore soldés : 638,00 € au total, sur le compte 4674. Les espèces n’y figurent jamais. | N11.7-affecter-a-classer et 6 autre(s) |
| Les parts font 1 353,20 € ; l’opération 4 353,20 €. | N11.7-affecter-parts-differentes |
| Aucun document ne correspond : l’opération va au compte 4711 « Opérations bancaires à classer » jusqu’à ce qu’un document la solde. | N11.7-affecter-a-classer |
| Aucun remboursement noté n’attend la banque. | N11.7-aucune-banque |
| Vous lisez la banque de la société : seuls le propriétaire et l’expert-comptable déclaré affectent ses opérations. | N11.7-banque-lecture-seule |
| Un bien se range en immobilisation quand sa charge d’origine le déclare ; l’amortissement linéaire part de sa mise en service, prorata temporis, sur 360 jours. | N11.8-ajouter-sans-date et 4 autre(s) |
| Une dépréciation se saisit à la main : PILIQI n’en calcule aucune. Elle se comptabilise en 6817 au débit et en 397 au crédit. | N11.9-ajouter-un-travail |
| Après la clôture, les écritures, le FEC et les comptes de 2027 ne changent plus : une correction passe par l’exercice suivant. | N11.10-cloturer-l-exercice |
| Exercice clos le 15/04/2028 par S. Haddad. Ses écritures, son FEC et ses comptes ne changent plus. | N11.10-exercice-clos |
| La catégorie est proposée d’après le bilan et le chiffre d’affaires net de l’exercice et du précédent, aux seuils de l’article D. 123-200 du code de commerce ; le nombre moyen de salariés, que PILIQI ne connaît pas, se saisit. | N11.11-arreter-les-comptes et 5 autre(s) |
| Les mentions de l’annexe (règles et méthodes comptables, engagements, effectif) : PILIQI remplit ce qu’il sait, le reste est à saisir. | N11.11-arreter-les-comptes et 3 autre(s) |
| Une fois arrêtés, le bilan, le compte de résultat et l’annexe ne changent plus : une correction passe par l’exercice suivant. | N11.11-arreter-les-comptes |
| Arrêtés le 12/04/2028 par S. Haddad. Chaque téléchargement s’inscrit au journal d’audit. | N11.11-comptes-arretes |
| PILIQI ne dépose jamais les comptes à votre place. | N11.11-entrepreneur-individuel et 1 autre(s) |
| Une fois validé, le bilan d’ouverture ne change plus : une erreur se corrige par une extourne, puis une nouvelle écriture. | N11.14-bilan-d-ouverture-valider |
| Les comptes de tiers gardent leurs comptes auxiliaires, pour le lettrage des factures émises avant PILIQI. | N11.14-bilan-d-ouverture-valide |

## Reprise des règles

Les textes écrits mot pour mot dans les règles :

| Règle | Texte | Page |
|---|---|---|
| comptabilite.md | Le journal VT-MTR saute du numéro 812 au 814 : la production s’arrête. | N11.12-fec-controle-echoue |
| ecrans.md | Cette page n’est pas ouverte à votre compte. | N11.12-fec-administrateur |
| comptabilite.md | Chaque mois de l’exercice se fige d’un geste de qui tient la comptabilité, ou de lui-même au plus tard le dernier jour du mois qui le suit | C11.5-exercice-en-cours-a-l-arrivee et 9 autre(s) |
| comptabilite.md | la liste « Remboursements à rapprocher » montre chaque remboursement hors espèces que la banque n’a pas encore soldé ; au-delà de 30 jours, il entre à l’« À faire » de qui voit la banque de la société. | N11.7-affecter-a-classer et 6 autre(s) |

## Remise et redessins du 13/12/2026

Décisions suivies : écrans de la maquette unique remis comme dans la maquette, sauf ce qu'une règle exige ; recommandations (a) appliquées sans réponse ; le cabinet lié et l'expert-comptable déclaré ont les mêmes droits sur la comptabilité de la société et le FEC, le cabinet lié depuis le dossier de son client, l'expert-comptable déclaré dans l'espace de la société, la double authentification étant exigée des deux pour clôturer et produire le FEC (décision de l'éditeur du 12/12/2026, `cabinets.md`, `comptabilite.md`, `connexion-et-securite.md`). 93 pages sont refaites ou remises (372 images), les autres sont inchangées.

**Remis comme dans la maquette**
- F11.8 : le libellé « Pièce manquante » revient dans la liste d'une charge validée ; aucune règle ne le retire (`charges-et-tva.md` ne dit rien du libellé).

**Refaits d'après la règle**
- Les 89 pages dont la bande portait la question Q11.2 : la bande dit « Q11.2, décision de l'éditeur du 12/12/2026 » et le texte de la règle (mêmes droits du cabinet lié et de l'expert-comptable déclaré) ; Q11.3, Q11.4 et C11.3 disent « recommandation appliquée (a) », C11.1 « décision de l'éditeur du 12/12/2026 ». Les lignes D4 et D7 sont mises d'accord.
- Les 12 pages qui disaient « jamais par un compte du cabinet lié » (C11.1-fec, E11.4-telecharger-les-documents-de-la-societe, E11.6-comptabilite-tenue-hors-de-piliqi, N11.1-tenue-hors-de-piliqi, N11.10-cloturer-l-exercice, N11.10-exercice-clos, les six pages N11.12-fec-…) : le cabinet lié a les mêmes droits ; N11.12-fec-exercice-clos montre la carte « Produire à nouveau le FEC » et deux productions (propriétaire, expert-comptable déclaré), avec la double authentification exigée de chacun.
- C11.1-fec et C11.1-grand-livre : pages de l'expert-comptable déclaré, rangées parmi les écrans nouveaux ; seule la ligne « cabinet lié » de la bande change. C11.3 : rangée parmi les ajouts, l'écran montre l'espace de la société de l'expert-comptable déclaré (C. Martin) et aucun panneau d'établissement.
- N11.10-cloturer-l-exercice : la fenêtre exige le code de la double authentification, sans repli sur le mot de passe.
- N11.11-liasse-preparee : au réel normal, la liasse ne se dépose que par un partenaire EDI ; la fenêtre N11.11-arreter-les-comptes est inchangée.
- N11.9 (six pages) : la bulle « i » dit « hors l'écriture du stock » (l'écriture du stock n'est jamais extournée, `comptabilite.md`).
- Neuf pages « lecture seule » : « seuls le propriétaire et l'expert-comptable de la société la tiennent ».
- N11.4-grand-livre-aucun-mouvement est gardée telle quelle. N13.4 (comptabilité d'un client dans le dossier de son cabinet) et la page « Ventes et achats » de l'expert-comptable déclaré ne sont pas dessinées ici : parties 13 et 14.

**Textes écrits par moi, à relire** : la ligne Q11.2 de la bande ; « PILIQI ne transmet jamais la liasse : au réel normal, elle se dépose par un partenaire EDI seulement, votre expert-comptable par exemple. » ; la bulle « Chaque écriture d'inventaire est datée du dernier jour de l'exercice et, hors l'écriture du stock, s'extourne d'elle-même au premier jour de l'exercice suivant. » ; « La double authentification est exigée pour clôturer un exercice / produire le FEC : tapez le code à 6 chiffres. » ; la carte « Produire à nouveau le FEC » (« Qui le produit », « Où », « Double authentification » et sa bulle) ; la ligne « seuls le propriétaire et l'expert-comptable de la société la tiennent ».

## Balayage des données du 14/12/2026

- Données fixes · SIREN 512 … 04 (numéro réel, masqué) → 005 123 450 (2 pages).
- Données fixes · SIREN 512 … 12 (numéro réel, masqué) → 005 123 468 (2 pages).
- Données fixes · SIREN 812 … 01 (numéro réel, masqué) → 008 123 465 (6 pages).
- Images · 7 pages recapturées sur 7 modifiées (28 images, mêmes variantes qu’avant : clair et sombre à 1 280 et à 390 px, clair seul pour les pages « tel qu’il est », WebP sans perte, mêmes noms) : C11.6-micro-entrepreneur-livres-seulement, N11.11-entrepreneur-individuel, N11.11-societe-micro-entreprise, N11.13-livre-des-recettes, N11.13-livre-sans-recette, N11.13-registre-des-achats, N11.13-registre-non-demande.
