# Règles rangées par partie : proposition

Proposition à montrer à l’éditeur avant de ranger les règles (`organisation-du-travail.md`, « Règles rangées par partie »). Rien n’est encore déplacé. Trois tableaux l’accompagnent : `regles-par-partie.tsv` (chaque ligne de règle et sa partie), `ecrans-par-partie.tsv` (chaque écran et sa partie), `boutons-par-ecran.tsv` (chaque bouton de chaque écran et ce qu’il fait).

## Contrôle

- Règles : 55 fichiers (54 de `.claude/rules/` et `laravel-boost/laravel-boost.md`), 4 165 lignes non vides lues, comptées à part avec `grep -c -v '^\s*$'` ; 4 165 lignes rangées, dont 3 541 dans les parties et 624 en-têtes de fichier (`paths`, titre, phrase d’introduction, renvois « X est dans Y »), qui se récrivent en tête de chaque nouveau fichier. Total des lignes lues = total des lignes rangées : 4 165 = 4 165.
- Écrans : 4 640 pages lues dans `en-cours/images-module-*` (sans `depart-*`, sans `index`, sans `essai-factures-recues/`) = 3 480 écrans comptés + 1 077 copies et versions rattachées + 83 pages retirées de leur galerie (non comptées : 68 de la partie 22, API refusée, 10 de la partie 23, 5 de la partie 19). Les écrans comptés ont 869 codes (789 écrans de galerie) et 13 800 images (clair et sombre, 390 et 1280 px), rangées avec leur page.
- Les 229 écrans acceptés de `PARTIES-ET-ECRANS.md` (numéros 001 à 229, une route chacun) sont les écrans de menu et d’onglet de la maquette unique ; la maquette en cours les détaille en 789 écrans de galerie (états, fenêtres, refus). 219 des 229 se retrouvent par leur route dans la maquette cliquable, 9 par leur titre (dont « Collaborateurs » et « Équipe et droits », fondus dans « Membres et équipes ») ; 078 « Stock et occasions · Dépôt-vente » n’a aucune page retrouvée (point 13).
- Boutons : 3 477 pages construites de la maquette cliquable lues (les 3 480 écrans comptés, hors 3 pages hors galerie) ; 15 697 gestes distincts par écran dans le contenu et les fenêtres (8 325 affichent sur place, 6 804 mènent à un écran, dont 4 258 dans une autre partie, 568 hors), et 706 gestes du cadre (menu et en-tête), écrits une fois par espace.
- Parties : 106 parties dans six espaces et 13 fichiers communs, soit 119 fichiers (avant les partages imposés par la limite de 40 000 caractères).

## 1. Les espaces

Six espaces, pris des menus de la maquette (pages de référence REF-1 à REF-14) et des règles :

- **Inscription et connexion** (`acces/`, 3 parties) : pages hors menu de `images-module-2`, `2b`, `1b` : inscription, lien d’inscription, connexion, double authentification, mot de passe oublié, profil.
- **Panneau d’un établissement** (`etablissement/`, 31 parties) : menu du propriétaire (REF-6) et du vendeur (REF-9 : « Ma caisse », « Mes notes de frais »).
- **Espace de la société** (`societe/`, 35 parties) : menu du propriétaire (REF-1), sous-menu « Cabinet comptable », menu de l’expert-comptable déclaré (REF-5).
- **Espace du cabinet** (`cabinet/`, 22 parties) : menu du cabinet (REF-11, REF-12), onglets d’un dossier et de « Nouveau dossier ».
- **Espace de l’éditeur** (`editeur/`, 12 parties) : menu des opérateurs et de l’administrateur de l’éditeur.
- **Site public** (`site-public/`, 3 parties) : pages publiques sans compte.

Les fichiers se rangent sous `.claude/rules/<espace>/<partie>.md` et `.claude/rules/commun/<fichier>.md`.

## 2. Les parties, espace par espace

Ordre du menu. Colonnes : lots du plan qui codent ses règles (tableau 4.1 du plan, section par section, le plus fréquent d’abord) ; lignes sources (fichier actuel et lignes) ; écrans (pages / codes) ; taille des règles en caractères ; boutons distincts des écrans (contenu et fenêtres) et ceux qui mènent à une autre partie. « absent du 4.1 » : aucune section de la partie n’est dans le tableau 4.1 du plan (relevé fait au commit b5f4453d) ; une section du 4.1 court jusqu’à la suivante et donne son lot à chaque partie de ses lignes ; 12 sections du 4.1 n’ont pas été retrouvées par leur texte dans les fichiers actuels (texte changé depuis le relevé).

### Inscription et connexion

| Partie | Fichier | Lots | Lignes sources | Écrans | Taille | Boutons (autre partie) |
| --- | --- | --- | --- | --- | --- | --- |
| Inscription | `acces/inscription.md` | L09, L46, L48 | comptes-et-equipe 19-31 ; inscription-et-verification 19-23,47-50,64-73 | 34 / 10 | 8 174 | 83 (56) |
| Connexion, accès perdu, alertes | `acces/connexion.md` | L07, L04, L08, L87 | connexion-et-securite 15-52,61-74,80-84 | 55 / 29 | 20 209 | 152 (88) |
| Profil | `acces/profil.md` | L07 | connexion-et-securite 53-60 | 61 / 27 | 2 363 | 272 (62) |

### Panneau d’un établissement

| Partie | Fichier | Lots | Lignes sources | Écrans | Taille | Boutons (autre partie) |
| --- | --- | --- | --- | --- | --- | --- |
| Tableau de bord | `etablissement/tableau-de-bord.md` | L29 | lois-a-relire 93-96 ; tableau-de-bord 16-41,65-89 | 41 / 25 | 12 730 | 670 (486) |
| La société | `etablissement/la-societe.md` | L11 | inscription-et-verification 74 | 10 / 7 | 191 | 7 (0) |
| Caisse, Ma caisse, Réglages de la caisse | `etablissement/caisse.md` | L24, L04, L20, L22 | caisse-et-clotures 16,18-30,112 ; comptes-et-equipe 93 ; lois-a-relire 78-80 | 77 / 22 | 5 478 | 286 (48) |
| Restauration (sur place) | `etablissement/restauration.md` | L30 | caisse-et-clotures 31-34 | 0 / 0 | 525 | 0 (0) |
| Clients | `etablissement/clients.md` | L13, L78, L96 | catalogue 18-36,61-65,75-80,83 | 56 / 17 | 13 033 | 502 (32) |
| Devis et son lien public | `etablissement/devis.md` | L25, L90, L97 | abonnements-formules 25 ; devis 16-73 ; documents-de-vente 115 ; emails-audit-fichiers 28 ; lois-a-relire 82-85 | 66 / 15 | 16 999 | 203 (24) |
| Factures, bon de livraison | `etablissement/factures.md` | L21, L98, L04, L22, L24 … | comptes-et-equipe 92 ; documents-de-vente 16-51,74-77,97-114,116-128,130-144 ; lois-a-relire 66-70 ; tableau-de-bord 14 | 172 / 48 | 23 365 | 595 (62) |
| Avoirs | `etablissement/avoirs.md` | L23, L22 | paiements-et-avoirs 49-51,58-72 | 28 / 13 | 5 248 | 124 (15) |
| Paiements | `etablissement/paiements.md` | L22 | caisse-et-clotures 119 ; lois-a-relire 72-76 ; paiements-et-avoirs 14-31,41-48,52-57 | 28 / 11 | 13 119 | 145 (7) |
| Les caisses, Clôtures de caisse | `etablissement/caisses-et-clotures.md` | L21, L24, L26, L02, L20 | caisse-et-clotures 35-85,90-96 ; tableau-de-bord 15 | 44 / 17 | 13 689 | 185 (8) |
| E-reporting | `etablissement/e-reporting.md` | L41 | facture-electronique 52-63,71-73,100-109 | 11 / 6 | 7 372 | 36 (0) |
| Caisse sécurisée | `etablissement/caisse-securisee.md` | L20, L26, L21 | caisse-et-clotures 17,86-89,97-110,113-118,120 ; lois-a-relire 62-64 | 24 / 10 | 9 436 | 49 (3) |
| Télécharger les documents | `etablissement/telecharger-les-documents.md` | L28, L105 | emails-audit-fichiers 55-75 ; lois-a-relire 87-91 | 30 / 18 | 8 513 | 238 (7) |
| Chantiers, Retenues, Attestations d’assurance | `etablissement/chantiers.md` | L32 | documents-de-vente 129 ; hebergement-chantiers-location 65-100 ; lois-a-relire 103-106 ; paiements-et-avoirs 77-80 ; prix-et-tva 123 | 36 / 5 | 11 445 | 36 (4) |
| Taxe de séjour, Séjours en cours | `etablissement/hebergement.md` | L31, L99 | catalogue 44 ; hebergement-chantiers-location 23-64 ; lois-a-relire 98-101 | 37 / 3 | 13 803 | 44 (1) |
| Contrats de location | `etablissement/location.md` | L33 | hebergement-chantiers-location 101-115 ; paiements-et-avoirs 81-90 | 23 / 4 | 4 903 | 45 (0) |
| Produits | `etablissement/produits.md` | L17, L78, L18, L19, L21 … | achats-et-stock 22,42,54-65,67-71 ; catalogue 37-43,47-54,60,70-74,81-82 ; emails-audit-fichiers 20-21 | 108 / 34 | 14 917 | 510 (8) |
| Services | `etablissement/services.md` | L32, L15 | catalogue 45-46,55-59 | 15 / 10 | 1 953 | 145 (3) |
| Factures d’achat | `etablissement/factures-d-achat.md` | L17, L40 | achats-et-stock 21,23-36,43-47,96-112 ; facture-electronique 37-51 ; lois-a-relire 52-56 ; prix-et-tva-des-achats 14-23,26-27 | 134 / 45 | 25 417 | 565 (52) |
| Commandes aux fournisseurs | `etablissement/commandes-aux-fournisseurs.md` | L93 | achats-et-stock 113 | 16 / 5 | 1 443 | 50 (17) |
| Avoirs fournisseur | `etablissement/avoirs-fournisseur.md` | L18 | achats-et-stock 48-53 ; prix-et-tva-des-achats 24-25 | 16 / 7 | 2 202 | 80 (5) |
| Inventaire d’ouverture | `etablissement/inventaire-d-ouverture.md` | L19 | achats-et-stock 37-41 | 25 / 11 | 1 750 | 71 (13) |
| Livre de police, occasion, TVA sur la marge | `etablissement/livre-de-police.md` | L43, L42, L44 | achats-et-stock 20,114 ; livre-de-police-et-occasion 14-88 ; lois-a-relire 127-134 ; prix-et-tva 143 ; tva-sur-la-marge 17-45 | 41 / 15 | 35 929 | 346 (9) |
| Équipe de l’établissement | `etablissement/equipe.md` | L04 | comptes-et-equipe 49-55,72-75 ; tableau-de-bord 13 | 19 / 5 | 2 927 | 122 (2) |
| Postes reconnus | `etablissement/postes-reconnus.md` | L07 | connexion-et-securite 75-78 | 23 / 9 | 1 824 | 37 (1) |
| Factures et devis (réglages) | `etablissement/reglages-factures-et-devis.md` | L21 | documents-de-vente 52-73,78-96 ; outillage 77 | 10 / 6 | 10 776 | 16 (2) |
| Prix de vente | `etablissement/prix-de-vente.md` | L19 | lois-a-relire 58-60 ; prix-et-tva 24-38 | 5 / 3 | 5 542 | 15 (1) |
| Relances | `etablissement/relances.md` | L27, L22 | catalogue 66-68 ; emails-audit-fichiers 18-19 ; paiements-et-avoirs 73-76 | 16 / 6 | 1 463 | 39 (8) |
| Paiement en ligne | `etablissement/paiement-en-ligne.md` | L82, L22 | integrations-et-paiement-en-ligne 16-22,32-47,49-53,57-64 ; lois-a-relire 170-176 ; paiements-et-avoirs 32-40 ; tableau-de-bord 58 | 18 / 6 | 24 616 | 7 (5) |
| Calcul des ventes (sans entrée de menu) | `etablissement/calcul-des-ventes.md` | L16, L01, L17, L19, L22 … | prix-et-tva 20-23,39-122,124-142 | 0 / 0 | 29 507 | 0 (0) |
| Ventes hors de France (sans entrée de menu) | `etablissement/ventes-hors-de-france.md` | L21, L16, L24, L35, L45 | territoires-et-ventes-hors-de-france 46-118 | 0 / 0 | 24 565 | 0 (0) |

### Espace de la société

| Partie | Fichier | Lots | Lignes sources | Écrans | Taille | Boutons (autre partie) |
| --- | --- | --- | --- | --- | --- | --- |
| Tableau de bord, Ventes, Recettes, Achats et dépenses | `societe/tableau-de-bord.md` | L36, L79, L84 | tableau-de-bord 42-49,60 | 116 / 61 | 5 340 | 659 (362) |
| Cabinet comptable (côté client) | `societe/mon-cabinet.md` | L49, L48, L51, L52 | cabinet-hors-des-etablissements 16,38 ; cabinets 59-72 | 145 / 46 | 7 003 | 473 (45) |
| Comptes | `societe/comptes.md` | L04, L12, L47 | comptes-et-equipe 16-18,32-47,56-69,76-91,95-101 | 30 / 18 | 17 077 | 78 (6) |
| Transmission de la propriété | `societe/transmission-de-la-propriete.md` | L12 | comptes-et-equipe 102-108 | 3 / 3 | 2 695 | 4 (4) |
| Vérification | `societe/verification.md` | L09, L11, L107 | inscription-et-verification 18,24-46,51-62 | 28 / 20 | 9 758 | 90 (53) |
| Identité | `societe/identite.md` | L11, L09, L10 | societe-et-etablissements 18-21,64-67,93-94,99-104 | 15 / 6 | 5 027 | 22 (0) |
| Établissements, Coordonnées | `societe/etablissements.md` | L11, L09, L33, L106, L03 … | activites-et-limites 18-63 ; inscription-et-verification 76-78 ; societe-et-etablissements 22-53,95-98,105-110 | 57 / 27 | 23 489 | 369 (4) |
| Paramètres fiscaux, territoires | `societe/parametres-fiscaux.md` | L10, L35, L16, L11 | lois-a-relire 27-38 ; societe-et-etablissements 56-63,68-92 ; territoires-et-ventes-hors-de-france 15-44 ; tva-exigible-et-regimes 59-96 | 87 / 22 | 40 754 | 155 (5) |
| Fournisseurs | `societe/fournisseurs.md` | L14 | catalogue 84-106 ; lois-a-relire 40-42 | 61 / 21 | 6 936 | 551 (9) |
| Stock et occasions | `societe/stock-et-occasions.md` | L78 | achats-et-stock 72-95,115 | 40 / 21 | 10 876 | 317 (40) |
| Charges, notes de frais, véhicules | `societe/charges.md` | L34, L40, L100 | charges-et-tva 12-80,83-95 ; facture-electronique 124 ; lois-a-relire 108-112 | 126 / 40 | 27 937 | 1083 (62) |
| TVA | `societe/tva.md` | L35, L22, L23 | charges-et-tva 82 ; declaration-de-tva 12-25 ; emails-audit-fichiers 81 ; tva-exigible-et-regimes 14-57 | 39 / 20 | 15 610 | 72 (37) |
| Déclaration de TVA (CA3) | `societe/declaration-ca3.md` | L60, L35 | declaration-de-tva 26-74 ; lois-a-relire 114-117 | 19 / 8 | 21 928 | 41 (19) |
| Crédit de TVA et prorata | `societe/credit-de-tva-et-prorata.md` | L35 | charges-et-tva 81 ; prorata-et-credit-de-tva 12-49 | 20 / 3 | 11 768 | 28 (7) |
| Guichet unique OSS | `societe/guichet-unique-oss.md` | L45 | guichet-unique-oss 14-111 ; lois-a-relire 136-138 | 10 / 3 | 26 327 | 22 (6) |
| Facture électronique | `societe/facture-electronique.md` | L39, L38, L40 | facture-electronique 14-27,29-36,64-70,74-99,110-123 ; lois-a-relire 123-125 ; tableau-de-bord 61-64 | 39 / 7 | 23 382 | 56 (2) |
| Journal d’audit | `societe/journal-d-audit.md` | L05, L38, L51, L83, L84 | emails-audit-fichiers 38-43,45-53 ; lois-a-relire 23-25 | 21 / 10 | 5 534 | 45 (7) |
| Banque, Lettrage | `societe/banque.md` | L82, L37, L103 | comptabilite-cloture-banque-et-tresorerie 34-46 ; comptabilite 64 ; integrations-et-paiement-en-ligne 48,66,68 | 45 / 14 | 6 891 | 119 (29) |
| Trésorerie | `societe/tresorerie.md` | L36 | comptabilite-cloture-banque-et-tresorerie 48-50,54 | 6 / 3 | 1 867 | 10 (2) |
| Impôts et taxes | `societe/impots-et-taxes.md` | L36 | comptabilite-cloture-banque-et-tresorerie 51-53 | 13 / 5 | 969 | 15 (2) |
| Rémunérations | `societe/remunerations.md` | L04, L71 | comptes-et-equipe 70-71 ; missions-du-cabinet 24 | 21 / 8 | 1 039 | 32 (3) |
| Associés et dividendes | `societe/associes-et-dividendes.md` | L72 | missions-du-cabinet 33,37-42,49 | 19 / 5 | 4 854 | 34 (3) |
| Tenue de l’exercice | `societe/tenue-de-l-exercice.md` | L102, L21, L104 | cabinet-hors-des-etablissements 44 ; comptabilite-cloture-banque-et-tresorerie 24-28 ; comptabilite 12-13,15-23,78 | 24 / 5 | 9 221 | 49 (4) |
| Livre des recettes, Registre des achats | `societe/livres-du-micro-entrepreneur.md` | L105 | regime-micro-et-reel 12-35 | 7 / 2 | 10 199 | 7 (1) |
| Écritures, Grand livre, Balance | `societe/ecritures-et-livres.md` | L37, L36, L102 | comptabilite-cloture-banque-et-tresorerie 55-61 ; comptabilite 24-63,65-70,77 ; lois-a-relire 193-196 | 51 / 10 | 22 946 | 154 (33) |
| Immobilisations | `societe/immobilisations.md` | L104 | comptabilite-cloture-banque-et-tresorerie 33 | 11 / 2 | 967 | 23 (2) |
| Contrôles | `societe/controles.md` | L104 | comptabilite-cloture-banque-et-tresorerie 47 | 2 / 1 | 836 | 5 (4) |
| Clôture de l’exercice | `societe/cloture-de-l-exercice.md` | L104 | comptabilite-cloture-banque-et-tresorerie 12-23,29-32 ; comptabilite 79 | 26 / 5 | 7 041 | 35 (7) |
| Fichier des écritures | `societe/fichier-des-ecritures.md` | L37 | comptabilite 14,71-76 ; lois-a-relire 119-121 | 11 / 2 | 2 950 | 12 (1) |
| Données personnelles, Après votre départ | `societe/donnees-personnelles.md` | L80, L05 | donnees-personnelles 16-35,40-51,54-62,64 ; lois-a-relire 166-168 ; outillage 76 ; tableau-de-bord 54-57 | 63 / 17 | 15 522 | 150 (7) |
| Intégrations | `societe/integrations.md` | L82 | integrations-et-paiement-en-ligne 23-31,54-55,67,69 | 17 / 4 | 12 505 | 27 (2) |
| Abonnement | `societe/abonnement.md` | L83, L21, L11, L90 | abonnements-formules 33-41,47-52 ; abonnements 15,19-83,87-94,96 ; cabinets 97 ; lois-a-relire 178-183 ; societe-et-etablissements 54-55 ; tableau-de-bord 59 | 76 / 23 | 41 571 | 161 (27) |
| Formules et fonctions | `societe/formules-et-fonctions.md` | L90, L83, L09, L48, L84 | abonnements-formules 19-24,26-32,42-46 ; abonnements 97 ; administration-de-l-editeur 32 | 10 / 5 | 13 867 | 35 (23) |
| Assistance de PILIQI, Aide et contact | `societe/assistance.md` | L84 | administration-de-l-editeur 44 | 14 / 4 | 222 | 21 (10) |
| Vue de l’expert-comptable déclaré | `societe/expert-comptable-declare.md` | L50, L48 | cabinet-hors-des-etablissements 37 ; cabinets 15-16,73-95 ; comptes-et-equipe 48 | 39 / 14 | 11 509 | 129 (32) |

### Espace du cabinet

| Partie | Fichier | Lots | Lignes sources | Écrans | Taille | Boutons (autre partie) |
| --- | --- | --- | --- | --- | --- | --- |
| Accueil | `cabinet/accueil.md` | L46, L69, L71 | tableau-de-bord 50-53,90-91 | 42 / 20 | 2 933 | 593 (382) |
| Dossiers, Portefeuille, Nouveau dossier, onglet Fiche | `cabinet/dossiers.md` | L48, L49, L70, L47, L80 | cabinet-hors-des-etablissements 39-40 ; cabinets 37-38,41-58,96 ; equipe-du-cabinet 49-51,59-65,71-77 | 53 / 18 | 18 183 | 318 (97) |
| Juridique (menu et onglet) | `cabinet/juridique.md` | L72, L68 | lois-a-relire 152-155,161-164 ; missions-du-cabinet 32,34-36,50 | 18 / 5 | 4 345 | 116 (63) |
| Échéancier | `cabinet/echeancier.md` | L66 | production-comptable-du-cabinet 31-34 | 7 / 3 | 2 746 | 31 (9) |
| Échanges (Messagerie et onglet) | `cabinet/echanges.md` | L52, L49, L56, L70 | cabinet-hors-des-etablissements 36,41 ; echanges-cabinet-client 15-29 | 32 / 8 | 9 567 | 209 (109) |
| Synthèse | `cabinet/synthese.md` | L84 | administration-de-l-editeur 60 | 17 / 5 | 207 | 108 (67) |
| Suivi des pièces (onglet Pièces) | `cabinet/suivi-des-pieces.md` | L56 | emails-audit-fichiers 34 ; facture-electronique 28 ; production-comptable-du-cabinet 23-24 | 13 / 2 | 776 | 92 (45) |
| Ventes et achats, Stock et occasions | `cabinet/ventes-et-achats.md` | L49 | cabinet-hors-des-etablissements 15,17-35 ; cabinets 17 | 45 / 9 | 12 379 | 342 (129) |
| Charges et TVA (onglets) | `cabinet/charges-et-tva.md` | — (aucune règle propre) | — (renvois) | 50 / 7 | 0 | 323 (138) |
| Banque | `cabinet/banque.md` | L76 | production-comptable-du-cabinet 27 | 25 / 6 | 721 | 233 (115) |
| Écritures, Comptes, Lettrage | `cabinet/ecritures-et-comptes.md` | L53, L54, L55 | cabinet-hors-des-etablissements 42 ; lois-a-relire 148-150 ; production-comptable-du-cabinet 15-22 | 60 / 14 | 3 944 | 508 (195) |
| Contrôles, feuille maîtresse | `cabinet/controles-et-revision.md` | L47, L55, L63 | methodes-du-cabinet 38-55 | 40 / 7 | 6 399 | 206 (106) |
| Clôture, FEC, livrables | `cabinet/cloture.md` | L67, L65, L68 | production-comptable-du-cabinet 25-26,35-39 | 18 / 5 | 3 869 | 192 (67) |
| Paie et DSN | `cabinet/paie-et-dsn.md` | L71 | cabinet-hors-des-etablissements 43 ; lois-a-relire 157-159 ; missions-du-cabinet 18-23,25-31 | 25 / 8 | 5 614 | 193 (109) |
| Conseil et IS, 2035, foyer fiscal | `cabinet/conseil-et-is.md` | L73, L74 | missions-du-cabinet 43-48 | 26 / 6 | 4 496 | 132 (79) |
| Mission | `cabinet/mission.md` | L48, L47, L55, L63, L71 | equipe-du-cabinet 66-70 ; methodes-du-cabinet 60-61 ; missions-du-cabinet 15-17 | 17 / 5 | 5 501 | 133 (86) |
| Équipe (Membres et équipes) | `cabinet/equipe.md` | L47 | cabinets 36,98 ; equipe-du-cabinet 15-48,54-58 ; lois-a-relire 144-146 | 24 / 5 | 14 516 | 66 (4) |
| Identité du cabinet | `cabinet/identite-du-cabinet.md` | L46 | cabinets 24-29 | 5 / 3 | 1 535 | 9 (5) |
| Vérification du cabinet | `cabinet/verification-du-cabinet.md` | L46 | cabinets 18-23,30-35 ; lois-a-relire 140-142 | 24 / 7 | 5 257 | 28 (0) |
| Honoraires (à facturer, Mon temps) | `cabinet/honoraires-et-temps.md` | L69 | production-comptable-du-cabinet 28-30 | 12 / 3 | 1 696 | 20 (1) |
| Journal d’audit, Journal des dossiers | `cabinet/journaux-d-audit.md` | L51 | emails-audit-fichiers 44 | 8 / 5 | 341 | 49 (24) |
| Méthodes du cabinet | `cabinet/methodes-du-cabinet.md` | L47, L55, L63, L102 | equipe-du-cabinet 52-53 ; lois-a-relire 198-202 ; methodes-du-cabinet 15-37,56-59 | 42 / 1 | 14 037 | 54 (4) |

### Espace de l’éditeur

| Partie | Fichier | Lots | Lignes sources | Écrans | Taille | Boutons (autre partie) |
| --- | --- | --- | --- | --- | --- | --- |
| Tableau de bord | `editeur/tableau-de-bord.md` | L84 | administration-de-l-editeur 14,18,75 ; lois-a-relire 185-187 | 5 / 3 | 3 045 | 8 (8) |
| Sociétés, suspension, révocation | `editeur/societes.md` | L84 | administration-de-l-editeur 54-59,83-88 | 76 / 10 | 2 515 | 57 (19) |
| À traiter | `editeur/a-traiter.md` | L107, L84 | administration-de-l-editeur 61-64,89,91 | 12 / 3 | 1 182 | 20 (8) |
| Récupérations, transfert forcé | `editeur/recuperations.md` | L84 | administration-de-l-editeur 47-53,95-96 | 35 / 15 | 3 410 | 90 (31) |
| Ouvertures (accès aux données) | `editeur/ouvertures.md` | L84 | administration-de-l-editeur 40-43,45-46,90 | 20 / 4 | 2 631 | 25 (4) |
| Abonnements | `editeur/abonnements.md` | L84 | abonnements 85 ; administration-de-l-editeur 97 | 4 / 1 | 1 212 | 7 (2) |
| Attestations | `editeur/attestations.md` | L84 | administration-de-l-editeur 67 | 4 / 1 | 234 | 6 (1) |
| Violations et demandes | `editeur/violations-et-demandes.md` | L80, L84, L82, L107 | administration-de-l-editeur 65-66,98 ; developpement 56-57 ; donnees-personnelles 36,63 ; integrations-et-paiement-en-ligne 65 | 6 / 1 | 2 932 | 13 (1) |
| Journal de l’éditeur | `editeur/journal-de-l-editeur.md` | L84 | administration-de-l-editeur 36-39,92,94 | 5 / 1 | 2 214 | 1 (1) |
| Opérateurs | `editeur/operateurs.md` | L84 | administration-de-l-editeur 20-31,33-35,72-73 | 12 / 2 | 8 891 | 17 (4) |
| Journaux du système, Statistiques | `editeur/journaux-et-statistiques.md` | L84 | administration-de-l-editeur 68-71,93 | 4 / 2 | 1 015 | 3 (2) |
| Maintenances | `editeur/maintenances.md` | L87 | administration-de-l-editeur 76-81 | 13 / 2 | 1 951 | 87 (63) |

### Site public

| Partie | Fichier | Lots | Lignes sources | Écrans | Taille | Boutons (autre partie) |
| --- | --- | --- | --- | --- | --- | --- |
| Présentation et tarifs | `site-public/presentation.md` | L110 | abonnements 95 ; nouveau-piliqi 27,37-40 ; outillage 74 | 0 / 0 | 3 068 | 0 (0) |
| Pages légales, sous-traitants, traceurs | `site-public/pages-legales.md` | L80, L83, L88 | abonnements-formules 53 ; donnees-personnelles 37-39,52 ; lois-a-relire 189-191 | 6 / 3 | 3 466 | 41 (14) |
| Démonstration publique | `site-public/demonstration.md` | L88, L80, L01, L84 | administration-de-l-editeur 74 ; demonstration 15-39 ; nouveau-piliqi 28 | 0 / 0 | 4 970 | 0 (0) |

## 3. Fichiers communs

Seules les règles qui valent pour toutes les parties : isolation, sécurité, calculs, écrans, plus l’outillage et l’organisation du travail.

| Fichier | Ce qu’il garde | Lots | Lignes sources | Taille |
| --- | --- | --- | --- | --- |
| `commun/isolation.md` | Isolation : lectures permises hors portée, unicités voulues dans tout le logiciel, liens secrets | L03, L48, L09, L10, L50 | developpement 30-31 ; isolation-et-lectures 19-98 | 26 741 |
| `commun/isolation-cabinets.md` | Isolation : lectures des cabinets et entre cabinets et sociétés | L48, L49, L52 | isolation-cabinets 17-83 | 27 660 |
| `commun/isolation-espace-de-la-societe.md` | Isolation : lectures de l’espace de la société | L36, L10, L28, L29, L34 … | isolation-espace-de-la-societe 21-73 | 24 421 |
| `commun/developpement-et-securite.md` | Repartir de zéro, semis, vérification de l’isolation, types, sécurité, API refusée | L01, L03, L05, L08, L84 | api-et-webhooks 16 ; developpement 16-29,32,38-49 | 4 903 |
| `commun/demandes-repetees.md` | Jeton unique de chaque geste de la liste, journal de ces gestes | L08, L21, L24, L25, L31 … | demandes-repetees 14-37 ; paiements-et-avoirs 91 | 20 163 |
| `commun/calculs.md` | Centimes entiers, calcul unique ligne par ligne, montants enregistrés jamais recalculés | L16, L01 | lois-a-relire 44-50 ; prix-et-tva 15-18,144-147 | 2 863 |
| `commun/ecrans-et-gestes.md` | Écrans, gestes, pages de refus et d’erreur, menu du compte, cloche, palette, impression, langue, accessibilité ; menus de référence | L06, L108, L46, L07, L08 … | cabinets 39-40 ; catalogue 69 ; ecrans 13-89,92-106 | 35 567 |
| `commun/versions-des-regles-fiscales.md` | Règles fiscales datées et « Veille et mises à jour » (même écran dans la société, le cabinet et chez l’expert-comptable déclaré) | L06 | developpement 50-55 ; ecrans 90-91 | 2 921 |
| `commun/vitesse-et-tables-de-totaux.md` | Lectures de chaque écran, tables de totaux, contrôle de chaque nuit, index | L91, L06, L17, L21, L29 … | achats-et-stock 66 ; developpement 34-36 ; vitesse-et-tables-de-totaux 12-96 | 34 147 |
| `commun/emails-audit-et-fichiers.md` | Mécanique des e-mails, du journal d’audit et des fichiers reçus | L08, L27, L05, L11, L24 … | comptes-et-equipe 94 ; emails-audit-fichiers 14-17,22-27,29-33,77-80,83-106 | 14 895 |
| `commun/conservation.md` | Conservation de dix ans, liste fermée des effacements | L09, L05, L80, L07, L79 … | caisse-et-clotures 111 ; conservation-et-effacements 14-52 ; emails-audit-fichiers 108-123 | 14 794 |
| `commun/outillage.md` | Paquets, versions, PostgreSQL, heures et fuseaux, tests, déploiement, Laravel Boost | L01, L02, L109, L08, L20 … | emails-audit-fichiers 35-36 ; laravel-boost/laravel-boost 7-139 ; lois-a-relire 19-21 ; outillage 23-73,75,78-80 | 24 705 |
| `commun/organisation.md` | Agents, CI, commits, questions, notes, maquette et cahier, lois à relire (méthode) | L01, L88, L06, L85 | demonstration 12-13 ; lois-a-relire 10-17 ; nouveau-piliqi 10-26,29-36,41 ; organisation-du-travail 11-65 | 24 384 |

## 4. Un écran dans le fichier de sa partie

Chaque fichier de partie a deux moitiés : ses règles, puis ses écrans. Un écran y est un code de la maquette (un écran de galerie) ; ses pages sont ses états ; une fenêtre qui s’ouvre sur lui et la page qui suit un geste sans quitter la partie restent sous lui. Pour chaque écran :

- la ligne de titre : code, nom, partie du menu ou onglet qui l’ouvre ;
- « Pages » : chaque page (ses quatre images vont avec elle), copies rattachées entre parenthèses ;
- « Sur place » : chaque geste qui ne change que l’affichage (filtre, onglet, tri, « Afficher N de plus », menu « ⋯ », fenêtre), avec ce qu’il montre ;
- « Suites dans la partie » : chaque bouton qui mène à un autre écran de la même partie, avec la page visée ;
- « Vers une autre partie » : le bouton, l’écran visé et le fichier de sa partie ;
- « Hors » : bouton désactivé dans le dessin, écran à dessiner, ou dessiné ailleurs sans lien.

Le menu et l’en-tête (recherche Ctrl K, cloche, menu du compte) ne se répètent pas : ils s’écrivent une fois par espace dans `commun/ecrans-et-gestes.md`, avec les menus de référence.

Exemple, `cabinet/suivi-des-pieces.md`, onglet « Pièces » d’un dossier (données de `boutons-par-ecran.tsv`) :

> **R16.3 · Pièces** — onglet « Pièces » d’un dossier.
> - Pages : `images-module-16/R16.3-pieces-tenue-par-mon-cabinet`, `-tenue-dans-piliqi`, `-assistante`, `-sans-signataire` ; et ses fenêtres et suites `N16.3-…` (9 pages : choix de l’écriture ou de l’opération bancaire, avant et après ; pièce classée sans écriture, avant et après ; pièce rejetée ; frais importés en charge ; liste après la validation du lot).
> - Sur place : « À traiter », « Comptabilisées », « Rejetées », « Classées », « Toutes » filtrent la liste ; « Joindre à une écriture », « Joindre à une opération bancaire », « Classer sans écriture » ouvrent leur fenêtre N16.3 sur la pièce ; dans la fenêtre, « Annuler » la ferme (R16.3) et le bouton qui confirme montre la liste après le geste (N16.3).
> - Suites dans la partie : « Rejeter » → N16.3, pièce rejetée (filtre « Rejetées ») ; « Importer en charge » → N16.3, frais importés en charge ; « Valider les 12 propositions prêtes » → N16.3, liste après la validation du lot.
> - Vers une autre partie : « Valider l’écriture » → N16.6, fiche d’une écriture (`cabinet/ecritures-et-comptes.md`) ; « Rapprocher aussi l’opération bancaire » → R16.4, banque (`cabinet/banque.md`) ; « Poser une question » → N15.2, nouvelle demande au client (`cabinet/echanges.md`) ; onglets du dossier : Synthèse → R16.1 (`cabinet/synthese.md`), Fiche → R16.2 (`cabinet/dossiers.md`), Ventes et achats → R14.1 (`cabinet/ventes-et-achats.md`), Charges → R14.2 et TVA → R17.1 (`cabinet/charges-et-tva.md`), Banque → R16.4, Écritures → R16.5 et Comptes → R16.6, Contrôles → R17.2, Paie et DSN → R18.2, Conseil et IS → R18.1, Mission → R17.4, Échanges → R15.1, chacun dans le fichier de sa partie.
> - Hors : aucun.

Sur la page « tenue dans PILIQI », la maquette cliquable n’a pas relié les onglets du dossier (geste d’affichage, aucune page pour cet état) : le fichier les écrit une fois, avec l’écran visé, pour tous les états.

Taille (estimée sur `boutons-par-ecran.tsv`) : les règles et les écrans d’une même partie dépassent 40 000 caractères dans 11 fichiers (`societe/charges`, `commun/ecrans-et-gestes`, `etablissement/factures-d-achat`, `etablissement/livre-de-police`, `societe/abonnement`, `etablissement/factures`, `societe/parametres-fiscaux`, `societe/tableau-de-bord`, `etablissement/produits`, `societe/etablissements`, `etablissement/tableau-de-bord`). Leurs écrans vont alors dans un second fichier, `<partie>-ecrans.md`, qui se partage encore par groupe d’écrans s’il dépasse lui-même 40 000 caractères (`societe/charges`, environ 47 000).

## 5. Cas difficiles

1. **Une fonction montrée dans plusieurs espaces.** Ses règles et ses écrans vont dans le fichier de l’espace qui tient sa donnée, celui de son premier lot ; les autres menus nomment ce fichier.
   - « Fournisseurs » du panneau : `societe/fournisseurs` (16 écrans).
   - « Charges de l’établissement », « Mes notes de frais », véhicules du profil : `societe/charges` (38 écrans).
   - « Les caisses » de la société : `etablissement/caisses-et-clotures` (4 écrans).
   - « Télécharger les documents » des quatre espaces : `etablissement/telecharger-les-documents` (30 écrans, règles de `emails-audit-fichiers` 55-76, L28).
   - « Données personnelles » et « Abonnement » du panneau et du cabinet : `societe/donnees-personnelles`, `societe/abonnement`.
   - « Coordonnées » du panneau : `societe/etablissements`.
   - « Veille et mises à jour » : `commun/versions-des-regles-fiscales` (même écran partout).
2. **La vue de l’expert-comptable déclaré** (115 écrans). Ses entrées propres (Bonjour, Ventes et achats, Échanges, Pièces, Justificatifs, La société : 39 écrans) vont dans `societe/expert-comptable-declare`. Ses 76 autres écrans vont dans la partie de leur fonction (Charges 15, TVA et CA3 15, Associés 8, Banque 6, écritures 6, Rémunérations 4, Impôts 2, Contrôles 1, profil 13, téléchargement 3, cadre 3) : c’est le même écran, vu par un autre compte.
3. **Le côté client du cabinet.** Le sous-menu « Cabinet comptable » de la société (Messages, Documents, Déclarations, Paie, Juridique, Mission et honoraires, Le dossier vu par le cabinet, Liaison et partage) a 145 écrans, avec l’invitation du cabinet, dans `societe/mon-cabinet`. Les règles de la paie, du juridique et de la mission restent dans `cabinet/paie-et-dsn`, `cabinet/juridique`, `cabinet/mission` ; `mon-cabinet` y renvoie.
4. **« Charges et TVA » du cabinet** a 50 écrans mais aucune ligne de règle propre : ses règles sont celles des charges et de la TVA de la société (`societe/charges`, `societe/tva`, `societe/declaration-ca3`, qui porte déjà le lot L60 « TVA du dossier »). Le fichier tient ses écrans et ses renvois.
5. **Règles qui servent plusieurs parties d’un même espace.**
   - Le calcul des ventes (`prix-et-tva`) sert la caisse, les devis, les factures et les avoirs : `etablissement/calcul-des-ventes`, partie sans écran ni menu, à laquelle les parties de vente renvoient.
   - De même `etablissement/ventes-hors-de-france` (`territoires` 46 et suivantes).
   - Le reste de `prix-et-tva` (centimes, calcul unique) va dans `commun/calculs`.
6. **Listes de lectures permises** (`isolation-*`) : chaque ligne concerne une partie, mais la liste se relit à chaque requête qui contourne une portée. Elles restent communes, entières.
7. **Effacements** : la liste fermée des effacements reste une seule liste, dans `commun/conservation` ; une partie ne crée pas d’effacement hors de cette liste.
8. **Pages des dossiers de copies sans originale** (80) : `1b` (18), `1d` (50, dont les menus REF et NC1 à NC3) et `26b` (12) sont gardées comme écrans et marquées. Les versions `2c` et `2d` de même nom gardent `2d` ; les 44 pages `-v2` de `2b` se rattachent à leur originale de `images-module-2`.
9. **Écrans à dessiner** : `etablissement/restauration`, `site-public/presentation` et `site-public/demonstration` ont des règles mais aucun écran dans la maquette.

## 6. Points à soumettre à l’éditeur

Pour chaque point, l’option a est la recommandation.

1. **Noms de l’espace du cabinet** (« Dossiers, Suivi des pièces, Ventes et achats, Charges et TVA, Paie et DSN, Juridique, Clôture, Échanges, Équipe, Honoraires »).
   - a) Correspondance avec le menu et les onglets :
     - Dossiers = Dossiers, Portefeuille, Nouveau dossier et l’onglet Fiche ;
     - Suivi des pièces = l’onglet « Pièces » ; la vue « Suivi des pièces » de « Ventes et achats » reste dans Ventes et achats, dont elle est une vue (`cabinet-hors-des-etablissements` 23) ;
     - Charges et TVA = les onglets Charges et TVA ;
     - Clôture, qui n’a pas d’onglet = les écrans de clôture, FEC, liasse et livrables, pris des onglets Contrôles, Écritures, Synthèse et Mission ;
     - Équipe = Membres et équipes ;
     - Honoraires = Honoraires à facturer et Mon temps ;
     - en plus : Synthèse, Banque, Écritures et comptes, Contrôles et révision, Conseil et IS, Mission, Échéancier, Accueil, Identité, Vérification, Journaux d’audit, Méthodes du cabinet.
   - b) Suivi des pièces prend aussi la vue « Suivi des pièces » de Ventes et achats.
2. **Fonction montrée dans plusieurs espaces** (cas 1).
   - a) Un fichier, dans l’espace qui tient la donnée.
   - b) Un fichier par espace qui la montre.
3. **Expert-comptable déclaré** (cas 2).
   - a) Ses écrans d’une fonction de la société vont dans la partie de cette fonction.
   - b) Tous ses écrans vont dans `societe/expert-comptable-declare`.
4. **Côté client du cabinet** (cas 3).
   - a) `societe/mon-cabinet`, avec renvois aux règles du cabinet.
   - b) Ses écrans vont dans les parties du cabinet (Paie avec `cabinet/paie-et-dsn`…).
5. **Fichiers communs.**
   - a) Les 13 du tableau 3, dont `vitesse-et-tables-de-totaux` et `demandes-repetees`, qui valent pour chaque lot.
   - b) Les sections par module de `vitesse-et-tables-de-totaux` vont dans la partie de leur module.
6. **Parties sans entrée de menu** (calcul des ventes, ventes hors de France, restauration, transmission de la propriété, formules et fonctions).
   - a) Ce sont des parties.
   - b) Chacune se fond dans la partie du menu qui l’ouvre (restauration dans la caisse, transmission dans les comptes, formules dans l’abonnement).
7. **Limite de 40 000 caractères.**
   - a) Une partie trop grosse se partage :
     - `societe/abonnement` (41 571 caractères) en « abonnement et factures de PILIQI » et « paiement, impayé, suspension, résiliation, réactivation » ;
     - `societe/parametres-fiscaux` (40 754 caractères) en « régime et exigibilité de la TVA » (`tva-exigible-et-regimes`) et « territoires et réglages communs » (`territoires` 15-45, `societe-et-etablissements`) ;
     - les écrans d’une partie qui ne tiennent pas avec ses règles vont dans `<partie>-ecrans.md`.
   - b) Un dossier par partie (`regles.md`, `ecrans.md`).
8. **Pages hors du compte.**
   - a) Les 83 pages retirées de leur galerie (68 de la partie 22, API refusée ; 10 de la partie 23 ; 5 de la partie 19, transferts entre établissements) ne se rangent pas.
   - b) Elles se rangent marquées « retirée ».
9. **Pages sans originale et versions** (cas 8).
   - a) Elles restent comme dit au cas 8.
   - b) L’éditeur désigne pour chaque `-v2` de `2b` la version acceptée.
10. **Écrans de refus et d’erreur.**
    - a) La page de refus propre à un écran (« page introuvable hors de l’équipe ») reste avec son écran.
    - b) Toutes les pages de refus vont dans `commun/ecrans-et-gestes`.
11. **En-têtes des fichiers actuels** (624 lignes : `paths`, introductions, « X est dans Y »).
    - a) Ils disparaissent ; chaque nouveau fichier a ses `paths` et une ligne qui dit sa partie, ses lots et ses écrans.
    - b) Ils se gardent en renvois.
12. **Lots qui servent plusieurs parties** (L04, L21, L48…).
    - a) Chaque lot nomme le fichier de sa partie principale et les autres fichiers qu’il applique (tableau 4.2 du plan).
    - b) Un lot qui touche deux parties se coupe en deux.
13. **Écran accepté sans page retrouvée** : 078 « Stock et occasions · Dépôt-vente » (route `{"v":"fin","t":"stock","x":"dep"}`).
    - a) Il se range dans `societe/stock-et-occasions`, à dessiner avant son lot (L78).
    - b) L’éditeur indique la page de la maquette en cours qui le remplace.
