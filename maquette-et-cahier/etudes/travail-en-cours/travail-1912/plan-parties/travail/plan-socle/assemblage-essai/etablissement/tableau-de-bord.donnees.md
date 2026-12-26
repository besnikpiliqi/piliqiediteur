---
paths:
  - "app/Domain/TableauDeBord/Models/**"
  - "tests/Feature/**/*{TableauDeBord,Widget,AFaire}*"
  - "tests/Unit/**/*{TableauDeBord,Widget,AFaire}*"
  - "app/Domain/Facturation/Models/*ChiffreDAffaires*"
---

# Tableau de bord de l'établissement · données

Annexe de `tableau-de-bord.md`, sections 3 à 5 ; la suite (entrées de l'« À faire », index à demander et essai, champs des écrans) est dans `tableau-de-bord.donnees-2.md`. Toute lecture se fait dans la portée de la session, l'établissement (`EtablissementScope`) ou sa société (`SocieteScope`), par le lecteur que fournit la partie qui tient la table : le lecteur d'une table de totaux (contrat `TableDeTotaux` de L91), `TvaDeLaPeriode`, ou la source d'une entrée de l'« À faire » (contrat `SourceDeLAFaire`, que tient cette partie en L29 ; `commun/a-faire` n'en porte que les règles). Aucune requête de cette partie sur la table d'une autre (`organisation-du-travail.md`, plan par partie), aucune lecture hors portée, aucune relecture des documents pour un total. Les chiffres et graphiques sont des montants agrégés (`vitesse-et-tables-de-totaux.md:94`), limités aux colonnes nommées, dans la forme que `isolation-espace-de-la-societe.md:60` donne aussi à l'espace de la société ; seule exception de lecture d'une autre portée : les questions du comptable, table du lien, par `isolation-cabinets.md:82`–`83`.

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
| Quatre chiffres clés, filtres, dix-neuf graphiques | propriétaire ; administrateur et responsable cochés « Tableau de bord : voir les graphiques » ; jamais vendeur ni observateur ; dans l'établissement d'un cabinet, son propriétaire et le membre coché | « Chiffres clés » ; établissement d'un cabinet : sans elle (`abonnements-formules.md:31`, point ouvert 2) | « Chiffres clés et graphiques » ci-dessous | section 2, « Graphiques et chiffres clés du tableau de bord », `:86` ; `abonnements-formules.md:24`, `:27` (hors du forfait), `:31` |

Un compte d'un cabinet lié et l'expert-comptable déclaré n'ouvrent jamais le panneau (`tableau-de-bord.md:33`) : aucun bloc ne leur est montré.

## Rôle × bloc

| Compte | Raccourcis | Aujourd'hui, CA | À faire / À surveiller | Factures et retenues à encaisser | Stock, avoirs | Chiffres clés, graphiques |
|---|---|---|---|---|---|---|
| Propriétaire avec « Je vends moi-même ici » | selon ses gestes, « Caisse » et « Nouvelle facture » compris | toute l'équipe | les siennes à faire, l'équipe à surveiller (`tableau-de-bord.md:33`) | toutes | oui | oui, TVA comprise |
| Propriétaire sans cette case | ni « Caisse » ni « Nouvelle facture » (`comptes-et-equipe.md:33`) ; « Nouveau devis », « Facture d'achat » selon la garde de leur geste | toute l'équipe | l'équipe à surveiller, aucun geste de vente à faire (écart de la maquette, E11.1) | toutes | oui | oui, TVA comprise |
| Administrateur de tous les établissements | selon ses cases | toute l'équipe s'il voit tous les documents | selon ses cases | toutes s'il voit toute l'équipe | selon ses cases | si coché et s'il voit tous les documents comptés ; TVA comprise |
| Administrateur d'une sélection | selon ses cases | idem | selon ses cases | idem | selon ses cases | idem, jamais la TVA (section 2, « Graphiques et chiffres clés du tableau de bord ») |
| Responsable | selon ses gestes | toute l'équipe | à faire et à surveiller | toutes | oui | si coché et s'il voit tous les documents comptés, sans TVA |
| Vendeur | selon ses gestes | « Mes ventes », ses encaissements, « Ma caisse » | ses entrées | les siennes s'il encaisse ou s'il est autorisé à contre-passer ; toutes avec « voir celles de toute l'équipe » (`tableau-de-bord.md:36`) | stock s'il voit les achats ; avoirs s'il les voit | jamais (`comptes-et-equipe.md:54`) |
| Observateur | aucun, sauf autorisations de vente cochées (`tableau-de-bord.md:13`) | s'il voit les factures | aucune, sauf les gestes qui lui sont cochés | les siennes s'il peut encaisser ou s'il est autorisé à contre-passer ; toutes avec « voir celles de toute l'équipe » | s'il les voit | jamais |
| Propriétaire ou membre autorisé d'un cabinet, dans son établissement | « Nouvelle facture » avec « Je facture moi-même ici » ou « Facturer » ; jamais « Caisse », « Nouveau devis », « Facture d'achat », « Les caisses » | « Honoraires » | factures, avoirs, paiements | factures selon ses cases ; jamais de retenue | avoirs ; jamais de stock | factures, avoirs, paiements seuls (`cabinets.md:102`), même sans « Chiffres clés » (`abonnements-formules.md:31`, point ouvert 2) |

Établissement sans « Revente d'articles », celui d'un cabinet compris : ni « Facture d'achat », ni « Stock à surveiller », ni N10, N12d, ni les entrées N12c des brouillons d'achat, d'avoir fournisseur, d'inventaire et des achats sans pièce, ni chiffre clé des achats, ni écart des prix (`activites-et-limites.md:44`, `ecrans.md:101`, section 2, « Graphiques et chiffres clés du tableau de bord », `:81` ; graphiques des achats : point ouvert 5) ; l'entrée N12c des factures reçues à traiter reste, « Factures d'achat » gardant son onglet « Reçues » (`ecrans.md:101`, `cabinets.md:101` ; cabinet : point ouvert 7). Sans « Chantiers », ni carte ni entrée des retenues ; sans « Hébergement », « Location », « Objets d'occasion », ni leurs entrées ; un cabinet, ni caisse, ni devis, ni stock (`cabinets.md:99`–`102`).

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
| établissement d'un cabinet | le forfait, les fonctions et leurs gardes ne valent que pour une société « Entreprise » (`abonnements-formules.md:27`) ; tant que la page de son abonnement ne dit pas ce qu'il prend, ni la garde ni les menus ne lui cachent ce qui lui sert (`:31`) : chiffres clés et graphiques montrés (point ouvert 2) |

## Tables d'autres parties lues

Chaque ligne : dans la portée de la session, par le lecteur de la partie qui la tient.

| Table | Partie | Ce qui se lit | Bloc | Règle | Index |
|---|---|---|---|---|---|
| `totaux_ventes_jour` | etablissement/factures | HT et TTC nets des avoirs, nombres de tickets, de factures et d'avoirs, HT et TTC des avoirs, HT des particuliers et des professionnels, des articles et des services, HT et coût de sortie ; vendeur : ses lignes | « Aujourd'hui », CA ou « Mes ventes », chiffre clé du CA, graphiques des ventes | `vitesse-et-tables-de-totaux.md:22`, `:94` ; `tableau-de-bord.md:14`, `:27`, `:86` | `totaux_ventes_jour_cle_unique (etablissement_id, jour, vendeur_id)` |
| `totaux_ventes_taux_jour` | etablissement/factures | base et TVA nettes par taux, territoire et nature | graphique « par taux » | `vitesse-et-tables-de-totaux.md:24` | unicité (etablissement_id, jour, territoire, taux, nature) |
| `totaux_encaissements_jour` | etablissement/paiements | encaissé, contre-passé, crédit d'avoir utilisé, remboursé, dépôts de garantie, par mode ; vendeur : ses lignes | « Aujourd'hui », encaissements par mode, état des caisses | `vitesse-et-tables-de-totaux.md:26` ; `tableau-de-bord.md:27`, `:28`, `:66` | unicité (etablissement_id, jour, vendeur_id, mode) |
| `totaux_produits_jour`, `totaux_clients_jour` | etablissement/factures | quantité, HT, coût de sortie par produit ; HT net par client | meilleurs produits, meilleurs clients | `vitesse-et-tables-de-totaux.md:27` | unicités (etablissement_id, jour, produit_id), (etablissement_id, jour, client_id) |
| `totaux_achats_jour` | etablissement/factures-d-achat | HT des achats validés et des avoirs fournisseur, TVA déductible par taux, par fournisseur | chiffre clé des achats, achats, meilleurs fournisseurs | `vitesse-et-tables-de-totaux.md:28` ; section 2, « Graphiques et chiffres clés du tableau de bord » | unicité (etablissement_id, jour, societe_id, fournisseur_id) |
| `totaux_stock_jour` | etablissement/produits | valeur à la fin du jour ; une ligne par jour qui a un mouvement | valeur du stock (bloc et graphique) | `vitesse-et-tables-de-totaux.md:30` | unicité (etablissement_id, jour) : dernière ligne au plus tard ce jour |
| `totaux_a_encaisser` | etablissement/paiements | nombre, restant dû, dont contre-passé, par vendeur, jour d'échéance, facture ou retenue ; retard calculé à la lecture ; lignes non soldées seulement (`nombre > 0`) | factures et retenues à encaisser, restant dû, ancienneté, entrée « en retard » | `vitesse-et-tables-de-totaux.md:34` ; `tableau-de-bord.md:34`–`36` | unicité (etablissement_id, vendeur_id, jour_echeance, nature), qui relit les lignes soldées gardées à zéro (essai B10) ; lecture : `totaux_a_encaisser_ouverts_idx`, demandé |
| `totaux_avoirs_ouverts` | etablissement/avoirs | nombre et montant restant | avoirs non utilisés, entrée | `vitesse-et-tables-de-totaux.md:35` ; `tableau-de-bord.md:65`–`66` | unicité (etablissement_id, avoir ou client), qui relit les bons soldés (B18) ; lecture : `totaux_avoirs_ouverts_restants_idx`, demandé |
| `TvaDeLaPeriode` (lecture) | societe/tva | TVA collectée moins déductible ; période, report et CA3 seulement dans une société à un établissement | chiffre clé et graphique de la TVA | section 2, « Graphiques et chiffres clés du tableau de bord », `:85` ; point ouvert 6 | celles de societe/tva, filtrées par l'établissement |
| `factures_achat` validées, `lignes_achat` | etablissement/factures-d-achat | jour, produit, quantité, coût unitaire net en centimes ; nom actuel du produit | « Écart des prix d'achat », seul graphique qui lit des lignes | `tableau-de-bord.md:81`–`83` ; `vitesse-et-tables-de-totaux.md:94` | demandés (« Index à demander ») : les achats validés de la période, puis leurs seules lignes par leur clé (`facture_achat_id = ANY`, G09b) ; jamais une jointure, qui relit toutes les lignes de l'établissement (G09) |
| `fournisseurs` (Société) | societe/fournisseurs | identifiant et seul nom, archivés compris, des fournisseurs des achats comptés | meilleurs fournisseurs | `isolation-espace-de-la-societe.md:60` (forme) | clé primaire (societe_id, id) |
| `factures` (tickets compris) | etablissement/factures | uuid, numéro, nom du client figé, `client_id`, `date_emission`, `cree_par`, TTC, statut, `restant_du`, `date_echeance`, `etat_transmission` | dernières ventes (six), lignes à encaisser, brouillons, entrées « en retard », « facture rejetée, refusée ou non transmise » (`tableau-de-bord.md:64`) et trop-perçu, vente après le dernier relevé, documents d'une fiche à anonymiser | `tableau-de-bord.md:20`, `:30`, `:34`, `:64` | `factures_liste_idx (etablissement_id, date_emission DESC NULLS FIRST, id DESC)` avec `date_emission IS NOT NULL` (B08) ; vendeur : `factures_vendeur_idx` (B09, B05d) ; brouillons : `factures_brouillons_idx` et `factures_brouillons_vendeur_idx` (F02, F03), jamais `factures_statut_idx` ; `factures_a_encaisser_idx (etablissement_id, date_echeance, id) WHERE restant_du > 0 AND numero IS NOT NULL` (B12), vendeur : `factures_a_encaisser_vendeur_idx`, tenu par etablissement/factures (B13d) ; `factures_tri_transmission_idx` (F11) ; `factures_tri_restant_du_idx` (trop-perçu, F12) ; `factures_client_idx` (F14, F14b) |
| `devis` | etablissement/devis | uuid (colonne demandée, point ouvert 15), numéro, statut, `date_validite`, `accepte_le`, `client_id` | entrées des devis ; documents d'une fiche à anonymiser (N4.6) | `tableau-de-bord.md:20` ; `catalogue.md:33` | `devis_a_suivre_idx`, demandé (F04) ; anonymisation devenue possible : `devis_client_en_cours_idx`, demandé (F15d) ; documents d'une fiche : `devis_client_idx`, demandé (F14b) |
| `produits` | etablissement/produits | nom, référence, `stock_quantite`, `seuil_alerte` (≥ 0, jamais vide), `suivi_stock`, `dernier_comptage_le` ; nom actuel | stock à surveiller, inventaire, meilleurs produits | `tableau-de-bord.md:21`, `:31` | (etablissement_id, dernier_comptage_le) (`cahier/2`) ; stock à surveiller : `produits_stock_a_surveiller_idx`, demandé (B16, B17), la requête répétant tout le prédicat de l'index (sinon B16b : 18 200 lignes relues) |
| `fiches_stock` | etablissement/produits | brouillons, dons sans attestation, dernier inventaire complet | entrées du stock | `tableau-de-bord.md:21` | (etablissement_id, complet, valide_le décroissant) ; partiels brouillon et don (`cahier/2`) |
| `clotures_caisse_personnelles` | etablissement/les-caisses | dernier `jusqu_au` de chaque `vendeur_id` | état des caisses, « caisses encore ouvertes », « Caisse à fermer » | `vitesse-et-tables-de-totaux.md:94` ; `caisse-et-clotures.md:84` ; point ouvert 9 | `clotures_caisse_personnelles_derniere_idx`, demandé : un `LATERAL … ORDER BY jusqu_au DESC LIMIT 1` par vendeur affecté (B05d), jamais `DISTINCT ON` (B05b) |
| `paiements` | etablissement/paiements | `cree_par`, `created_at` : un encaissement après le dernier relevé du vendeur | « caisses encore ouvertes », « Caisse à fermer » | `caisse-et-clotures.md:84` ; point ouvert 9 | `paiements_vendeur_idx (etablissement_id, cree_par, created_at DESC)`, demandé (B05d) |
| `clients` | etablissement/clients | nom ; dernière activité, nombre de documents (factures et devis) des particuliers inactifs depuis 3 ans | meilleurs clients (à qui voit les fiches clients), N4.6 | `catalogue.md:33` | partiel (etablissement_id, derniere_activite_le) des particuliers non anonymisés (`cahier/2`, F14) ; anonymisation devenue possible : colonne et partiel demandés (point ouvert 15), avec `factures_client_ouvertes_idx` et `devis_client_en_cours_idx` (F15d) |
| `preuves_operation`, état de preuve, `bordereaux_detaxe`, `visas_detaxe` | etablissement/factures | état et échéance de preuve, bordereau et date limite du visa | entrée et page N7.5 | `territoires-et-ventes-hors-de-france.md:85`, `:97`, `:102`, `:105` | état : `etats_preuve_facture`, partiel (etablissement_id, etat, echeance), proposé par etablissement/factures (point ouvert 15, F09) ; `bordereaux_detaxe_a_viser_idx (etablissement_id, visa_au_plus_tard_le, id)`, visas et annulations par leur unicité, cherchés pour chaque bordereau (F10b ; `NOT EXISTS` relit tous les visas, F10) |
| `transmissions_pdp` (Établissement) | societe/facture-electronique | factures reçues à traiter seulement : direction reçue, statut « à traiter » que fixe sa partie ; jamais une facture émise, dont l'état (rejetée, refusée, non transmise) se lit sur `factures.etat_transmission` (ligne `factures` ci-dessus, F11), `transmissions_pdp_a_suivre_idx` n'étant plus demandé | entrée N12c des factures reçues à traiter | `ecrans.md:101` ; `tableau-de-bord.md:64` | celui de sa partie, avec L40 (non essayé) |
| `remboursements_signales`, `paiements_en_ligne` | etablissement/paiement-en-ligne | remboursements à noter ou en échec (colonne de l'échec demandée, point ouvert 15), contestations | entrées du paiement par lien | `tableau-de-bord.md:58` | partiels (etablissement_id, signale_le), (etablissement_id, conteste_le) (`vitesse-et-tables-de-totaux.md:87`, F12) |
| `questions_pieces` (Lien) | cabinet/ventes-et-achats | questions des pièces que le compte voit : nombre, date attendue, statut | entrée, page N15.5 | `isolation-cabinets.md:82`–`83` ; `echanges-cabinet-client.md:26` | (societe_id, lien_id, etablissement_id, statut) (`vitesse-et-tables-de-totaux.md:45`) : le panneau la lit sans le lien, par le saut de PostgreSQL 18 (F08b, N15.5) ; `etablissement_id` absent de `cahier/2` (point ouvert 15) |
| `demandes_personnes` (Société) | societe/donnees-personnelles | demandes notées depuis une fiche de l'établissement | entrée du responsable | `tableau-de-bord.md:55` | (societe_id, etablissement_id) (`vitesse-et-tables-de-totaux.md:78`) relit les demandes closes (F13 : 1 600 lues pour 2) ; partiel demandé (F13b) |
| `etablissements` | societe/etablissements | nom, territoire (calendrier, TVA), activités cochées, état | en-tête, calendrier, blocs d'une activité | section 2, « Graphiques et chiffres clés du tableau de bord » ; `activites-et-limites.md:44` | clé primaire |
| `societes` | societe/identite | état (lecture seule, suspendue), type | gardes des gestes, page en lecture seule | `societe-et-etablissements.md` | clé primaire |
| `regimes_tva_societe` (Société) | societe/parametres-fiscaux | régime au jour, choisi ou non | TVA ; carte « Choisir le régime de TVA » (E3.8) | section 2, « Graphiques et chiffres clés du tableau de bord » ; `societe-et-etablissements.md:60` | celui de sa partie, essayé sous la forme (societe_id, date_effet DESC, created_at DESC) (B19, F16) |
| fin de l'exercice en cours | etablissement/clotures-de-caisse | date gardée et datée (`caisse-et-clotures.md:95`) | période « Exercice » | `tableau-de-bord.md:75`–`76` | aucune table : point ouvert 13 ; `fins_exercice` proposée, la ligne la plus récente de chacun des deux derniers exercices par `debut_exercice` (B21b), jamais les deux dernières lignes (B21) |
| `preferences_tableau_de_bord` (Société) | societe/tableau-de-bord | `reglages` de (societe_id, user_id, ecran = 'etablissement') | graphiques, ordre, type, filtres | section 2, « Graphiques et chiffres clés du tableau de bord » | unicité (societe_id, user_id, ecran) (B20) |
| `fonctions_societe` (Société) | societe/fonctions-et-options | par la seule garde commune | blocs d'une fonction | `abonnements-formules.md:55` ; point ouvert 3 | celui de la garde |
| `affectations`, `autorisations_affectations` | etablissement/equipe-de-l-etablissement | rôle, « Je vends moi-même ici », cases | « Bonjour », chaque garde | `tableau-de-bord.md:16` ; `comptes-et-equipe.md:50`, `:54`, `:56` | celles de leur partie |

Sources du point ouvert 14, sans table dans `cahier/2` ni le découpage (`periodes_taxe_sejour`, `attestations_assurance_etablissements` et `attestations_assurance`, `depots_garantie` et `contrats_location`, `preparations_modele_repete`, `contrats_depot`) : tables, index et essais T1 à T5 dans `tableau-de-bord.donnees-2.md`, « Entrées » et « Index à demander et essai ».

`comptes_paiement_en_ligne` n'est pas lu dans le panneau : le compte à reconnecter va à l'« À faire » de l'espace de la société (point ouvert 4).

## Chiffres clés et graphiques

Tables d'établissement, lues dans l'établissement de la session pour la seule période affichée (`vitesse-et-tables-de-totaux.md:18`, `:94`) ; à l'ouverture, depuis le 1er janvier de l'année précédente comparée (section 2, « Graphiques et chiffres clés du tableau de bord », `:87`), chacune par son unicité (essais G01 à G08 : passent, de 0,2 à 26 ms, meilleurs produits 127 à 137 ms).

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
| Par établissement | `totaux_ventes_jour` ; un seul établissement, sans filtre (section 2, « Graphiques et chiffres clés du tableau de bord ») | etablissement/factures |
| Écart des prix d'achat (avec « Revente d'articles », à qui voit les achats) | lignes des achats validés de la période, lues par leur clé (G09b), seule exception | etablissement/factures-d-achat |

Sans « Revente d'articles » : ni chiffre clé des achats ni écart ; « Achats » et « Meilleurs fournisseurs » proposés à zéro (point ouvert 5).

## Tables d'autres parties écrites

| Table | Action de la partie qui la tient | Geste |
|---|---|---|
| `preferences_tableau_de_bord` | enregistrement des préférences de societe/tableau-de-bord, `ecran = 'etablissement'`, en arrière-plan, valeur inconnue refusée (section 2, « Graphiques et chiffres clés du tableau de bord ») | W1 |
| `clients` (`anonymise_le`, colonnes vidées) | « Anonymiser » d'etablissement/clients, qui relit chaque fiche dans l'établissement actif (protocole, point 2) et refuse une fiche qui a une facture due, un devis en cours ou un brouillon (`catalogue.md:34`) ; jeton unique, journal d'audit | W2 |

