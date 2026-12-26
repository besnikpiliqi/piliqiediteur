# Partie 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré

Ouvrir `index.html`. 56 pages, chacune en clair et en sombre, à 1 280 px et à 390 px (224 images WebP sans perte, au facteur 2), plus 40 pages « Tel qu'il est » (80 images claires, 1 280 et 390 px).

| Groupe | Pages | Repères |
|---|---|---|
| Écrans du cabinet modernisés | 29 (28 modernisés, 1 retiré) | R14.1 (18), R14.2 (6), R14.3 (1, retiré), R14.4 (4) |
| Ajouts aux écrans existants | 10 | E14.1 à E14.5 |
| Corrections proposées | 2 | F14.9, F14.10 |
| Écrans nouveaux | 15 | N14.1 (5), N14.2 (3), N14.3 (2), N14.4 (5) |

## Ce qui n'est dit qu'une fois ici (les bandes ne le répètent pas)

- Bande d'annotation : première ligne = la marque (Modernisé, Retiré, Ajout, Correction proposée, Nouvel écran), puis « Changé · », « Ajout · », « Retiré · » (avec la règle), puis les points de fond (F14.n, D1, D2, Q14.n « recommandation appliquée (a) »). Elle ne se code pas.
- D1 : le contrat de dépôt et le bon de rachat se lisent avec la pièce, jamais le numéro de la pièce d'identité, ni le domicile du vendeur, ni les IMEI ; le paiement d'un rachat et le règlement d'un déposant se lisent sous « Factures d'achat ». D2 : les droits se relisent au clic, pas seulement à l'affichage. Les deux sont définis dans le cahier 4 (R200 à R203).
- Cabinet lié et expert-comptable déclaré ont les mêmes droits : chaque écran existant dans les deux espaces est dessiné dans les deux, avec les mêmes données et les mêmes gestes.
- Personnes et sociétés fictives : Cabinet Exemple (SIREN 009 900 119, Claire D., signataire inscrite n° 14-0042871 ; Paul R., Inès B., Sarah V., Marc L.) ; clients Atelier Morel, Hôtel des Tilleuls, Lebrun Mobile, Mobile Express, Troc Multimédia, Maison Ferrand ; expert-comptable déclaré Jean P., Cabinet Voisin (SIREN 007 479 900). Toutes les pages de l'espace de la société lues par l'expert-comptable (E14.x, F14.x, N14.1 à N14.4) sont celles de SARL Troc Multimédia (un établissement, Nantes · Talensac), pour garder les mêmes chiffres partout. Date d'ancrage : vendredi 03/12/2027, règles 2027.4.
- Les images « Tel qu'il est » sont les écrans existants figés dans la maquette actuelle, rendus par le même outil à 1 280 et à 390 px (clair) ; elles ne reprennent donc pas la bande de démonstration des images de `modeles/ecrans`. Une image de 390 px dépassant 16 383 px de haut est coupée en deux (`…-390.webp` et `…-390-suite.webp` : Mobile Express, charges).
- Les écrans du cabinet se lisent dans le style de `images-module-13/` ; ceux de la société dans le style de la maquette actuelle (liseré « Ajout » en tirets, cadre « Correction proposée »).

## Écrans existants : ce qui change

- **145, 159, 173, 187 (Ventes et achats) → R14.1** (journaux Ventes, Achats, Encaissements, Clôtures de caisse ; Mois par mois ; Suivi des pièces ; fenêtres pièce, ticket, export, ZIP ; états rôle d'assistante, mois sans pièce, avant votre lien, case close, huit cases fermées, société suspendue, cabinet non vérifié). Changé : bandeau « Écran proposé » retiré (F14.1) ; cinq onglets deviennent quatre journaux (Q14.1 a) ; « Factures du mois (ZIP) » devient « Préparer le ZIP du mois » en arrière-plan (F14.4) ; « Exporter (CSV) » devient « Exporter » en CSV ou XLSX (Q14.2 a, F14.3) ; colonne d'établissement sous le numéro de pièce, code de journal en colonne ; TVA collectée par taux et par territoire (F14.8). Ajout : suivi des pièces et ses états (Q14.3 a, F14.7 ; le chemin d’une pièce, cabinets.md l. 30), « Mois par mois », rôle du dossier, filtres exercice, mois et établissement, bon de rachat et contrat de dépôt lus avec la pièce (D1), liste des tickets d'une clôture et ticket ouvert en lecture (F14.2). Retiré : l'onglet « Avoirs » (les avoirs se lisent sous leur facture ; règle cabinets.md, ligne des journaux).
- **114, 126, 146, 160, 174, 188 (Charges) → R14.2** (collaboratrice, assistante, dossier sans signataire, deux établissements sur trois sans le report du crédit, fenêtre « Renvoyer », rôle sans accès). Changé : bandeau retiré ; tuiles, filtres, tableau type par mois et liste du mois dans le style du cabinet ; « La TVA du mois, telle que votre tableau de bord la compte » devient « telle que la société la compte » (F14.10) ; « Après le report du crédit » devient « Sans le report du crédit de TVA » quand le lien n'ouvre pas tous les établissements. Ajout : gestes selon le rôle (l'assistante saisit sans valider), bandeau « Ce dossier n'a pas de signataire ». Retiré : « Types de charge », « Ajouter un type », « Supprimer un type » (règle charges-et-tva.md, ligne 29 ; F14.9). Gardés : Pièce, Modifier, Renvoyer, Supprimer (avant validation), Valider, Corriger, Télécharger, Ajouter une charge.
- **151 et sous-onglets (Stock et occasions) → R14.3, retiré.** Retiré : tout l'onglet, registre des objets avec IMEI, livre de police avec identité, domicile et pièce du vendeur, « Présenter le livre », dépôt-vente, TVA sur marge : règles cabinets.md (le livre de police n'est jamais lu par le comptable) et livre-de-police-et-occasion.md, « Lecture du livre ». Ce qui est permis se lit dans R14.1 (D1), N14.2 (état du stock) et N14.4 (TVA sur la marge, Union, e-reporting).
- **214 (Télécharger les documents) → R14.4.** Changé : bandeau retiré ; la liste de 1 482 documents choisis un par un est remplacée par « Préparer le téléchargement » et « Vos téléchargements » (prêt, en préparation, expiré : F14.4). Ajout : type « État du stock à une date » (date, origine), liste des clients limitée au rôle, page « aucun dossier » pour l'assistante (F14.13).
- **080, 081, 108, 092, 093, 100, 106, 102 (société) → E14.1 à E14.5** : écran gardé tel quel, ajout en liseré. 080 : validation des charges par l'expert-comptable ; 081 : confirmer ou corriger le crédit de départ, « Noter une CA3 » avec double authentification ; 108 : état du stock à une date, téléchargement expiré ; 092, 093, 100, 106 : bandeau « Lecture seule » ; 102 : filtre « Exports de mon expert-comptable » et ses lignes (nommé E14.5 ici : l'étude ne lui donnait pas de numéro). Corrections : F14.9 (types de charge montrés au comptable), F14.10 (« votre tableau de bord »).

## Non dessiné, et pourquoi

- Contradictions C14.1 à C14.6 : aucune ne change un écran au-delà de ce qui est déjà dessiné, donc pas de page.
- « Sans le report du crédit de TVA » côté expert-comptable, et expert-comptable à établissements partiels : la société choisie n'a qu'un établissement ; le cas est dessiné côté cabinet (Mobile Express, deux établissements sur trois : R14.2 et N14.4).
- F14.12 (onglet Charges d'un client à l'impôt sur le revenu, EI A. K.) : ce client n'a qu'une demande de lien dans les données de la partie 13 ; pas d'image.
- Listes longues : seules les premières lignes d'une page de 50 sont dessinées, les totaux sont ceux du mois entier.
- Menu de l'expert-comptable : visible à 1 280 px sur chaque page de son espace ; à 390 px il reste derrière le bouton de menu, comme dans la maquette actuelle.
- Sans objet ici (parties 16 à 18) : page CA3, mission, vigilance, reste de l'onglet « TVA » du dossier, la phrase « Ce que voit votre expert-comptable » de 099 et 103.

## Contrôles et alertes connues

Faits sur chaque page : aucune coupure de texte ni défilement de côté à 390 px, police Inter chargée, aucun script ni appel externe, aucun mot « magasin », hauteur sous 16 383 px, contrastes relus en sombre. Restent signalés, hérités des écrans existants de la maquette ou de ses boutons primaires (non modifiés) : texte blanc sur vert à 3,77:1 (boutons primaires), pastilles « Pièce manquante » et « Accès » à 3,07:1, tableaux de la maquette qui défilent dans leur cadre à 390 px (`.tw`, `pcl-t`), en-têtes de tableau masqués au téléphone.

## À relire en priorité

Les textes français des fenêtres et des messages que j'ai écrits (« Noter une CA3 », « Renvoyer la charge au client », « Aucun de vos dossiers n'ouvre ce téléchargement », « Lecture seule … »), les noms et références inventés (Bouchon du Vieux Lyon, Léa Dupuy, Anaïs Bonnet, RB-NTE-2027-0415, DV-NTE-2027-0031, F-2027-0988), les chiffres fictifs des journaux, du stock, de la TVA sur la marge, de l'Union et de l'e-reporting, et le nommage E14.5.
