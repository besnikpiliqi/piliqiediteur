# Tableau de bord de l'établissement · données

Annexe de `tableau-de-bord.md`, sections 3 et 4. Toute lecture se fait dans la portée de la session, l'établissement (`EtablissementScope`) ou sa société (`SocieteScope`), par le lecteur que fournit la partie qui tient la table : le lecteur d'une table de totaux (contrat `TableDeTotaux` de L91), `TvaDeLaPeriode`, ou la source d'une entrée de l'« À faire » (contrat de `commun/a-faire`). Aucune requête de cette partie sur la table d'une autre (`organisation-du-travail.md`, plan par partie), aucune lecture hors portée, aucune relecture des documents pour un total. Les chiffres et graphiques sont des montants agrégés (`vitesse-et-tables-de-totaux.md:94`), limités aux colonnes nommées, dans la forme que `isolation-espace-de-la-societe.md:60` donne aussi à l'espace de la société ; seule exception de lecture d'une autre portée : les questions du comptable, table du lien, par `isolation-cabinets.md:82`–`83`.

## Blocs

| Bloc | Qui le voit | Fonction | Source (partie) | Règle |
|---|---|---|---|---|
| « Bonjour » et rôle | tout compte | forfait | affectation du compte | `tableau-de-bord.md:16` |
| Raccourcis « Caisse », « Nouvelle facture », « Nouveau devis », « Facture d'achat » | chacun selon la garde de son geste ; ni « Caisse » ni « Nouvelle facture » au propriétaire sans « Je vends moi-même ici » ; « Facture d'achat » avec « Revente d'articles » | forfait | aucune lecture | `tableau-de-bord.md:26` ; `comptes-et-equipe.md:33` ; `activites-et-limites.md:44` |
| « Aujourd'hui » | qui voit les factures ; pour qui ne voit que les siennes, ses ventes, ses encaissements et « Ma caisse » | forfait | `totaux_ventes_jour` (factures), `totaux_encaissements_jour` (paiements) ; état des caisses : dernier relevé (les-caisses), puis vente (factures) ou encaissement (paiements) postérieur (point ouvert 9) | `tableau-de-bord.md:27`, `:28` |
| « Honoraires » (établissement d'un cabinet, à la place) | qui y voit les factures | forfait du cabinet | `totaux_ventes_jour` (facturé du jour net des avoirs, nombre de factures), `totaux_encaissements_jour` (encaissé par mode), `totaux_a_encaisser` (factures en retard, retard calculé à la lecture) ; sans ticket, panier ni caisse | `tableau-de-bord.md:27` ; `cabinets.md:102` |
| Chiffre d'affaires ou « Mes ventes » : semaine, mois, année | qui voit les factures ; vendeur : les siennes | forfait | `totaux_ventes_jour` (factures) | `tableau-de-bord.md:29` |
| « À faire », « À surveiller » | chacun ce qu'il peut faire ; l'équipe pour propriétaire, responsables, administrateurs qui voient ces documents | forfait ; une entrée d'une fonction suit sa garde | source de chaque entrée (« Entrées » ci-dessous) | `tableau-de-bord.md:16`–`24` |
| Dernières ventes | qui voit les factures ; vendeur : les siennes | forfait | `factures` (factures) | `tableau-de-bord.md:30` |
| Factures à encaisser | `tableau-de-bord.md:34`–`36` | forfait | `totaux_a_encaisser`, nature facture, lignes non soldées (paiements) ; lignes : `factures` | `vitesse-et-tables-de-totaux.md:34` |
| Retenues à encaisser (E8.10, N9.8) | qui voit les factures, dans un établissement « Chantiers » | forfait | `totaux_a_encaisser`, nature retenue ; la part échue se calcule à la lecture, jamais en retard avant l'échéance | `tableau-de-bord.md:34`, `:39` ; `vitesse-et-tables-de-totaux.md:34` |
| Stock à surveiller (E5.11, E19.5) : valeur du stock, en rupture, sous le seuil, liste | qui voit les achats, avec « Revente d'articles » | forfait | `totaux_stock_jour`, `produits` (produits) | `tableau-de-bord.md:31` ; `activites-et-limites.md:44` |
| Avoirs non utilisés | qui voit les avoirs | forfait | `totaux_avoirs_ouverts` (avoirs) | `tableau-de-bord.md:65`, `:66` |
| Quatre chiffres clés, filtres, dix-neuf graphiques | propriétaire ; administrateur et responsable cochés « Tableau de bord : voir les graphiques » ; jamais vendeur ni observateur ; dans l'établissement d'un cabinet, son propriétaire et le membre coché | « Chiffres clés » ; établissement d'un cabinet : sans elle (point ouvert 2) | « Chiffres clés et graphiques » ci-dessous | `tableau-de-bord.md:84`, `:86` ; `abonnements-formules.md:24`, `:27` |

Un compte d'un cabinet lié et l'expert-comptable déclaré n'ouvrent jamais le panneau (`tableau-de-bord.md:33`) : aucun bloc ne leur est montré.

## Rôle × bloc

| Compte | Raccourcis | Aujourd'hui, CA | À faire / À surveiller | Factures et retenues à encaisser | Stock, avoirs | Chiffres clés, graphiques |
|---|---|---|---|---|---|---|
| Propriétaire avec « Je vends moi-même ici » | selon ses gestes, « Caisse » et « Nouvelle facture » compris | toute l'équipe | les siennes à faire, l'équipe à surveiller (`tableau-de-bord.md:33`) | toutes | oui | oui, TVA comprise |
| Propriétaire sans cette case | ni « Caisse » ni « Nouvelle facture » (`comptes-et-equipe.md:33`) ; « Nouveau devis », « Facture d'achat » selon la garde de leur geste | toute l'équipe | l'équipe à surveiller, aucun geste de vente à faire (écart de la maquette, E11.1) | toutes | oui | oui, TVA comprise |
| Administrateur de tous les établissements | selon ses cases | toute l'équipe s'il voit tous les documents | selon ses cases | toutes s'il voit toute l'équipe | selon ses cases | si coché et s'il voit tous les documents comptés ; TVA comprise |
| Administrateur d'une sélection | selon ses cases | idem | selon ses cases | idem | selon ses cases | idem, jamais la TVA (`tableau-de-bord.md:85`) |
| Responsable | selon ses gestes | toute l'équipe | à faire et à surveiller | toutes | oui | si coché et s'il voit tous les documents comptés, sans TVA |
| Vendeur | selon ses gestes | « Mes ventes », ses encaissements, « Ma caisse » | ses entrées | les siennes s'il encaisse ou s'il est autorisé à contre-passer ; toutes avec « voir celles de toute l'équipe » (`tableau-de-bord.md:36`) | stock s'il voit les achats ; avoirs s'il les voit | jamais (`comptes-et-equipe.md:54`) |
| Observateur | aucun, sauf autorisations de vente cochées (`tableau-de-bord.md:13`) | s'il voit les factures | aucune, sauf les gestes qui lui sont cochés | les siennes s'il peut encaisser ou s'il est autorisé à contre-passer ; toutes avec « voir celles de toute l'équipe » | s'il les voit | jamais |
| Propriétaire ou membre autorisé d'un cabinet, dans son établissement | « Nouvelle facture » avec « Je facture moi-même ici » ou « Facturer » ; jamais « Caisse », « Nouveau devis », « Facture d'achat », « Les caisses » | « Honoraires » | factures, avoirs, paiements | factures selon ses cases ; jamais de retenue | avoirs ; jamais de stock | factures, avoirs, paiements seuls (`cabinets.md:102`), même sans « Chiffres clés » (`abonnements-formules.md:27`, point ouvert 2) |

Établissement sans « Revente d'articles », celui d'un cabinet compris : ni « Facture d'achat », ni « Stock à surveiller », ni N10, N12d, ni les entrées N12c des brouillons d'achat, d'avoir fournisseur, d'inventaire et des achats sans pièce, ni chiffre clé des achats, ni écart des prix (`activites-et-limites.md:44`, `ecrans.md:101`, `tableau-de-bord.md:71`, `:81` ; graphiques des achats : point ouvert 5) ; l'entrée N12c des factures reçues à traiter reste, « Factures d'achat » gardant son onglet « Reçues » (`ecrans.md:101`, `cabinets.md:101` ; cabinet : point ouvert 7). Sans « Chantiers », ni carte ni entrée des retenues ; sans « Hébergement », « Location », « Objets d'occasion », ni leurs entrées ; un cabinet, ni caisse, ni devis, ni stock (`cabinets.md:99`–`102`).

## Fonction × bloc

| Fonction prise | Ce qui change sur ce tableau de bord |
|---|---|
| forfait seul | tous les blocs du haut, l'« À faire », le chiffre d'affaires de la semaine, du mois et de l'année (`tableau-de-bord.md:25`) ; aucun chiffre clé ni graphique |
| « Chiffres clés » | quatre chiffres clés, filtres, dix-neuf graphiques, marge brute, meilleurs produits (`abonnements-formules.md:24`) |
| « TVA en temps réel » | sans elle, la TVA du mois se cache (`abonnements-formules.md:44`) : chiffre clé et graphique de la TVA avec « Chiffres clés » et « TVA en temps réel » (point ouvert 1) |
| « Trésorerie », « Charges », « Comptabilité », « Stockage » | rien ici (pages de l'espace de la société) |
| « Votre comptable » | entrée « Questions de votre comptable » quand un cabinet lié ou l'expert-comptable déclaré pose une question (`abonnements-formules.md:28`) |
| « Paiement par lien » | entrées du paiement par lien de l'établissement (`tableau-de-bord.md:58`) |
| « Devis en ligne » | rien de plus : le raccourci « Nouveau devis » est du forfait |
| établissement d'un cabinet | le forfait, les fonctions et leurs gardes ne valent que pour une société « Entreprise » (`abonnements-formules.md:27`) ; chiffres clés et graphiques montrés tant que la page de son abonnement ne dit pas ce qu'il prend (`:27`, point ouvert 2) |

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
| `totaux_a_encaisser` | etablissement/paiements | nombre, restant dû, dont contre-passé, par vendeur, jour d'échéance, facture ou retenue ; retard calculé à la lecture ; lignes non soldées seulement (`nombre > 0`) | factures et retenues à encaisser, restant dû, ancienneté, entrée « en retard » | `vitesse-et-tables-de-totaux.md:34` ; `tableau-de-bord.md:34`–`36` | unicité (etablissement_id, vendeur_id, jour_echeance, nature), qui relit les lignes soldées gardées à zéro (essai B10) ; lecture : `totaux_a_encaisser_ouverts_idx`, demandé |
| `totaux_avoirs_ouverts` | etablissement/avoirs | nombre et montant restant | avoirs non utilisés, entrée | `vitesse-et-tables-de-totaux.md:35` ; `tableau-de-bord.md:65`–`66` | unicité (etablissement_id, avoir ou client), qui relit les bons soldés (B18) ; lecture : `totaux_avoirs_ouverts_restants_idx`, demandé |
| `TvaDeLaPeriode` (lecture) | societe/tva | TVA collectée moins déductible ; période, report et CA3 seulement dans une société à un établissement | chiffre clé et graphique de la TVA | `tableau-de-bord.md:72`, `:85` ; point ouvert 6 | celles de societe/tva, filtrées par l'établissement |
| `factures_achat` validées, `lignes_achat` | etablissement/factures-d-achat | jour, produit, quantité, coût unitaire net en centimes ; nom actuel du produit | « Écart des prix d'achat », seul graphique qui lit des lignes | `tableau-de-bord.md:81`–`83` ; `vitesse-et-tables-de-totaux.md:94` | demandés (« Index à demander ») : les achats validés de la période, puis leurs seules lignes par leur clé (`facture_achat_id = ANY`, G09b) ; jamais une jointure, qui relit toutes les lignes de l'établissement (G09) |
| `fournisseurs` (Société) | societe/fournisseurs | identifiant et seul nom, archivés compris, des fournisseurs des achats comptés | meilleurs fournisseurs | `isolation-espace-de-la-societe.md:60` (forme) | clé primaire (societe_id, id) |
| `factures` (tickets compris) | etablissement/factures | uuid, numéro, nom du client figé, `client_id`, `date_emission`, `cree_par`, TTC, statut, `restant_du`, `date_echeance`, `etat_transmission` | dernières ventes (six), lignes à encaisser, brouillons, entrées « en retard », « facture rejetée, refusée ou non transmise » (`tableau-de-bord.md:64`) et trop-perçu, vente après le dernier relevé, documents d'une fiche à anonymiser | `tableau-de-bord.md:20`, `:30`, `:34`, `:64` | `factures_liste_idx (etablissement_id, date_emission DESC NULLS FIRST, id DESC)` avec `date_emission IS NOT NULL` (B08) ; vendeur : `factures_vendeur_idx` (B09, B05d) ; brouillons : `factures_brouillons_idx` et `factures_brouillons_vendeur_idx` (F02, F03), jamais `factures_statut_idx` ; `factures_a_encaisser_idx (etablissement_id, date_echeance, id) WHERE restant_du > 0 AND numero IS NOT NULL` (B12), vendeur : `factures_a_encaisser_vendeur_idx`, demandé (B13d) ; `factures_tri_transmission_idx` (F11) ; `factures_tri_restant_du_idx` (trop-perçu, F12) ; `factures_client_idx` (F14) |
| `devis` | etablissement/devis | uuid (colonne demandée, point ouvert 15), numéro, statut, `date_validite`, `accepte_le` | entrées des devis | `tableau-de-bord.md:20` | `devis_a_suivre_idx`, demandé (F04) |
| `produits` | etablissement/produits | nom, référence, `stock_quantite`, `seuil_alerte` (≥ 0, jamais vide), `suivi_stock`, `dernier_comptage_le` ; nom actuel | stock à surveiller, inventaire, meilleurs produits | `tableau-de-bord.md:21`, `:31` | (etablissement_id, dernier_comptage_le) (`cahier/2`) ; stock à surveiller : `produits_stock_a_surveiller_idx`, demandé (B16, B17), la requête répétant tout le prédicat de l'index (sinon B16b : 18 200 lignes relues) |
| `fiches_stock` | etablissement/produits | brouillons, dons sans attestation, dernier inventaire complet | entrées du stock | `tableau-de-bord.md:21` | (etablissement_id, complet, valide_le décroissant) ; partiels brouillon et don (`cahier/2`) |
| `clotures_caisse_personnelles` | etablissement/les-caisses | dernier `jusqu_au` de chaque `vendeur_id` | état des caisses, « caisses encore ouvertes », « Caisse à fermer » | `vitesse-et-tables-de-totaux.md:94` ; `caisse-et-clotures.md:84` ; point ouvert 9 | `clotures_caisse_personnelles_derniere_idx`, demandé : un `LATERAL … ORDER BY jusqu_au DESC LIMIT 1` par vendeur affecté (B05d), jamais `DISTINCT ON` (B05b) |
| `paiements` | etablissement/paiements | `cree_par`, `created_at` : un encaissement après le dernier relevé du vendeur | « caisses encore ouvertes », « Caisse à fermer » | `caisse-et-clotures.md:84` ; point ouvert 9 | `paiements_vendeur_idx (etablissement_id, cree_par, created_at DESC)`, demandé (B05d) |
| `clients` | etablissement/clients | nom ; dernière activité, nombre de documents des particuliers inactifs depuis 3 ans | meilleurs clients (à qui voit les fiches clients), N4.6 | `catalogue.md:33` | partiel (etablissement_id, derniere_activite_le) des particuliers non anonymisés (`cahier/2`, F14) ; anonymisation devenue possible : colonne et partiel demandés (point ouvert 15, F15) |
| `preuves_operation`, état de preuve, `bordereaux_detaxe`, `visas_detaxe` | etablissement/factures | état et échéance de preuve, bordereau et date limite du visa | entrée et page N7.5 | `territoires-et-ventes-hors-de-france.md:85`, `:97`, `:102`, `:105` | état : `etats_preuve_facture`, partiel (etablissement_id, etat, echeance), proposé par etablissement/factures (point ouvert 15, F09) ; `bordereaux_detaxe_a_viser_idx (etablissement_id, visa_au_plus_tard_le, id)`, visas et annulations par leur unicité (F10) |
| `transmissions_pdp` (Établissement) | societe/facture-electronique | rien : l'état d'une facture émise (rejetée, refusée, non transmise) se lit sur `factures.etat_transmission`, que tient etablissement/factures (ligne `factures` ci-dessus, F11) ; l'index `transmissions_pdp_a_suivre_idx` n'est plus demandé | — | `tableau-de-bord.md:64` | — |
| `remboursements_signales`, `paiements_en_ligne` | etablissement/paiement-en-ligne | remboursements à noter ou en échec (colonne de l'échec demandée, point ouvert 15), contestations | entrées du paiement par lien | `tableau-de-bord.md:58` | partiels (etablissement_id, signale_le), (etablissement_id, conteste_le) (`vitesse-et-tables-de-totaux.md:87`, F12) |
| `questions_pieces` (Lien) | cabinet/ventes-et-achats | questions des pièces que le compte voit : nombre, date attendue, statut | entrée, page N15.5 | `isolation-cabinets.md:82`–`83` ; `echanges-cabinet-client.md:26` | (societe_id, lien_id, etablissement_id, statut) (`vitesse-et-tables-de-totaux.md:45`) : le panneau la lit sans le lien, par le saut de PostgreSQL 18 (F08b, N15.5) ; `etablissement_id` absent de `cahier/2` (point ouvert 15) |
| `demandes_personnes` (Société) | societe/donnees-personnelles | demandes notées depuis une fiche de l'établissement | entrée du responsable | `tableau-de-bord.md:55` | (societe_id, etablissement_id) (`vitesse-et-tables-de-totaux.md:78`) relit les demandes closes (F13 : 1 600 lues pour 2) ; partiel demandé (F13b) |
| `etablissements` | societe/etablissements | nom, territoire (calendrier, TVA), activités cochées, état | en-tête, calendrier, blocs d'une activité | `tableau-de-bord.md:72` ; `activites-et-limites.md:44` | clé primaire |
| `societes` | societe/identite | état (lecture seule, suspendue), type | gardes des gestes, page en lecture seule | `societe-et-etablissements.md` | clé primaire |
| `regimes_tva_societe` (Société) | societe/parametres-fiscaux | régime au jour, choisi ou non | TVA ; carte « Choisir le régime de TVA » (E3.8) | `tableau-de-bord.md:72` ; `societe-et-etablissements.md:60` | celui de sa partie, essayé sous la forme (societe_id, date_effet DESC, created_at DESC) (B19, F16) |
| fin de l'exercice en cours | etablissement/clotures-de-caisse | date gardée et datée (`caisse-et-clotures.md:95`) | période « Exercice » | `tableau-de-bord.md:75`–`76` | aucune table : point ouvert 13 ; `fins_exercice` proposée, deux dernières lignes (B21) |
| `preferences_tableau_de_bord` (Société) | societe/tableau-de-bord | `reglages` de (societe_id, user_id, ecran = 'etablissement') | graphiques, ordre, type, filtres | `tableau-de-bord.md:88` | unicité (societe_id, user_id, ecran) (B20) |
| `fonctions_societe` (Société) | societe/fonctions-et-options | par la seule garde commune | blocs d'une fonction | `abonnements-formules.md:55` ; point ouvert 3 | celui de la garde |
| `affectations`, `autorisations_affectations` | etablissement/equipe-de-l-etablissement | rôle, « Je vends moi-même ici », cases | « Bonjour », chaque garde | `tableau-de-bord.md:16` ; `comptes-et-equipe.md:50`, `:54`, `:56` | celles de leur partie |

`comptes_paiement_en_ligne` n'est pas lu dans le panneau : le compte à reconnecter va à l'« À faire » de l'espace de la société (point ouvert 4).

## Chiffres clés et graphiques

Tables d'établissement, lues dans l'établissement de la session pour la seule période affichée (`vitesse-et-tables-de-totaux.md:18`, `:94`) ; à l'ouverture, depuis le 1er janvier de l'année précédente comparée (`tableau-de-bord.md:75`, `:87`), chacune par son unicité (essais G01 à G08 : passent, de 0,2 à 26 ms, meilleurs produits 127 ms).

| Chiffre clé ou graphique | Table de totaux | Partie |
|---|---|---|
| CA HT du mois net des avoirs et sa variation ; ventes ; CA par an ou par exercice ; particuliers et professionnels ; articles et services ; nombre de ventes et panier moyen ; avoirs ; jours de la semaine ; marge brute | `totaux_ventes_jour` | etablissement/factures |
| Achats HT nets (chiffre clé, avec « Revente d'articles ») ; achats ; meilleurs fournisseurs (nom : societe/fournisseurs) | `totaux_achats_jour` | etablissement/factures-d-achat |
| TVA à payer (chiffre clé, « estimation ») ; TVA | `TvaDeLaPeriode`, filtrée par l'établissement (point ouvert 6) | societe/tva |
| Restant dû des clients et sa part en retard ; factures à encaisser par ancienneté | `totaux_a_encaisser` | etablissement/paiements |
| Par taux | `totaux_ventes_taux_jour` | etablissement/factures |
| Encaissements par mode, remboursements à part | `totaux_encaissements_jour` | etablissement/paiements |
| Meilleurs produits ; meilleurs clients (à qui voit les fiches clients) | `totaux_produits_jour`, `totaux_clients_jour` ; à l'ouverture, les dix premiers de chaque période, calculés par la base (point ouvert 16) | etablissement/factures |
| Valeur du stock | `totaux_stock_jour` | etablissement/produits |
| Par établissement | `totaux_ventes_jour` ; un seul établissement, sans filtre (`tableau-de-bord.md:77`) | etablissement/factures |
| Écart des prix d'achat (avec « Revente d'articles », à qui voit les achats) | lignes des achats validés de la période, lues par leur clé (G09b), seule exception | etablissement/factures-d-achat |

Sans « Revente d'articles » : ni chiffre clé des achats ni écart ; « Achats » et « Meilleurs fournisseurs » proposés à zéro (point ouvert 5).

## Tables d'autres parties écrites

| Table | Action de la partie qui la tient | Geste |
|---|---|---|
| `preferences_tableau_de_bord` | enregistrement des préférences de societe/tableau-de-bord, `ecran = 'etablissement'`, en arrière-plan, valeur inconnue refusée (`tableau-de-bord.md:88`) | W1 |
| `clients` (`anonymise_le`, colonnes vidées) | « Anonymiser » d'etablissement/clients, qui relit chaque fiche dans l'établissement actif (protocole, point 2) et refuse une fiche qui a une facture due, un devis en cours ou un brouillon (`catalogue.md:34`) ; jeton unique, journal d'audit | W2 |

## Entrées de l'« À faire » et de l'« À surveiller »

Chaque entrée vient de la partie qui tient ses données, lue par son index, et arrive avec le lot de cette partie ; L29 pose l'assemblage, les filtres et les entrées des lots déjà faits. Urgence : celle que dessine la maquette, tri par urgence puis date (`tableau-de-bord.md:23`). Les entrées « jamais dans un établissement » (`tableau-de-bord.md:43`–`47`, `:59`, `:60`, `:62`, `:63`) n'y sont pas.

| Entrée (urgence) | Source | Index | Pour qui | Geste | Lot |
|---|---|---|---|---|---|
| Factures en retard de paiement ; d'honoraires dans un cabinet (Urgent) | `totaux_a_encaisser`, nature facture, échéance avant le jour de l'établissement (paiements) ; liste : `factures_a_encaisser_idx` | `totaux_a_encaisser_ouverts_idx`, demandé (F01) | qui voit ces factures (`tableau-de-bord.md:34`–`36`) | N12a | L22 |
| Brouillons de facture (En attente) | `factures` (factures) | `factures_brouillons_idx` ; vendeur : `factures_brouillons_vendeur_idx` (F02, F03) | qui peut l'émettre ; à surveiller : `tableau-de-bord.md:18` | N13 « Émettre », N12a | L21 |
| Brouillon de devis, devis envoyé à 7 jours de sa fin, devis accepté (En attente) | `devis` (devis) | `devis_a_suivre_idx`, demandé (F04) | qui peut l'émettre ou le transformer | N13, N12b | L25 |
| Brouillons de facture d'achat, d'avoir fournisseur, d'inventaire d'ouverture ; achats sans pièce | factures-d-achat, avoirs-fournisseur, inventaire-d-ouverture | partiel (etablissement_id, date_facture) où `piece_manquante` (`cahier/2`) ; brouillons : `factures_achat_brouillons_idx`, demandé (F05) | qui voit les achats, avec « Revente d'articles » (`activites-et-limites.md:44`) | N13, N12c | L17, L18, L19 |
| Factures reçues à traiter | onglet « Reçues » de « Factures d'achat » (factures-d-achat, facture électronique reçue) | celui de sa partie, à demander avec L40 | qui voit les achats, avec ou sans « Revente d'articles » (`ecrans.md:101`) ; cabinet : point ouvert 7 | N12c | L40 |
| Produits en stock bas (Pour information) | `produits` (produits) | `produits_stock_a_surveiller_idx`, demandé (B16) | qui voit les achats, avec « Revente d'articles » | N12d, N10 | L17 |
| Fiche de stock en brouillon, inventaire à 11 mois puis urgent à 12, don sans attestation | `fiches_stock`, `produits` (produits) | partiels brouillon et don ; (etablissement_id, complet, valide_le) ; (etablissement_id, dernier_comptage_le) ; première entrée en stock : première ligne de `totaux_stock_jour` (F06) | propriétaire, responsables, comptes qui ajustent le stock (`tableau-de-bord.md:21`) | N13 « Compter », N12d | L78 |
| Avoirs non utilisés (Pour information) | `totaux_avoirs_ouverts` (avoirs) | `totaux_avoirs_ouverts_restants_idx`, demandé (B18b) | qui voit les avoirs (`tableau-de-bord.md:65`) | N12e, N11 | L23 |
| Caisse à fermer ; caisses encore ouvertes (Pour information) | `clotures_caisse_personnelles` (les-caisses), `factures` (factures), `paiements` (paiements) ; un total du jour ne dit pas l'heure du relevé | `clotures_caisse_personnelles_derniere_idx`, `factures_vendeur_idx`, `paiements_vendeur_idx` (B05d) ; point ouvert 9 | qui tient une caisse ; à surveiller : qui voit les relevés de l'équipe (`caisse-et-clotures.md:84`) | N6, N12f | L24 |
| Modèle répété à revoir | etablissement/factures | point ouvert 14 | qui peut le modifier (`tableau-de-bord.md:22`) | N12a | L98 |
| Taxe de séjour, retenue échue, attestation d'assurance, dépôt de garantie à rendre | taxe-de-sejour ; `totaux_a_encaisser`, nature retenue ; attestations-d-assurance ; contrats-de-location | retenue : `totaux_a_encaisser_ouverts_idx` (B14) ; autres : point ouvert 14 | qui peut faire le geste (`tableau-de-bord.md:37`–`41`) | N12h, N12g, N12i, N12j | L31, L32, L33 |
| Dépôt-vente échu, somme due au déposant | etablissement/livre-de-police | point ouvert 14 | qui tient le livre | N12m | L44 |
| Questions de votre comptable | `questions_pieces` (cabinet/ventes-et-achats) | (societe_id, lien_id, etablissement_id, statut) (F08b) | tout compte qui voit la pièce | N12k | L52 |
| Preuves et visas à suivre | état de preuve, `bordereaux_detaxe` (factures) | partiel (etablissement_id, etat, echeance) (F09, table proposée : point ouvert 15) ; `bordereaux_detaxe_a_viser_idx` (F10) | qui note les preuves (`societe-et-etablissements.md:19`) | N12l | L29 (`tableau-de-bord.md`, section 8) |
| Rétractation : avoir à émettre, remboursement | devis, avoirs | à demander avec les entrées des devis | qui émet l'avoir (`devis.md:56`) | N12e, N13 | L25, L23 |
| Facture rejetée, refusée ou non transmise | `factures.etat_transmission` (factures) | `factures_tri_transmission_idx` (F11) | qui voit ces factures (`tableau-de-bord.md:64`) | N12a | L39, L41 |
| Paiement par lien : contestation, trop-perçu, remboursement à noter ou en échec | `paiements_en_ligne`, `remboursements_signales` (paiement-en-ligne) | partiels (etablissement_id, conteste_le), (etablissement_id, signale_le) ; trop-perçu : `factures_tri_restant_du_idx` (F12) | qui « Intégrations et paiement en ligne » nomme (`tableau-de-bord.md:58`) | N13 « Noter », N12a | L82 |
| Demande d'une personne notée depuis une fiche | `demandes_personnes` (societe/donnees-personnelles) | partiel des demandes ouvertes, demandé (F13b) | responsable (`tableau-de-bord.md:55`) | N12n | L80 |
| Fiches à anonymiser ; anonymisation devenue possible | `clients` (clients) | partiel des particuliers inactifs (F14) ; anonymisation devenue possible : partiel demandé (F15) | propriétaire, responsable (`catalogue.md:33`, `tableau-de-bord.md:57`) | L1, W2 | L80 |
| Régime de TVA à choisir | `regimes_tva_societe` (societe/parametres-fiscaux) | celui de sa partie (F16) | tout compte, établissement d'un territoire de la TVA (`societe-et-etablissements.md:60`) | aucun bouton | L10 |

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
