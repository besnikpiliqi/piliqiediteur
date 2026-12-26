---
paths:
  - "app/Domain/TableauDeBord/**"
  - "app/Filament/App/**/*{TableauDeBord,Widget,AFaire}*"
  - "app/Policies/*{TableauDeBord,Widget,AFaire}*"
  - "tests/**/*{TableauDeBord,Widget,AFaire}*"
  - "app/Filament/App/**/Widgets/**"
  - "app/Domain/Facturation/**/*ChiffreDAffaires*"
  - "**/*{TableDeTotaux,RegistreDesTotaux,VerifierTotaux,CompteursDesListes}*"
---
# Tableau de bord de l'établissement · données

Annexe de `tableau-de-bord.md`, sections 3 et 4. Toute lecture se fait dans la portée de la session, l'établissement (`EtablissementScope`) ou sa société (`SocieteScope`), par le lecteur que fournit la partie qui tient la table : le lecteur d'une table de totaux (contrat `TableDeTotaux` de L91), `TvaDeLaPeriode`, ou la source d'une entrée de l'« À faire » (contrat de `commun/a-faire`). Aucune requête de cette partie sur la table d'une autre (`organisation-du-travail.md`, plan par partie), aucune lecture hors portée, aucune relecture des documents pour un total. Les chiffres et graphiques sont des montants agrégés (`vitesse-et-tables-de-totaux.md:94`), limités aux colonnes nommées, dans la forme que `isolation-espace-de-la-societe.md:60` donne aussi à l'espace de la société ; seule exception de lecture d'une autre portée : les questions du comptable, table du lien, par `isolation-cabinets.md:82`–`83`.

## Blocs

| Bloc | Qui le voit | Fonction | Source (partie) | Règle |
|---|---|---|---|---|
| « Bonjour » et rôle | tout compte | forfait | affectation du compte | `tableau-de-bord.md:16` |
| Raccourcis « Caisse », « Nouvelle facture », « Nouveau devis », « Facture d'achat » | chacun selon la garde de son geste ; ni « Caisse » ni « Nouvelle facture » au propriétaire sans « Je vends moi-même ici » ; « Facture d'achat » avec « Revente d'articles » | forfait | aucune lecture | `tableau-de-bord.md:26` ; `comptes-et-equipe.md:33` ; `activites-et-limites.md:44` |
| « Aujourd'hui » | qui voit les factures ; pour qui ne voit que les siennes, ses ventes, ses encaissements et « Ma caisse » | forfait | `totaux_ventes_jour` (factures), `totaux_encaissements_jour` (paiements), relevés (les-caisses) | `tableau-de-bord.md:27`, `:28` |
| « Honoraires » (établissement d'un cabinet, à la place) | qui y voit les factures | forfait du cabinet | `totaux_ventes_jour` (facturé du jour net des avoirs, nombre de factures), `totaux_encaissements_jour` (encaissé par mode), `totaux_a_encaisser` (factures en retard, retard calculé à la lecture) ; sans ticket, panier ni caisse | `tableau-de-bord.md:27` ; `cabinets.md:102` |
| Chiffre d'affaires ou « Mes ventes » : semaine, mois, année | qui voit les factures ; vendeur : les siennes | forfait | `totaux_ventes_jour` (factures) | `tableau-de-bord.md:29` |
| « À faire », « À surveiller » | chacun ce qu'il peut faire ; l'équipe pour propriétaire, responsables, administrateurs qui voient ces documents | forfait ; une entrée d'une fonction suit sa garde | source de chaque entrée (« Entrées » ci-dessous) | `tableau-de-bord.md:16`–`24` |
| Dernières ventes | qui voit les factures ; vendeur : les siennes | forfait | `factures` (factures) | `tableau-de-bord.md:30` |
| Factures à encaisser | `tableau-de-bord.md:34`–`36` | forfait | `totaux_a_encaisser`, nature facture (paiements) ; lignes : `factures` | `vitesse-et-tables-de-totaux.md:34` |
| Retenues à encaisser (E8.10, N9.8) | qui voit les factures, dans un établissement « Chantiers » | forfait | `totaux_a_encaisser`, nature retenue ; la part échue se calcule à la lecture, jamais en retard avant l'échéance | `tableau-de-bord.md:34`, `:39` ; `vitesse-et-tables-de-totaux.md:34` |
| Stock à surveiller (E5.11, E19.5) : valeur du stock, en rupture, sous le seuil, liste | qui voit les achats, avec « Revente d'articles » | forfait | `totaux_stock_jour`, `produits` (produits) | `tableau-de-bord.md:31` ; `activites-et-limites.md:44` |
| Avoirs non utilisés | qui voit les avoirs | forfait | `totaux_avoirs_ouverts` (avoirs) | `tableau-de-bord.md:65`, `:66` |
| Quatre chiffres clés, filtres, dix-neuf graphiques | propriétaire ; administrateur et responsable cochés « Tableau de bord : voir les graphiques » ; jamais vendeur ni observateur ; dans l'établissement d'un cabinet, son propriétaire et le membre coché | « Chiffres clés » ; établissement d'un cabinet : sans elle (point ouvert 6) | « Chiffres clés et graphiques » ci-dessous | `tableau-de-bord.md:84`, `:86` ; `abonnements-formules.md:24`, `:31` |

Un compte d'un cabinet lié et l'expert-comptable déclaré n'ouvrent jamais le panneau (`tableau-de-bord.md:33`) : aucun bloc ne leur est montré.

## Fonction × bloc

| Fonction prise | Ce qui change sur ce tableau de bord |
|---|---|
| forfait seul | tous les blocs du haut, l'« À faire », le chiffre d'affaires de la semaine, du mois et de l'année (`tableau-de-bord.md:25`) ; aucun chiffre clé ni graphique |
| « Chiffres clés » | quatre chiffres clés, filtres, dix-neuf graphiques, marge brute, meilleurs produits (`abonnements-formules.md:24`) |
| « TVA en temps réel » | sans elle, la TVA du mois se cache (`abonnements-formules.md:44`) : chiffre clé et graphique de la TVA avec « Chiffres clés » et « TVA en temps réel » (point ouvert 5) |
| « Trésorerie », « Charges », « Comptabilité », « Stockage » | rien ici (pages de l'espace de la société) |
| « Votre comptable » | entrée « Questions de votre comptable » quand un cabinet lié ou l'expert-comptable déclaré pose une question (`abonnements-formules.md:28`) |
| « Paiement par lien » | entrées du paiement par lien de l'établissement (`tableau-de-bord.md:58`) |
| « Devis en ligne » | rien de plus : le raccourci « Nouveau devis » est du forfait |
| établissement d'un cabinet | le forfait, les fonctions et leurs gardes ne valent que pour une société « Entreprise » (`abonnements-formules.md:27`) ; chiffres clés et graphiques montrés tant que la page de son abonnement ne dit pas ce qu'il prend (`:31`, point ouvert 6) |

## Tables d'autres parties lues

Chaque ligne : dans la portée de la session, par le lecteur de la partie qui la tient.

| Table | Partie | Ce qui se lit | Bloc | Règle | Index |
|---|---|---|---|---|---|
| `totaux_ventes_jour` | etablissement/factures | HT et TTC nets des avoirs, nombres de tickets, de factures et d'avoirs, HT et TTC des avoirs, HT des particuliers et des professionnels, des articles et des services, HT et coût de sortie ; vendeur : ses lignes | « Aujourd'hui », CA ou « Mes ventes », chiffre clé du CA, graphiques des ventes | `vitesse-et-tables-de-totaux.md:22`, `:94` ; `tableau-de-bord.md:14`, `:27`, `:86` | `totaux_ventes_jour_cle_unique (etablissement_id, jour, vendeur_id)` |
| `totaux_ventes_taux_jour` | etablissement/factures | base et TVA nettes par taux, territoire et nature | graphique « par taux » | `vitesse-et-tables-de-totaux.md:24` | unicité (etablissement_id, jour, territoire, taux, nature) |
| `totaux_encaissements_jour` | etablissement/paiements | encaissé, contre-passé, crédit d'avoir utilisé, remboursé, dépôts de garantie, par mode ; vendeur : ses lignes | « Aujourd'hui », encaissements par mode, état des caisses | `vitesse-et-tables-de-totaux.md:26` ; `tableau-de-bord.md:27`, `:28`, `:66` | unicité (etablissement_id, jour, vendeur_id, mode) |
| `totaux_produits_jour`, `totaux_clients_jour` | etablissement/factures | quantité, HT, coût de sortie par produit ; HT net par client | meilleurs produits, meilleurs clients | `vitesse-et-tables-de-totaux.md:27` | unicités (etablissement_id, jour, produit_id), (etablissement_id, jour, client_id) |
| `totaux_achats_jour` | etablissement/factures-d-achat | HT des achats validés et des avoirs fournisseur, TVA déductible par taux, par fournisseur | chiffre clé des achats, achats, meilleurs fournisseurs | `vitesse-et-tables-de-totaux.md:28` ; `tableau-de-bord.md:71` | unicité (etablissement_id, jour, societe_id, fournisseur_id) |
| `totaux_stock_jour` | etablissement/produits | valeur à la fin du jour ; une ligne par jour qui a un mouvement | valeur du stock (bloc et graphique) | `vitesse-et-tables-de-totaux.md:30` | unicité (etablissement_id, jour) : dernière ligne au plus tard ce jour |
| `totaux_a_encaisser` | etablissement/paiements | nombre, restant dû, dont contre-passé, par vendeur, jour d'échéance, facture ou retenue ; retard calculé à la lecture | factures et retenues à encaisser, restant dû, ancienneté, entrée « en retard » | `vitesse-et-tables-de-totaux.md:34` ; `tableau-de-bord.md:34`–`36` | unicité (etablissement_id, vendeur_id, jour_echeance, nature) |
| `totaux_avoirs_ouverts` | etablissement/avoirs | nombre et montant restant | avoirs non utilisés, entrée | `vitesse-et-tables-de-totaux.md:35` ; `tableau-de-bord.md:65`–`66` | unicité (etablissement_id, avoir ou client) |
| `TvaDeLaPeriode` (lecture) | societe/tva | TVA collectée moins déductible ; période, report et CA3 seulement dans une société à un établissement | chiffre clé et graphique de la TVA | `tableau-de-bord.md:72`, `:85` ; point ouvert 23 | celles de societe/tva, filtrées par l'établissement |
| `factures_achat` validées, `lignes_achat` | etablissement/factures-d-achat | jour, produit, quantité, coût unitaire net en centimes ; nom actuel du produit | « Écart des prix d'achat », seul graphique qui lit des lignes | `tableau-de-bord.md:81`–`83` ; `vitesse-et-tables-de-totaux.md:94` | à demander (« Index à demander ») |
| `fournisseurs` (Société) | societe/fournisseurs | identifiant et seul nom, archivés compris, des fournisseurs des achats comptés | meilleurs fournisseurs | `isolation-espace-de-la-societe.md:60` (forme) | clé primaire (societe_id, id) |
| `factures` (tickets compris) | etablissement/factures | uuid, numéro, nom du client figé, `date_emission`, `cree_par`, TTC, statut, `restant_du`, `date_echeance` | dernières ventes (six), lignes à encaisser, brouillons, entrée « en retard » | `tableau-de-bord.md:20`, `:30`, `:34` | `factures_liste_idx (etablissement_id, date_emission DESC NULLS FIRST, id DESC)` ; vendeur : `factures_vendeur_idx (etablissement_id, cree_par, …)` ; brouillons : `factures_statut_idx (etablissement_id, statut, …)` ; `factures_a_encaisser_idx (etablissement_id, date_echeance, id) WHERE restant_du > 0 AND numero IS NOT NULL` |
| `devis` | etablissement/devis | uuid, numéro, statut, `date_validite`, `accepte_le` | entrées des devis | `tableau-de-bord.md:20` | à demander |
| `produits` | etablissement/produits | nom, référence, `stock_quantite`, `seuil_alerte` (≥ 0, jamais vide), `suivi_stock`, `dernier_comptage_le` ; nom actuel | stock à surveiller, inventaire, meilleurs produits | `tableau-de-bord.md:21`, `:31` | (etablissement_id, dernier_comptage_le) (`cahier/2`) ; stock à surveiller : à demander |
| `fiches_stock` | etablissement/produits | brouillons, dons sans attestation, dernier inventaire complet | entrées du stock | `tableau-de-bord.md:21` | (etablissement_id, complet, valide_le décroissant) ; partiels brouillon et don (`cahier/2`) |
| `clotures_caisse_personnelles` | etablissement/les-caisses | dernier `jusqu_au` de chaque `vendeur_id` | état des caisses, « caisses encore ouvertes », « Caisse à fermer » | `vitesse-et-tables-de-totaux.md:94` ; `caisse-et-clotures.md:84` ; point ouvert 9 | à demander |
| `clients` | etablissement/clients | nom ; dernière activité, nombre de documents des particuliers inactifs depuis 3 ans | meilleurs clients (à qui voit les fiches clients), N4.6 | `catalogue.md:33` | partiel (etablissement_id, derniere_activite_le) des particuliers non anonymisés (`cahier/2`) |
| `preuves_operation`, état de preuve, `bordereaux_detaxe`, `visas_detaxe` | etablissement/factures | état et échéance de preuve, bordereau et date limite du visa | entrée et page N7.5 | `territoires-et-ventes-hors-de-france.md:85`, `:97`, `:102`, `:105` | état : `etats_preuve_facture`, partiel (etablissement_id, etat, echeance), proposé par etablissement/factures ; `bordereaux_detaxe_a_viser_idx (etablissement_id, visa_au_plus_tard_le, id)` |
| `transmissions_pdp` (Établissement) | societe/facture-electronique | factures émises rejetées, refusées ou non transmises | entrée | `tableau-de-bord.md:64` | à demander |
| `remboursements_signales`, `paiements_en_ligne` | etablissement/paiement-en-ligne | remboursements à noter ou en échec, contestations | entrées du paiement par lien | `tableau-de-bord.md:58` | partiels (etablissement_id, signale_le), (etablissement_id, conteste_le) (`vitesse-et-tables-de-totaux.md:87`) |
| `questions_pieces` (Lien) | cabinet/ventes-et-achats | questions des pièces que le compte voit : nombre, date attendue, statut | entrée, page N15.5 | `isolation-cabinets.md:82`–`83` ; `echanges-cabinet-client.md:26` | (societe_id, lien_id, etablissement_id, statut) (`vitesse-et-tables-de-totaux.md:45`) |
| `demandes_personnes` (Société) | societe/donnees-personnelles | demandes notées depuis une fiche de l'établissement | entrée du responsable | `tableau-de-bord.md:55` | (societe_id, etablissement_id) (`vitesse-et-tables-de-totaux.md:78`) |
| `etablissements` | societe/etablissements | nom, territoire (calendrier, TVA), activités cochées, état | en-tête, calendrier, blocs d'une activité | `tableau-de-bord.md:72` ; `activites-et-limites.md:44` | clé primaire |
| `societes` | societe/identite | état (lecture seule, suspendue), type | gardes des gestes, page en lecture seule | `societe-et-etablissements.md` | clé primaire |
| `regimes_tva_societe` (Société) | societe/parametres-fiscaux | régime au jour, choisi ou non | TVA ; carte « Choisir le régime de TVA » (E3.8) | `tableau-de-bord.md:72` ; `societe-et-etablissements.md:60` | celui de sa partie |
| fin de l'exercice en cours | etablissement/clotures-de-caisse | date gardée et datée (`caisse-et-clotures.md:95`) | période « Exercice » | `tableau-de-bord.md:75`–`76` | aucune table : point ouvert 25 |
| `preferences_tableau_de_bord` (Société) | societe/tableau-de-bord | `reglages` de (societe_id, user_id, ecran = 'etablissement') | graphiques, ordre, type, filtres | `tableau-de-bord.md:88` | unicité (societe_id, user_id, ecran) |
| `fonctions_societe` (Société) | societe/fonctions-et-options | par la seule garde commune | blocs d'une fonction | `abonnements-formules.md:55` ; point ouvert 12 | celui de la garde |
| `affectations`, `autorisations_affectations` | etablissement/equipe-de-l-etablissement | rôle, « Je vends moi-même ici », cases | « Bonjour », chaque garde | `tableau-de-bord.md:16` ; `comptes-et-equipe.md:50`, `:54`, `:56` | celles de leur partie |

`comptes_paiement_en_ligne` n'est pas lu dans le panneau : le compte à reconnecter va à l'« À faire » de l'espace de la société (point ouvert 19).

## Chiffres clés et graphiques

Tables d'établissement, lues dans l'établissement de la session pour la seule période affichée (`vitesse-et-tables-de-totaux.md:18`, `:94`).

| Chiffre clé ou graphique | Table de totaux | Partie |
|---|---|---|
| CA HT du mois net des avoirs et sa variation ; ventes ; CA par an ou par exercice ; particuliers et professionnels ; articles et services ; nombre de ventes et panier moyen ; avoirs ; jours de la semaine ; marge brute | `totaux_ventes_jour` | etablissement/factures |
| Achats HT nets (chiffre clé, avec « Revente d'articles ») ; achats ; meilleurs fournisseurs (nom : societe/fournisseurs) | `totaux_achats_jour` | etablissement/factures-d-achat |
| TVA à payer (chiffre clé, « estimation ») ; TVA | `TvaDeLaPeriode`, filtrée par l'établissement (point ouvert 23) | societe/tva |
| Restant dû des clients et sa part en retard ; factures à encaisser par ancienneté | `totaux_a_encaisser` | etablissement/paiements |
| Par taux | `totaux_ventes_taux_jour` | etablissement/factures |
| Encaissements par mode, remboursements à part | `totaux_encaissements_jour` | etablissement/paiements |
| Meilleurs produits ; meilleurs clients (à qui voit les fiches clients) | `totaux_produits_jour`, `totaux_clients_jour` | etablissement/factures |
| Valeur du stock | `totaux_stock_jour` | etablissement/produits |
| Par établissement | `totaux_ventes_jour` ; un seul établissement, sans filtre (`tableau-de-bord.md:77`) | etablissement/factures |
| Écart des prix d'achat (avec « Revente d'articles », à qui voit les achats) | lignes des achats validés de la période, par un index, seule exception | etablissement/factures-d-achat |

Sans « Revente d'articles » : ni chiffre clé des achats ni écart ; « Achats » et « Meilleurs fournisseurs » proposés à zéro (point ouvert 22).

## Tables d'autres parties écrites

| Table | Action de la partie qui la tient | Geste |
|---|---|---|
| `preferences_tableau_de_bord` | enregistrement des préférences de societe/tableau-de-bord, `ecran = 'etablissement'`, en arrière-plan, valeur inconnue refusée (`tableau-de-bord.md:88`) | W1 |
| `clients` (`anonymise_le`, colonnes vidées) | « Anonymiser » d'etablissement/clients, qui relit chaque fiche dans l'établissement actif (protocole, point 2) et refuse une fiche qui a une facture due, un devis en cours ou un brouillon (`catalogue.md:34`) ; jeton unique, journal d'audit | W2 |

## Entrées de l'« À faire » et de l'« À surveiller »

Chaque entrée vient de la partie qui tient ses données, lue par son index, et arrive avec le lot de cette partie ; L29 pose l'assemblage, les filtres et les entrées des lots déjà faits. Urgence : celle que dessine la maquette, tri par urgence puis date (`tableau-de-bord.md:23`). Les entrées « jamais dans un établissement » (`tableau-de-bord.md:43`–`47`, `:59`, `:60`, `:62`, `:63`) n'y sont pas.

| Entrée (urgence) | Source | Index | Pour qui | Geste | Lot |
|---|---|---|---|---|---|
| Factures en retard de paiement ; d'honoraires dans un cabinet (Urgent) | `totaux_a_encaisser`, nature facture, échéance avant le jour de l'établissement (paiements) ; liste : `factures_a_encaisser_idx` | unicité de la table | qui voit ces factures (`tableau-de-bord.md:34`–`36`) | N12a | L22 |
| Brouillons de facture (En attente) | `factures` (factures) | `factures_statut_idx`, `statut = 'brouillon'` | qui peut l'émettre ; à surveiller : `tableau-de-bord.md:18` | N13 « Émettre », N12a | L21 |
| Brouillon de devis, devis envoyé à 7 jours de sa fin, devis accepté (En attente) | `devis` (devis) | à demander | qui peut l'émettre ou le transformer | N13, N12b | L25 |
| Brouillons de facture d'achat, d'avoir fournisseur, d'inventaire d'ouverture ; achats sans pièce | factures-d-achat, avoirs-fournisseur, inventaire-d-ouverture | partiel (etablissement_id, date_facture) où `piece_manquante` (`cahier/2`) ; brouillons : à demander | qui voit les achats, avec « Revente d'articles » (`activites-et-limites.md:44`) | N13, N12c | L17, L18, L19 |
| Factures reçues à traiter | onglet « Reçues » de « Factures d'achat » (factures-d-achat, facture électronique reçue) | celui de sa partie, à demander avec L40 | qui voit les achats, avec ou sans « Revente d'articles » (`ecrans.md:101`) ; cabinet : point ouvert 28 | N12c | L40 |
| Produits en stock bas (Pour information) | `produits` (produits) | à demander | qui voit les achats, avec « Revente d'articles » | N12d, N10 | L17 |
| Fiche de stock en brouillon, inventaire à 11 mois puis urgent à 12, don sans attestation | `fiches_stock`, `produits` (produits) | partiels brouillon et don ; (etablissement_id, complet, valide_le) ; (etablissement_id, dernier_comptage_le) | propriétaire, responsables, comptes qui ajustent le stock (`tableau-de-bord.md:21`) | N13 « Compter », N12d | L78 |
| Avoirs non utilisés (Pour information) | `totaux_avoirs_ouverts` (avoirs) | unicité de la table | qui voit les avoirs (`tableau-de-bord.md:65`) | N12e, N11 | L23 |
| Caisse à fermer ; caisses encore ouvertes (Pour information) | `clotures_caisse_personnelles`, `totaux_encaissements_jour` (les-caisses, paiements) | à demander ; point ouvert 9 | qui tient une caisse ; à surveiller : qui voit les relevés de l'équipe (`caisse-et-clotures.md:84`) | N6, N12f | L24 |
| Modèle répété à revoir | etablissement/factures | point ouvert 27 | qui peut le modifier (`tableau-de-bord.md:22`) | N12a | L98 |
| Taxe de séjour, retenue échue, attestation d'assurance, dépôt de garantie à rendre | taxe-de-sejour ; `totaux_a_encaisser`, nature retenue ; attestations-d-assurance ; contrats-de-location | retenue : unicité de la table ; autres : point ouvert 27 | qui peut faire le geste (`tableau-de-bord.md:37`–`41`) | N12h, N12g, N12i, N12j | L31, L32, L33 |
| Dépôt-vente échu, somme due au déposant | etablissement/livre-de-police | point ouvert 27 | qui tient le livre | N12m | L44 |
| Questions de votre comptable | `questions_pieces` (cabinet/ventes-et-achats) | (societe_id, lien_id, etablissement_id, statut) | tout compte qui voit la pièce | N12k | L52 |
| Preuves et visas à suivre | état de preuve, `bordereaux_detaxe` (factures) | partiel (etablissement_id, etat, echeance) ; `bordereaux_detaxe_a_viser_idx` | qui note les preuves (`societe-et-etablissements.md:19`) | N12l | L29 (point ouvert 13) |
| Rétractation : avoir à émettre, remboursement | devis, avoirs | à demander avec les entrées des devis | qui émet l'avoir (`devis.md:56`) | N12e, N13 | L25, L23 |
| Facture rejetée, refusée ou non transmise | `transmissions_pdp` (societe/facture-electronique) | à demander | qui voit ces factures (`tableau-de-bord.md:64`) | N12a | L39, L41 |
| Paiement par lien : contestation, trop-perçu, remboursement à noter ou en échec | `paiements_en_ligne`, `remboursements_signales` (paiement-en-ligne) | partiels (etablissement_id, conteste_le), (etablissement_id, signale_le) | qui « Intégrations et paiement en ligne » nomme (`tableau-de-bord.md:58`) | N13 « Noter », N12a | L82 |
| Demande d'une personne notée depuis une fiche | `demandes_personnes` (societe/donnees-personnelles) | (societe_id, etablissement_id) | responsable (`tableau-de-bord.md:55`) | N12n | L80 |
| Fiches à anonymiser ; anonymisation devenue possible | `clients` (clients) | partiel des particuliers inactifs | propriétaire, responsable (`catalogue.md:33`, `tableau-de-bord.md:57`) | L1, W2 | L80 |
| Régime de TVA à choisir | `regimes_tva_societe` (societe/parametres-fiscaux) | celui de sa partie | tout compte, établissement d'un territoire de la TVA (`societe-et-etablissements.md:60`) | aucun bouton | L10 |

## Index à demander

Prédicats sans date ni fonction variable ; chaque partie propriétaire les crée dans son lot (point ouvert 10) :

- etablissement/produits : `produits_stock_a_surveiller_idx ON produits (etablissement_id, stock_quantite) WHERE suivi_stock AND deleted_at IS NULL AND stock_quantite <= seuil_alerte` ; « en rupture » (stock négatif) se compte sur le même index, `seuil_alerte` étant ≥ 0 et jamais vide ;
- etablissement/devis : `devis_a_suivre_idx ON devis (etablissement_id, statut, date_validite) WHERE statut IN (brouillon, envoyé, accepté)`, valeurs que fixe la partie ; le seuil des 7 jours se compare à la lecture ;
- etablissement/les-caisses : `clotures_caisse_personnelles_derniere_idx ON clotures_caisse_personnelles (etablissement_id, vendeur_id, jusqu_au DESC)` ;
- etablissement/factures-d-achat : `factures_achat_validees_idx ON factures_achat (etablissement_id, date_validation) WHERE statut = 'validee'` et `lignes_achat (etablissement_id, facture_achat_id, produit_id)` pour l'écart ; brouillons : partiel (etablissement_id) où statut = 'brouillon' ;
- societe/facture-electronique : `transmissions_pdp_a_suivre_idx ON transmissions_pdp (etablissement_id, statut_maj_le) WHERE direction` émise `AND statut IN` (rejetée, refusée, non transmise), valeurs que fixe la partie.

## Champs des écrans

| Donnée affichée | Source | Index ou calcul |
|---|---|---|
| « Bonjour », rôle, date du jour | compte et affectation ; calendrier du territoire de l'établissement | calculé |
| Ventes du jour TTC puis HT, tickets, factures | `totaux_ventes_jour` du jour | unicité de la table |
| Encaissé par mode, « Remboursé » par mode, dépôts reçus et rendus | `totaux_encaissements_jour` du jour | unicité de la table |
| Panier moyen TTC | TTC du jour ÷ nombre de ventes, en centimes, arrondi une fois | calculé |
| État des caisses | relevés et encaissements du jour par vendeur | point ouvert 9 |
| CA de la semaine, du mois, de l'année et leurs écarts | `totaux_ventes_jour`, sommes de jours | calculé (`tableau-de-bord.md:29`) |
| Dernières ventes | `factures` | `factures_liste_idx` (vendeur : `factures_vendeur_idx`), six lignes |
| Factures à encaisser : total, nombre, en retard, à échoir, contre-passées | `totaux_a_encaisser`, nature facture ; lignes : `factures` | unicité ; `factures_a_encaisser_idx` |
| Retenues à encaisser : total, part échue, « Voir les retenues » | `totaux_a_encaisser`, nature retenue | unicité ; échue calculée à la lecture |
| Valeur du stock (au coût, hors TVA) | `totaux_stock_jour`, dernière ligne au plus tard ce jour | unicité (etablissement_id, jour) |
| En rupture ; sous le seuil ; liste du stock à surveiller | `produits` | compte et liste sur `produits_stock_a_surveiller_idx` (à demander) |
| Avoirs non utilisés : nombre et montant | `totaux_avoirs_ouverts` | unicité |
| Compteurs des filtres d'urgence et de chaque entrée | sources des entrées | index de chaque source ; filtrage dans le navigateur |
| Quatre chiffres clés du mois et leur variation | `totaux_ventes_jour`, `totaux_achats_jour`, `TvaDeLaPeriode`, `totaux_a_encaisser` | calculé, même jour de l'an passé (`tableau-de-bord.md:29`) |
| Dix-neuf graphiques, détail d'une barre, « Voir les chiffres » | tables de totaux de la période, en une lecture | calculé dans le navigateur (`tableau-de-bord.md:87`) |
| Bornes de la période « Exercice » | fin de l'exercice en cours gardée (`caisse-et-clotures.md:95`) | point ouvert 25 |
| Message « Les totaux de cette page ont été refaits cette nuit… », 30 jours ; « Contrôle échoué : ces totaux sont en cours de correction. Vos documents et vos écritures ne sont pas touchés. » | trace de la vérification de chaque nuit (L91) | `vitesse-et-tables-de-totaux.md:19` ; point ouvert 24 |
| Fenêtre « Fiches à anonymiser » : nom, dernière activité, documents, « N fiches cochées sur M » | `clients` ; documents du client | partiel des particuliers inactifs ; compte par l'index des documents du client ; « cochées » dans le navigateur |
| N15.5 : pièce, fournisseur, date, montant, question, date attendue | `questions_pieces`, `factures_achat` | (societe_id, lien_id, etablissement_id, statut) |
| N7.5 : quatre groupes et leurs compteurs, document, client, date, nature, ce qui manque | état de preuve, `bordereaux_detaxe` | partiel (etablissement_id, etat, echeance) ; `bordereaux_detaxe_a_viser_idx` ; filtres dans le navigateur |
