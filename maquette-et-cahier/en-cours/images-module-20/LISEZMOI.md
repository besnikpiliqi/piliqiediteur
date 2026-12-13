# Partie 20 · pièces jointes, contacts et coordonnées bancaires des fournisseurs

Images (pas de code) des écrans de la partie 20 de la maquette de PILIQI : la pièce du fournisseur d'un achat, d'un avoir fournisseur et d'une charge en plusieurs fichiers, la fenêtre « Joindre des fichiers », les documents joints, le contact, le compte bancaire (IBAN) et les documents d'un fournisseur, la carte « Comptes bancaires à vérifier », les e-mails au propriétaire et les événements du journal d'audit. Ouvrir `index.html` : 71 pages, chacune en clair et en sombre, à 1 280 px et à 390 px (284 images WebP sans perte, facteur 2, aucune de plus de 16 383 px de haut), plus 106 pages « Tel qu'il est » (clair seulement, 1 280 et 390 px). Chaque page existe aussi en HTML autonome (`<nom>.html`), sans script ni appel extérieur. Rien n'est commité ni poussé ; seuls ce dossier et `dessin-p20/` ont été écrits ; les pages des parties 4, 5, 9, 10, 14 et 15 sont lues, jamais modifiées.

Les règles installées dans `.claude/rules/` (commit 824acc6d) priment sur l'étude `partie-20.md` ; chaque ligne « Ajout », « Changé » ou « Retiré » de la bande dit sa règle (fichier et ligne, lus dans le texte installé au moment de la fabrication : si un fichier de règles change ensuite, les numéros de ligne se refont par `outils/build20.py`) ou son défaut (F20.n). Seuls le diff du commit 824acc6d, `emails-audit-fichiers.md`, `ecrans.md`, `nouveau-piliqi.md` et des recherches ciblées ont été lus en entier ou en partie parmi les fichiers de règles.

## Les trois groupes

| Groupe | Pages |
|---|---|
| Ajouts aux écrans existants (E20.1 à E20.12), liseré « Ajout » | 20 |
| Corrections proposées (F20.1, F20.2, F20.5, F20.6, F20.8), cadre « Correction proposée » | 10 |
| Écrans nouveaux (N20.1 à N20.6 et les états de N20.2), marque « Nouvel écran » | 41 |

Aucun groupe « Écrans modernisés » : la partie 20 ne modernise aucun écran. Aucune page « Question ouverte » : les neuf questions Q20.1 à Q20.9 appliquent la recommandation (a) partout, et la bande le dit « Q20.n, recommandation appliquée (a) · ». C20.1 à C20.9 : aucune page propre, aucune ne change un écran (C20.1, le fichier retiré d'un brouillon qui reste gardé, se voit sur N20.1, N20.2 et F20.6).

## Notes qui valent pour toutes les pages (dites ici une seule fois)

- D1 à D5 : décisions de droit de l'étude, à numéroter dans `cahier/4` (renvoi : R320 à R326). D1 : un document joint est un fichier reçu de la piste d'audit, gardé dix ans avec l'achat, et ne remplace jamais la pièce du fournisseur ; D2 : une pièce compte jusqu'à dix fichiers dans leur ordre, l'original est gardé avec sa copie d'affichage, une facture papier se range en PDF sans traitement de l'image ; D3 : le contact d'un fournisseur (nom et fonction), son information et son effacement trois ans après l'archivage ; D4 : le compte bancaire d'un fournisseur, IBAN à la clé contrôlée, chiffré, montré par ses quatre derniers caractères, PILIQI ne vérifie pas le compte et ne fait aucun virement ; D5 : un fichier envoyé attend ses contrôles hors de toute pièce, refusé il s'efface aussitôt, la trace restant au journal d'audit.
- Q20.1 à Q20.9 : option a appliquée dans les pages, en point « Q20.n, recommandation appliquée (a) · » ; aucune page « Question ouverte ».
- Méthode : chaque page part d'une page déjà publiée (« hôte »), lue puis complétée ; la bande d'annotation d'origine est remplacée par la nôtre ; les liserés « Ajout » ou « Correction proposée » des parties précédentes sont neutralisés, pour que seul ce que la partie 20 ajoute ou corrige soit encadré. L'hôte, sans aucun changement, est l'image « Tel qu'il est » (`depart-<page>-clair-<1280|390>.webp`, avec `depart-<page>.html`). Les pages « Nouvel écran » posées sur un hôte (fenêtres, états d'une pièce, cartes) n'ont pas toujours de « Tel qu'il est » : c'est le cas des e-mails, de la fenêtre « Joindre des fichiers » et des pages d'accès, qui n'existent pas encore.
- Aucun écran d'un établissement ne nomme un autre établissement ni une autre société ; une ligne ou un fichier ne se désigne que par son uuid ; aucun chemin de stockage n'est montré ; aucun IBAN entier n'est montré sans le geste « Afficher l'IBAN » (ni dans un e-mail, ni au journal d'audit, ni dans un établissement) ; le compte bancaire et les documents d'un fournisseur ne se lisent que dans l'espace de la société, par le propriétaire et l'administrateur coché « Gérer les fournisseurs de la société » ; le comptable lit la pièce et les documents joints d'un achat, jamais un contact, un compte ni un document de fiche.
- Données fictives, ancrées au vendredi 03/12/2027 : SAS Mobile Express (S. Haddad propriétaire, H. Perrin responsable de Montreuil, T. Girard administrateur), fournisseurs Distrimobile France (SIREN 009 307 554) et Accessoires Pro Distribution ; cabinet Exemple (Inès B., Claire D., Paul R., Sarah V., Marc L.), expert-comptable déclaré Jean P. (Cabinet Voisin) ; IBAN fictifs à clé juste (reste 1 de la division par 97) et code banque 99999 qui n'existe pas, montrés par leurs quatre derniers caractères (•••• 8945, •••• 7868, •••• 7727) ; adresses e-mail en `.example` ; noms de fichiers, tailles, empreintes et heures inventés ; montants justes au centime.
- États illustratifs : plusieurs états de la partie n'existent pas dans la maquette actuelle (fichier bloqué, compte à confirmer, document retiré, connexion perdue) ; la bande le dit en « Données fixes ».
- Les messages du tableau « Messages et « À faire » de la partie » de l'étude paraissent tous au moins une fois, avec le texte des règles installées quand il diffère de l'étude. Textes écrits par Claude, à relire : le message du PDF dangereux (« Ce PDF contient un script, un formulaire ou un fichier joint : il n'a pas été envoyé. Demandez une copie propre à votre fournisseur, ou imprimez-la en PDF. »), les libellés des e-mails au propriétaire (texte autour de la phrase de l'étude), « Fournisseur introuvable dans la société. » et « Pièce introuvable dans cet établissement. » (étude, M20.32), la phrase « Aucun fournisseur n'a de compte à confirmer. », « En attente de la connexion », « Pièce bloquée » dans le récapitulatif du ZIP, et les noms inventés (Restaurant Le Comptoir, F-2027-0398).
- Non dessiné sur toutes les pages : les bulles « i » sont fermées ; le bouton « Prendre une photo » n'apparaît que sur un téléphone (390 px).
- Contrôles faits sur chaque page, aux 4 variantes : aucun appel extérieur, aucun script, Inter chargée, pas de défilement latéral de la page à 390 px, aucune image de plus de 16 383 px de haut, aucun mot « magasin », images présentes et non vides. Alertes restantes, toutes héritées des pages hôtes déjà publiées (vérifiées en capturant l'hôte seul) : bouton « Archiver » à 2,15 et « Parcourir » à 2,62 en sombre, pastilles « Validée » à 3,15, « Urgent » à 4,41, « En attente » à 3,07, boutons verts à 3,77, pastille « proposé » à 3,58, en-têtes de tableau cachés à 390 px, étiquettes « SMALL », « B », « INPUT » et `fi-ta` signalées « texte coupé » ; le contraste des éléments propres à la partie 20 est vérifié.
- Isolation : « Chaque geste qui écrit porte un jeton et s'inscrit au journal d'audit » ; ouvrir un bloc déjà chargé, changer l'ordre des fichiers avant l'envoi, afficher l'historique et « Copier l'IBAN » ne changent que l'affichage et n'appellent pas le serveur.

## Défauts trouvés dans les écrans déjà dessinés (corrections proposées)

Les pages d'origine ne sont pas modifiées : chaque correction est une copie, le texte corrigé entouré d'un liseré, la page d'origine en « Tel qu'il est ».

- F20.1 : « Prenez une photo par page ou réduisez le PDF. » (N15.3 et R15.1, partie 15) devient « Déposez-le en plusieurs fichiers, par exemple une page par fichier. ».
- F20.2 et F20.7 : la zone de la pièce d'une charge dit « La pièce (PDF, JPEG ou PNG) », n'accepte pas la photo d'iPhone et un seul fichier. Corrigée sur trois représentants : `E10.2-ajouter-une-charge-etablissement`, `E4.12-charges-fournisseur-de-la-societe`, `E10.1-ajouter-une-charge-carburant`. Même défaut, non redessiné, dans `images-module-10` : E10.1 (article-283, bien-union, cadeau, debits-et-immobilisation, hotel-en-deplacement, ligne-mixte, saint-martin, service-hors-de-france, sous-traitance), C10.2 (saint-martin-ht-et-taxe-de-la-piece), F10.8, F10.9, F10.13 ; dans `images-module-04` : F4.12 (charges-aide-du-fournisseur) ; la zone « Glissez-déposez vos fichiers » à un seul fichier se retrouve sur 39 pages publiées des parties 3 à 12 (`grep -l "Glissez-déposez vos fichiers"`). `E4.11` (nouvelle facture d'achat d'un fournisseur) et `E5.5` n'écrivent pas de liste de formats : leur zone a reçu un ajout (E20.1), pas une correction ; `E12.6` (facture d'achat en lot) a la même zone à un fichier.
- F20.5 : l'annotation de N9.4 disait « la facture telle qu'elle est arrivée » pour une carte rendue depuis ses données ; seul le texte de l'annotation était faux, l'écran ne change pas.
- F20.6 : N10.4 « Remplacer la pièce » ne disait pas que l'ancienne pièce reste gardée ; « Cette pièce est déjà déposée. » devient le message de Q20.9.
- F20.8 : « votre cabinet comptable » dans le bandeau d'E5.6, deux variantes.
- Autres écrans qui parlent de la partie sans que j'y aie touché : N3.1 (justificatif du régime de TVA : « PDF, JPG ou PNG ») et les preuves de devis du module 7 sont des documents hors pièces d'achat et de charge, à voir par l'éditeur ; N4.1 et N4.2 (fournisseurs de la société, partie 4) : rien n'y est rendu faux, la partie 20 les complète (E20.5, E20.7, N20.3, N20.5).

## Ce qui n'est pas dessiné, et pourquoi

- E20.3, la saisie d'un avoir fournisseur (fenêtre N5.3) : même zone que E20.1, non redessinée ; seule la fiche d'un avoir l'est.
- E20.9, côté comptable (E14.3) : la case « Joindre les pièces originales des fournisseurs » est réservée au propriétaire, la page du comptable ne change pas.
- Le téléchargement d'un RIB et le journal côté comptable : non dessinés (le comptable ne lit jamais un document de fiche).
- Aucun écran pour « Télécharger l'original » du propriétaire sur la fiche d'un achat (E20.2 le dit dans la bande) : la ligne n'est visible que du propriétaire, les pages sont dessinées vues par le responsable de l'établissement.
- E20.10 : la pièce ouverte d'un rachat (livre de police) n'a ni fichiers reçus ni documents joints ; la page montre donc une facture d'achat, et le rachat s'ouvre comme avant.

## Ce qui change, page par page

Les lignes ci-dessous sont celles de la bande d’annotation de chaque page.

### E20.1 · 073 « Nouvelle facture d’achat » (2 pages)

- `E20.1-073-nouvelle-facture-d-achat-fichiers-acceptes-et-documents-joints`
  - Ajout : Nouvelle facture d’achat (073, complétée par la partie 5) : la pièce du fournisseur compte plusieurs fichiers, contrôlés en arrière-plan ; les documents joints et le n° de votre bon de commande s’ajoutent. Seul ce qui est encadré est nouveau.
  - Ajout : trois fichiers acceptés dans leur ordre, dont une photo d’iPhone gardée avec sa copie en JPEG, avec « Retirer » et « Remplacer » ; une page remplacée reste en ligne « Remplacé · gardé », jamais effacée (C20.1 ; achats-et-stock.md l. 30 ; caisse-et-clotures.md l. 113).
  - Ajout : « Documents joints » déplié : un bon de livraison et un bon de commande, chacun « Retirer » avant la validation (Q20.1 ; D1 ; achats-et-stock.md l. 31).
  - Ajout : « N° de votre bon de commande » rempli : BC-2027-044 (D1 ; achats-et-stock.md l. 32).
- `E20.1-073-nouvelle-facture-d-achat-fichiers-en-controle`
  - Ajout : Nouvelle facture d’achat (073, complétée par la partie 5) : la pièce du fournisseur compte plusieurs fichiers, contrôlés en arrière-plan ; les documents joints et le n° de votre bon de commande s’ajoutent. Seul ce qui est encadré est nouveau. « Créer » valide l’achat : il attend les contrôles.
  - Ajout : sous « Pièce du fournisseur », la liste des envois dans leur ordre (nom, taille, barre d’avancement, état « Envoi 64 % », « Contrôle du fichier… », « Accepté »), avec « Retirer » et les deux cases « Une seule pièce » et « C’est une facture papier » (D2 ; achats-et-stock.md l. 30 ; emails-audit-fichiers.md l. 88).
  - Ajout : l’aide « PDF, JPEG, PNG ou photo d’iPhone, 10 Mo au plus par fichier, dix fichiers au plus. » (emails-audit-fichiers.md l. 82 ; emails-audit-fichiers.md l. 88).
  - Ajout : « Documents joints » replié, avec « Ajouter un document » (Q20.1 ; D1 ; achats-et-stock.md l. 31).
  - Ajout : le champ « N° de votre bon de commande », facultatif, 35 caractères au plus (D1 ; achats-et-stock.md l. 32).
  - Ajout : le message « Un fichier est encore en contrôle : attendez quelques secondes. » et « Créer » grisé tant qu’un fichier est en contrôle : l’achat ne se valide pas pendant ce temps (emails-audit-fichiers.md l. 90).

### F20.1 · N15.3 et R15.1, « réduisez le PDF » (2 pages)

- `F20.1-N15.3-repondre-refus-fichiers-trop-lourd`
  - Changé : « Ce fichier pèse 14,2 Mo : 10 Mo au plus. Prenez une photo par page ou réduisez le PDF. » devient « Ce fichier pèse 14,2 Mo : 10 Mo au plus. Déposez-le en plusieurs fichiers, par exemple une page par fichier. » : un fichier trop lourd se dépose en plusieurs fichiers, jamais réduit (emails-audit-fichiers.md l. 88).
- `F20.1-R15.1-joindre-des-fichiers-trop-lourd`
  - Changé : « Ce fichier pèse 14,2 Mo : 10 Mo au plus. Prenez une photo par page ou réduisez le PDF. » devient « Ce fichier pèse 14,2 Mo : 10 Mo au plus. Déposez-le en plusieurs fichiers, par exemple une page par fichier. » : un fichier trop lourd se dépose en plusieurs fichiers, jamais réduit (emails-audit-fichiers.md l. 88).

### N20.1 · fenêtre « Joindre des fichiers » (11 pages)

- `N20.1-joindre-des-fichiers-acceptes`
  - Ajout : « Retirer », « Remplacer » et les flèches de l’ordre sur chaque fichier : tant que le document est un brouillon, un fichier retiré ou remplacé reste gardé dans l’historique de la pièce (achats-et-stock.md l. 30 ; charges-et-tva.md l. 29).
  - Ajout : « Une seule pièce » cochée d’office parce qu’il n’y a que des photos ; la photo d’iPhone se garde telle quelle avec sa copie en JPEG (D2 ; emails-audit-fichiers.md l. 82).
  - Ajout : « Envoyer 3 fichiers » (paiements-et-avoirs.md l. 93).
- `N20.1-joindre-des-fichiers-connexion-perdue`
  - Ajout : « La connexion est perdue : l’envoi reprendra dès qu’elle revient. » avec chaque fichier « En attente de la connexion » (emails-audit-fichiers.md l. 90).
- `N20.1-joindre-des-fichiers-dix-fichiers-atteints`
  - Ajout : « Dix fichiers au plus par envoi. » sur le onzième fichier ; les dix premiers restent dans leur ordre (emails-audit-fichiers.md l. 88).
- `N20.1-joindre-des-fichiers-en-controle`
  - Ajout : chaque fichier avec son nom, sa taille, une barre d’avancement puis son état : « Envoi 64 % », « Contrôle du fichier… », « Accepté » (emails-audit-fichiers.md l. 90).
  - Ajout : « Envoyer » reste grisé tant qu’un fichier est en contrôle ; fermer la fenêtre n’interrompt pas le contrôle, qui finit hors de toute pièce (emails-audit-fichiers.md l. 90).
- `N20.1-joindre-des-fichiers-fichier-trop-lourd`
  - Ajout : « Ce fichier pèse 14,2 Mo : 10 Mo au plus. Déposez-le en plusieurs fichiers, par exemple une page par fichier. » (emails-audit-fichiers.md l. 88).
- `N20.1-joindre-des-fichiers-meme-fichier-deja-depose`
  - Ajout : « Ce fichier est déjà joint à ce document. » ; « Ce fichier est déjà la pièce de la facture d’achat n° F-2027-0398 de cet établissement. » ; « Ce fichier est déjà la pièce de la charge du 02/12/2027 de Restaurant Le Comptoir. » (Q20.9, recommandation appliquée (a) ; achats-et-stock.md l. 33).
- `N20.1-joindre-des-fichiers-piece-validee-ajouter-une-page`
  - Ajout : les quatre fichiers validés se lisent et se téléchargent, sans « Retirer » ni « Remplacer » ; la page ajoutée garde son « Retirer » tant que la fenêtre n’est pas envoyée (achats-et-stock.md l. 30).
  - Ajout : « Ajouter 1 fichier » : la page se range après les autres, sans rien recalculer (paiements-et-avoirs.md l. 93).
- `N20.1-joindre-des-fichiers-refuses`
  - Ajout : chaque fichier refusé en rouge avec sa raison : « Ce fichier n’est pas un PDF, un JPEG, un PNG ou une photo d’iPhone : il n’a pas été envoyé. » ; le message du PDF dangereux ; « L’antivirus a trouvé un problème dans ce fichier : il n’a pas été envoyé. » ; « Le contrôle des fichiers est indisponible : réessayez dans quelques minutes. » ; « Cette photo d’iPhone n’a pas pu être convertie : elle n’a pas été envoyée. Reprenez-la ou envoyez-la en JPEG. » (emails-audit-fichiers.md l. 89).
  - Ajout : « Envoyer 1 fichier » : les refusés ne partent pas, le journal d’audit garde leur nom réécrit, leur taille et leur raison (caisse-et-clotures.md l. 131).
- `N20.1-joindre-des-fichiers-vide`
  - Ajout : la zone « Glissez vos fichiers ici ou Parcourir » et, sur un téléphone seulement, « Prendre une photo » ; l’aide « PDF, JPEG, PNG ou photo d’iPhone, 10 Mo au plus par fichier, dix fichiers au plus. » (emails-audit-fichiers.md l. 82 ; emails-audit-fichiers.md l. 88).
  - Ajout : les cases « Une seule pièce » et « C’est une facture papier » avec son rappel et le lien « Numériser vos factures papier » (D2 ; emails-audit-fichiers.md l. 84).
  - Ajout : « Envoyer » grisé tant qu’aucun fichier n’est déposé ; « Fermer » (paiements-et-avoirs.md l. 93).
- `N20.1-joindre-un-document-a-la-fiche-du-fournisseur`
  - Ajout : le libellé : « RIB », « Attestation », « Conditions générales », « Catalogue » ou « Autre » (Q20.1, recommandation appliquée (a) ; catalogue.md l. 99).
  - Ajout : la phrase du RIB : son téléchargement s’inscrit au journal d’audit comme « IBAN affiché » (catalogue.md l. 101).
- `N20.1-joindre-un-document-libelle`
  - Ajout : le choix du libellé : « Bon de commande », « Bon de livraison », « Procès-verbal de réception » ou « Autre » (Q20.1, recommandation appliquée (a) ; D1 ; achats-et-stock.md l. 31).
  - Ajout : pas de case « Une seule pièce » ni « C’est une facture papier » : elles ne valent que pour la pièce du fournisseur.

### E20.2 · fiche d’une facture d’achat (E5.6) (2 pages)

- `E20.2-fiche-achat-piece-et-documents-joints`
  - Ajout : Fiche d’une facture d’achat (E5.6, complétée par la partie 5) : la pièce du fournisseur et ses fichiers, les documents joints et le n° de votre bon de commande. Seul ce qui est encadré est nouveau.
  - Changé : la ligne « Pièce du fournisseur : Manquante » dit « 4 fichiers » et le bandeau « Pièce du fournisseur manquante » ne s’affiche plus : ce sont les deux états déjà prévus d’une pièce jointe, montrés ici (achats-et-stock.md l. 25).
  - Ajout : le bloc « Pièce du fournisseur » : les fichiers dans leur ordre (nom, type, taille, reçu le, par qui), « Télécharger », « Ajouter une page », « Ajouter une copie lisible », « Historique de la pièce » replié ; la copie nettoyée d’une photo d’iPhone s’ajoute à l’original, jamais à sa place (D2 ; achats-et-stock.md l. 30 ; emails-audit-fichiers.md l. 84).
  - Ajout : le bloc « Documents joints » avec « Ajouter un document » (Q20.1 ; D1 ; achats-et-stock.md l. 31).
  - Ajout : la ligne « N° de votre bon de commande » (achats-et-stock.md l. 32).
- `N20.2-fiche-achat-lecture-seule-societe-suspendue`
  - Ajout : Fiche d’une facture d’achat (E5.6, complétée par la partie 5) : la pièce du fournisseur et ses fichiers, les documents joints et le n° de votre bon de commande. Seul ce qui est encadré est nouveau. Société suspendue.
  - Changé : les quatre boutons de l’en-tête (« Rattacher des frais », « Modifier », « Créer un avoir fournisseur », « Joindre la pièce ») sont grisés : une société suspendue est en lecture seule, consultation et téléchargements permis (societe-et-etablissements.md l. 18).
  - Ajout : le bloc « Pièce du fournisseur » se lit et se télécharge, sans « Ajouter une page » ni « Ajouter une copie lisible » ; il dit « La société est suspendue : aucune pièce ne se joint plus ici. Gardez la pièce reçue : elle se conserve dix ans. »
  - Ajout : le bloc « Documents joints » se lit et se télécharge, sans « Ajouter un document ».

### F20.2 · zone de la pièce d’une charge (E10.2, E4.12, E10.1) (3 pages)

- `F20.2-E10.1-ajouter-une-charge-carburant-pieces`
  - Changé : le libellé « La pièce (PDF, JPEG ou PNG) » devient « La pièce (PDF, JPEG, PNG ou photo d’iPhone) » : un HEIC s’accepte (emails-audit-fichiers.md l. 82 ; charges-et-tva.md l. 29).
  - Changé : la zone « Glissez-déposez vos fichiers ou Parcourir » prend plusieurs fichiers, ajoute « 10 Mo au plus par fichier, dix fichiers au plus. » et accepte le HEIC : la pièce d’une charge compte jusqu’à dix fichiers dans leur ordre (charges-et-tva.md l. 29).
  - Changé : « Elle remplace la pièce d’avant. » devient « Avant la validation, un fichier retiré ou remplacé reste gardé, marqué comme tel. » : un fichier reçu se garde dix ans, jamais effacé (emails-audit-fichiers.md l. 84 ; charges-et-tva.md l. 29).
- `F20.2-E10.2-ajouter-une-charge-etablissement-pieces`
  - Changé : le libellé « La pièce (PDF, JPEG ou PNG) » devient « La pièce (PDF, JPEG, PNG ou photo d’iPhone) » : un HEIC s’accepte (emails-audit-fichiers.md l. 82 ; charges-et-tva.md l. 29).
  - Changé : la zone « Glissez-déposez vos fichiers ou Parcourir » prend plusieurs fichiers, ajoute « 10 Mo au plus par fichier, dix fichiers au plus. » et accepte le HEIC : la pièce d’une charge compte jusqu’à dix fichiers dans leur ordre (charges-et-tva.md l. 29).
  - Changé : « Elle remplace la pièce d’avant. » devient « Avant la validation, un fichier retiré ou remplacé reste gardé, marqué comme tel. » : un fichier reçu se garde dix ans, jamais effacé (emails-audit-fichiers.md l. 84 ; charges-et-tva.md l. 29).
- `F20.2-E4.12-charges-fournisseur-de-la-societe-pieces`
  - Changé : le libellé « La pièce (PDF, JPEG ou PNG) » devient « La pièce (PDF, JPEG, PNG ou photo d’iPhone) » : un HEIC s’accepte (emails-audit-fichiers.md l. 82 ; charges-et-tva.md l. 29).
  - Changé : la zone « Glissez-déposez vos fichiers ou Parcourir » prend plusieurs fichiers, ajoute « 10 Mo au plus par fichier, dix fichiers au plus. » et accepte le HEIC : la pièce d’une charge compte jusqu’à dix fichiers dans leur ordre (charges-et-tva.md l. 29).
  - Changé : « Elle remplace la pièce d’avant. » devient « Avant la validation, un fichier retiré ou remplacé reste gardé, marqué comme tel. » : un fichier reçu se garde dix ans, jamais effacé (emails-audit-fichiers.md l. 84 ; charges-et-tva.md l. 29).

### N20.2 · fiche d’une facture d’achat, états de la pièce (3 pages)

- `N20.2-fiche-achat-piece-bloquee-et-question-du-comptable`
  - Changé : la ligne « Pièce du fournisseur : Manquante » dit « 4 fichiers, dont un bloqué » et le bandeau ne s’affiche plus (état prévu d’une pièce jointe).
  - Ajout : un fichier « Bloqué » dit pourquoi et n’offre plus « Télécharger » : « Le contrôle des fichiers a bloqué ce fichier : il ne se télécharge plus. Demandez une nouvelle copie à votre fournisseur. » (emails-audit-fichiers.md l. 91).
  - Ajout : la question du comptable avec son motif « Pièce illisible » et la copie lisible en cours de contrôle (isolation-cabinets.md l. 24).
- `N20.2-fiche-achat-piece-manquante-et-documents-joints`
  - Ajout : le bloc « Pièce du fournisseur » dit « Manquante » et propose « Joindre la pièce » (achats-et-stock.md l. 25).
  - Ajout : le bloc « Documents joints » : un bon de livraison joint à côté ne remplace pas la pièce, l’achat reste « pièce du fournisseur manquante » (Q20.1 ; D1 ; achats-et-stock.md l. 32).
- `N20.2-piece-introuvable`
  - Ajout : « Pièce introuvable dans cet établissement. » : rien ne laisse deviner qu’il existe d’autres établissements (ecrans.md l. 59).

### E20.3 · fiche d’un avoir fournisseur (E5.7) (1 page)

- `E20.3-fiche-avoir-fournisseur-piece-et-documents-joints`
  - Ajout : Fiche d’un avoir fournisseur (E5.7, complétée par la partie 5) : la pièce de l’avoir, en plusieurs fichiers comme celle d’un achat, et les documents joints. La liste des avoirs ne change pas. Seul ce qui est encadré est nouveau.
  - Ajout : le bloc « Pièce du fournisseur » : ici « Manquante », avec « Joindre la pièce » ; jointe, il montre ses fichiers comme celui d’un achat (achats-et-stock.md l. 30).
  - Ajout : le bloc « Documents joints » : un bon de retour de marchandises, « Ajouter un document » (Q20.1 ; D1 ; achats-et-stock.md l. 31).

### N20.3 · compte bancaire d’un fournisseur (18 pages)

- `N20.3-changer-de-compte-case-a-cocher`
  - Ajout : « Cochez la case : un compte se confirme par un appel au fournisseur, à un numéro que vous connaissiez avant ce message. » (catalogue.md l. 102)
- `N20.3-comparer-un-iban-c-est-le-compte`
  - Ajout : « C’est le compte enregistré. » (catalogue.md l. 100)
- `N20.3-comparer-un-iban-ce-n-est-pas-le-compte`
  - Ajout : « Ce n’est pas le compte enregistré : ne payez pas avant d’avoir appelé le fournisseur à son numéro habituel. » (catalogue.md l. 100)
- `N20.3-compte-bancaire-a-confirmer-administrateur`
  - Ajout : l’état « À confirmer » sans « Confirmer le compte » ni « Refuser » : ils sont réservés au propriétaire, avec la double authentification (Q20.4 ; comptes-et-equipe.md l. 92).
- `N20.3-compte-bancaire-a-confirmer-proprietaire`
  - Ajout : « Nouveau compte •••• 7868 en attente de confirmation par S. Haddad ; l’ancien reste celui du fournisseur jusque-là. » avec « Confirmer le compte » et « Refuser » (Q20.4 ; comptes-et-equipe.md l. 92).
- `N20.3-compte-bancaire-aucun-compte`
  - Ajout : l’état « Aucun compte », la phrase de la fiche et « Enregistrer un compte » (catalogue.md l. 100).
- `N20.3-compte-bancaire-fiche-archivee-compte-a-changer`
  - Ajout : la section « Compte bancaire » avec « Changer de compte » (catalogue.md l. 99).
- `N20.3-compte-bancaire-iban-affiche`
  - Ajout : « Afficher l’IBAN » devient « Masquer l’IBAN » ; « Copier l’IBAN » copie l’IBAN sans appeler le serveur ; le journal d’audit garde l’affichage avec les quatre derniers caractères (catalogue.md l. 101).
- `N20.3-compte-bancaire-lecture-seule-societe-suspendue`
  - Changé : « Modifier » et « Archiver » de l’en-tête sont grisés : une société suspendue est en lecture seule (societe-et-etablissements.md l. 18).
  - Ajout : la section « Compte bancaire » sans « Changer de compte » ; « Comparer un IBAN » reste offert ; « Afficher l’IBAN » reste offert, il ne change rien.
  - Ajout : la section « Documents » sans « Ajouter un document » ni « Retirer ».
- `N20.3-compte-bancaire-refuse`
  - Ajout : « Le compte •••• 7868 a été refusé » avec son motif ; l’historique garde le compte refusé : ses quatre derniers caractères, son titulaire et ses dates, dix ans (caisse-et-clotures.md l. 130).
- `N20.3-compte-sans-autorisation`
  - Ajout : « Cette page n’est pas ouverte à votre compte. » à la place de la fiche : jamais « Accès refusé » (ecrans.md l. 59).
- `N20.3-confirmer-le-compte`
  - Ajout : un seul code confirme tous les comptes à confirmer (connexion-et-securite.md l. 40).
- `N20.3-enregistrer-un-compte`
  - Ajout : le titulaire écrit comme sur le RIB, l’IBAN à la clé contrôlée, le BIC facultatif, le document du RIB facultatif (zone de N20.1) et la case « J’ai confirmé ce compte par un appel au fournisseur, à un numéro que je connaissais avant ce message. » (catalogue.md l. 102).
  - Ajout : le code de la double authentification, redemandé même sur un appareil de confiance (connexion-et-securite.md l. 40).
- `N20.3-enregistrer-un-compte-deja-un-autre-fournisseur`
  - Ajout : l’avertissement « Ce compte est déjà celui du fournisseur Accessoires Pro Distribution. Vérifiez avant d’enregistrer. » : il ne cite qu’un fournisseur de la société active (catalogue.md l. 100).
- `N20.3-enregistrer-un-compte-iban-invalide`
  - Ajout : « Cet IBAN n’est pas valide : vérifiez ses caractères. » (catalogue.md l. 100)
- `N20.3-enregistrer-un-compte-pays-sans-iban`
  - Ajout : « Ce pays n’utilise pas l’IBAN : PILIQI n’enregistre que des IBAN. » (catalogue.md l. 100)
- `N20.3-fournisseur-introuvable`
  - Ajout : « Fournisseur introuvable dans la société. » : aucun nom, aucun nombre ni aucune trace d’une autre société (ecrans.md l. 59).
- `N20.3-refuser-le-compte-motif-obligatoire`
  - Ajout : « Écrivez pourquoi vous refusez ce compte. » (catalogue.md l. 102)

### E20.4 · fournisseur dans l’établissement (E4.8, 072) (2 pages)

- `E20.4-072-nouveau-fournisseur-contact`
  - Ajout : Nouveau fournisseur dans l’établissement (072, complété par la partie 4) : les champs « Contact » et « Fonction », facultatifs, sous l’e-mail.
  - Ajout : « Contact » et « Fonction », facultatifs, 100 caractères chacun (Q20.3 ; catalogue.md l. 97).
- `E20.4-fiche-fournisseur-de-l-etablissement-contact`
  - Ajout : Fiche d’un fournisseur dans l’établissement (E4.8, complétée par la partie 4) : le contact de la fiche, avec « Appeler » et « Écrire » (liens du téléphone et du courrier, sans appel au serveur). La fiche n’a ni compte bancaire ni document : ils sont dans l’espace de la société.
  - Ajout : « Contact » : nom et fonction, à côté de l’identité, lus et modifiés comme elle (Q20.3 ; catalogue.md l. 97).

### N20.4 · carte « Comptes bancaires à vérifier » (3 pages)

- `N20.4-aucun-compte-a-verifier`
  - Ajout : l’état sans carte : « Comptes bancaires à vérifier » n’existe que si l’un de ses deux groupes n’est pas vide, comme « Achats à vérifier » (tableau-de-bord.md l. 43).
- `N20.4-carte-comptes-bancaires-a-verifier-administrateur`
  - Ajout : la même carte, sans « Confirmer » : « Seul le propriétaire le confirme. » ; l’administrateur voit les factures de sa portée seulement (tableau-de-bord.md l. 43 ; comptes-et-equipe.md l. 92).
- `N20.4-carte-comptes-bancaires-a-verifier-proprietaire`
  - Ajout : la carte « Comptes bancaires à vérifier », à côté de « Achats à vérifier » : le groupe « À confirmer » (fournisseur, quatre derniers caractères, saisi par, le) avec « Confirmer » pour le propriétaire (Q20.4, recommandation appliquée (a) ; tableau-de-bord.md l. 43 ; comptes-et-equipe.md l. 92).
  - Ajout : le groupe « Factures avec un autre compte » : numéro, date et établissement de la portée, « •••• 7868 au lieu de •••• 8945 » dit par la phrase de D4, et « Vérifié après appel » (D4 ; facture-electronique.md l. 51).

### E20.5 · fournisseur dans l’espace de la société (N4.2, N4.1) (3 pages)

- `E20.5-fiche-fournisseur-archivee-compte-et-documents`
  - Ajout : Fiche d’un fournisseur archivé (N4.2) : les deux sections se lisent ; le compte se change encore (catalogue.md l. 82, repris dans la règle citée). Seul ce qui est encadré est nouveau.
  - Ajout : le contact, la section « Compte bancaire » et la section « Documents », lus comme sur une fiche active ; « Changer de compte » reste offert (catalogue.md l. 99).
- `E20.5-fiche-fournisseur-de-la-societe-contact-compte-et-documents`
  - Ajout : Fiche d’un fournisseur de la société (N4.2, écran nouveau de la partie 4) : le contact, la section « Compte bancaire » et la section « Documents », sous l’identité, pour le propriétaire et l’administrateur coché « Gérer les fournisseurs de la société ». Seul ce qui est encadré est nouveau.
  - Ajout : « Contact » : nom et fonction, avec « Appeler » et « Écrire » (Q20.3 ; catalogue.md l. 97).
  - Ajout : la section « Compte bancaire » : titulaire, « IBAN •••• 8945 » caché, BIC, « Afficher l’IBAN », « Comparer un IBAN », « Changer de compte », « Historique des comptes » (D4 ; catalogue.md l. 100).
  - Ajout : la section « Documents » : RIB, attestation, conditions générales, catalogue, avec « Ajouter un document », « Télécharger » et « Retirer » (Q20.1 ; catalogue.md l. 99).
- `E20.5-nouveau-fournisseur-contact-et-fonction`
  - Ajout : Nouveau fournisseur de la société (N4.1, écran nouveau de la partie 4) : les champs « Contact » et « Fonction », facultatifs, sous l’e-mail. Le compte bancaire et les documents s’ajoutent sur la fiche, pas ici. Seul ce qui est encadré est nouveau.
  - Ajout : « Contact » et « Fonction », facultatifs, 100 caractères chacun (Q20.3, recommandation appliquée (a) ; catalogue.md l. 97).

### F20.5 · N9.4, carte « Document » (1 page)

- `F20.5-N9.4-facture-recue-a-traiter-document-lu`
  - Changé : l’annotation de N9.4 disait « la facture telle qu’elle est arrivée » : la carte « Document » est une lecture, rendue par PILIQI à partir des données de la facture ; le fichier reçu se télécharge par « Télécharger », toujours en pièce jointe, jamais affiché dans une page de PILIQI (emails-audit-fichiers.md l. 92).

### N20.5 · documents d’un fournisseur (2 pages)

- `N20.5-documents-de-la-fiche-document-retire`
  - Ajout : la ligne « Retiré » du catalogue d’automne 2026, sans « Télécharger » ni « Retirer » (caisse-et-clotures.md l. 113).
- `N20.5-documents-de-la-fiche-du-fournisseur`
  - Ajout : chaque document avec son libellé, son auteur et sa date, « Télécharger », « Retirer » ; le téléchargement d’un RIB s’inscrit au journal d’audit comme « IBAN affiché » (catalogue.md l. 101).

### E20.6 · charges, lecture d’une pièce (2 pages)

- `E20.6-charges-lecture-d-une-piece-en-plusieurs-fichiers`
  - Ajout : La fenêtre de lecture d’une pièce de charge (A.chview) montre la liste des fichiers de la pièce, avec « Télécharger ». Seul ce qui est encadré est nouveau ; la liste des charges derrière est celle de la partie 10.
  - Changé : la fenêtre de lecture, qui n’avait que « Fermer », montre les fichiers de la pièce dans leur ordre, chacun avec son type, sa taille, son auteur et « Télécharger » : la pièce s’ouvre (F20.3 ; charges-et-tva.md l. 29 ; emails-audit-fichiers.md l. 92).
  - Ajout : « Télécharger l’original » pour le propriétaire seulement (emails-audit-fichiers.md l. 84).
- `E20.6-charges-lecture-d-une-piece-illisible-corriger`
  - Ajout : La même fenêtre pour une charge validée dont la pièce est illisible : « Corriger ». Seul ce qui est encadré est nouveau ; la liste des charges derrière est celle de la partie 10.
  - Ajout : « Corriger » dans le pied de la fenêtre : il crée une charge nouvelle avec sa pièce lisible, sans toucher à la charge validée (charges-et-tva.md l. 29).

### F20.6 · N10.4, pièce remplacée et pièce déjà déposée (2 pages)

- `F20.6-N10.4-piece-deja-deposee-message`
  - Changé : « Cette pièce est déjà déposée. » devient « Ce fichier est déjà la pièce de la charge du 02/12/2027 de Restaurant Le Comptoir. » : le message ne cite qu’une charge que le vendeur voit, ses seules notes dans le panneau de l’établissement, et ne compare rien à ce qu’il ne voit pas (Q20.9, recommandation appliquée (a) ; achats-et-stock.md l. 33 ; isolation-et-lectures.md l. 92).
  - Changé : la zone prend plusieurs fichiers : « plusieurs fichiers possibles, dix au plus, 10 Mo chacun » (charges-et-tva.md l. 29).
- `F20.6-N10.4-remplacer-la-piece-ancienne-gardee`
  - Changé : la zone prend plusieurs fichiers (« Photos ou PDF de la pièce », dix au plus, 10 Mo chacun) : une note est une charge, dont la pièce compte jusqu’à dix fichiers (charges-et-tva.md l. 29).
  - Ajout : la ligne « Pièce remplacée : billet-train-2811.pdf, gardée, est remplacée par billet-train-2811-date.pdf » : l’ancien fichier reste gardé dix ans et se lit dans l’historique de la note, marqué « Remplacée le 03/12/2027 » (emails-audit-fichiers.md l. 84).

### N20.6 · e-mails au propriétaire (4 pages)

- `N20.6-email-compte-bancaire-a-confirmer`
  - Ajout : l’objet « Compte bancaire de Distrimobile France à confirmer » : le texte dit que l’ancien compte reste en cours et demande l’appel au fournisseur (catalogue.md l. 102 ; comptes-et-equipe.md l. 92).
- `N20.6-email-compte-bancaire-confirme`
  - Ajout : l’objet « Compte bancaire de Distrimobile France confirmé » et le texte avec l’auteur, les quatre derniers caractères et l’instant (connexion-et-securite.md l. 40).
- `N20.6-email-compte-bancaire-enregistre`
  - Ajout : l’objet « Compte bancaire de Distrimobile France enregistré » et le texte « T. Girard a enregistré le compte •••• 7868 pour Distrimobile France le 03/12/2027 à 10:05. Si vous n’en savez rien, ouvrez PILIQI et refusez-le, puis changez le mot de passe de ce compte. » (catalogue.md l. 102).
- `N20.6-email-compte-bancaire-refuse`
  - Ajout : l’objet « Compte bancaire de Distrimobile France refusé » : le texte dit quel compte reste en cours (catalogue.md l. 102).

### E20.7 · « Fournisseurs » de la société (N4.1) (3 pages)

- `E20.7-fournisseurs-de-la-societe-aucun-compte-a-confirmer`
  - Ajout : Le filtre « Compte à confirmer » quand aucun compte n’attend le propriétaire : la liste dit qu’il n’y en a pas, et la carte « Comptes bancaires à vérifier » du tableau de bord ne s’affiche pas.
  - Ajout : l’état vide du filtre : « Aucun fournisseur n’a de compte à confirmer. » (tableau-de-bord.md l. 43).
  - Changé : le filtre « Actifs » n’est plus le filtre en cours : c’est « Compte à confirmer » (même geste que les autres filtres).
- `E20.7-fournisseurs-de-la-societe-filtres-compte`
  - Ajout : Liste « Fournisseurs » de l’espace de la société (N4.1, partie 4) : deux filtres s’ajoutent aux trois de la liste. Seul ce qui est encadré est nouveau.
  - Ajout : deux filtres, « Sans compte bancaire » et « Compte à confirmer », qui se lisent au serveur par pages de 50, sans tuile ni total (Q20.4, recommandation appliquée (a) ; catalogue.md l. 99).
- `E20.7-fournisseurs-de-la-societe-sans-revente`
  - Ajout : La page « sans revente » (N4.1, partie 4) : sa phrase s’explique d’une ligne de plus.
  - Ajout : la phrase « Le fournisseur de vos charges s’écrit en texte : PILIQI ne garde ni son compte ni son contact. » : la société sans « Revente d’articles » n’a aucune fiche de fournisseur, le fournisseur d’une charge y est un texte libre (catalogue.md l. 95 ; catalogue.md l. 99).

### E20.8 · facture reçue (N9.4) (1 page)

- `E20.8-facture-recue-compte-de-paiement`
  - Ajout : Facture reçue (N9.4, partie 9) : la ligne « Compte de paiement » s’ajoute aux données de la facture. Seul ce qui est encadré est nouveau.
  - Ajout : « Compte de paiement : •••• 7868 », lu dans la facture (le BT-84 de la facture électronique) ; le compte enregistré du fournisseur ne se lit pas dans un établissement, il n’y a donc aucune comparaison ici (facture-electronique.md l. 51 ; catalogue.md l. 99).

### F20.8 · E5.6, bandeau « Pièce du fournisseur manquante » (2 pages)

- `F20.8-E5.6-fiche-achat-bandeau-comptable`
  - Changé : « votre cabinet comptable en a besoin » devient « votre comptable en a besoin » : la société peut n’avoir qu’un expert-comptable déclaré, qui n’est pas un cabinet lié (charges-et-tva.md l. 108).
- `F20.8-E5.6-fiche-achat-bandeau-sans-comptable`
  - Changé : « votre cabinet comptable en a besoin pour la déduction de la TVA » devient « elle justifie la déduction de la TVA » : une société sans comptable n’en a pas à citer (charges-et-tva.md l. 108).

### E20.9 · « Télécharger les documents » (E5.12) (1 page)

- `E20.9-telecharger-les-documents-documents-joints-et-piece-bloquee`
  - Ajout : « Télécharger les documents » (E5.12, partie 5) : la phrase sous la case des pièces originales et une pièce bloquée dans le récapitulatif. Seul ce qui est encadré est nouveau.
  - Ajout : « Avec les documents joints aux achats et aux avoirs fournisseur. » sous « Joindre les pièces originales des fournisseurs » : les documents joints entrent dans le ZIP avec les originaux, jamais les documents d’une fiche de fournisseur (Q20.1, recommandation appliquée (a) ; emails-audit-fichiers.md l. 66).
  - Ajout : une ligne dont la pièce est bloquée par le contrôle des fichiers : « Pièce bloquée » ; son fichier n’entre pas dans le ZIP et le récapitulatif le dit (emails-audit-fichiers.md l. 91).

### E20.10 · pièce ouverte du comptable (R14.1, N14.1) (2 pages)

- `E20.10-n14-1-piece-ouverte-fichiers-recus-et-documents-joints`
  - Ajout : Pièce ouverte de l’expert-comptable déclaré (N14.1, partie 14), au même endroit et avec les mêmes gestes que celle du cabinet lié : les fichiers reçus, les documents joints et le motif de sa question. Seul ce qui est encadré est nouveau.
  - Changé : la pièce ouverte est une facture d’achat (F-2027-0988, Distrib. Électro Ouest, Nantes · Talensac) et non un rachat : seuls les achats, les avoirs fournisseur et les charges ont des fichiers reçus et des documents joints ; le rachat du livre de police s’ouvre comme avant.
  - Ajout : le bloc « Fichiers reçus » : chaque fichier, son type, sa taille, « Télécharger » (copie nettoyée ou fichier reçu, en pièce jointe) ; un fichier « Bloqué » le dit (isolation-cabinets.md l. 24).
  - Ajout : le bloc « Documents joints » (Q20.8, recommandation appliquée (a) ; isolation-cabinets.md l. 24).
  - Ajout : « Poser une question » demande un motif : « Pièce illisible », « Pièce incomplète (pages manquantes) », « Ce n’est pas la facture de cet achat » ou « Autre » (echanges-cabinet-client.md l. 24).
- `E20.10-r14-1-piece-ouverte-fichiers-recus-et-documents-joints`
  - Ajout : Pièce ouverte du comptable d’un cabinet lié (R14.1, partie 14, modernisée) : une facture d’achat avec ses fichiers reçus, ses documents joints et le motif de sa question. Seul ce qui est encadré est nouveau.
  - Changé : la pièce ouverte est une facture d’achat (F-2027-0988, Distrib. Électro Ouest, Nantes · Talensac) et non un rachat : seuls les achats, les avoirs fournisseur et les charges ont des fichiers reçus et des documents joints ; le rachat du livre de police s’ouvre comme avant.
  - Ajout : le bloc « Fichiers reçus » : chaque fichier, son type, sa taille, « Télécharger » (copie nettoyée ou fichier reçu, en pièce jointe) ; un fichier « Bloqué » le dit (isolation-cabinets.md l. 24).
  - Ajout : le bloc « Documents joints » (Q20.8, recommandation appliquée (a) ; isolation-cabinets.md l. 24).
  - Ajout : « Poser une question » demande un motif : « Pièce illisible », « Pièce incomplète (pages manquantes) », « Ce n’est pas la facture de cet achat » ou « Autre » (echanges-cabinet-client.md l. 24).

### E20.12 · journal d’audit (E9.11) (1 page)

- `E20.12-journal-d-audit-evenements-des-fichiers-et-des-comptes`
  - Ajout : Journal d’audit de la société (E9.11, partie 9) : les événements de la partie 20 se lisent avec ceux qui y sont déjà, dans la catégorie « Opérations ». Seules les lignes encadrées sont nouvelles.
  - Ajout : « Fichier refusé » (nom, taille, raison), « Fichier ajouté », « Fichier retiré d’un brouillon », « Copie lisible ajoutée », chacun avec son auteur et son instant (emails-audit-fichiers.md l. 89 ; caisse-et-clotures.md l. 131).
  - Ajout : « Contact modifié », sans la valeur du contact (catalogue.md l. 98).
  - Ajout : « Compte bancaire enregistré », « confirmé » et « refusé », « IBAN affiché » et « Document de fournisseur ajouté » : un compte ne s’y dit que par ses quatre derniers caractères (catalogue.md l. 101 ; caisse-et-clotures.md l. 130).

