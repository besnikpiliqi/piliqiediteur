# Étude de complétude · Partie 20 · Pièces jointes, contacts et coordonnées bancaires des fournisseurs

Faite le 13/12/2026 sur la maquette de la branche `claude/sauvegarde-maquette-cahier` (commit e0521332, lue sans rien modifier) et sur les règles du dépôt au commit 4a45f99e (règles des parties 2 à 18 installées ; celles de la partie 19 encore à écrire, son étude faisant foi là où les règles se taisent) ; les numéros de lignes cités sont ceux de ce commit. Le plan à 26 modules (module 20, « Pièces jointes, contacts et coordonnées bancaires des fournisseurs ») et ses cinq tables sont lus sur la branche `claude/sauvegarde-modules-etapes` (commit 4b7c5f4d), qui seule les porte : le `cahier/2` courant n'a ni `pieces_jointes`, ni `pieces_jointes_fournisseurs`, ni `contacts_clients`, ni `contacts_fournisseurs`, ni `rib_fournisseurs`.

Lu pour l'étude :

- `CLAUDE.md` ; les règles, lues en entier : `catalogue.md`, `achats-et-stock.md`, `emails-audit-fichiers.md` ; par recherche ciblée sur les pièces, les fichiers, les fournisseurs, les contacts, l'IBAN, la double authentification, la conservation et la lecture seule : `prix-et-tva-des-achats.md`, `charges-et-tva.md`, `facture-electronique.md`, `paiements-et-avoirs.md`, `caisse-et-clotures.md` (« Conservation et effacements », l. 107 à 128), `comptabilite.md`, `connexion-et-securite.md` (l. 30 à 42), `isolation-et-lectures.md` (l. 21, 22, 33, 53, 92, 93, 107), `isolation-cabinets.md` (l. 23 à 30), `cabinets.md` (l. 15 à 30, 83, 100), `echanges-cabinet-client.md`, `comptes-et-equipe.md`, `tableau-de-bord.md` (l. 16 à 32), `ecrans.md`, `nouveau-piliqi.md`, `developpement.md` (« Vitesse » et « Sécurité », l. 37 à 106), `outillage.md` (l. 70 à 74), `organisation-du-travail.md`, `societe-et-etablissements.md` (l. 18 à 22, 92, 108, 116), `declaration-de-tva.md` (l. 47), `devis.md` (l. 53), `hebergement-chantiers-location.md` (l. 89 à 98), `demonstration.md` (l. 32 et 33) ;
- le plan à 26 modules, module 20 en entier (objet, étude, tables, déclencheurs, lectures, gestes, écrans, tests, règles à réécrire) et ses questions QE7 (confirmation d'un changement d'IBAN) et QE10 (taille d'une pièce) ; les cinq tables du module dans le `cahier/2` de la même branche (`pieces_jointes`, `pieces_jointes_fournisseurs`, `contacts_clients`, `contacts_fournisseurs`, `rib_fournisseurs`) ;
- `cahier/1` (M02 : E-M02-02, EF-M02-03 ; EF-M03-03 ; EF-M18-04) ; `cahier/2` courant (`fournisseurs`, `pieces_fournisseur`, `pieces_de_charge`, `pieces_deposees`, `pieces_jointes_cabinet`, `pieces_rachat`, `factures_achat`, `avoirs_fournisseur`, `charges`, `comptes_bancaires_societe`, `comptes_bancaires_dossier`, `tiers_dossier`, `0-index.md`) ; `cahier/4` (S26, R46, R47, R102, R120, R222) ; `cahier/5` (L79) ; `CONTRADICTIONS.md` (S111, S123) ;
- `PARTIES-ET-ECRANS.md` (partie 20 : aucun écran rangé ; 017, 056, 072 et 073 en partie 4 et 5, « maquette unique, gardé tel quel ») ;
- les études 4 (Q4.3, N4.1, N4.2, E4.7, E4.8, F4.1, F4.2), 5 (E5.6, E5.7, E5.12, F5.12), 9 (N9.3, N9.4), 10 (N10.4, N10.5), 11 (F11.8), 14 (tableau 2.1 de la parité, N14.1, R14.1, R14.2, M14.15), 15 (D3, M15.4, M15.25, N15.3, E15.4, F15.8), 16, 17 (N17.8, IL17.6), 18 et 19 (modèle ; Q16.1, Q16.2, Q17.7, Q18.2 et Q18.4 lues pour n'y rien bâtir) ;
- le code de la maquette : `app-etab2.js` (`fx.file('piece', …)`, bandeau « Pièce du fournisseur manquante », `A.achpiece`, `F.achpiece`), `app-real.js` (`fx.file`, ses types par défaut), `app-real2.js` (`A.chview`, exemple « pièce illisible » du renvoi d'une charge), `app-soc.js` (dépôt « Glissez un fichier ici »), `app-fin3.js` (justificatifs), `app-listes.js` (tuile des pièces manquantes), `app-livre.js` (bon de rachat, récépissé) ; aucun IBAN ni contact de fournisseur dans le code ;
- les images : `modeles/ecrans/etablissement/` 017, 056, 072, 073 (et 002, 014, 018, 019, 041, 053, 057, 058 par leur fiche) ; `modeles/ecrans/societe/` 080, 087, 102, 108 (par leur fiche) ; `en-cours/images-module-04/` E4.8 (fiche fournisseur de l'établissement), N4.2 (fiche fournisseur de la société) ; `en-cours/images-module-05/` E5.6 (fiche d'un achat) ; `en-cours/images-module-09/` N9.4 (facture reçue à traiter) ; `en-cours/images-module-10/` N10.4 (remplacer la pièce, pièce déjà déposée) ; `en-cours/images-module-14/` N14.1 (pièce ouverte) ; et, par recherche, les LISEZMOI des modules 4, 5, 9, 10, 14 et 15 ;
- les textes de droit de la section 8, lus le 13/12/2026.

Décisions de l'éditeur appliquées : les écrans de la société et des établissements tirés de la maquette unique se gardent tels quels, complétés seulement de ce qu'une règle exige, à leur style, sans rien retirer ni changer d'autre (13/12/2026) ; les écrans de l'espace du cabinet se modernisent (10/12/2026, confirmée le 13/12/2026) ; les écrans nouveaux se dessinent au style nouveau de `ecrans.md` (09/12/2026), chaque image étant acceptée sauf refus de l'éditeur (13/12/2026) ; PILIQI ne fait aucune opération de banque (12/12/2026) ; le cabinet lié et l'expert-comptable déclaré ont les mêmes droits, seule la place change (12/12/2026) ; « établissement », jamais « magasin » (07/12/2026) ; un établissement est strictement isolé ; l'éditeur n'est jamais obligé de répondre : chaque question porte une option a recommandée, appliquée sans réponse, et une recommandation ne remplace jamais une décision écrite de l'éditeur (13/12/2026) ; la page de revue montre « Tel qu'il est » à côté de « Ce que je vais faire » (13/12/2026). Q16.1, Q16.2, Q17.7, Q18.2 et Q18.4 restent ouvertes : rien ne se construit ici sur leur option a (aucune ne touche les pièces, les contacts ni les comptes des fournisseurs).

Repères utilisés :

- M20.1 à M20.52 : manques ; D1 à D5 : décisions de droit de cette étude, à numéroter dans `cahier/4` par le coordinateur ; « cahier/4 · S26 » : une entrée existante ; « D3 de l'étude de la partie 15 » : un repère d'une autre étude ; « QE7 du plan » : une question du plan à 26 modules, qui n'est pas une décision ;
- Q20.1 à Q20.9 : questions à l'éditeur ;
- E20.1 à E20.12 : écrans existants complétés ; N20.1 à N20.6 : écrans nouveaux ; F20.1 à F20.8 : défauts ;
- IL20.1 et IL20.2 : lignes d'isolation à écrire ; LR20.1 à LR20.14 : lignes de règle à écrire ;
- C20.1 à C20.9 : contradictions ;
- [S1] à [S14] : sources (section 8) ; PC20.n et CG20.n : phrases pour les pages légales (section 9).

Vocabulaire. La « pièce du fournisseur » est la facture ou l'avoir reçu qui justifie une facture d'achat ou un avoir fournisseur (`achats-et-stock.md`, l. 25) ; la « pièce d'une charge » est celle de `charges-et-tva.md`, l. 28. Un « document joint » est un fichier joint à côté de la pièce, qui ne la remplace jamais (bon de commande, bon de livraison, procès-verbal, photo de la marchandise reçue), ce que le plan appelle « pièce jointe » (table `pieces_jointes`). Un « fichier » est l'un des fichiers reçus qui forment une pièce (une page photographiée, un PDF). Le « compte bancaire » d'un fournisseur est ce que le plan appelle son RIB (`rib_fournisseurs`) : titulaire, IBAN, BIC. Le « contact » d'un fournisseur est la personne à joindre chez lui. « En contrôle » est l'état d'un fichier envoyé et pas encore accepté : il n'est pas encore une pièce. « Comptable » désigne, comme dans `charges-et-tva.md`, le cabinet lié ou l'expert-comptable déclaré.

Ce que couvre la partie 20, et où c'est défini :

| Sujet | Définition lue | Ce qu'elle en dit |
|---|---|---|
| Pièces jointes d'un document ou d'une fiche | Plan, module 20, objet et tables (`pieces_jointes`, `pieces_jointes_fournisseurs`) ; `cahier/5` L79 | Une pièce jointe appartient à l'établissement du document ou de la fiche qui la porte, à la société pour une fiche fournisseur ; elle ne remplace jamais une pièce justificative, qui garde sa table (`pieces_fournisseur`, `pieces_de_charge`, `pieces_deposees`) |
| Pièce du fournisseur et pièce d'une charge | `achats-et-stock.md`, l. 25 à 29 ; `charges-et-tva.md`, l. 28 et 44 ; `emails-audit-fichiers.md`, l. 73 à 90 | Jointe à la saisie, jamais retirée après la validation, gardée octet pour octet dix ans avec son empreinte ; copie nettoyée ; photo de facture papier rangée dans un PDF |
| Contacts | Plan (`contacts_clients`, `contacts_fournisseurs`) ; `catalogue.md`, l. 24 (client : un nom de contact, sans liste) ; S123 | Un contact principal par fiche selon le plan ; la règle des clients dit le contraire (C20.2) ; rien pour les fournisseurs |
| Coordonnées bancaires | Plan (`rib_fournisseurs`, QE7) ; `cahier/1` E-M02-02, EF-M03-03 ; S111 | Une ligne en cours par fournisseur, chaque changement une ligne nouvelle, double authentification, e-mail au propriétaire, journal d'audit avant et après ; aucune règle |
| Écrans à créer | Plan, module 20, « Écrans » ; `PARTIES-ET-ECRANS.md` (aucun écran rangé en partie 20) | Onglet « Pièces jointes » (dépôt, liste, aperçu) ; onglet « Contacts » ; « Coordonnées bancaires » d'un fournisseur avec son historique ; fiches client (005, 031, 044) et fournisseur (017, 056) et fiches des documents à rebrancher |

## 1. En bref

- **La pièce du fournisseur est bien réglée ; ce qui l'entoure ne l'est pas.** Jointe à la saisie, contrôlée, gardée dix ans octet pour octet, jamais retirée après la validation, lue par le comptable : la règle tient. Il manque une pièce de plusieurs pages, les documents joints (bon de livraison, bon de commande), le dépôt de fichiers lourds sans attente, les états d'un fichier, et tout ce qui touche le fournisseur lui-même : son contact, son compte bancaire, ses documents, dont aucune règle ne parle. Les cinq tables du plan n'existent que sur la branche `claude/sauvegarde-modules-etapes` ; trois s'opposent aux règles (C20.2, C20.3, C20.7).
- **Manques : 52** (section 3) : 11 de droit, 14 besoins des professionnels, 6 d'écrans et d'états, 8 d'isolation, 4 de vitesse, 9 pour le lot du code.
- **Cinq décisions de droit (section 4)** :
  - D1 : les documents joints à un achat ou à un avoir fournisseur sont des pièces de la piste d'audit (CGI, art. 289, VII, 1° [S4] ; BOI-CF-COM-10-10-30, § 280 [S6]) : fichiers reçus gardés dix ans avec l'achat, jamais retirés après la validation, jamais à la place de la pièce ; n° du bon de commande sur l'achat (C. com., L. 441-9 [S1]) ;
  - D2 : une pièce compte jusqu'à dix fichiers dans leur ordre ; une copie lisible ou une page oubliée s'ajoute à un achat validé, une charge validée se corrige par « Corriger » ; un PDF signé ou cacheté se garde avec sa signature, jamais refusé pour elle ; format d'origine gardé ; une page d'aide décrit la numérisation (LPF, A. 102 B-2 [S2]) ; le message « réduisez le PDF » disparaît ;
  - D3 : le contact d'un fournisseur (nom, fonction), traité sur l'intérêt légitime, phrase d'information à reprendre par la société, effacé trois ans après l'archivage de la fiche, journalisé sans sa valeur (RGPD, art. 6, 14, 21 [S7]) ;
  - D4 : le compte bancaire d'un fournisseur : IBAN à la clé contrôlée, chiffré, montré par ses quatre derniers caractères, empreinte propre à la société ; titulaire tel que sur le RIB ; « PILIQI ne vérifie pas ce compte et ne fait aucun virement : votre banque vérifiera… » (vérification du bénéficiaire depuis le 09/10/2025 [S8]) ; « Comparer un IBAN » ; compte de paiement (BT-84) d'une facture reçue comparé au compte enregistré ; historique gardé dix ans ;
  - D5 : un fichier envoyé attend ses contrôles hors de toute pièce ; refusé, il s'efface aussitôt, la trace restant au journal d'audit.
- **Neuf questions (section 5)**, l'option a recommandée et appliquée sans réponse : Q20.1 documents joints aux seuls achats et avoirs fournisseur, et documents de la fiche d'un fournisseur dans l'espace de la société ; Q20.2 10 Mo et dix fichiers partout ; Q20.3 un contact par fiche de fournisseur (nom, fonction) ; Q20.4 changement de compte : code redemandé, case « confirmé par un appel », confirmation du propriétaire quand un administrateur saisit, l'ancien compte gardé jusque-là, e-mail au propriétaire ; Q20.5 « Afficher l'IBAN » à la demande, journalisé, pour le propriétaire et l'administrateur qui gère les fournisseurs ; Q20.6 aucun fichier de virements ; Q20.7 société suspendue : rien ne se joint, la règle telle qu'elle est ; Q20.8 le comptable lit les documents joints avec l'achat ; Q20.9 un même fichier refusé dans le même établissement et parmi les charges que la personne voit.
- **Écrans (section 6)** : 12 écrans existants complétés (E20.1 à E20.12 : nouvelle facture d'achat 073, fiche d'un achat, avoirs fournisseur, nouveau fournisseur et fiche de l'établissement, fiche et création dans l'espace de la société, charges et `A.chview`, liste des fournisseurs de la société, facture reçue N9.4, téléchargement des documents, pièce ouverte du comptable R14.1 et N14.1, notes de frais N10.4, journal d'audit) ; 6 écrans nouveaux (N20.1 à N20.6 : fenêtre « Joindre des fichiers », bloc de la pièce, section « Compte bancaire » et ses fenêtres, carte « Comptes bancaires à vérifier », section « Documents » d'une fiche, e-mail au propriétaire) ; 8 défauts (F20.1 à F20.8), dont le HEIC refusé par la maquette, `A.chview` sans « Télécharger » et « votre cabinet comptable » dans le bandeau d'E5.6.
- **Neuf contradictions (section 7)**, dont C20.1 (un fichier retiré d'un brouillon effacé par le cahier et par N10.4, gardé dix ans par la règle), C20.3 (l'IBAN au journal d'audit, en clair, selon le plan), C20.5 (« réduisez le PDF » contre l'arrêté du 22/03/2017) et C20.8 (L79 attend un choix du HEIC déjà tranché).
- **Parité** : le cabinet lié et l'expert-comptable déclaré lisent la pièce et, selon Q20.8 a, les documents joints d'un achat au même endroit, l'un dans « Ventes et achats » du dossier, l'autre sur la page de la société ; ni l'un ni l'autre ne lit un contact, un compte ni un document de fiche, et rien de la partie ne s'écrit par eux, sauf la pièce d'une charge qu'ils ajoutent. Il leur manque le fichier lui-même dans la pièce ouverte (E20.10) et un motif à leur question.
- **Isolation** : chaque fichier se désigne par son uuid, se range dans l'espace de sa société et se sert après relecture des droits ; le doublon se cherche dans l'établissement ou parmi les seules charges que la personne voit ; le compte bancaire et les documents d'un fournisseur restent dans l'espace de la société (IL20.1) ; l'empreinte de l'IBAN a une clé par société ; aucun IBAN entier dans un journal ni un e-mail.
- **Vitesse** : aucune table de totaux nouvelle ; index partiels des achats sans pièce, des comptes à confirmer et des factures à un autre compte ; index des empreintes ; le dépôt part fichier par fichier, se contrôle en file d'attente, et l'écran ne relit que ses propres envois (M20.43).
- **Taille des règles** : quatorze lignes de règle (LR20.1 à LR20.14) dans onze fichiers et deux lignes d'isolation ; aucun fichier ne dépasse 40 000 caractères, mais `isolation-et-lectures.md` atteint 39 648 avec les études 19 et 20 et `cabinets.md` 38 822 : un partage d'`isolation-et-lectures.md` est proposé si une autre étude y ajoute plus de 352 caractères.

## 2. Ce qui est complet

**La pièce du fournisseur et la pièce d'une charge sont parmi les parties les mieux réglées de PILIQI : jointes à la saisie, contrôlées (type lu dans le contenu, HEIC converti, PDF dangereux refusé, antivirus au dépôt et au téléchargement), gardées dix ans octet pour octet avec leur empreinte, jamais retirées après la validation, lues par le comptable avec la pièce comptable qu'elles justifient, et l'hébergement en France répond à l'article L. 102 C du LPF. Ce qui manque est surtout autour d'elles : une pièce de plusieurs pages, les documents joints à côté, le dépôt sans attente, les états d'un fichier, et tout ce qui touche le fournisseur lui-même (contact, compte bancaire, documents), dont aucune règle ne parle.**

### 2.1 Où chacun lit et agit : le cabinet lié et l'expert-comptable déclaré, geste par geste

La règle du 12/12/2026 demande que les deux aient les mêmes droits ; ce tableau dit, pour chaque geste de la partie, la place de l'un et de l'autre. « EC » désigne l'expert-comptable déclaré.

| Geste | Cabinet lié : où | EC : où | Condition, pour les deux | Règle | Maquette | Écart |
|---|---|---|---|---|---|---|
| Lire la pièce du fournisseur d'une facture d'achat ou d'un avoir fournisseur (le fichier reçu) | Dossier du client, onglet « Ventes et achats », journal « Achats », pièce ouverte (R14.1) | Page « Ventes et achats » de l'espace de la société, même vue (N14.1) | Cases « Factures d'achat : voir », « Avoirs fournisseur : voir » ; établissements ouverts ; lien actif ou déclaration en cours | `isolation-cabinets.md`, l. 23 (« avec le PDF émis ou le fichier reçu du fournisseur ») ; `cabinets.md`, l. 17 à 30 | R14.1 et N14.1 montrent la pièce et ses questions, sans fichier à ouvrir ni à télécharger | M20.21, E20.10 |
| Lire les documents joints d'un achat (bon de livraison, bon de commande, procès-verbal) | Même place, sous la pièce | Même place, sous la pièce | Comme la pièce (Q20.8 a) | Aucune : la règle ne nomme que « le fichier reçu du fournisseur » ; elle remet pourtant la pièce « À traiter » quand « une pièce jointe » s'ajoute (`cabinets.md`, l. 30) | Rien | Q20.8, IL20.2 |
| Télécharger les originaux | ZIP du mois d'un journal (« Ventes et achats »), sous la case « Documents : télécharger les documents par période » | Page « Télécharger les documents » de la société (108, E14.3), même case | Case « Documents » ; droits relus au clic | `emails-audit-fichiers.md`, l. 61, 64 et 65 ; `cabinets.md`, l. 26 | E5.12 (case « Joindre les pièces originales des fournisseurs », propriétaire) ; E14.3 | Documents joints dans le ZIP (Q20.1 a, E20.9) |
| Lire la pièce d'une charge | Dossier, onglet « Charges » (R14.2) | Page « Charges » de la société (080, E14.1) | Case « Charges : voir, ajouter, saisir et valider » | `charges-et-tva.md`, l. 19 ; `cabinets.md`, l. 83 | `A.chview` : icône et nom du fichier, sans bouton pour l'ouvrir | F20.3, E20.6 |
| Déposer la pièce d'une charge | Même place | Même place | Même case | `charges-et-tva.md`, l. 19 (« une charge qu'ajoute, avec ses chiffres et sa pièce, qui peut la valider naît validée ») | Dépôt d'un seul fichier | N20.1 (dépôt commun), D2 |
| Déposer la pièce d'un achat ou un document joint | Jamais | Jamais | — | `cabinets.md`, l. 23 (« ils ne saisissent rien dans un établissement ») | Conforme | Aucun |
| Demander une pièce manquante, lisible ou complète | Question sur la pièce, dans « Suivi des pièces » du dossier ; ou demande de documents, onglet « Échanges » | Question sur la pièce, page « Ventes et achats » de la société ; ou demande de documents, page « Échanges » de la société | Pièce lisible par lui ; la société répond depuis la pièce ou depuis « Mon cabinet » (cabinet lié), « Mon expert-comptable » (EC) | `cabinets.md`, l. 25 et 31 ; `echanges-cabinet-client.md`, l. 22 | N14.1 (question sur un rachat) ; N15.3 (répondre) | Motif « Pièce illisible » proposé (M20.22) |
| Contacts, compte bancaire et documents d'un fournisseur | Jamais | Jamais | — | `cabinets.md`, l. 19 (« ni les fiches des clients, des fournisseurs ») | Rien | Conforme ; les déclencheurs `…_jamais_ecrits_par_un_comptable` du plan le tiennent dans la base (M20.45) |
| Remettre une pièce « À traiter » quand un fichier s'ajoute | Suivi des pièces du dossier | Même vue dans l'espace de la société | Pièce déjà « Traitée » | `cabinets.md`, l. 30 | Rien | Ce qui compte comme « pièce jointe ajoutée » (M20.23) |

### 2.2 Ce que les règles tiennent déjà, et ce que la maquette en montre

| Point | Règle | Maquette | Ce qui manque |
|---|---|---|---|
| Pièce du fournisseur (PDF ou photo) jointe à la saisie d'une facture d'achat ou d'un avoir fournisseur saisi à la main ; aucune pour un achat reçu par l'API ou la plateforme agréée | `achats-et-stock.md`, l. 25 | 073 (zone « Glissez-déposez vos fichiers ou Parcourir ») ; `fx.file('piece', …)` | Plusieurs fichiers pour une pièce (D2) ; états d'un fichier (M20.26) ; HEIC refusé par `accept` (F20.2) |
| Achat validé sans pièce : « pièce du fournisseur manquante » dans « À faire », jusqu'à ce qu'elle soit jointe | `achats-et-stock.md`, l. 25 ; `tableau-de-bord.md`, l. 17 à 20 | E5.6 (bandeau, « Joindre la pièce ») ; tuile de `app-listes.js` | Index du compteur (M20.40) ; dépôt après la validation (N20.1) |
| Pièce jamais retirée après la validation ; une charge validée ne change plus, ni sa pièce | `achats-et-stock.md`, l. 25 ; `charges-et-tva.md`, l. 44 | — | Retrait et remplacement dans un brouillon (C20.1) ; copie lisible ajoutée à un achat validé (M20.16) ; la charge validée se corrige par « Corriger » (D2) |
| Original octet pour octet, empreinte SHA-256, instant UTC, dix ans ; copie nettoyée d'une photo ; photo de facture papier rangée dans un PDF avec son empreinte et son horodatage | `achats-et-stock.md`, l. 29 ; `emails-audit-fichiers.md`, l. 81 à 84 ; cahier/4 · S26 | — | Colonnes de `pieces_fournisseur` et `pieces_de_charge` (M20.47) |
| Type lu dans le contenu (PDF, JPEG, PNG), nom réécrit ; HEIC converti en JPEG ; PDF dangereux refusé | `emails-audit-fichiers.md`, l. 77 à 80 | `accept='.pdf,.jpg,.jpeg,.png'` dans `fx.file` | PDF signé ou cacheté (D2) ; HEIC (F20.2) |
| Antivirus au dépôt et au téléchargement ; antivirus injoignable : dépôt refusé | `emails-audit-fichiers.md`, l. 87 | — | État « Bloquée » d'une pièce trouvée dangereuse au téléchargement (M20.30) |
| Une pièce se télécharge en pièce jointe, jamais affichée dans une page, sauf la copie nettoyée d'une photo, servie avec un type fixe et `nosniff` | `emails-audit-fichiers.md`, l. 88 | `A.chview` : icône et nom ; N9.4 : le document rendu depuis ses données | Bouton « Télécharger » (F20.3) ; ce que N9.4 montre (F20.5) |
| Taille et nombre des fichiers | `emails-audit-fichiers.md`, l. 85, pour les seuls échanges (10 Mo, dix fichiers) | — | Pour les pièces des achats, des charges et des fournisseurs (Q20.2) |
| Chaque refus au journal d'audit, avec un message qui dit sa raison | `emails-audit-fichiers.md`, l. 86 et 90 | — | Les messages hors des échanges (M20.27) |
| Originaux dans le téléchargement des documents par période | `emails-audit-fichiers.md`, l. 65 | E5.12 | Documents joints (Q20.1 a, E20.9) |
| Fournisseurs de la société, créés et modifiés dans un établissement, archivés dans l'espace de la société ; fiche d'un établissement sans rien d'un autre établissement | `catalogue.md`, l. 76 à 89 ; `isolation-et-lectures.md`, l. 21, 33, 52 | 017, 056, 072 ; N4.1, N4.2, E4.8 | Contact (Q20.3) ; compte bancaire (Q20.4, Q20.5) ; documents du fournisseur (Q20.1 a) |
| Aucune fiche de fournisseur dans une société sans « Revente d'articles » | `catalogue.md`, l. 90 | N4.1 « sans revente » | Le fournisseur d'une charge y est un texte libre : ni compte ni contact (M20.24) |
| Hébergement en France, données et sauvegardes | `outillage.md`, l. 70 | — | Conforme à l'article L. 102 C du LPF [S2] |
| Un IBAN gardé chiffré, ses quatre derniers caractères seuls à l'écran, jamais vers un fichier ni un message | `declaration-de-tva.md`, l. 47 ; `isolation-et-lectures.md`, l. 92 et 93 ; `comptes_bancaires_societe` (`iban_chiffre`, `iban_fin`) | N17.8 | Modèle à reprendre pour les fournisseurs (C20.3) |
| Double authentification redemandée pour les gestes sensibles | `connexion-et-securite.md`, l. 32, 38, 39 | — | Le compte bancaire d'un fournisseur (Q20.4, LR20.7) |
| Fichiers des échanges : 10 Mo, dix fichiers, « Une seule pièce », « C'est une facture papier » | `emails-audit-fichiers.md`, l. 85 ; D3 de l'étude de la partie 15 | N15.3 | Le même dépôt pour les achats et les charges (D2, Q20.2) |

## 3. Ce qui manque

### 3.1 Le droit

- **M20.1 · Les documents joints à un achat sont des pièces de la piste d'audit fiable.** Un bon de commande, un bon de livraison ou un procès-verbal de réception sont les « contrôles documentés et permanents » qui relient une facture reçue à la livraison (CGI, art. 289, VII, 1° [S4]) ; ils se gardent comme elle (LPF, L. 102 B, I bis [S2] ; BOI-CF-COM-10-10-30, § 280 [S6]) et sont des pièces justificatives au sens de l'article L. 123-22 du code de commerce [S1] ; la facture porte d'ailleurs le numéro du bon de commande que l'acheteur a établi (C. com., L. 441-9 [S1]). Aucune règle ne les nomme. → D1, Q20.1.
- **M20.2 · Une pièce de plusieurs pages.** La règle dit « la pièce du fournisseur (PDF ou photo) » au singulier (`achats-et-stock.md`, l. 25 ; `charges-et-tva.md`, l. 28). Une facture papier de trois pages se photographie en trois photos ; sa copie numérisée n'est fidèle que complète (LPF, A. 102 B-2, I [S2] ; BOI-CF-COM-10-10-30, § 110 et 130 [S6]). Les échanges ont déjà « Une seule pièce » (`emails-audit-fichiers.md`, l. 85) ; les achats et les charges ne l'ont pas. → D2.
- **M20.3 · La facture électronique signée ou cachetée reçue en PDF.** Son destinataire la garde avec sa signature ou son cachet et leur certificat, « dans leur forme et contenu originels » (CGI, ann. III, art. 96 F bis et 96 F quater [S5] ; BOI-CF-COM-10-10-30, § 210 à 240 [S6]). La règle garde l'original octet pour octet (l. 81), mais refuse un PDF qui « ne se lit pas en entier » ou porte « une action automatique autre qu'un affichage » (l. 80) : rien ne dit qu'une signature n'est pas un motif de refus. → D2.
- **M20.4 · L'organisation documentée de la numérisation.** L'archivage d'une facture papier numérisée suit « une organisation documentée, faisant l'objet de contrôles internes » (LPF, A. 102 B-2, II [S2]), propre à chaque entreprise, qui reste responsable même quand un tiers numérise (BOI-CF-COM-10-10-30, § 110 [S6]). PILIQI fait une partie du travail (PDF sans traitement, empreinte, horodatage) sans le décrire à la société. → D2, PC20.2.
- **M20.5 · Le message de refus d'un fichier trop lourd conseille de « réduire le PDF ».** Pour une facture papier numérisée, « les dispositifs de traitements sur l'image sont interdits » et une compression se fait « sans perte » (LPF, A. 102 B-2, I [S2] ; BOI-CF-COM-10-10-30, § 110 [S6]). → C20.5.
- **M20.6 · Les contacts sont des données personnelles.** Le nom d'une personne chez un fournisseur se traite pour la relation avec lui (RGPD, art. 6, 1, f [S7]), réduit au nécessaire et gardé le temps utile (art. 5, 1, c et e [S7]) ; la personne est informée au plus tard à la première communication (art. 14, 3, b), sauf si elle sait déjà (art. 14, 5, a) ; elle peut s'opposer à la prospection (art. 21, 2). Aucune règle ne dit ce que la fiche d'un fournisseur en garde, ni quand cela s'efface. → D3, Q20.3.
- **M20.7 · Le compte bancaire d'un fournisseur.** Aucune règle. Ce que le droit en dit : l'IBAN n'est pas une mention obligatoire de la facture (CGI, ann. II, art. 242 nonies A [S3] ; C. com., L. 441-9 [S1]) : PILIQI n'a rien à contrôler sur une pièce papier ; une facture électronique payable par virement porte l'identifiant du compte de paiement (règle BR-61 de la norme EN 16931, BT-84 [S11]) ; depuis le 09/10/2025, la banque du payeur vérifie, avant chaque virement SEPA, que le nom du bénéficiaire saisi correspond à l'IBAN (règlement (UE) n° 260/2012 modifié par le règlement (UE) 2024/886 ; guide du CNMP [S8], page de la Banque de France [S9]). PILIQI ne paie pas : son rôle est de garder le bon compte, de faire écrire le titulaire tel qu'il est sur le RIB, et de dire que la banque vérifie. → D4.
- **M20.8 · La fraude au changement de coordonnées bancaires.** « Pour toute demande de virement sur un nouveau RIB reçu par message, contactez directement votre créancier sur son numéro habituel pour lui faire confirmer le message et les coordonnées du RIB reçus » [S10] ; la fraude suit souvent le piratage d'une messagerie [S10] ; la Banque de France conseille de séparer la saisie et la validation (lu en résumé seulement, section 8). Le plan propose la double authentification et un e-mail au propriétaire (QE7 du plan) ; aucune règle. → Q20.4, D4.
- **M20.9 · Le fichier de virements à remettre à la banque.** Aucune règle ne dit si produire un fichier SEPA (pain.001) que la société remet elle-même à sa banque est une « opération de banque » : PILIQI n'y transmettrait rien, mais un tel fichier groupé est précisément le cas où une personne morale peut renoncer à la vérification du bénéficiaire (« opt out », virements par lot [S8]). → Q20.6.
- **M20.10 · Ce qui se garde d'un fichier refusé.** La règle contrôle un fichier « avant d'être enregistré » et inscrit chaque refus au journal d'audit (`emails-audit-fichiers.md`, l. 73 et 90), sans dire ce que devient le fichier refusé pendant et après son contrôle. → D5.
- **M20.11 · L'effacement des données des fournisseurs.** La liste des effacements (`caisse-et-clotures.md`, l. 112 à 128) ne nomme ni le contact d'un fournisseur, ni l'ancien IBAN d'un compte remplacé, ni un fichier refusé. → D3, D4, D5, LR20.6.

### 3.2 Les besoins des professionnels

- **Le commerçant au comptoir**, qui photographie la facture d'un livreur avec son téléphone : plusieurs pages, des photos d'iPhone, une connexion lente ; il veut voir que la pièce est arrivée, sans attendre devant l'écran.
  - **M20.12 · Le dépôt sans attente.** Chaque fichier part seul, avec sa barre d'avancement ; le contrôle (type, antivirus, conversion du HEIC, PDF) se fait en arrière-plan ; l'écran reste utilisable et ne relit que l'état de ses propres envois. → section 3.5, N20.1.
- **Le responsable des achats**, qui reçoit la marchandise et parle au commercial du fournisseur.
  - **M20.13 · Joindre le bon de livraison ou le bon de commande à l'achat,** surtout pour un achat « Facture à recevoir », validé sur le numéro et la date du bon de livraison (`achats-et-stock.md`, l. 28) dont le bon lui-même n'a nulle part où aller. → Q20.1, D1.
  - **M20.14 · Savoir qui appeler chez le fournisseur.** La fiche (072) porte un téléphone et un e-mail, pas de nom. → Q20.3.
- **Le gérant d'un établissement**, qui ne voit que son établissement.
  - **M20.15 · Ne rien apprendre d'un autre établissement** par une pièce, un doublon ou une fiche : le contrôle d'un fichier déjà déposé se limite à son établissement (comme N10.4, « Cette pièce est déjà déposée. », comparée à ses seules notes). → Q20.9.
- **Le comptable de la société** (propriétaire ou administrateur des finances), qui prépare la TVA et répond au cabinet.
  - **M20.16 · Une pièce illisible après la validation.** Elle ne se retire jamais (`achats-et-stock.md`, l. 25) : pour un achat ou un avoir fournisseur, il faut « Ajouter une copie lisible », l'ancien fichier restant gardé et marqué. → N20.2.
  - **M20.17 · L'original à portée de main.** La règle le réserve au propriétaire (`emails-audit-fichiers.md`, l. 82) et au téléchargement par période (l. 65) ; la fiche d'un achat ne montre ni quel fichier est l'original ni son empreinte. → N20.2.
- **Le propriétaire ou le gérant de la société**, qui paie les fournisseurs depuis sa banque, hors de PILIQI.
  - **M20.18 · Un compte bancaire de référence par fournisseur,** pour payer sur le compte connu plutôt que sur celui d'un message ; l'historique des changements, avec leur auteur. → Q20.4, N20.3.
  - **M20.19 · Comparer l'IBAN d'une nouvelle facture** au compte enregistré, sans recopier l'IBAN entier à l'écran : « Comparer un IBAN » dit seulement « C'est le compte enregistré » ou « Ce n'est pas le compte enregistré ». → N20.3.
  - **M20.20 · Être prévenu** de chaque changement de compte (e-mail, « À faire ») et d'une facture électronique reçue dont le compte de paiement diffère du compte enregistré. → Q20.4, D4, N20.4.
- **L'expert-comptable, cabinet lié ou déclaré**, qui justifie chaque écriture par sa pièce (`comptabilite.md`, l. 12).
  - **M20.21 · Ouvrir le fichier de la pièce** là où il la lit : R14.1 et N14.1 montrent la pièce et ses questions sans le fichier reçu, que la règle lui ouvre (`isolation-cabinets.md`, l. 23). → E20.10.
  - **M20.22 · Dire pourquoi une pièce ne va pas.** Le mot libre qui renvoie une charge propose en exemple « pièce illisible » (`demo/app-real2.js`, l. 698) ; la question sur une pièce d'achat n'a aucun motif à choisir ; proposer : « Pièce illisible », « Pièce incomplète (pages manquantes) », « Ce n'est pas la facture de cet achat », « Autre ». → E20.10.
  - **M20.23 · Ce qui remet une pièce « À traiter ».** `cabinets.md`, l. 30 : « une pièce jointe ajoutée ensuite à une facture d'achat » ; il faut dire que c'est tout fichier ajouté à la pièce ou, selon Q20.8 a, tout document joint, jamais un fichier en contrôle ni un fichier refusé. → LR20.4.
- **La société sans « Revente d'articles »** (un cabinet, un artisan qui ne revend rien).
  - **M20.24 · Elle n'a aucune fiche de fournisseur** (`catalogue.md`, l. 90) : le fournisseur de ses charges est un texte libre (`charges-et-tva.md`, l. 31) ; elle n'a donc ni compte bancaire ni contact de fournisseur dans PILIQI. C'est voulu ; la page d'aide le dit (N20.3, état « Sans fiche de fournisseur »).
- **La société et ses fournisseurs, ensemble.**
  - **M20.25 · Un même fournisseur dans deux sociétés** reste deux fiches sans lien : un compte, un contact ou un document saisis dans l'une ne se lisent ni ne se proposent jamais dans l'autre, même pour une personne qui a un compte dans les deux. → section 3.4.

### 3.3 Les écrans et leurs états

| État | Où | Ce que l'écran dit ou montre | Repère |
|---|---|---|---|
| Fichier envoyé, en contrôle | Fenêtre de dépôt (N20.1), bloc « Pièce » d'un achat, d'un avoir fournisseur, d'une charge | Barre d'avancement puis « Contrôle du fichier… » ; « Valider » attend : « Un fichier est encore en contrôle : attendez quelques secondes. » | M20.26 |
| Fichier refusé : type | N20.1 | « Ce fichier n'est pas un PDF, un JPEG, un PNG ou une photo d'iPhone : il n'a pas été envoyé. » (règle, l. 86) | M20.27 |
| Fichier refusé : taille, nombre | N20.1, dans le navigateur avant l'envoi, puis par le serveur | « Ce fichier pèse 14,2 Mo : 10 Mo au plus. Déposez-le en plusieurs fichiers, par exemple une page par fichier. » (C20.5) ; « Dix fichiers au plus par envoi. » | Q20.2, M20.27 |
| Fichier refusé : contenu dangereux | N20.1 | Le message du PDF dangereux (règle, l. 80) ; « L'antivirus a trouvé un problème dans ce fichier : il n'a pas été envoyé. » | M20.27 |
| Fichier refusé : contrôle indisponible | N20.1 | « Le contrôle des fichiers est indisponible : réessayez dans quelques minutes. » | M20.27 |
| Photo d'iPhone non convertie | N20.1 | « Cette photo d'iPhone n'a pas pu être convertie : elle n'a pas été envoyée. Reprenez-la ou envoyez-la en JPEG. » (le plan, module 20, veut qu'une conversion qui échoue « le dise » ; texte proposé) | M20.27 |
| Pièce jointe | Bloc « Pièce du fournisseur » (N20.2) | Fichiers dans leur ordre : nom, type, taille, date, auteur ; « Télécharger » ; « Télécharger l'original » pour le propriétaire | M20.28 |
| Pièce manquante | E5.6, liste des achats, « À faire » | Bandeau existant « Pièce du fournisseur manquante » ; « Joindre la pièce » | Règle existante |
| Fichier retiré ou remplacé dans un brouillon | N20.2, « Historique de la pièce » | « Retiré le JJ/MM/AAAA par [nom] » ; « Remplacé le JJ/MM/AAAA par [nom du fichier] » ; le fichier reste gardé (C20.1) | M20.29 |
| Pièce illisible, incomplète | N20.2 | La question du comptable et son motif (M20.22) ; pour un achat ou un avoir fournisseur, « Ajouter une copie lisible » ou « Ajouter une page » ; pour une charge validée, « Corriger » (`charges-et-tva.md`, l. 44) ; l'ancien fichier reste, marqué « Remplacé par une copie lisible le … » sans jamais disparaître | M20.16 |
| Fichier en double | N20.1 | Même document : « Ce fichier est déjà joint à ce document. » ; même établissement (Q20.9 a) : « Ce fichier est déjà la pièce de la facture d'achat n° [numéro] de cet établissement. » ; jamais rien d'un autre établissement | Q20.9 |
| Pièce bloquée (antivirus au téléchargement) | N20.2 ; pièce ouverte du comptable | « Le contrôle des fichiers a bloqué ce fichier : il ne se télécharge plus. Demandez une nouvelle copie à votre fournisseur. » ; « Ajouter une copie » | M20.30 |
| Lecture seule (société suspendue, résiliée ou révoquée, établissement fermé) | N20.2 | Aucun dépôt (Q20.7 a) : « La société est suspendue : aucune pièce ne se joint plus ici. Gardez la pièce reçue : elle se conserve dix ans. » ; « Télécharger » reste | Q20.7 |
| Contact | Fiche du fournisseur, dans l'établissement et dans l'espace de la société | Selon Q20.3 a : « Contact » (nom, fonction) à côté du téléphone et de l'e-mail de la fiche ; un contact parti s'efface ou se remplace (« Modifier ») ; un contact sans e-mail n'existe pas en a, la fiche gardant l'e-mail du fournisseur | Q20.3 |
| Fournisseur sans compte bancaire | Fiche dans l'espace de la société (N20.3) ; filtre de N4.1 | « Aucun compte bancaire enregistré. » ; « Enregistrer un compte » | M20.31 |
| Compte enregistré | N20.3 | Titulaire, « IBAN •••• 0189 », BIC, « Depuis le JJ/MM/AAAA, enregistré par [nom] » ; « Afficher l'IBAN » (Q20.5 a), « Comparer un IBAN », « Changer de compte » | M20.18, M20.19 |
| Compte en attente de confirmation | N20.3 ; « À faire » de l'espace de la société (N20.4) | « Nouveau compte •••• 5678 en attente de confirmation par [propriétaire] ; l'ancien reste celui du fournisseur jusque-là. » | Q20.4 |
| Compte refusé | N20.3, historique | « Refusé le JJ/MM/AAAA par [nom] : [motif] » ; la ligne reste | Q20.4 |
| IBAN mal écrit | Fenêtre « Enregistrer un compte » | « Cet IBAN n'est pas valide : vérifiez ses caractères. » ; « Ce pays n'utilise pas l'IBAN : PILIQI n'enregistre que des IBAN. » | D4 |
| IBAN déjà celui d'un autre fournisseur | Même fenêtre | « Ce compte est déjà celui du fournisseur [nom]. Vérifiez avant d'enregistrer. » (avertissement, dans la société seulement) | D4 |
| Facture électronique reçue avec un autre compte | N20.4, carte « Comptes bancaires à vérifier » | « La facture n° [numéro] de [fournisseur] demande un paiement sur le compte •••• 5678 ; le compte enregistré est •••• 0189. Confirmez par un appel avant de payer. » | D4, M20.20 |
| Fiche archivée | N4.2 (archivée), N20.3 | Le compte et le contact se lisent ; changer de compte reste permis dans l'espace de la société, comme la fiche (`catalogue.md`, l. 82) | M20.31 |
| Société suspendue, résiliée ou révoquée | N4.2, N20.3 | Lecture seule (`societe-et-etablissements.md`, l. 18) : ni compte, ni contact, ni document ne s'écrivent (Q20.7 a) | Q20.7 |
| Société sans « Revente d'articles » | N4.1 « sans revente » | Phrase existante ; l'aide ajoute : « Le fournisseur de vos charges s'écrit en texte : PILIQI ne garde ni son compte ni son contact. » | M20.24 |

- **M20.26 · L'état « En contrôle »** n'existe nulle part ; c'est l'état d'un envoi, pas d'une pièce : la pièce ne naît qu'une fois le fichier accepté (`emails-audit-fichiers.md`, l. 73).
- **M20.27 · Les messages de refus** sont écrits pour les échanges (l. 86) ; il faut les mêmes pour toute pièce, plus celui du HEIC non converti et celui de la taille corrigé (C20.5).
- **M20.28 · Le bloc « Pièce du fournisseur »** de E5.6 montre un nom de fichier ; il lui faut ses fichiers, leur ordre, leurs gestes et leur historique (N20.2).
- **M20.29 · Le retrait et le remplacement dans un brouillon** ne sont dessinés que pour une note de frais (N10.4) et suppriment l'ancien fichier, contre la règle (C20.1).
- **M20.30 · L'état « Bloquée ».** `pieces_fournisseur`, `pieces_de_charge` et `pieces_deposees` ont `bloquee_le` et `menace` pour l'antivirus repassé au téléchargement (l. 87) ; aucun écran ne le montre.
- **M20.31 · Le compte bancaire d'un fournisseur** n'a aucun écran (N20.3).

### 3.4 L'isolation

- **M20.32 · Chaque fichier se désigne par son uuid**, jamais par son `id` ni par un chemin de stockage : le fichier se range sous une clé tirée au hasard, dans un espace propre à sa société (un archivage commun à plusieurs sociétés n'est pas conforme pour les factures, BOI-CF-COM-10-10-30, § 260 [S6]) ; il ne s'ouvre jamais par son chemin (`developpement.md`, « Sécurité ») ; chaque téléchargement relit, dans la même requête, l'établissement actif ou la portée, l'autorisation et, pour un comptable, le lien actif ou la déclaration, la case et les établissements ouverts (`emails-audit-fichiers.md`, l. 64).
- **M20.33 · Les envois en contrôle** sont rangés à part, dans l'établissement de leur document (achat, avoir fournisseur) ou dans la société (charge, fiche de fournisseur), et ne se lisent que par leur auteur, dans le contexte où il les a envoyés : une personne qui change d'établissement ne voit pas l'état de ses envois de l'autre ; un compte d'un cabinet ou l'expert-comptable déclaré, qui dépose la pièce d'une charge (`charges-et-tva.md`, l. 19), ne lit ses envois que sous son lien actif ou sa déclaration en cours. → section 3.6.
- **M20.34 · Le contrôle d'un fichier déjà déposé** compare l'empreinte aux seules pièces de l'établissement (achat, avoir fournisseur) ou aux seules charges que la personne voit ; il ne dit jamais qu'un fichier est connu ailleurs. Entre deux établissements, la carte « Achats à vérifier » garde son rôle pour le même fournisseur et le même numéro (`achats-et-stock.md`, l. 84) ; le même fichier n'y ajoute rien (Q20.9 a).
- **M20.35 · Le compte bancaire, le contact et les documents d'un fournisseur** sont des données de la société. Le compte et les documents ne se lisent que dans l'espace de la société, par le propriétaire et l'administrateur coché « Gérer les fournisseurs de la société » : jamais dans un établissement, jamais par un administrateur qui ne gère pas les fournisseurs, jamais par le cabinet lié ni par l'expert-comptable déclaré (`cabinets.md`, l. 19). C'est une lecture nouvelle de l'espace de la société, à écrire. → IL20.1.
- **M20.36 · Le contact** se lit avec l'identité de la fiche, dans chaque établissement qui voit les fournisseurs (`catalogue.md`, l. 88, « son identité ») : la règle des fournisseurs le nomme (LR20.1), sans ligne d'isolation nouvelle, la lecture de la fiche étant déjà permise (`isolation-et-lectures.md`, l. 33).
- **M20.37 · Un même fournisseur dans deux sociétés.** L'empreinte qui compare deux IBAN se calcule avec une clé propre à chaque société : un même IBAN donne deux empreintes différentes dans deux sociétés, et une copie de la base ne les rapproche pas. L'import des fournisseurs (`catalogue.md`, l. 74) n'apporte jamais de compte bancaire : chaque compte s'enregistre et se confirme un par un (Q20.4).
- **M20.38 · Le journal d'audit et les e-mails** ne portent jamais l'IBAN entier, seulement ses quatre derniers caractères et l'empreinte de la société (`developpement.md`, l. 91 : « aucun mot de passe, jeton, secret, donnée bancaire sensible ni information personnelle inutile dans les journaux ») ; un changement de contact s'y inscrit sans sa valeur. Le plan, qui journalise « l'IBAN avant et après (S111) », s'y oppose. → C20.3.
- **M20.39 · Les documents joints lus par le comptable** : une lecture nouvelle du cabinet, à écrire si Q20.8 a. → IL20.2.

### 3.5 La vitesse

Aucun écran ne lit plus que ce qu'il montre : les compteurs lisent des index ou des tables de totaux, les listes se lisent par pages, et aucun écran ne lit un fichier pour compter ou lister.

| Ce que l'écran montre | Écran | Table ou index lu | Écrit quand | Au cahier 2 |
|---|---|---|---|---|
| « N achats sans pièce du fournisseur » (« À faire » de l'établissement) | Tableau de bord, « À faire » | Index partiel `factures_achat (etablissement_id, date_facture) WHERE piece_manquante AND statut = 'validee'`, de même sur `avoirs_fournisseur` | `piece_manquante` posé à la validation sans pièce, levé par la base dans la transaction qui accepte la pièce | La colonne existe ; **l'index manque** (M20.40) |
| Pièces sans fichier d'un mois (comptable) | « Mois par mois » | `totaux_pieces_jour.sans_fichier` | À la naissance de la pièce, à l'ajout de son fichier | Existe (`developpement.md`, l. 57) |
| Fichiers d'une pièce | N20.2 | Index `(facture_achat_id, ordre)`, `(avoir_fournisseur_id, ordre)` sur `pieces_fournisseur`, `(charge_id, ordre)` sur `pieces_de_charge`, `(fournisseur_id, created_at)` sur `pieces_jointes_fournisseurs` | — | **À ajouter** avec la colonne `ordre` (M20.47) |
| Fichier déjà déposé | N20.1 | Index `(etablissement_id, empreinte)` sur `pieces_fournisseur` ; `(societe_id, empreinte)` sur `pieces_de_charge`, toujours lu avec, dans la requête, le filtre des charges que la personne voit (établissement actif ; établissements de sa portée et charges de la société dans l'espace de la société ; établissements ouverts au comptable) | — | **À ajouter** (M20.41) |
| État de mes envois | N20.1 | Clé `(uuid)` des envois en contrôle, lus par leur seul auteur ; une relecture toutes les deux secondes au plus, des seuls envois de la fenêtre, arrêtée dès qu'ils sont acceptés ou refusés | Par la tâche de contrôle | **Tables à créer** (M20.48) |
| Fournisseurs sans compte bancaire | Filtre de N4.1 | `NOT EXISTS` sur l'index unique partiel `rib_fournisseurs_un_en_cours (fournisseur_id) WHERE statut = 'en_cours'`, 50 fiches par page ; aucune tuile ni aucun total | — | L'index est sur la branche ; sa condition change (M20.46) |
| Comptes en attente de confirmation | « À faire » de l'espace de la société (N20.4) | Index partiel `rib_fournisseurs (societe_id) WHERE statut = 'a_confirmer'` | — | **À ajouter** (M20.46) |
| Factures reçues dont le compte diffère | N20.4 | Index partiel sur les factures reçues `(societe_id, etablissement_id) WHERE compte_paiement_different AND compte_verifie_le IS NULL` | À la réception de la facture, par la tâche qui la lit | **Colonnes et index à ajouter** à la table des factures reçues de la partie 9 (M20.42) |
| IBAN déjà celui d'un autre fournisseur ; « Comparer un IBAN » | N20.3 | Index `(societe_id, iban_empreinte)` de `rib_fournisseurs` | À l'enregistrement d'un compte | **À ajouter** (M20.46) |

- **M20.40 · L'index des achats sans pièce** : la colonne `piece_manquante` existe sur `factures_achat` et `avoirs_fournisseur`, sans index ; l'« À faire » est « calculé à chaque affichage » (`tableau-de-bord.md`, l. 16).
- **M20.41 · L'index des empreintes** pour le contrôle du doublon, limité à l'établissement ou à la société.
- **M20.42 · Le compte de paiement d'une facture reçue** : la tâche qui reçoit une facture électronique lit son BT-84, le compare dans la société à l'empreinte du compte en cours de son fournisseur, et pose `compte_paiement_different` avec `compte_paiement_fin`, les quatre derniers caractères du compte reçu, que N20.4 affiche, sans recopier l'IBAN hors de la facture, qui se garde entière comme tout fichier reçu ; une facture sans BT-84 ou d'un fournisseur sans compte ne pose rien.
- **M20.43 · Un dépôt de plusieurs fichiers lourds sans bloquer l'écran.**
  1. Le navigateur vérifie la taille et le nombre avant l'envoi, sans appeler le serveur (`emails-audit-fichiers.md`, l. 85).
  2. Chaque fichier part seul, deux à la fois au plus, avec sa barre d'avancement ; un fichier de 10 Mo part en morceaux de 2 Mo, chacun repris s'il échoue, sans recommencer le fichier.
  3. Le serveur range le fichier reçu dans une zone de contrôle, hors de toute pièce, écrit une ligne « en contrôle » avec son jeton, et répond aussitôt.
  4. Une tâche en file d'attente lit le type dans le contenu, passe l'antivirus, convertit un HEIC, contrôle un PDF, calcule l'empreinte ; elle n'écrit la ligne de la pièce, et ne déplace le fichier vers son espace définitif, qu'après tous ces contrôles, dans une transaction qui relit le document dans son établissement ; un refus efface le fichier de la zone de contrôle (D5).
  5. L'écran relit l'état de ses seuls envois (table ci-dessus) ; la personne peut continuer sa saisie ; « Valider » attend que plus aucun fichier ne soit en contrôle.
  6. Antivirus injoignable : la tâche réessaie pendant deux minutes, puis refuse avec le message de la règle (l. 86 et 87) ; rien n'est gardé.

### 3.6 Le lot du code

- **M20.44 · L79 (`cahier/5`, l. 2395 à 2409) dit des tables « que `cahier/2` ne décrit pas encore » et porte la marque « Attend le choix de l'éditeur : bibliothèque de conversion du format HEIC (S60) ».** Les cinq tables sont décrites sur la branche `claude/sauvegarde-modules-etapes`, pas dans le cahier courant ; le HEIC est tranché par la règle (`emails-audit-fichiers.md`, l. 79). → C20.8.
- **M20.45 · Les tables du plan à reprendre, corrigées.**
  - `contacts_fournisseurs` et `contacts_clients` : ni l'une ni l'autre selon Q20.3 a (C20.2) ; la colonne `fournisseurs.contact_nom` (varchar(100), nulle) et `fournisseurs.contact_fonction` (varchar(100), nulle) la remplacent, avec `contact_efface_le` pour l'effacement de D3 ;
  - `pieces_jointes` : ni fiches de clients ni de produits, ni devis, ni factures, ni avoirs de vente selon Q20.1 a (C20.7) ; les documents joints d'un achat ou d'un avoir fournisseur vont dans `pieces_fournisseur`, avec une colonne `role` (`piece`, `document_joint`) et un `libelle` ;
  - `pieces_jointes_fournisseurs` (société), gardée, pour les documents de la fiche dans l'espace de la société, avec `role` (`releve_identite_bancaire`, `document`) ;
  - les deux déclencheurs `pieces_jointes_fournisseurs_jamais_ecrites_par_un_comptable` et `rib_fournisseurs_jamais_ecrits_par_un_comptable` gardés (celui de `contacts_fournisseurs` tombe avec sa table, le contact suivant la garde de la fiche `fournisseurs`, qu'aucun comptable n'écrit) ; `pieces_jointes_auteur_de_l_etablissement` devient `pieces_fournisseur_auteur_de_l_etablissement`, pour les documents joints comme pour la pièce ; le contrôle de la nuit de chaque table repris.
- **M20.46 · `rib_fournisseurs`, corrigée** (C20.3, C20.4, Q20.4, D4) : `iban_chiffre` (text, chiffré par la clé de l'application) à la place de `iban` ; `iban_fin` (char(4)) ; `iban_pays` (char(2), contrôlé dans la liste des pays qui utilisent l'IBAN, tenue datée comme les autres listes) ; `iban_empreinte` (char(64), HMAC-SHA256 par une clé dérivée de la clé de l'application et de l'uuid de la société) ; `titulaire` ; `bic` (nul, contrôle de forme gardé) ; `statut` (`a_confirmer`, `en_cours`, `remplace`, `refuse`) ; `confirme_par`, `confirme_le`, `confirme_par_appel` (booléen, la case de Q20.4 a), `refuse_par`, `refuse_le`, `motif_refus` ; `remplacee_le`, `remplacee_par` gardées ; `iban_efface_le` (D4) ; unicités `rib_fournisseurs_un_en_cours (fournisseur_id) WHERE statut = 'en_cours'` et `rib_fournisseurs_un_a_confirmer (fournisseur_id) WHERE statut = 'a_confirmer'` ; le déclencheur `rib_fournisseurs_cle_iban_juste` ne peut plus lire la clé dans un IBAN chiffré : la base contrôle la forme de `iban_fin`, `iban_pays` et `iban_empreinte`, et seule la passe du statut `a_confirmer` à `en_cours` ou `refuse`, puis à `remplace` (C20.4).
- **M20.47 · `pieces_fournisseur` et `pieces_de_charge`, complétées** (D2, C20.1) :
  - `ordre` (smallint), `envoi` (uuid, les fichiers d'un même envoi), `role` et `libelle` (`pieces_fournisseur`), `copie_de_travail` et `facture_papier` comme `pieces_deposees` (le PDF des photos marquées « Une seule pièce ») ;
  - `chemin_original` et `chemin_affichage` séparés (copie nettoyée d'une photo, JPEG d'un HEIC), deux empreintes pour un HEIC ;
  - `recu_le` (timestamptz, non nul) à la place de `created_at` nul ; `ajoutee_par` nul pour un achat reçu par l'API ou la plateforme ;
  - `retiree_le`, `retiree_par`, `remplacee_par_id` (le fichier qui le remplace), posés une fois, à la place des déclencheurs `pieces_fournisseur_effacees_d_un_brouillon_seulement` et `pieces_de_charge_effacees_avant_la_validation` (C20.1) ;
  - `pieces_de_charge` : l'unicité `(charge_id)` devient `(charge_id, empreinte)` ; une charge validée garde ses fichiers, la base refusant tout retrait après la validation (`charges-et-tva.md`, l. 44) ;
  - la note « S26 à revoir » se ferme : S26 est tranché et écrit (`achats-et-stock.md`, l. 29).
- **M20.48 · Les envois en contrôle** : deux tables nouvelles, `fichiers_en_controle` (établissement, `BelongsToEtablissement`) et `fichiers_en_controle_societe` (société, `BelongsToSociete`) : uuid, auteur (dans `fichiers_en_controle_societe`, un compte de la société, d'un cabinet lié ou l'expert-comptable déclaré, avec son lien ou sa déclaration, relus à l'acceptation et à chaque lecture), document visé par son uuid relu à l'acceptation, nom réécrit, taille, état (`en_controle`, `accepte`, `refuse`), raison du refus, jeton de la demande, instants ; une ligne refusée ou acceptée s'efface après 30 jours, comme les jetons des demandes répétées (`caisse-et-clotures.md`, l. 115), le refus restant au journal d'audit ; `php artisan app:verifier-isolation` les couvre.
- **M20.49 · Les gestes et leurs gardes** :
  - `piece_fournisseur.deposer`, `.retirer` (brouillon), `.ajouter_copie` (après la validation), `.telecharger`, `.telecharger_original` (propriétaire) ; de même pour la charge et pour `document_joint` (Q20.1 a) ;
  - `fournisseur.contact.modifier` (Q20.3 a ; « Fournisseurs : modifier » dans l'établissement, « Gérer les fournisseurs de la société » dans l'espace de la société) ;
  - `fournisseur.compte.enregistrer`, `.confirmer`, `.refuser`, `.afficher`, `.comparer` (propriétaire et administrateur coché « Gérer les fournisseurs de la société », Q20.4, Q20.5) ;
  - `fournisseur.document.deposer`, `.retirer` (mêmes comptes) ;
  - chacun avec son jeton de demande répétée (`paiements-et-avoirs.md`, « Demandes répétées », l. 88 à 101 ; LR20.12) et son entrée au journal d'audit ; jamais un compte d'un cabinet ni l'expert-comptable déclaré.
- **M20.50 · Les services simulés** : `Services.antivirus.examiner`, `Services.fichiers.convertirHeic` (plan) ; un fichier de test EICAR, un PDF avec JavaScript, un PDF signé, un HEIC, un fichier nommé `.heic` qui n'en est pas un.
- **M20.51 · Les données fictives** (`fictif/m20.js`) : pour chaque établissement de la démonstration qui a « Revente d'articles », un achat avec une pièce de trois photos rangées en un PDF, un achat « Facture à recevoir » avec son bon de livraison joint, un achat sans pièce, une pièce bloquée ; pour chaque fournisseur, un contact et un compte, dont un compte remplacé et un compte en attente de confirmation, IBAN fictifs à la clé juste, vérifiés à leur entrée dans la maquette, qui n'appartiennent à aucun vrai compte (`demonstration.md`, l. 32 et 33).
- **M20.52 · Les tests**, en plus de ceux du plan :
  - permis et refusés pour chaque rôle (propriétaire, administrateur de tous les établissements, administrateur d'une sélection avec et sans « Gérer les fournisseurs de la société », responsable, vendeur, observateur, cabinet lié et ses sept rôles, expert-comptable déclaré) sur chaque geste de M20.49 ;
  - isolation : un fichier, un envoi en contrôle, un compte ou un document d'un autre établissement ou d'une autre société jamais lu ni écrit, même par son uuid, avec la même réponse qu'un uuid inconnu ;
  - limites : 10 Mo exactement accepté, 10 Mo et un octet refusé ; dix fichiers acceptés, onze refusés ; un IBAN de 15 et de 34 caractères ; une clé juste, une clé fausse ;
  - conservation : un fichier retiré d'un brouillon reste lisible par le propriétaire ; un fichier refusé ne reste pas ; le nom du contact s'efface trois ans après l'archivage, pas un jour avant ;
  - concurrence (groupe `concurrence`) : deux onglets qui enregistrent un nouveau compte pour le même fournisseur, un seul « à confirmer » ; deux confirmations simultanées ; un dépôt accepté pendant la validation de l'achat ; deux dépôts du même fichier sur le même achat ;
  - navigateur : chaque geste de N20.1 à N20.6, le refus de taille sans appel au serveur, la relecture des seuls envois en cours, l'ouverture d'un bloc déjà chargé sans appel, « Copier l'IBAN » sans appel.

## 4. Décisions de droit

Cinq décisions, là où aucune règle ne tranche, puis les compléments d'entrées existantes. Chaque texte est prêt à copier dans `cahier/4` ; les numéros définitifs sont ceux que le coordinateur leur donne. Les textes sont lus le 13/12/2026 (section 8). Une décision qui dépend d'une question de la section 5 le dit : elle vaut pour l'option a et se relit si l'éditeur en choisit une autre.

### Texte de D1

```markdown
## D1 · Les documents joints à un achat : pièces de la piste d'audit, gardés dix ans avec lui

**Question.** Un bon de commande, un bon de livraison, un procès-verbal de réception ou un échange avec le fournisseur, joints à une facture d'achat ou à un avoir fournisseur à côté de sa pièce, se gardent-ils comme elle, et peuvent-ils se retirer ?

**Décision de Claude.**
- Un document joint à un achat ou à un avoir fournisseur (Q20.1 a) est un fichier reçu (`emails-audit-fichiers.md`, « Fichiers reçus ») : contrôlé avant d'être enregistré, gardé octet pour octet avec son empreinte SHA-256 et l'instant de sa réception, pendant dix ans.
- Il ne remplace jamais la pièce du fournisseur : l'achat sans pièce reste « pièce du fournisseur manquante » même avec un bon de livraison joint.
- Dans un brouillon, un document joint se retire, gardé et marqué « Retiré » ; après la validation, il ne se retire plus, et un document ajouté ensuite s'ajoute sans rien remplacer.
- Il se lit, se télécharge et entre dans le téléchargement des documents par période avec l'achat qu'il accompagne, pour les mêmes personnes (Q20.8 a pour le comptable).
- Le numéro du bon de commande de l'acheteur, quand il existe, se saisit sur l'achat (« N° de votre bon de commande »), puisque la facture le mentionne.

**Pourquoi**
- La piste d'audit fiable relie la facture à la livraison de biens ou à la prestation de services qui la fonde ; ses documents se conservent dans les mêmes délais que les factures.
- Un document de la piste d'audit numérisé, par exemple un bon de commande annoté, se garde selon les mêmes exigences que la facture numérisée.
- Les pièces justificatives se conservent dix ans.
- Pendant toute la durée de conservation, le contenu d'origine ne se modifie pas.
- La facture mentionne le numéro du bon de commande quand l'acheteur l'a établi.

**Ce que PILIQI fait**
1. Bloc « Documents joints » sous la pièce, dans la saisie et la fiche d'un achat et d'un avoir fournisseur : « Ajouter un document » (fenêtre de dépôt commune), libellé choisi dans une liste (« Bon de commande », « Bon de livraison », « Procès-verbal de réception », « Échange avec le fournisseur », « Autre »), dix fichiers au plus par envoi.
2. Champ « N° de votre bon de commande » (texte, 35 caractères au plus) sur l'achat.
3. Retrait dans un brouillon gardé et marqué ; aucun retrait après la validation, la base le refusant.
4. Règles : `achats-et-stock.md` (« Achats »), `emails-audit-fichiers.md` (« Fichiers reçus », « Téléchargement des documents par période »), `isolation-cabinets.md` (lecture par le comptable).

**Ce sur quoi repose la décision (à confirmer)**
- CGI, art. 289, VII, 1° (piste d'audit fiable) : lu le 13/12/2026 (édition codes.droit.org du 21/11/2026).
- LPF, art. L. 102 B, I bis : lu le 13/12/2026 (édition du 27/11/2026).
- BOI-CF-COM-10-10-30-20250903, § 280 et 300 : lus le 13/12/2026.
- Code de commerce, art. L. 123-22 et L. 441-9 : lus le 13/12/2026 (édition du 01/12/2026).

**Questions au professionnel**
- Le bon de livraison joint doit-il porter la signature de qui a reçu la marchandise pour servir à la piste d'audit, et PILIQI doit-il le demander ?
- Faut-il garder un bon de commande émis par la société elle-même, ou seulement ceux reçus ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 20), sous Q20.1 a. Règles à compléter. Maquette : E20.1, E20.2, E20.3, N20.2. Réponse d'un professionnel : en attente.
```

### Texte de D2

```markdown
## D2 · Une pièce en plusieurs fichiers, la facture signée reçue en PDF, la numérisation décrite

**Question.** Comment une facture de plusieurs pages, photographiée page par page, ou accompagnée de son PDF signé, devient-elle une seule pièce d'un achat, d'un avoir fournisseur ou d'une charge ? Que dit PILIQI de la numérisation qu'il fait ?

**Décision de Claude.**
- La pièce du fournisseur d'un achat, d'un avoir fournisseur ou d'une charge compte jusqu'à dix fichiers, dans leur ordre, comme un envoi des échanges (`emails-audit-fichiers.md`, l. 85) : 10 Mo au plus par fichier (Q20.2 a), case « Une seule pièce » cochée d'office quand l'envoi n'a que des photos, case « C'est une facture papier » ; le PDF fait des photos s'ajoute à elles, jamais à leur place.
- Un fichier s'ajoute à une pièce déjà jointe ; dans un brouillon, il se retire ou se remplace, gardé et marqué ; après la validation, rien ne se retire : à un achat ou à un avoir fournisseur, une page oubliée ou une copie lisible s'ajoute (« Ajouter une page », « Ajouter une copie lisible »), le document restant validé, sans rien recalculer ; une charge validée, dont ni la pièce ni rien d'autre ne change (`charges-et-tva.md`, l. 44), se corrige par « Corriger », qui crée une charge nouvelle avec sa pièce lisible.
- Un PDF signé ou cacheté se garde tel quel, octet pour octet, avec sa signature ; la signature n'est jamais un motif de refus et PILIQI ne la vérifie pas ; seuls les contenus de la liste de la règle (JavaScript, lancement, action automatique, formulaire qui s'envoie, multimédia, fichier joint autre que le XML d'une Factur-X, PDF illisible) le font refuser, avec le message qui dit comment obtenir une copie propre.
- Le format d'origine se garde : une copie d'affichage (copie nettoyée d'une photo, JPEG d'un HEIC) s'ajoute à l'original, jamais à sa place.
- Le message de taille ne conseille plus de réduire le PDF : « Ce fichier pèse 14,2 Mo : 10 Mo au plus. Déposez-le en plusieurs fichiers, par exemple une page par fichier. »
- Une page de l'aide, liée depuis le rappel de la case « C'est une facture papier », décrit ce que PILIQI fait de la copie numérisée (PDF sans traitement de l'image, compression sans perte seulement si nécessaire, empreinte, horodatage, original gardé, stockage en France) et ce qui reste à la société : organiser sa numérisation, contrôler que chaque copie est complète et lisible avant de jeter le papier, et garder la trace de ces contrôles.

**Pourquoi**
- La copie numérisée d'une facture papier est conforme à l'original en image et en contenu, sans traitement de l'image, avec une compression sans perte seulement ; elle se conserve en PDF avec une empreinte, un cachet ou une signature, et un horodatage.
- La numérisation suit une organisation documentée, faisant l'objet de contrôles internes, propre à l'entreprise, qui en reste responsable même quand un tiers numérise.
- La facture électronique signée ou cachetée se conserve avec sa signature ou son cachet et leur certificat, dans sa forme et son contenu d'origine ; une conversion pour la gestion est permise si l'original est gardé à côté.
- Sans copie conforme, la facture papier reste la pièce : la société doit alors la garder.

**Ce que PILIQI fait**
1. Fenêtre de dépôt commune (N20.1) pour la pièce, les documents joints et les documents d'une fiche de fournisseur : plusieurs fichiers, ordre réglable, contrôle en arrière-plan.
2. Bloc de la pièce (N20.2) : fichiers dans leur ordre, l'original et sa copie d'affichage, l'empreinte, « Télécharger », « Télécharger l'original » (propriétaire), « Ajouter une page », « Ajouter une copie lisible », historique.
3. Message de taille réécrit partout où il paraît (échanges compris).
4. Page d'aide « Numériser vos factures papier » ; la page publique de la conservation la reprend (PC20.2).
5. Règles : `achats-et-stock.md` (« Achats »), `charges-et-tva.md` (pièce d'une charge), `emails-audit-fichiers.md` (« Fichiers reçus »).

**Ce sur quoi repose la décision (à confirmer)**
- LPF, art. A. 102 B-2 (arrêté du 22/03/2017), I à III : lu le 13/12/2026 (édition du 27/11/2026).
- BOI-CF-COM-10-10-30-20250903, § 110, 120, 130, 180, 210 à 240 : lus le 13/12/2026.
- CGI, ann. III, art. 96 F, 96 F bis, 96 F quater : lus le 13/12/2026 (édition du 24/11/2026).
- CGI, art. 289, V et VI : lus le 13/12/2026.

**Questions au professionnel**
- La page d'aide suffit-elle à la société comme base de son « organisation documentée », ou faut-il lui proposer un modèle de procédure à signer ?
- Un horodatage interne de PILIQI (instant UTC enregistré par le serveur, avec l'empreinte) répond-il à l'« horodatage » du III de l'arrêté, ou faut-il un horodatage qualifié d'un prestataire ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 20). Règles à compléter. Maquette : N20.1, N20.2, E20.1, E20.2, E20.3, E20.6. Réponse d'un professionnel : en attente.
```

### Texte de D3

```markdown
## D3 · Le contact d'un fournisseur : ce qui se garde, l'information, l'effacement

**Question.** Le nom d'une personne chez un fournisseur est une donnée personnelle. Sur quelle base PILIQI le traite-t-il pour la société, que garde-t-il, combien de temps ?

**Décision de Claude.**
- La fiche d'un fournisseur porte, selon Q20.3 a, un contact : son nom (100 caractères au plus) et sa fonction (100 au plus), facultatifs, à côté du téléphone et de l'e-mail de la fiche ; aucune autre donnée de la personne (ni date de naissance, ni adresse privée, ni note libre sur elle).
- La société traite ce contact pour gérer ses achats auprès du fournisseur, sur la base de son intérêt légitime ; PILIQI n'envoie jamais rien à un fournisseur, ni à son contact, de sa propre initiative.
- L'aide de la fiche donne à la société une phrase d'information qu'elle peut reprendre dans sa première commande : « [Société] garde votre nom et votre fonction pour gérer ses achats auprès de [fournisseur], pendant la relation et trois ans après. Vous pouvez demander à les voir, à les corriger ou à les faire effacer en écrivant à [adresse de la société]. »
- Le nom et la fonction du contact s'effacent trois ans après l'archivage de la fiche, sauf restauration avant ; leur changement s'inscrit au journal d'audit sans leur valeur (« Contact modifié »).
- Les liens « Appeler » (`tel:`) et « Écrire » (`mailto:`) ouvrent l'application de la personne sans appeler le serveur.

**Pourquoi**
- Un traitement est licite quand il est nécessaire à l'intérêt légitime du responsable, sans que prévalent les intérêts de la personne ; les données sont adéquates, pertinentes, limitées au nécessaire, et gardées le temps nécessaire.
- La personne dont les données ne viennent pas d'elle est informée au plus tard à la première communication, sauf si elle dispose déjà de l'information ; elle peut s'opposer à la prospection.
- Le référentiel de la CNIL sur la gestion des activités commerciales ne vise que les clients et les prospects ; il garde les données d'un prospect trois ans après le dernier contact. Faute de texte propre aux fournisseurs, PILIQI reprend ce délai après la fin de la relation, qu'il mesure à l'archivage de la fiche.
- Les fiches ne se suppriment jamais : seules les données de la personne s'effacent.

**Ce que PILIQI fait**
1. Fiche du fournisseur, dans l'établissement (072, E4.8) et dans l'espace de la société (N4.2) : « Contact » et « Fonction » ; liens « Appeler », « Écrire ».
2. Tâche de nuit, filtrée par société : efface le nom et la fonction du contact des fiches archivées depuis trois ans, pose `contact_efface_le`.
3. Règles : `catalogue.md` (« Fournisseurs »), `caisse-et-clotures.md` (« Conservation et effacements »), `emails-audit-fichiers.md` (journal d'audit).

**Ce sur quoi repose la décision (à confirmer)**
- RGPD, art. 5, 1, c et e ; art. 6, 1, f ; art. 14, 3, b et 5, a ; art. 21, 2 : lus le 13/12/2026 (EUR-Lex, version consolidée).
- CNIL, référentiel relatif aux traitements de données à caractère personnel mis en œuvre aux fins de gestion des activités commerciales : lu le 13/12/2026.
- CNIL, guide « Les durées de conservation » (juillet 2020) : lu le 13/12/2026 ; rien de propre aux fournisseurs.

**Questions au professionnel**
- Trois ans après l'archivage conviennent-ils pour un contact de fournisseur, ou faut-il cinq ans, la durée de la prescription des obligations entre commerçants (C. com., L. 110-4) ?
- La phrase d'information suffit-elle, ou la société doit-elle l'envoyer elle-même au contact ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 20), sous Q20.3 a. Règles à compléter. Maquette : E20.4, E20.5. Réponse d'un professionnel : en attente.
```

### Texte de D4

```markdown
## D4 · Le compte bancaire d'un fournisseur : ce que PILIQI contrôle, garde et dit

**Question.** Comment PILIQI garde-t-il le compte bancaire d'un fournisseur, pour que la société le paie sur le bon compte depuis sa banque, sans jamais faire lui-même d'opération de banque ?

**Décision de Claude.**
- Un compte est un IBAN (15 à 34 caractères, lettres et chiffres, d'un pays qui l'utilise), sa clé contrôlée (reste de la division par 97 égal à 1) ; le BIC est facultatif, sa forme contrôlée ; le titulaire s'écrit tel qu'il figure sur le RIB, 150 caractères au plus.
- L'IBAN se garde chiffré, avec ses quatre derniers caractères, son pays et une empreinte calculée avec une clé propre à la société ; il ne paraît jamais en entier dans une liste, un export, un e-mail, un journal ni un message ; « Afficher l'IBAN » selon Q20.5 a.
- Un même IBAN déjà enregistré pour un autre fournisseur de la société avertit sans refuser : « Ce compte est déjà celui du fournisseur [nom]. Vérifiez avant d'enregistrer. »
- La fiche dit : « PILIQI ne vérifie pas ce compte et ne fait aucun virement : votre banque vérifiera, à chaque virement, que le nom du titulaire correspond à l'IBAN. Écrivez le titulaire exactement comme sur le RIB. »
- « Comparer un IBAN » : la personne colle l'IBAN d'une facture ; PILIQI répond seulement « C'est le compte enregistré » ou « Ce n'est pas le compte enregistré ».
- Une facture électronique reçue qui porte un compte de paiement (BT-84) différent du compte en cours de son fournisseur entre dans la carte « Comptes bancaires à vérifier » ; la comparaison n'enregistre que le constat de la différence et les quatre derniers caractères de ce compte, la facture elle-même se gardant entière, comme tout fichier reçu.
- Un changement de compte suit Q20.4 ; l'ancien compte reste dans l'historique, marqué « Remplacé le … » ; l'IBAN chiffré d'un compte remplacé ou refusé s'efface dix ans après, la ligne gardant ses quatre derniers caractères, son titulaire et ses dates.

**Pourquoi**
- L'IBAN n'est pas une mention obligatoire de la facture : PILIQI n'a rien à exiger de la pièce.
- Une facture électronique payable par virement porte l'identifiant du compte de paiement du vendeur.
- Depuis le 09/10/2025, la banque du payeur vérifie, avant chaque virement, la concordance du nom du bénéficiaire et de son IBAN, gratuitement ; elle répond concordance, concordance partielle avec le nom enregistré, ou absence de concordance ; une personne morale peut y renoncer pour les virements groupés envoyés par fichier.
- La fraude au faux RIB passe par un message qui annonce un changement de coordonnées : la parade est de confirmer par un appel au numéro habituel.
- Aucune donnée bancaire sensible n'entre dans les journaux.
- Le RIB reçu en fichier se garde dix ans comme tout fichier reçu ; l'historique des comptes se garde autant, au-delà de la prescription de cinq ans des obligations entre commerçants.

**Ce que PILIQI fait**
1. Bloc « Compte bancaire » de la fiche dans l'espace de la société (N20.3), avec ses fenêtres et son historique.
2. Carte « Comptes bancaires à vérifier » (N20.4).
3. Contrôle de la forme dans la base, de la clé par l'application avant le chiffrement, relecture de nuit de chaque clé par une tâche filtrée par société (C20.4).
4. Règles : `catalogue.md` (« Fournisseurs »), `developpement.md` (« Sécurité »), `facture-electronique.md` (« Import d'une facture reçue »), `caisse-et-clotures.md` (« Conservation et effacements »).

**Ce sur quoi repose la décision (à confirmer)**
- CGI, ann. II, art. 242 nonies A ; C. com., L. 441-9 et L. 110-4 : lus le 13/12/2026.
- Norme EN 16931, règle BR-61 (annexe 7 des spécifications externes de la facturation électronique) : lue le 13/12/2026.
- Règlement (UE) n° 260/2012 modifié par le règlement (UE) 2024/886, art. 5 quater : lu en résumé dans le guide du CNMP de la Banque de France (septembre 2025), lu le 13/12/2026 ; EUR-Lex n'a pas servi le texte.
- Banque de France, « Le virement SEPA », mise à jour du 15/09/2026 : lue le 13/12/2026.
- Cybermalveillance.gouv.fr, fiche réflexe « Fraude au virement (faux RIB) » : lue le 13/12/2026.
- Contrôle de la clé : norme ISO 13616, citée sans être lue (ce n'est pas une règle de droit).

**Questions au professionnel**
- Le titulaire doit-il être la raison sociale, le nom commercial, ou tel qu'écrit sur le RIB (choix de PILIQI) pour que la vérification de la banque réponde « concordance » ?
- Dix ans pour l'historique des comptes : est-ce trop pour l'IBAN d'un fournisseur entrepreneur individuel ?

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 20). Règles à compléter. Maquette : N20.3, N20.4. Réponse d'un professionnel : en attente.
```

### Texte de D5

```markdown
## D5 · Le fichier refusé et le fichier en contrôle : ce qui s'en garde

**Question.** Entre son arrivée et son acceptation, où est un fichier reçu ? Que garde PILIQI d'un fichier refusé ?

**Décision de Claude.**
- Un fichier envoyé reste dans une zone de contrôle, hors de toute pièce, jusqu'à la fin de ses contrôles ; il n'est lisible par personne, ni téléchargeable.
- Accepté, il devient la pièce ou le document visé, dans la transaction qui relit ce document dans son établissement ou sa société.
- Refusé, il s'efface aussitôt de la zone de contrôle ; le journal d'audit garde son nom réécrit, sa taille, son empreinte, la raison du refus, l'auteur et l'instant, jamais le fichier.
- Un envoi resté sans réponse de l'antivirus deux minutes est refusé (« Le contrôle des fichiers est indisponible : réessayez dans quelques minutes. ») et s'efface de même.

**Pourquoi**
- Toute pièce reçue est contrôlée avant d'être enregistrée ; chaque refus s'inscrit au journal d'audit.
- Un fichier dangereux gardé serait un risque pour tous ceux qui pourraient l'ouvrir plus tard ; un fichier refusé n'est la pièce de rien : la conservation de dix ans ne le vise pas.

**Ce que PILIQI fait**
1. Tables des envois en contrôle (`fichiers_en_controle`, `fichiers_en_controle_societe`), leurs lignes effacées après 30 jours.
2. Effacement du fichier refusé dans la même tâche que le refus ; vérification de nuit qu'aucun fichier de la zone n'a plus d'une heure.
3. Règles : `emails-audit-fichiers.md` (« Fichiers reçus »), `caisse-et-clotures.md` (« Conservation et effacements »).

**Ce sur quoi repose la décision (à confirmer)**
- Règles existantes de PILIQI (`emails-audit-fichiers.md`, l. 73, 87 et 90) ; `developpement.md`, « Sécurité ».

**Questions au professionnel**
- Aucune.

**État.** Décision prise le 13/12/2026 (étude de complétude de la partie 20). Règles à compléter. Maquette : N20.1. Réponse d'un professionnel : sans objet.
```

### Compléments d'entrées existantes de `cahier/4`

Complément de cahier/4 · S26 (à ajouter à l'entrée existante)

- **Ce sur quoi repose la décision, à compléter par :** « BOI-CF-COM-10-10-30-20250903, lu en entier le 13/12/2026 : § 110 à 130 (numérisation, copie conforme, PDF avec empreinte et horodatage), § 180 (format d'origine gardé, conversion de gestion permise à côté), § 210 à 240 (signature ou cachet gardés), § 260 (un archivage commun à plusieurs sociétés n'est pas conforme), § 300 (contenu d'origine non modifié), § 360 à 460 (stockage en France ou dans l'Union, accès en ligne). LPF, A. 102 B-2, lu le 13/12/2026 (édition du 27/11/2026). »
- **Ce que PILIQI fait, nouveau point :** « Une pièce compte jusqu'à dix fichiers dans leur ordre ; rien ne se retire d'une pièce validée ; une copie lisible s'ajoute à celle d'un achat ou d'un avoir fournisseur, une charge validée se corrigeant par « Corriger » ; un fichier retiré ou remplacé d'un brouillon reste gardé ; les fichiers de chaque société se rangent dans un espace qui lui est propre (D1, D2 de l'étude de la partie 20). »
- **État, à compléter par :** « Complétée le 13/12/2026 (étude de complétude de la partie 20). »

Complément de cahier/4 · R222 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, point 1, à remplacer par :** « Le navigateur refuse, avant l'envoi et sans appeler le serveur, un fichier de plus de 10 Mo (« Ce fichier pèse 14,2 Mo : 10 Mo au plus. Déposez-le en plusieurs fichiers, par exemple une page par fichier. ») et un onzième fichier (« Dix fichiers au plus par envoi. ») ; le serveur vérifie de nouveau et refuse de même, chaque refus au journal d'audit. La même limite vaut pour la pièce d'un achat, d'un avoir fournisseur et d'une charge, et pour les documents joints (D2 de l'étude de la partie 20). »
- **Pourquoi, nouveau point :** « Conseiller de « réduire le PDF » pousserait à recompresser une facture numérisée, alors que l'arrêté du 22/03/2017 n'admet qu'une compression sans perte et interdit tout traitement de l'image. »

Complément de cahier/4 · R102 (à ajouter à l'entrée existante)

- **Ce sur quoi repose la décision, à compléter par :** « LPF, L. 102 B, dans l'édition de codes.droit.org du 27/11/2026, lue le 13/12/2026 : dit toujours « six ans » ; la loi n° 2026-534 n'y est pas reportée à cette date. À relire après le 01/01/2027. »

Complément de cahier/4 · R47 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « Une facture reçue rattachée à une fiche dont le compte bancaire est enregistré compare son compte de paiement (BT-84) à ce compte, par son empreinte ; s'ils diffèrent, la facture entre dans la carte « Comptes bancaires à vérifier » de l'espace de la société (D4 de l'étude de la partie 20). »

Complément de cahier/4 · R120 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « Le bon de livraison d'un achat « Facture à recevoir » se joint à l'achat comme document joint ; il ne remplace jamais la pièce du fournisseur, qui reste « manquante » jusqu'à la facture (D1 de l'étude de la partie 20). »

### Lignes du tableau récapitulatif

| Repère | Sujet | Décision | Règles | État |
|---|---|---|---|---|
| D1 | Documents joints à un achat | Fichiers reçus gardés dix ans avec l'achat ; jamais retirés après la validation ; jamais à la place de la pièce ; n° du bon de commande | `achats-et-stock.md`, `emails-audit-fichiers.md`, `isolation-cabinets.md` | Décision prise le 13/12/2026 (partie 20) ; réponse en attente |
| D2 | Pièce en plusieurs fichiers, PDF signé, numérisation | Dix fichiers dans leur ordre ; copie lisible ajoutée ; signature gardée, jamais refusée ; format d'origine gardé ; page d'aide de la numérisation ; message de taille réécrit | `achats-et-stock.md`, `charges-et-tva.md`, `emails-audit-fichiers.md` | Idem |
| D3 | Contact d'un fournisseur | Nom et fonction ; intérêt légitime ; phrase d'information ; effacés trois ans après l'archivage | `catalogue.md`, `caisse-et-clotures.md` | Idem |
| D4 | Compte bancaire d'un fournisseur | IBAN contrôlé, chiffré, quatre derniers caractères ; titulaire du RIB ; « PILIQI ne vérifie pas ce compte » ; « Comparer un IBAN » ; BT-84 comparé ; historique dix ans | `catalogue.md`, `developpement.md`, `facture-electronique.md`, `caisse-et-clotures.md` | Idem |
| D5 | Fichier en contrôle, fichier refusé | Zone de contrôle ; refusé effacé aussitôt, trace au journal d'audit | `emails-audit-fichiers.md`, `caisse-et-clotures.md` | Décision prise le 13/12/2026 (partie 20) ; sans objet |

## 5. Questions à l'éditeur

Chaque question porte une option a, recommandée, la plus sûre pour la société et pour ses fournisseurs, que le code applique si l'éditeur ne répond pas. Aucune option a ne contredit une décision écrite de l'éditeur ; une option qui en contredirait une le dit, et la question resterait alors ouverte si elle était choisie.

### Q20.1 · Où joindre des documents à côté d'une pièce ?

**Le contexte.**
- Le plan veut des « pièces jointes » sur les fiches de clients et de produits, les devis, les factures, les avoirs, les factures d'achat et les avoirs fournisseur, et sur la fiche d'un fournisseur (`pieces_jointes`, `pieces_jointes_fournisseurs`).
- La fiche d'un client garde une liste fermée de données (`catalogue.md`, l. 26) ; un devis a déjà son « Document signé » (`devis.md`, l. 53), un chantier son attestation, son procès-verbal et sa lettre d'opposition (`hebergement-chantiers-location.md`, l. 89 à 98), le livre de police ses pièces ; une facture et un avoir émis ne changent jamais.
- Un achat n'a que sa pièce ; le bon de livraison d'un achat « Facture à recevoir » n'a nulle part où aller (M20.13) ; les documents de la piste d'audit se gardent comme les factures (D1).
- Une fiche de fournisseur n'a ni RIB ni document.

**Les options.**
- **a. Recommandée : seulement aux achats et aux avoirs fournisseur, et à la fiche d'un fournisseur dans l'espace de la société.** Bloc « Documents joints » d'un achat ou d'un avoir fournisseur (D1), dans son établissement ; bloc « Documents » de la fiche d'un fournisseur (RIB reçu, attestation, conditions générales, catalogue), dans l'espace de la société seulement, pour le propriétaire et l'administrateur coché « Gérer les fournisseurs de la société ».
  - Conséquences : `pieces_jointes` ne se crée pas (C20.7) ; `pieces_fournisseur` reçoit un `role` ; `pieces_jointes_fournisseurs` se garde ; aucune donnée nouvelle sur un client, un produit, une facture ni un avoir émis ; LR20.2, LR20.1.
- **b. La liste du plan.** Pièces jointes sur toutes ces fiches et tous ces documents.
  - Conséquences : contraire à la liste fermée de la fiche d'un client (`catalogue.md`, l. 26) et à la liste fermée des effacements (le plan efface une pièce d'une fiche de client, `caisse-et-clotures.md`, l. 112 à 128) ; un fichier joint à une facture émise ferait douter de ce qui a été envoyé au client. Si elle était choisie, la question resterait ouverte jusqu'à ce que l'éditeur change ces deux règles.
- **c. Nulle part.** La pièce seule.
  - Conséquences : le bon de livraison d'un achat « Facture à recevoir » et le RIB reçu restent hors de PILIQI ; D1 tombe.

### Q20.2 · Quelle taille et combien de fichiers pour une pièce ?

**Le contexte.**
- Les échanges ont 10 Mo par fichier et dix fichiers par envoi (`emails-audit-fichiers.md`, l. 85 ; `cahier/4` · R222) ; la vérification de la société, 10 Mo (image V7 de l'étude de la partie 2) ; le plan propose 20 Mo par fichier (QE10).
- Une photo de téléphone pèse de 2 à 5 Mo ; un PDF de facture, quelques centaines de Ko ; un PDF de plusieurs dizaines de pages scannées en couleur peut dépasser 10 Mo.

**Les options.**
- **a. Recommandée : 10 Mo par fichier, dix fichiers par envoi, partout.** La même limite que les échanges ; un PDF plus lourd se dépose en plusieurs fichiers (D2).
  - Conséquences : un seul message ; LR20.3.
- **b. 20 Mo par fichier (QE10 du plan).**
  - Conséquences : deux limites, selon l'écran ; contraire à la décision de Claude du 13/12/2026 écrite pour les échanges, qui se réécrirait ; double du temps d'antivirus et d'envoi sur une connexion lente.

### Q20.3 · Les contacts d'un fournisseur : un nom, une liste, ou rien ?

**Le contexte.**
- La fiche d'un client a « un seul nom de contact, sans liste » (`catalogue.md`, l. 24) ; le plan veut une liste de contacts pour les clients et les fournisseurs, un « principal » chacun (S123).
- La fiche d'un fournisseur a déjà un téléphone et un e-mail (072) ; le contact est une donnée personnelle (D3).

**Les options.**
- **a. Recommandée : un contact par fiche, son nom et sa fonction,** à côté du téléphone et de l'e-mail de la fiche ; effacé trois ans après l'archivage (D3).
  - Conséquences : deux colonnes et une date sur `fournisseurs` ; `contacts_fournisseurs` et `contacts_clients` ne se créent pas (C20.2) ; LR20.1.
- **b. Une liste de contacts par fournisseur** (nom, fonction, e-mail, téléphone, « principal »), comme le plan.
  - Conséquences : une table, un onglet « Contacts », des états (contact parti, contact sans e-mail) ; plus de données personnelles à garder et à effacer ; pour les clients, contraire à `catalogue.md`, l. 24, qui resterait tel quel.
- **c. Aucun contact.**
  - Conséquences : le responsable des achats garde le nom ailleurs (M20.14).

### Q20.4 · Comment se confirme un changement du compte bancaire d'un fournisseur ?

**Le contexte.**
- La fraude au faux RIB passe par un message qui annonce un nouveau compte ; la parade est un appel au numéro habituel du fournisseur (M20.8) ; PILIQI ne paie pas, mais le compte qu'il garde est celui que la société recopiera dans sa banque.
- Le plan propose la double authentification redemandée et un e-mail au propriétaire (QE7) ; le propriétaire et l'administrateur ont déjà la double authentification (`connexion-et-securite.md`, l. 32 et 33), redemandée, même sur un appareil de confiance, pour les réglages fiscaux communs et les comptes de paiement des impôts (l. 38 et 39).
- Les comptes de paiement des impôts s'enregistrent par le propriétaire seul, avec la double authentification (`declaration-de-tva.md`, l. 47).

**Les options.**
- **a. Recommandée : appel confirmé, deux personnes quand c'est un administrateur, l'ancien compte gardé jusque-là.**
  - « Enregistrer un compte » et « Changer de compte » : propriétaire ou administrateur coché « Gérer les fournisseurs de la société », code de la double authentification redemandé, case obligatoire « J'ai confirmé ce compte par un appel au fournisseur, à un numéro que je connaissais avant ce message. ».
  - Saisi par un administrateur, le compte reste « À confirmer » jusqu'à ce que le propriétaire le confirme ou le refuse (code redemandé ; plusieurs à la fois avec un seul code), l'ancien compte restant celui du fournisseur ; saisi par le propriétaire, il est en cours aussitôt.
  - Chaque enregistrement, confirmation ou refus envoie un e-mail au propriétaire (fournisseur, quatre derniers caractères, auteur, instant, jamais l'IBAN entier) et s'inscrit au journal d'audit de la société.
  - Conséquences : statut et colonnes de confirmation sur `rib_fournisseurs` (M20.46) ; groupe « À confirmer » de la carte « Comptes bancaires à vérifier » (N20.4) ; e-mail N20.6 ; LR20.1, LR20.7, LR20.8.
- **b. QE7 du plan : double authentification redemandée et e-mail au propriétaire,** le compte en cours aussitôt.
  - Conséquences : un administrateur dont la messagerie est piratée peut changer seul le compte ; l'e-mail arrive après le changement.
- **c. Rien de plus que l'autorisation.**
  - Conséquences : la fiche devient la porte d'entrée d'une fraude au faux RIB.

### Q20.5 · L'IBAN entier d'un fournisseur se lit-il à l'écran ?

**Le contexte.**
- L'IBAN entier d'un compte de paiement des impôts ne sort jamais vers un écran (`isolation-et-lectures.md`, l. 93) : seul le partenaire EDI s'en sert.
- L'IBAN d'un fournisseur, au contraire, sert à la société, qui le recopie dans sa banque pour payer ; le RIB reçu en fichier, s'il est joint, le montre déjà en entier.

**Les options.**
- **a. Recommandée : « Afficher l'IBAN », à la demande, pour le propriétaire et l'administrateur coché « Gérer les fournisseurs de la société », dans l'espace de la société seulement.** Masqué par défaut (« •••• 0189 ») ; « Afficher l'IBAN » le lit au serveur et s'inscrit au journal d'audit (« IBAN affiché », fournisseur, quatre derniers caractères) ; « Copier l'IBAN » copie, une fois affiché, sans appeler le serveur ; jamais dans une liste, un export, un e-mail ni un fichier que PILIQI produit ; le téléchargement d'un RIB reçu, qui montre l'IBAN entier, s'inscrit au journal de même.
  - Conséquences : un geste lu et journalisé (M20.49) ; IL20.1.
- **b. Jamais en entier,** comme les comptes des impôts : quatre derniers caractères et « Comparer un IBAN » seulement.
  - Conséquences : la société recopie l'IBAN du RIB ou de la facture, précisément ce que la fraude vise ; le compte gardé ne sert qu'à comparer.
- **c. Toujours en entier** sur la fiche, pour ces deux comptes.
  - Conséquences : l'IBAN reste à l'écran de qui passe ; aucune trace de qui l'a lu.

### Q20.6 · PILIQI prépare-t-il un fichier de virements ?

**Le contexte.**
- PILIQI ne fait aucune opération de banque (décision de l'éditeur du 12/12/2026) ; un fichier de virements SEPA, remis par la société à sa banque, n'en ferait aucune lui-même, mais dirait à la banque quoi payer.
- Une personne morale peut renoncer à la vérification du bénéficiaire pour les virements groupés envoyés par fichier (M20.9) ; ce que la société doit encore à chaque fournisseur n'est pas tenu par cette partie.

**Les options.**
- **a. Recommandée : aucun fichier de virements.** La fiche dit « PILIQI ne fait aucun virement » (D4) ; la société paie depuis sa banque.
  - Conséquences : rien à construire ; PC20.3, CG20.1.
- **b. Un fichier de virements (XML SEPA) pour le propriétaire,** des achats qu'il coche, aux comptes en cours.
  - Conséquences : il faut tenir le reste dû de chaque achat, le format de chaque banque, et une nouvelle vérification de chaque compte ; la société pourrait renoncer, dans sa banque, à la vérification du bénéficiaire de ces virements ; proche d'une opération de banque, ce que l'éditeur refuse : si elle était choisie, la question resterait ouverte jusqu'à ce qu'il le dise.

### Q20.7 · Société suspendue : une pièce arrivée après se joint-elle ?

**Le contexte.**
- Une société suspendue, résiliée ou révoquée est en lecture seule, hors une liste d'obligations qui survivent (`societe-et-etablissements.md`, l. 18 et 19, décision de l'éditeur du 10/12/2026) ; ses charges et sa CA3 s'arrêtent, et elle déclare sa TVA hors de PILIQI.
- Une facture d'un fournisseur peut arriver après la suspension pour un achat validé sans pièce.

**Les options.**
- **a. Recommandée : rien ne se joint, la règle telle qu'elle est.** La pièce, le contact, le compte et les documents se lisent et se téléchargent ; aucun dépôt ; l'achat sans pièce dit « La société est suspendue : aucune pièce ne se joint plus ici. Gardez la pièce reçue : elle se conserve dix ans. »
  - Conséquences : aucune règle à changer ; un message (section 6).
- **b. La pièce manquante d'un achat validé se joint encore** (dépôt seul, jamais un retrait).
  - Conséquences : une exception de plus à la lecture seule, contraire à la décision de l'éditeur du 10/12/2026, qui se réécrirait : si elle était choisie, la question resterait ouverte jusqu'à ce qu'il change `societe-et-etablissements.md`, l. 19.

### Q20.8 · Le comptable lit-il les documents joints d'un achat ?

**Le contexte.**
- Le cabinet lié et l'expert-comptable déclaré lisent les factures d'achat et les avoirs fournisseur « avec le PDF émis ou le fichier reçu du fournisseur » (`isolation-cabinets.md`, l. 23), jamais une fiche (`cabinets.md`, l. 19) ; une « pièce jointe ajoutée ensuite à une facture d'achat » remet la pièce « À traiter » (`cabinets.md`, l. 30).
- Un bon de livraison ou un procès-verbal joint justifie l'écriture de l'achat (D1).

**Les options.**
- **a. Recommandée : oui, avec l'achat, sous la même case,** et dans le ZIP du mois ; jamais les documents de la fiche d'un fournisseur.
  - Conséquences : IL20.2 ; R14.1 et N14.1 montrent le bloc (E20.10) ; un document joint ajouté remet la pièce « À traiter » (LR20.4).
- **b. Non : la pièce seule.**
  - Conséquences : le comptable demande le bon de livraison par une demande de documents ; `cabinets.md`, l. 30, se lit seulement pour la pièce.

### Q20.9 · Un même fichier déposé deux fois ?

**Le contexte.**
- Une note de frais refuse une pièce déjà déposée, comparée aux seules notes du vendeur (N10.4) ; les achats refusent le même numéro du même fournisseur dans l'établissement, et la carte « Achats à vérifier » signale le même numéro entre établissements (`achats-et-stock.md`, l. 81 à 85).
- Un même fichier sur deux achats ou deux charges est le signe d'une saisie en double et d'une TVA déduite deux fois.

**Les options.**
- **a. Recommandée : refus dans le même établissement et parmi les charges que la personne voit.** Le même fichier (même empreinte de l'original) ne se joint pas deux fois à un même document (« Ce fichier est déjà joint à ce document. »), ni à deux achats ou avoirs fournisseur du même établissement (« Ce fichier est déjà la pièce de la facture d'achat n° [numéro] de cet établissement. »), ni à deux charges que la personne voit : celles de l'établissement actif dans son panneau, celles des établissements de sa portée et de la société dans l'espace de la société, celles des établissements ouverts au cabinet lié ou à l'expert-comptable déclaré (« Ce fichier est déjà la pièce de la charge du JJ/MM/AAAA de [fournisseur]. ») ; aucune comparaison avec une charge ou un achat qu'elle ne voit pas, ni entre une charge et un achat : un refus venu d'ailleurs révélerait un autre établissement.
  - Conséquences : index des empreintes (M20.41) ; aucun message ne nomme un autre établissement (M20.34).
- **b. Avertissement seulement,** le dépôt restant permis.
  - Conséquences : la saisie en double passe si la personne ne lit pas l'avertissement.
- **c. Aucune comparaison** hors du même document.
  - Conséquences : rien à construire ; la carte « Achats à vérifier » reste la seule garde.

## 6. Écrans

### Ce qui vaut pour tous les écrans de la partie (dit ici une seule fois)

- Les écrans existants (E) sont de la maquette unique ou déjà complétés par une partie précédente : ils se gardent tels quels, à leur style, et ne reçoivent que ce qu'une règle exige, sans rien retirer ni changer d'autre (décision du 13/12/2026). Pour chacun, l'image « Tel qu'il est » est donnée dans `modeles/ecrans/`, et, quand une partie précédente l'a déjà complété, l'image de cette partie dans `en-cours/`, sur laquelle les ajouts se posent. R14.1 et N14.1, de l'espace du cabinet ou modernisés par la partie 14, se complètent à leur style moderne.
- Les écrans nouveaux (N) se dessinent au style de `ecrans.md` (en-tête de page, sections à titre, tableaux de la maquette, fenêtres `fiModal`), en clair et en sombre, à 1280 et 390 px. « Image à faire accepter. »
- Accès : la pièce, ses fichiers et les documents joints d'un achat, pour qui voit l'achat dans l'établissement actif (« Factures d'achat : voir », « Avoirs fournisseur : voir ») et les écrit avec l'autorisation de le saisir ; la pièce d'une charge, pour qui voit les charges ; le contact, avec la fiche du fournisseur ; le compte bancaire et les documents d'un fournisseur, dans l'espace de la société seulement, pour le propriétaire et l'administrateur coché « Gérer les fournisseurs de la société ». Le cabinet lié et l'expert-comptable déclaré lisent la pièce et les documents joints d'un achat (Q20.8 a), jamais un contact, un compte ni un document de fiche, et n'écrivent rien de cette partie, sauf la pièce d'une charge qu'ils ajoutent (`charges-et-tva.md`, l. 19).
- Chaque geste qui écrit porte un jeton (LR20.12) et s'inscrit au journal d'audit ; ouvrir un bloc déjà chargé, changer l'ordre des fichiers avant l'envoi, afficher l'historique, « Copier l'IBAN » une fois affiché, ne changent que l'affichage et n'appellent pas le serveur ; le refus de taille ou de nombre se fait dans le navigateur, avant l'envoi ; chaque geste a son test en navigateur.
- Une ligne et un fichier se désignent par leur uuid ; un fichier, un compte ou un document d'ailleurs répond comme un uuid inconnu (« Pièce introuvable dans cet établissement. », « Fournisseur introuvable dans la société. »).
- Lecture seule (société suspendue, résiliée ou révoquée, établissement fermé) : les blocs se lisent et se téléchargent, sans bouton qui écrit (Q20.7 a).

### Écrans existants complétés

**E20.1 · 073 « Nouvelle facture d'achat »**

- Image « Tel qu'il est » : `modeles/ecrans/etablissement/073-nouvelle-facture-d-achat-etablissement-mtr.webp` ; complétée par la partie 5 : `en-cours/images-module-05/E5.5-mentions-et-refus-clair-1280.webp`, `E5.5-facture-a-recevoir-clair-1280.webp`.
- Tel qu'il est : fournisseur, numéro et date de sa facture, lignes, totaux par taux ; zone « Pièce du fournisseur » « Glissez-déposez vos fichiers ou Parcourir », un seul fichier, aide « PDF, JPG ou PNG. » ; « Facture à recevoir » de la partie 5.
- Ajout :
  - la zone de la pièce prend plusieurs fichiers et montre, sous elle, la liste des envois de N20.1 (nom, taille, barre, état), avec « Une seule pièce » et « C'est une facture papier » (D2) ;
  - un bloc « Documents joints » replié sous la pièce, « Ajouter un document » (Q20.1 a, D1), libellé choisi dans la liste de D1 ;
  - un champ « N° de votre bon de commande », facultatif, sous le numéro de la facture du fournisseur (D1) ;
  - « Valider » attend que plus aucun fichier ne soit en contrôle, avec le message de M20.26.
- Changé ce qu'une règle exige : l'aide devient « PDF, JPEG, PNG ou photo d'iPhone, 10 Mo au plus par fichier, dix fichiers au plus. » et la zone accepte le HEIC (`emails-audit-fichiers.md`, l. 79 ; F20.2, F20.7).
- Retiré : rien. « Magasin » sur cet écran : déjà F5.12 de l'étude de la partie 5.

**E20.2 · Fiche d'une facture d'achat (`pgAchat`, E5.6)**

- Image « Tel qu'il est » : aucune image dans `modeles/ecrans/` (fiche lue dans le code) ; complétée par la partie 5 : `en-cours/images-module-05/E5.6-fiche-achat-clair-1280.webp`, `E5.6-joindre-la-facture-clair-1280.webp`, `E5.6-fiche-achat-a-recevoir-clair-1280.webp`, `E5.6-fiche-achat-frais-clair-1280.webp` (vues le 13/12/2026).
- Tel qu'il est : en-tête « Rattacher des frais », « Modifier », « Créer un avoir fournisseur », « Joindre la pièce » ; bandeau « Pièce du fournisseur manquante. Joignez le PDF ou la photo de la facture reçue : votre cabinet comptable en a besoin pour la déduction de la TVA. » ; ligne « Pièce du fournisseur : Manquante ».
- Ajout :
  - la ligne « Pièce du fournisseur » ouvre le bloc N20.2 (fichiers dans leur ordre, « Télécharger », « Télécharger l'original » pour le propriétaire, « Ajouter une page », « Ajouter une copie lisible », « Historique de la pièce ») ;
  - le bloc « Documents joints » (D1), avec « Ajouter un document » ;
  - la ligne « N° de votre bon de commande », s'il est saisi ;
  - « Joindre la pièce » ouvre N20.1.
- Changé ce qu'une règle exige : rien (la phrase du bandeau est un défaut proposé à l'éditeur, F20.8).
- Retiré : rien.

**E20.3 · 019 et 058 « Avoirs fournisseur », fiche d'un avoir (E5.7)**

- Image « Tel qu'il est » : `modeles/ecrans/etablissement/019-avoirs-fournisseur-etablissement-mtr.webp`, `058-avoirs-fournisseur-etablissement-lyo.webp` ; complétée par la partie 5 : `en-cours/images-module-05/E5.7-liste-avoirs-fournisseur-clair-1280.webp`, `E5.7-fiche-avoir-a-recevoir-clair-1280.webp`.
- Ajout : sur la fiche, les mêmes blocs que E20.2 (pièce en plusieurs fichiers, documents joints) ; dans la saisie, la même zone que E20.1. La liste ne change pas.
- Changé : rien. Retiré : rien.

**E20.4 · 072 « Nouveau fournisseur » et fiche du fournisseur dans l'établissement (E4.8)**

- Image « Tel qu'il est » : `modeles/ecrans/etablissement/072-nouveau-fournisseur-etablissement-mtr.webp` ; complétée par la partie 4 : `en-cours/images-module-04/E4.8-fiche-fournisseur-de-l-etablissement-clair-1280.webp`, `E4.8-nouveau-fournisseur-siren-et-pays-clair-1280.webp` (vues le 13/12/2026).
- Tel qu'il est : identité (nom, SIREN, SIRET, n° de TVA, pays, adresse), téléphone, e-mail ; achats et avoirs de l'établissement.
- Ajout (Q20.3 a, D3) : « Contact » et « Fonction », facultatifs, sous l'e-mail ; sur la fiche, le contact à côté du téléphone et de l'e-mail, avec « Appeler » et « Écrire » (liens `tel:` et `mailto:`, sans appel au serveur).
- Aucun compte bancaire ni document de fiche dans l'établissement (M20.35).
- Changé : rien. Retiré : rien. « Magasin » et « Archiver » : déjà F4.1 et F4.2 de l'étude de la partie 4.

**E20.5 · Fiche d'un fournisseur et « Nouveau fournisseur » dans l'espace de la société (N4.2, N4.1)**

- Image « Tel qu'il est » : écrans nouveaux de la partie 4, `en-cours/images-module-04/N4.2-fiche-fournisseur-de-la-societe-clair-1280.webp`, `N4.2-fiche-fournisseur-administrateur-clair-1280.webp`, `N4.2-fiche-fournisseur-de-la-societe-archive-clair-1280.webp`, `N4.1-nouveau-fournisseur-clair-1280.webp` (vues le 13/12/2026).
- Ajout :
  - le contact, comme E20.4 ;
  - la section « Compte bancaire » (N20.3) et la section « Documents » (N20.5), sous l'identité, pour le propriétaire et l'administrateur coché « Gérer les fournisseurs de la société » ;
  - sur la fiche archivée, les deux sections se lisent et le compte se change encore (`catalogue.md`, l. 82).
- Changé : rien. Retiré : rien.

**E20.6 · « Charges » de la société et de l'établissement (080, 002, 041), lecture d'une pièce (`A.chview`)**

- Image « Tel qu'il est » : `modeles/ecrans/societe/080-charges.webp`, `modeles/ecrans/etablissement/002-charges-de-l-etablissement-etablissement-mtr.webp`, `041-charges-de-l-etablissement-etablissement-lyo.webp` ; pour le comptable, `en-cours/images-module-14/E14.1-charges-expert-comptable-clair-1280.webp`, `R14.2-renvoyer-une-charge-clair-1280.webp`.
- Tel qu'il est : dépôt d'une pièce par charge ; `A.chview` montre l'icône et le nom du fichier, ou l'aperçu d'un achat, avec le seul bouton « Fermer ».
- Ajout : la pièce d'une charge en plusieurs fichiers (N20.1, D2) ; dans `A.chview`, la liste des fichiers avec « Télécharger » et, pour le propriétaire, « Télécharger l'original » (F20.3) ; une charge validée à la pièce illisible montre « Corriger » (`charges-et-tva.md`, l. 44).
- Changé ce qu'une règle exige : la zone accepte le HEIC (F15.8 de l'étude de la partie 15, F20.2). Retiré : rien.

**E20.7 · « Fournisseurs » de la société (N4.1)**

- Image « Tel qu'il est » : `en-cours/images-module-04/N4.1-fournisseurs-de-la-societe-clair-1280.webp`, `N4.1-fournisseurs-de-la-societe-administrateur-clair-1280.webp`, `N4.1-fournisseurs-de-la-societe-sans-revente-clair-1280.webp`.
- Ajout : filtres « Sans compte bancaire » et « Compte à confirmer » (M20.31, Q20.4 a), qui se lisent au serveur par pages de 50, sans tuile ni total ; dans la phrase « sans revente », la phrase d'aide de M20.24.
- Changé : rien. Retiré : rien.

**E20.8 · Facture reçue, onglet « Reçues » (N9.4)**

- Image « Tel qu'il est » : `en-cours/images-module-09/N9.4-facture-recue-a-traiter-clair-1280.webp` (vue le 13/12/2026).
- Tel qu'il est : carte « Document » rendue depuis les données de la facture, « Télécharger », « Données de la facture », lignes, historique des statuts.
- Ajout : dans « Données de la facture », « Compte de paiement : •••• 5678 », lu dans la facture, sans comparaison (le compte enregistré ne se lit pas dans un établissement, M20.35).
- Changé ce qu'une règle exige : l'annotation dit que la carte est une lecture des données de la facture, et que le fichier reçu se télécharge par « Télécharger » (`emails-audit-fichiers.md`, l. 88 ; F20.5).
- Retiré : rien.

**E20.9 · « Télécharger les documents » (108, 014, 053, E5.12, E14.3)**

- Image « Tel qu'il est » : `modeles/ecrans/societe/108-telecharger-les-documents.webp`, `modeles/ecrans/etablissement/014-telecharger-les-documents-etablissement-mtr.webp`, `053-telecharger-les-documents-etablissement-lyo.webp` ; complétée : `en-cours/images-module-05/E5.12-telecharger-pieces-originales-clair-1280.webp`, `en-cours/images-module-14/E14.3-telechargement-expire-clair-1280.webp`.
- Ajout : sous la case « Joindre les pièces originales des fournisseurs », la phrase « Avec les documents joints aux achats et aux avoirs fournisseur. » (Q20.1 a, LR20.14) ; dans le récapitulatif du ZIP, une pièce « Bloquée » (M20.30) dite comme telle.
- Changé : rien. Retiré : rien.

**E20.10 · Pièce ouverte du comptable (R14.1, N14.1)**

- Image « Tel qu'il est » : `en-cours/images-module-14/R14.1-piece-et-questions-clair-1280.webp`, `R14.1-journal-achats-clair-1280.webp` (cabinet lié) ; `N14.1-ventes-et-achats-piece-ouverte-clair-1280.webp` (expert-comptable déclaré) (vues le 13/12/2026).
- Tel qu'il est : la pièce, son rachat, le fil des questions, « Remettre à traiter », « Poser une question », « Marquer traitée » ; aucun fichier à télécharger.
- Ajout, au même endroit pour l'un et l'autre :
  - le bloc « Fichiers reçus » de la pièce : chaque fichier, son type, sa taille, « Télécharger » (copie nettoyée ou fichier reçu, en pièce jointe) ; une pièce « Bloquée » le dit (M20.30) ;
  - le bloc « Documents joints » (Q20.8 a) ;
  - à « Poser une question », un motif à choisir : « Pièce illisible », « Pièce incomplète (pages manquantes) », « Ce n'est pas la facture de cet achat », « Autre » (M20.22).
- Changé : rien. Retiré : rien.

**E20.11 · « Mes notes de frais » : remplacer la pièce, pièce déjà déposée (N10.4)**

- Image « Tel qu'il est » : `en-cours/images-module-10/N10.4-remplacer-la-piece-clair-1280.webp`, `N10.4-piece-deja-deposee-clair-1280.webp` (vues le 13/12/2026).
- Tel qu'il est : « Remplacer la pièce » d'une note renvoyée ; « Cette pièce est déjà déposée. ».
- Changé ce qu'une règle exige : la pièce remplacée reste gardée et se lit dans l'historique de la note (« Remplacée le JJ/MM/AAAA »), le fichier reçu se gardant dix ans (`emails-audit-fichiers.md`, l. 81 ; C20.1, F20.6).
- Ajout : la zone accepte plusieurs fichiers (D2). Retiré : rien.

**E20.12 · « Journal d'audit » de la société (102)**

- Image « Tel qu'il est » : `modeles/ecrans/societe/102-journal-d-audit.webp`.
- Ajout : les événements de la partie, chacun avec son auteur et son instant : « Fichier refusé » (nom, taille, raison), « Fichier ajouté », « Fichier retiré d'un brouillon », « Copie lisible ajoutée », « Contact modifié » (sans sa valeur), « Compte bancaire enregistré », « confirmé », « refusé », « IBAN affiché », « Document de fournisseur ajouté » ; un compte ne s'y dit que par ses quatre derniers caractères.
- Changé : rien. Retiré : rien.

### Écrans nouveaux

**N20.1 · Fenêtre « Joindre des fichiers » (commune à la pièce, aux documents joints et aux documents d'une fiche)**

- Où : depuis E20.1, E20.2, E20.3, E20.6, E20.11 et N20.5 ; `fiModal`. « Image à faire accepter. »
- Contenu : zone de dépôt (« Glissez vos fichiers ici ou Parcourir »), « Prendre une photo » sur un téléphone ; liste des fichiers dans leur ordre, chacun avec son nom, sa taille, une barre d'avancement puis son état (« Contrôle du fichier… », « Accepté », « Refusé » et sa raison), des flèches pour l'ordre avant l'envoi, « Retirer » avant l'envoi ; cases « Une seule pièce » et « C'est une facture papier », avec le rappel de ses conditions et le lien « Numériser vos factures papier » (D2) ; pour un document joint, le libellé (D1).
- États : vide ; envoi en cours ; en contrôle ; tous acceptés ; un refusé (type, taille, nombre, PDF dangereux, antivirus, contrôle indisponible, HEIC non converti, fichier en double) ; connexion perdue (« La connexion est perdue : l'envoi reprendra dès qu'elle revient. ») ; lecture seule (la fenêtre ne s'ouvre pas).
- Gestes : « Envoyer » (jeton), « Fermer » ; la fenêtre fermée pendant un contrôle laisse le contrôle finir, et le bloc de la pièce montre l'état.

**N20.2 · Bloc « Pièce du fournisseur » et « Documents joints » (lecture d'une pièce)**

- Où : E20.2, E20.3 (et, de même forme, dans `A.chview` d'E20.6). « Image à faire accepter. »
- Contenu : fichiers dans leur ordre (aperçu de la copie nettoyée d'une photo, icône d'un PDF), type, taille, reçu le, par qui ou « reçu par la plateforme » ; empreinte de l'original repliée ; « Télécharger », « Télécharger l'original » (propriétaire) ; « Ajouter une page », « Ajouter une copie lisible » ; dans un brouillon, « Retirer » et « Remplacer » ; « Historique de la pièce » (ajouté, retiré, remplacé, copie lisible ajoutée, bloqué), replié.
- États : manquante ; jointe ; en contrôle ; bloquée ; avec une question du comptable (son motif) ; lecture seule.

**N20.3 · Section « Compte bancaire » d'un fournisseur et ses fenêtres (espace de la société)**

- Où : E20.5. « Image à faire accepter. »
- Section : titulaire, « IBAN •••• 0189 », BIC, « Depuis le JJ/MM/AAAA, enregistré par [nom], confirmé par [nom] » ; la phrase de D4 ; « Afficher l'IBAN » (Q20.5 a) puis « Copier l'IBAN » ; « Comparer un IBAN » ; « Changer de compte » ; « Historique » (comptes remplacés et refusés, quatre derniers caractères, dates, auteurs, motif).
- Fenêtre « Enregistrer un compte » (ou « Changer de compte ») : titulaire, IBAN, BIC, document du RIB (facultatif, N20.1), case d'appel de Q20.4 a, code de la double authentification ; messages de D4.
- Fenêtre « Confirmer le compte » (propriétaire) : fournisseur, titulaire, quatre derniers caractères, qui l'a saisi et quand, case d'appel, code ; « Confirmer », « Refuser » (motif obligatoire).
- Fenêtre « Comparer un IBAN » : un champ ; réponse « C'est le compte enregistré. » ou « Ce n'est pas le compte enregistré : ne payez pas avant d'avoir appelé le fournisseur à son numéro habituel. ».
- États : aucun compte ; en cours ; à confirmer ; refusé ; fiche archivée ; lecture seule ; société sans « Revente d'articles » (pas de fiche).

**N20.4 · Carte « Comptes bancaires à vérifier » de l'« À faire » de l'espace de la société**

- Où : tableau de bord de l'espace de la société, à côté de « Achats à vérifier ». « Image à faire accepter. »
- Contenu : groupe « À confirmer » (fournisseur, quatre derniers caractères, saisi par, le ; « Confirmer » pour le propriétaire) ; groupe « Factures avec un autre compte » (fournisseur, facture, date, établissement de la portée, « •••• 5678 au lieu de •••• 0189 », « Vérifié » après appel) ; aucune carte quand les deux sont vides.

**N20.5 · Section « Documents » de la fiche d'un fournisseur (espace de la société)**

- Où : E20.5. « Image à faire accepter. »
- Contenu : documents (libellé : « RIB », « Attestation », « Conditions générales », « Catalogue », « Autre »), ajouté le, par qui ; « Ajouter un document » (N20.1) ; « Télécharger » (pour un document « RIB », inscrit au journal d'audit comme « IBAN affiché », puisqu'il montre l'IBAN entier) ; « Retirer », qui marque le document « Retiré » sans l'effacer (fichier reçu gardé dix ans).

**N20.6 · E-mail au propriétaire : compte bancaire d'un fournisseur**

- Objet : « Compte bancaire de [fournisseur] enregistré » (ou « à confirmer », « confirmé », « refusé »).
- Texte : « [Nom] a enregistré le compte •••• 5678 pour [fournisseur] le JJ/MM/AAAA à HH:MM. Si vous n'en savez rien, ouvrez PILIQI et refusez-le, puis changez le mot de passe de ce compte. » ; jamais l'IBAN entier ni de lien qui confirme sans connexion. « Image à faire accepter. »

### Défauts

- **F20.1 · « Réduisez le PDF ».** `en-cours/images-module-15/N15.3-repondre-refus-fichiers-clair-1280.webp` et `R15.1-joindre-des-fichiers-clair-1280.webp` montrent « Prenez une photo par page ou réduisez le PDF. » (C20.5) ; le message devient celui de D2.
- **F20.2 · Le HEIC refusé par la maquette.** `fx.file` (`app-real.js`, l. 98) a pour types par défaut `.pdf,.jpg,.jpeg,.png`, et l'aide d'`A.achpiece` dit « PDF, JPG ou PNG. », alors qu'un HEIC s'accepte (`emails-audit-fichiers.md`, l. 79). Voisin de F15.8 (`accept=".pdf,image/*"` dans `app-soc.js` et `app-fin3.js`).
- **F20.3 · `A.chview` sans « Télécharger ».** La lecture d'une pièce de charge n'a que « Fermer » (`app-real2.js`) : la pièce ne s'ouvre pas.
- **F20.4 · `F.achpiece` ne garde que le nom du fichier** (`app-etab2.js`) : la maquette perd le fichier ; elle doit garder un fichier fictif pour montrer N20.2.
- **F20.5 · L'annotation de N9.4** dit « la facture telle qu'elle est arrivée » pour une carte rendue depuis ses données.
- **F20.6 · N10.4 remplace la pièce sans la garder** (C20.1).
- **F20.7 · Un seul fichier.** `fx.file` n'a pas `multiple` alors que la zone dit « Glissez-déposez vos fichiers ».
- **F20.8 · « Votre cabinet comptable »** dans le bandeau de la pièce manquante d'E5.6 (`app-etab2.js`, l. 344), même pour une société sans comptable ou avec un expert-comptable déclaré. Proposé : « votre comptable en a besoin » quand la société a un cabinet lié ou un expert-comptable déclaré, et la phrase sans lui sinon (« Joignez le PDF ou la photo de la facture reçue : elle justifie la déduction de la TVA. »).
- Déjà signalés, cités sans être refaits : F4.1 et F5.12 (« magasin » sur 017, 072 et 073), F4.2 (« Archiver » dans l'établissement), F15.8 (types des dépôts).

### Messages et « À faire » de la partie

| Où | Message | Repère |
|---|---|---|
| N20.1, avant l'envoi | « Ce fichier pèse 14,2 Mo : 10 Mo au plus. Déposez-le en plusieurs fichiers, par exemple une page par fichier. » ; « Dix fichiers au plus par envoi. » | D2, Q20.2 a |
| N20.1 | « Ce fichier n'est pas un PDF, un JPEG, un PNG ou une photo d'iPhone : il n'a pas été envoyé. » ; le message du PDF dangereux ; « L'antivirus a trouvé un problème dans ce fichier : il n'a pas été envoyé. » ; « Le contrôle des fichiers est indisponible : réessayez dans quelques minutes. » (règle, l. 86) | M20.27 |
| N20.1 | « Cette photo d'iPhone n'a pas pu être convertie : elle n'a pas été envoyée. Reprenez-la ou envoyez-la en JPEG. » | M20.27 |
| N20.1 | « Ce fichier est déjà joint à ce document. » ; « Ce fichier est déjà la pièce de la facture d'achat n° [numéro] de cet établissement. » ; « Ce fichier est déjà la pièce de la charge du JJ/MM/AAAA de [fournisseur]. » (une charge qu'elle voit) | Q20.9 a |
| N20.1 | « La connexion est perdue : l'envoi reprendra dès qu'elle revient. » | M20.43 |
| E20.1, E20.2, E20.6, « Valider » | « Un fichier est encore en contrôle : attendez quelques secondes. » | M20.26 |
| N20.2 | « Le contrôle des fichiers a bloqué ce fichier : il ne se télécharge plus. Demandez une nouvelle copie à votre fournisseur. » | M20.30 |
| N20.2, lecture seule | « La société est suspendue : aucune pièce ne se joint plus ici. Gardez la pièce reçue : elle se conserve dix ans. » | Q20.7 a |
| N20.3 | « Cet IBAN n'est pas valide : vérifiez ses caractères. » ; « Ce pays n'utilise pas l'IBAN : PILIQI n'enregistre que des IBAN. » ; « Ce compte est déjà celui du fournisseur [nom]. Vérifiez avant d'enregistrer. » | D4 |
| N20.3 | « PILIQI ne vérifie pas ce compte et ne fait aucun virement : votre banque vérifiera, à chaque virement, que le nom du titulaire correspond à l'IBAN. Écrivez le titulaire exactement comme sur le RIB. » | D4 |
| N20.3 | « Nouveau compte •••• 5678 en attente de confirmation par [propriétaire] ; l'ancien reste celui du fournisseur jusque-là. » ; « Cochez la case : un compte se confirme par un appel au fournisseur, à un numéro que vous connaissiez avant ce message. » ; « Écrivez pourquoi vous refusez ce compte. » | Q20.4 a |
| N20.3 | « C'est le compte enregistré. » ; « Ce n'est pas le compte enregistré : ne payez pas avant d'avoir appelé le fournisseur à son numéro habituel. » | D4 |
| N20.4 | « La facture n° [numéro] de [fournisseur] demande un paiement sur le compte •••• 5678 ; le compte enregistré est •••• 0189. Confirmez par un appel avant de payer. » | D4 |
| Uuid inconnu ou d'ailleurs | « Pièce introuvable dans cet établissement. » ; « Fournisseur introuvable dans la société. » | M20.32 |
| « À faire » de l'établissement (existant) | « N achats sans pièce du fournisseur » | Règle existante, index M20.40 |
| « À faire » de l'espace de la société | carte « Comptes bancaires à vérifier » (N20.4) | LR20.8 |

### Lignes d'isolation à écrire

Mesures au commit 4a45f99e (`LC_ALL=C.UTF-8 wc -m`), avec les lignes de l'étude 19 qui ne sont pas encore écrites. Un ajout dans une ligne existante est compté sans retour à la ligne.

- **IL20.1** · `isolation-et-lectures.md`, l. 53 (page « Fournisseurs » de l'espace de la société), mots gardés, ajout à la fin du point, avant son point final (38 557 au commit 4a45f99e ; 39 244 avec IL19.1 et IL19.3 ; **39 648 après celle-ci**, 404 de plus), selon Q20.1 a, Q20.4 a, Q20.5 a : « ; avec chaque fiche, son contact, son compte bancaire (titulaire, quatre derniers caractères de l'IBAN, l'IBAN entier par « Afficher l'IBAN », journalisé) et ses documents ; dans la carte « Comptes bancaires à vérifier », les factures reçues des établissements de sa portée dont le compte de paiement diffère, par leur numéro, leur date et leur établissement seulement (décision de Claude du 13/12/2026) ». Il ne reste alors que 352 caractères avant le plafond : si une autre étude y ajoute davantage avant celle-ci, le fichier se partage en deux (`isolation-et-lectures.md` garde les principes et l'établissement, un nouveau `isolation-espace-de-la-societe.md` reçoit les lectures de l'espace de la société, l. 50 à 99), le tableau de `CLAUDE.md` et les `paths` mis à jour.
- **IL20.2** · `isolation-cabinets.md`, l. 23, mots remplacés (23 753 au commit 4a45f99e ; 23 967 avec IL19.2 ; **24 031 après celle-ci**, 64 de plus), selon Q20.8 a : « avec le PDF émis ou le fichier reçu du fournisseur » devient « avec le PDF émis ou les fichiers reçus du fournisseur et les documents joints à un achat ou à un avoir fournisseur ». L'expert-comptable déclaré les lit de même par `isolation-et-lectures.md`, l. 82 (« avec les mêmes champs … que « Ventes et achats » d'un cabinet »), sans autre ligne.
- Le contact se lit avec la fiche dans l'établissement (`isolation-et-lectures.md`, l. 33) : LR20.1 le nomme, sans ligne d'isolation.

### Lignes de règle à écrire

Mesures et numéros de lignes au commit 4a45f99e, avant les lignes de l'étude 19 (qui en décalent certains : chaque place se repère aussi par les mots qu'elle cite) ; les tailles « après » comptent les lignes de l'étude 19 qui ne sont pas encore écrites (`catalogue.md` +963, `achats-et-stock.md` +4 707, `emails-audit-fichiers.md` +319, `caisse-et-clotures.md` +341, `tableau-de-bord.md` +231, `developpement.md` +237, `paiements-et-avoirs.md` +377). Aucun fichier ne dépasse 40 000 caractères ; `cabinets.md` (38 822 après) et `isolation-et-lectures.md` (39 648 après) sont les plus près.

| Repère | Fichier et place | Texte | Taille du fichier après |
|---|---|---|---|
| LR20.1 | `catalogue.md` (20 852), après l. 90 (quatre espaces, sous-points à six), à la fin des fournisseurs ; Q20.3 a, Q20.4 a, Q20.5 a, D3, D4 | bloc ci-dessous | 23 682 (1 867 de plus) |
| LR20.2 | `achats-et-stock.md` (22 106), après l. 29 (quatre espaces) ; D1, D2, Q20.1 a, Q20.9 a | bloc ci-dessous | 28 179 (1 366 de plus) |
| LR20.3 | `emails-audit-fichiers.md` (22 912), l. 85, mots remplacés : « Pièces jointes d'un échange entre le comptable et la société (message, réponse, dépôt) : » devient « Pièces jointes d'un échange entre le comptable et la société (message, réponse, dépôt), pièce d'un achat, d'un avoir fournisseur ou d'une charge, document joint et document d'une fiche de fournisseur : » ; et « Prenez une photo par page ou réduisez le PDF. » devient « Déposez-le en plusieurs fichiers, par exemple une page par fichier. » ; Q20.2 a, D2, C20.5 | Remplacements | 135 de plus |
| LR20.4 | `cabinets.md` (38 745), l. 30, mots remplacés : « une pièce jointe ajoutée ensuite à une facture d'achat » devient « un fichier ou un document joint ajouté ensuite à une facture d'achat ou à un avoir fournisseur, une fois accepté par ses contrôles, » ; M20.23, Q20.8 a | Remplacement | 38 822 (77 de plus) |
| LR20.5 | `emails-audit-fichiers.md`, après l. 86 (deux espaces) ; D2, D5, M20.43 | « - Un fichier envoyé attend ses contrôles hors de toute pièce, lisible par personne ; l'écran suit ses seuls envois sans bloquer la saisie, et un document ne se valide pas tant qu'un de ses fichiers est en contrôle ; accepté, le fichier rejoint sa pièce dans la transaction qui relit son document ; refusé, il s'efface aussitôt, le journal d'audit gardant son nom, sa taille, son empreinte et la raison ; un PDF signé ou cacheté se garde avec sa signature, qui n'est jamais un motif de refus (décision de Claude du 13/12/2026). » | 529 de plus |
| LR20.14 | `emails-audit-fichiers.md`, l. 65, mots gardés, ajout à la fin du point, avant son point final ; D1, Q20.8 a | « ; les documents joints aux achats et aux avoirs fournisseur y entrent avec eux (décision de Claude du 13/12/2026) » | 24 009 (778 de plus pour LR20.3, LR20.5 et LR20.14) |
| LR20.6 | `caisse-et-clotures.md` (28 965), après l. 125 (six espaces), à côté du contact d'un client anonymisé ; D3, D4, D5 | « - le nom et la fonction du contact d'un fournisseur, trois ans après l'archivage de sa fiche ; l'IBAN chiffré d'un compte de fournisseur remplacé ou refusé, dix ans après, sa ligne gardant ses quatre derniers caractères ; un fichier reçu refusé, aussitôt ; la ligne d'un envoi de fichier, accepté ou refusé, après 30 jours (décision de Claude du 13/12/2026) ; » | 29 672 (366 de plus) |
| LR20.7 | `connexion-et-securite.md` (22 161), après l. 39 (quatre espaces) ; Q20.4 a | « - Elle est aussi exigée, code redemandé même sur un appareil de confiance, pour enregistrer, changer, confirmer ou refuser le compte bancaire d'un fournisseur (voir « Clients, produits, fournisseurs ») (décision de Claude, option recommandée, 13/12/2026). » | 22 421 (260 de plus) |
| LR20.8 | `tableau-de-bord.md` (18 828), après l. 41 (deux espaces), à côté de « Achats à vérifier » ; Q20.4 a, D4 | « - Dans l'« À faire » de l'espace de la société, pour le propriétaire et l'administrateur coché « Gérer les fournisseurs de la société », la carte « Comptes bancaires à vérifier » montre les comptes de fournisseurs « À confirmer », que seul le propriétaire confirme ou refuse, et les factures reçues, des seuls établissements de sa portée, dont le compte de paiement diffère du compte enregistré, avec les quatre derniers caractères des deux comptes, jusqu'à « Vérifié » (décision de Claude du 13/12/2026). » | 19 567 (508 de plus) |
| LR20.9 | `facture-electronique.md` (33 250), après l. 40 (six espaces), après le rattachement à la fiche ; D4 | « - une facture rattachée à une fiche dont le compte bancaire est enregistré compare son compte de paiement à ce compte, par son empreinte ; s'ils diffèrent, elle entre dans la carte « Comptes bancaires à vérifier » de l'espace de la société, avec les quatre derniers caractères seulement (décision de Claude du 13/12/2026) ; » | 33 580 (330 de plus) |
| LR20.10 | `developpement.md` (24 320), après l. 68 (deux espaces), après les échanges ; M20.40 à M20.43 | « - Pièces et fournisseurs (décision de Claude du 13/12/2026) : aucune table de totaux ; les achats sans pièce, les comptes bancaires à confirmer et les factures reçues à un autre compte se comptent sur un index partiel des seules lignes en attente ; les fichiers d'une pièce se lisent sur (document, ordre), et aucune liste ni aucun compteur ne lit un fichier ; l'écran de dépôt ne relit que l'état de ses propres envois. » | 423 de plus |
| LR20.11 | `developpement.md`, sous l. 93 (« aucun fichier ne s'ouvre au seul fait de connaître son chemin », quatre espaces) ; M20.32, M20.37, D4 | « - un fichier reçu se range sous une clé tirée au hasard, dans un espace propre à sa société, et ne se sert que par PILIQI, qui relit les droits à chaque téléchargement ; un IBAN se garde chiffré, avec ses quatre derniers caractères et une empreinte dont la clé est propre à la société, qui seule sert à le comparer (décision de Claude du 13/12/2026) ; » | 25 336 (779 de plus pour LR20.10 et LR20.11) |
| LR20.12 | `paiements-et-avoirs.md` (33 887), après l. 101 (deux espaces) ; M20.49 | « - Portent aussi chacun leur jeton unique, lié au contenu de la demande, et s'inscrivent au journal d'audit de la société : le dépôt, le retrait et le remplacement d'un fichier d'une pièce ou d'un document joint, l'ajout d'une copie lisible, le changement du contact d'un fournisseur, l'enregistrement, la confirmation et le refus de son compte bancaire, le dépôt et le retrait d'un document de sa fiche ; l'affichage de l'IBAN s'y inscrit sans jeton (décision de Claude du 13/12/2026). » | 34 752 (488 de plus) |
| LR20.13 | `charges-et-tva.md` (29 898), l. 28 : « (PDF, JPEG, PNG) » devient « (PDF, JPEG, PNG ou photo d'iPhone) », et ajout à la fin du point, avant son point final ; D2, F20.2 | « ; elle compte jusqu'à dix fichiers dans leur ordre, comme celle d'un achat (voir « Achats et stock »), et la pièce illisible d'une charge validée se corrige par « Corriger » (décision de Claude du 13/12/2026) » | 30 125 (227 de plus) |

Texte de LR20.1 (`catalogue.md`, après l. 90) :

```markdown
    - Contact, compte bancaire et documents d'un fournisseur (décision de Claude, option recommandée, 13/12/2026) :
      - la fiche porte un contact, son nom et sa fonction, à côté de son téléphone et de son e-mail, lus et modifiés comme son identité ; ils s'effacent trois ans après l'archivage de la fiche (voir « Caisse et clôtures », « Conservation et effacements ») ;
      - son compte bancaire (titulaire tel qu'écrit sur le RIB, IBAN à la clé contrôlée, BIC facultatif) et ses documents (RIB reçu, attestation, conditions) ne se lisent et ne s'écrivent que dans l'espace de la société, par le propriétaire et l'administrateur coché « Gérer les fournisseurs de la société », jamais dans un établissement ni par un comptable ; l'IBAN se garde chiffré, ne se montre que par ses quatre derniers caractères, entier seulement par « Afficher l'IBAN », journalisé, jamais dans une liste, un export, un e-mail ni un fichier que PILIQI produit ; le téléchargement d'un RIB reçu s'inscrit au journal comme un affichage ;
      - enregistrer ou changer un compte redemande le code de la double authentification et la case « J'ai confirmé ce compte par un appel au fournisseur, à un numéro que je connaissais avant ce message. » ; saisi par un administrateur, il reste « À confirmer » jusqu'à ce que le propriétaire le confirme ou le refuse, l'ancien compte restant en cours ; chaque geste envoie un e-mail au propriétaire et s'inscrit au journal d'audit, avec les quatre derniers caractères seulement ;
      - un IBAN déjà celui d'un autre fournisseur de la société avertit sans refuser ; « Comparer un IBAN » dit seulement s'il est le compte enregistré ; la fiche dit « PILIQI ne vérifie pas ce compte et ne fait aucun virement : votre banque vérifiera, à chaque virement, que le nom du titulaire correspond à l'IBAN. » ; un compte ne s'importe jamais par un fichier.
```

Texte de LR20.2 (`achats-et-stock.md`, après l. 29) :

```markdown
    - Une pièce compte jusqu'à dix fichiers dans leur ordre, contrôlés en arrière-plan, l'achat ne se validant pas tant qu'un fichier est en contrôle (voir « E-mails, journal d'audit, téléchargements, fichiers reçus ») ; dans un brouillon, un fichier se retire ou se remplace, gardé et marqué ; après la validation, rien ne se retire et une page oubliée ou une copie lisible s'ajoute à un achat ou à un avoir fournisseur, sans rien recalculer ; un PDF signé ou cacheté se garde tel quel (décision de Claude du 13/12/2026).
    - Documents joints (décision de Claude, option recommandée, 13/12/2026) : un bon de commande, un bon de livraison, un procès-verbal ou un échange se joignent à un achat ou à un avoir fournisseur, à côté de sa pièce, jamais à sa place ; ils se gardent comme elle, ne se retirent plus après la validation et se lisent avec l'achat ; l'achat porte aussi, facultatif, le numéro du bon de commande de la société.
    - Le même fichier (même empreinte de l'original) ne se joint pas deux fois à un document, ni à deux achats ou avoirs fournisseur du même établissement, ni à deux charges que la personne voit (de l'établissement actif dans son panneau, de sa portée dans l'espace de la société, des établissements ouverts au comptable), avec un message qui ne cite qu'une pièce qu'elle voit (décision de Claude, option recommandée, 13/12/2026).
```

`societe-et-etablissements.md` (39 460) ne reçoit rien : Q20.7 a garde sa lecture seule telle qu'elle est. `prix-et-tva-des-achats.md`, `comptabilite.md` et `echanges-cabinet-client.md` ne reçoivent rien : la partie ne change ni un montant, ni une écriture, ni un échange.

## 7. Contradictions

- **C20.1 · Le fichier retiré d'un brouillon (cahier et étude contre règle).** `emails-audit-fichiers.md`, l. 81 : « Le fichier reçu se garde tel quel, octet pour octet, … pendant 10 ans », hors les seules pièces de la vérification ; le `cahier/2` courant a les déclencheurs `pieces_fournisseur_effacees_d_un_brouillon_seulement` et `pieces_de_charge_effacees_avant_la_validation`, qui laissent effacer la ligne et son fichier, et N10.4 de l'étude de la partie 10 « remplace la pièce » d'une note renvoyée sans la garder. **Recommandation** : la règle prime ; un fichier retiré ou remplacé reste gardé, marqué (`retiree_le`, `remplacee_par_id`), et les deux déclencheurs deviennent « seul le marquage d'un brouillon » (M20.47, F20.6, LR20.2).
- **C20.2 · Les contacts d'un client (plan contre règle).** Le plan à 26 modules, module 20, et sa table `contacts_clients` (une liste, un « principal ») ; `catalogue.md`, l. 24 : la fiche d'un client a un seul nom de contact, sans liste (décision du 13/12/2026), ce que Q4.3 a de l'étude de la partie 4 avait retenu. **Recommandation** : la règle prime ; `contacts_clients` ne se crée pas ; pour les fournisseurs, Q20.3 a reprend la même forme.
- **C20.3 · L'IBAN au journal d'audit (plan contre règle).** Le plan, gestes du module 20, et `CONTRADICTIONS.md`, S111 : « au journal d'audit de la société avec l'IBAN avant et après » ; la table du plan garde `iban` en clair ; `developpement.md`, l. 91 : aucune « donnée bancaire sensible » dans les journaux ; le modèle déjà écrit des comptes de la société et des impôts garde l'IBAN chiffré et ses quatre derniers caractères (`declaration-de-tva.md`, l. 47 ; `comptes_bancaires_societe`). **Recommandation** : la règle prime ; le journal et l'e-mail portent les quatre derniers caractères, la table `iban_chiffre`, `iban_fin` et `iban_empreinte` (M20.38, M20.46, D4).
- **C20.4 · La clé de l'IBAN contrôlée par la base (plan contre chiffrement).** Le plan veut un déclencheur `rib_fournisseurs_cle_iban_juste` (ISO 13616) ; un IBAN chiffré par la clé de l'application ne se lit plus dans la base ; `developpement.md`, l. 94 : « l'intégrité des données » ne repose jamais « sur le seul Laravel ». **Recommandation** : la base contrôle ce qu'elle peut lire (forme de `iban_fin`, pays de la liste, empreinte de 64 caractères, une seule ligne en cours, passages de statut permis) ; l'application contrôle la clé avant de chiffrer ; une tâche de nuit, filtrée par société, déchiffre et relit chaque clé et signale à l'éditeur toute ligne fausse, sans jamais l'écrire dans un journal.
- **C20.5 · « Réduisez le PDF » (règle contre droit).** `emails-audit-fichiers.md`, l. 85, et `cahier/4` · R222 : « Prenez une photo par page ou réduisez le PDF. » ; LPF, A. 102 B-2, I, et BOI-CF-COM-10-10-30, § 110 : aucun traitement de l'image, compression sans perte seulement, pour une facture papier numérisée. **Recommandation** : le droit prime ; le message de D2 (LR20.3, complément de R222, F20.1).
- **C20.6 · La taille d'une pièce (plan contre règle).** QE10 du plan : 20 Mo par fichier ; `emails-audit-fichiers.md`, l. 85 : 10 Mo pour les échanges (décision de Claude du 13/12/2026). **Recommandation** : Q20.2 a, une seule limite de 10 Mo ; QE10 se ferme.
- **C20.7 · Les pièces jointes des clients et des produits (plan contre règles).** La table `pieces_jointes` du plan porte des pièces sur une fiche de client ou de produit, un devis, une facture et un avoir, et son `effacee_le` efface la pièce d'une fiche de client (« DP1 ») ; `catalogue.md`, l. 26, ferme la liste des données d'une fiche de client ; `caisse-et-clotures.md`, l. 112 à 128, ferme la liste des effacements, qui ne la nomme pas ; `cahier/5`, L79, place des écrans sur les fiches de clients 005, 031 et 044, et les données fictives du plan mettent une pièce sur une facture émise et sur une fiche de client. **Recommandation** : Q20.1 a ; `pieces_jointes` ne se crée pas, L79 ne touche aucune fiche de client.
- **C20.8 · L'entrée de L79 (cahier contre cahier et règle).** `cahier/5`, L79 : des tables « que `cahier/2` ne décrit pas encore » et la marque « Attend le choix de l'éditeur : bibliothèque de conversion du format HEIC (S60) » ; les cinq tables sont décrites sur la branche `claude/sauvegarde-modules-etapes`, et le HEIC est tranché par la règle (`emails-audit-fichiers.md`, l. 79), ce que le plan lui-même dit (« S60 … est tranché par la règle »). **Recommandation** : L79 cite les tables corrigées de M20.45 à M20.48, l'étude 20 et ses décisions, et ne garde que la marque « Attend l'écran de la maquette » jusqu'à l'acceptation de N20.1 à N20.6.
- **C20.9 · L'instant de réception d'une pièce (cahier contre règle).** `emails-audit-fichiers.md`, l. 81, et `achats-et-stock.md`, l. 29 : le fichier se garde « avec son empreinte SHA-256 et l'instant de sa réception (UTC) » ; `pieces_fournisseur.created_at` et `pieces_de_charge.created_at` sont nuls permis dans le `cahier/2` courant. **Recommandation** : la règle prime ; `recu_le` non nul (M20.47).

## 8. Sources lues

- [S1] Code de commerce, édition de codes.droit.org du 01/12/2026, lu le 13/12/2026 : L. 110-4, I (prescription de cinq ans des obligations entre commerçants), L. 123-22 (« Les documents comptables et les pièces justificatives sont conservés pendant dix ans »), L. 441-9 (mentions de la facture, sans IBAN ; numéro du bon de commande établi par l'acheteur).
- [S2] Livre des procédures fiscales, édition de codes.droit.org du 27/11/2026 (dernière modification le 01/10/2026), lu le 13/12/2026 : L. 102 B (I, I bis, piste d'audit ; « six ans » dans cette édition), L. 102 C (stockage en France ou dans l'Union, accès en ligne), A. 102 B-1, A. 102 B-2 (arrêté du 22/03/2017 : I, copie conforme sans traitement de l'image, compression sans perte ; II, organisation documentée et contrôles internes ; III, PDF ou PDF/A-3 avec cachet serveur, empreinte, signature ou dispositif équivalent, et horodatage).
- [S3] Annexe II au CGI, édition de codes.droit.org du 09/12/2026, lue le 13/12/2026 : art. 242 nonies A (mentions de la facture ; aucune coordonnée bancaire).
- [S4] Code général des impôts, édition de codes.droit.org du 21/11/2026, lu le 13/12/2026 : art. 289, V (authenticité, intégrité, lisibilité), VI (la facture électronique tient lieu d'original), VII, 1° à 4° (piste d'audit fiable, signature, EDI, cachet).
- [S5] Annexe III au CGI, édition de codes.droit.org du 24/11/2026, lue le 13/12/2026 : art. 96 F, 96 F bis, 96 F ter, 96 F quater (facture signée ou cachetée gardée avec sa signature ou son cachet et son certificat, dans sa forme d'origine), 96 G (EDI) ; l'article 96 F-0 bis n'existe pas dans cette édition.
- [S6] BOFiP, BOI-CF-COM-10-10-30-20250903 (« Obligation de conservation des documents », en vigueur depuis le 03/09/2025), lu en entier le 13/12/2026 : § 1 à 70 (délais), 110 (numérisation), 120 (PDF et dispositifs), 130 (copie numérisée et original papier), 180 (format d'origine), 210 à 240 (signature ou cachet), 250 (EDI), 260 (archivage commun à plusieurs sociétés non conforme), 280 (documents de la piste d'audit), 300 (contenu d'origine non modifié), 360 à 460 (lieu de stockage, accès en ligne).
- [S7] Règlement (UE) 2016/679 (RGPD), version française d'EUR-Lex (copie de l'étude 19), relu le 13/12/2026 : art. 5, 1, c et e ; art. 6, 1, f ; art. 14, 1 à 5 ; art. 21, 2.
- [S8] Banque de France, Comité national des moyens de paiement, guide sur la vérification du bénéficiaire (septembre 2025), PDF, lu le 13/12/2026 : vérification depuis le 09/10/2025, gratuite, trois résultats, renonciation possible d'une personne morale pour les virements groupés par fichier, SIREN utilisable si la banque le gère.
- [S9] Banque de France, « Le virement SEPA », page mise à jour le 15/09/2026, lue le 13/12/2026 : le virement demande l'IBAN du bénéficiaire ; vérification du bénéficiaire depuis le 09/10/2025.
- [S10] Cybermalveillance.gouv.fr, fiche réflexe « Fraude au virement (faux RIB) », version V240201, PDF, lue le 13/12/2026 : confirmer un nouveau RIB par un appel au numéro habituel du créancier ; double authentification ; preuves ; plainte.
- [S11] Spécifications externes de la facturation électronique, annexe 7 (règles de la norme EN 16931 ; copie de l'étude 9), relue le 13/12/2026 : BR-61 (compte de paiement BT-84 présent pour un paiement par virement).
- [S12] CNIL, référentiel relatif aux traitements de données mis en œuvre aux fins de gestion des activités commerciales, PDF, lu le 13/12/2026 : il vise les fichiers « clients » et « prospects » ; données gardées pendant la relation puis trois ans après sa fin, ou trois ans après le dernier contact d'un prospect.
- [S13] CNIL, guide « Les durées de conservation » (juillet 2020), PDF, lu le 13/12/2026 : rien de propre aux fournisseurs.
- [S14] Lus en résumé seulement, à ne pas citer comme lus mot pour mot : règlement (UE) n° 260/2012 et règlement (UE) 2024/886 (EUR-Lex n'a servi qu'une réponse vide ; lus à travers [S8] et [S9]) ; recommandation de la Banque de France de séparer la saisie et la validation d'un virement (résumé de recherche) ; loi n° 2026-534, art. 36 (dix ans au lieu de six, lue par `cahier/4` · R102 dans des commentaires).
- Non lus, cités seulement comme questions ou repères : CIBS (renumérotation au 01/01/2027, `outillage.md`, l. 74) ; code du travail, L. 8222-1 (attestation de vigilance d'un sous-traitant, que la fiche d'un fournisseur pourrait garder en document : question au professionnel, non tranchée ici) ; code civil, art. 2224 ; norme ISO 13616 (calcul de la clé de l'IBAN, une norme et non du droit) ; BOI-TVA-DECLA-30-20-30, cité par le plan.
- Légifrance a refusé la lecture automatique (réponse 403) ; les codes sont lus dans les éditions de codes.droit.org, datées ci-dessus.

## 9. Pour les pages légales du site public

### 9.1 Politique de confidentialité

- **PC20.1 · Les pièces et leur lieu.** « Les pièces que vous déposez (factures de vos fournisseurs, photos, PDF, documents joints) sont gardées telles que vous les avez envoyées, avec leur empreinte et l'instant de leur réception, pendant dix ans, chez notre hébergeur en France (Paris). Les fichiers de chaque société sont rangés à part. Un fichier refusé par nos contrôles est effacé aussitôt ; seule la trace du refus reste au journal d'audit de votre société. »
- **PC20.2 · La numérisation des factures papier.** « Quand vous cochez « C'est une facture papier », PILIQI range vos photos dans un PDF, sans retoucher l'image, avec une empreinte et un horodatage, à côté des photos reçues. Votre société reste responsable de sa numérisation : vérifiez que chaque copie est complète et lisible avant de jeter le papier. La page « Numériser vos factures papier » décrit ce que PILIQI fait et ce qui reste à faire. »
- **PC20.3 · Le compte bancaire de vos fournisseurs.** « PILIQI garde l'IBAN de vos fournisseurs chiffré ; il ne s'affiche qu'à votre demande, par ses quatre derniers caractères le reste du temps, et ne figure dans aucun e-mail ni aucun export. PILIQI ne fait aucun virement et ne vérifie pas les comptes : votre banque vérifie, à chaque virement, que le nom du titulaire correspond à l'IBAN. »
- **PC20.4 · Les contacts de vos fournisseurs.** « Pour chaque fournisseur, PILIQI garde, si vous les saisissez, le nom et la fonction d'une personne à joindre. Votre société en est responsable ; PILIQI les traite pour elle. Ils s'effacent trois ans après l'archivage de la fiche. PILIQI n'écrit jamais à vos fournisseurs. »

### 9.2 Conditions générales d'utilisation

- **CG20.1 · Pas d'opération de banque.** « PILIQI ne fait aucun paiement, aucun virement ni aucun prélèvement pour votre société, et ne produit aucun fichier de virements. Le compte bancaire d'un fournisseur que vous enregistrez vous sert de référence ; vérifiez chaque nouveau compte par un appel à votre fournisseur, à un numéro que vous connaissiez déjà. »
- **CG20.2 · Vos obligations de conservation.** « PILIQI garde vos pièces dix ans et vous permet de les télécharger, originaux compris, pour un contrôle. La tenue de votre organisation de numérisation, et la conservation du papier tant qu'une copie n'est pas conforme, restent à votre charge. »
- **CG20.3 · Les fichiers déposés.** « Chaque fichier est contrôlé (type, antivirus, contenu d'un PDF) avant d'être accepté, 10 Mo au plus par fichier et dix fichiers au plus par envoi. Un fichier refusé n'est pas gardé. »

### 9.3 Mentions légales et cookies

- Rien de nouveau : la partie ne pose aucun traceur ; « Copier l'IBAN » et les liens « Appeler » et « Écrire » ne passent par aucun service tiers.

## 10. Pour les pages de présentation du site public

- À écrire :
  - « Toutes vos factures d'achat au même endroit : en PDF ou en photo, même de plusieurs pages, gardées dix ans telles que vous les avez reçues. »
  - « Photographiez une facture papier : PILIQI la range en PDF, sans la retoucher, avec son empreinte et son horodatage. »
  - « Joignez le bon de livraison et le bon de commande à l'achat : votre comptable les retrouve avec la facture. »
  - « Le compte bancaire de chaque fournisseur, chiffré, avec l'historique de ses changements ; un nouveau compte se confirme par un appel et, saisi par un administrateur, par le propriétaire. »
  - « Collez l'IBAN d'une facture : PILIQI vous dit si c'est bien le compte enregistré. »
  - « Envoyez plusieurs fichiers lourds sans attendre : le contrôle se fait en arrière-plan. »
- À ne pas écrire : « PILIQI vérifie l'IBAN de vos fournisseurs » ; « PILIQI paie vos fournisseurs » ; « PILIQI vous protège de la fraude au faux RIB » ; « conforme à toute numérisation fiscale » (l'organisation reste à la société) ; « stockage illimité ».
