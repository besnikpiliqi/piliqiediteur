# Tableau de bord de l'établissement · données

Annexe de `tableau-de-bord.md`, section 4. Toute lecture se fait dans l'établissement de la session (`EtablissementScope`) ou dans sa société (`SocieteScope`), par le lecteur que fournit la partie qui tient la table : le lecteur d'une table de totaux (contrat `TableDeTotaux` de L91) ou la source d'une entrée de l'« À faire » (contrat de `commun/a-faire`). La partie n'écrit aucune requête sur la table d'une autre partie (`organisation-du-travail.md`, plan par partie). Aucune lecture ne passe hors de la portée : aucune ne contourne un scope, aucune ne relit les documents pour un total.

## Tables de la partie

Aucune : la partie n'a ni table, ni migration, ni modèle de données (`parties.json`, « tables » vide). `app:verifier-isolation` n'a rien de nouveau à vérifier pour elle (protocole, point 6).

## Tables d'autres parties lues

| Table | Partie qui la tient | Ce qui se lit | Bloc | Lecture permise | Index |
|---|---|---|---|---|---|
| `totaux_ventes_jour` | etablissement/factures | HT et TTC nets des avoirs, nombres de tickets, de factures et d'avoirs, HT et TTC des avoirs, HT des particuliers et des professionnels, des articles et des services, HT et coût de sortie des articles suivis ; pour un vendeur, ses lignes seules | « Aujourd'hui » (ventes du jour, panier moyen), chiffre d'affaires ou « Mes ventes » de la semaine, du mois et de l'année, chiffre clé du CA, graphiques des ventes, CA par an ou par exercice, particuliers et professionnels, articles et services, nombre de ventes et panier moyen, avoirs, jours de la semaine, marge brute | `vitesse-et-tables-de-totaux.md:22`, `:94` ; `tableau-de-bord.md:86` ; vendeur : `tableau-de-bord.md:14`, `:27` | unicité (etablissement_id, jour, vendeur_id) |
| `totaux_ventes_taux_jour` | etablissement/factures | base et TVA nettes par taux, territoire et nature | graphique « par taux » | `vitesse-et-tables-de-totaux.md:24`, `:94` | unicité (etablissement_id, jour, territoire, taux, nature) |
| `totaux_encaissements_jour` | etablissement/paiements | encaissé, contre-passé, crédit d'avoir utilisé, remboursé, dépôts de garantie reçus, rendus et gardés, par mode ; pour un vendeur, ses lignes seules | « Aujourd'hui » (encaissé par mode, « Remboursé » à part, dépôts de garantie à part), graphique des encaissements par mode, état des caisses | `vitesse-et-tables-de-totaux.md:26`, `:94` ; `tableau-de-bord.md:27`, `:28`, `:66` | unicité (etablissement_id, jour, vendeur_id, mode) |
| `totaux_produits_jour` | etablissement/factures | quantité, HT, coût de sortie par produit | meilleurs produits | `vitesse-et-tables-de-totaux.md:27`, `:94` | unicité (etablissement_id, jour, produit_id) |
| `produits` | etablissement/produits | nom actuel ; pour le stock à surveiller : nom, référence, quantité en stock, seuil | meilleurs produits ; « Stock à surveiller » | `tableau-de-bord.md:31` ; `isolation-espace-de-la-societe.md:60` | partiel (etablissement_id) où suivi en stock et quantité ≤ seuil : à demander (point ouvert 10) |
| `totaux_clients_jour`, `clients` | etablissement/factures ; etablissement/clients | HT net par client ; nom de la fiche, à qui voit les fiches clients | meilleurs clients | `vitesse-et-tables-de-totaux.md:27`, `:94` ; `isolation-espace-de-la-societe.md:60` | unicité (etablissement_id, jour, client_id) ; clé primaire |
| `totaux_achats_jour` | etablissement/factures-d-achat | HT des achats validés et des avoirs fournisseur, TVA déductible par taux, par fournisseur | chiffre clé des achats, graphique des achats, meilleurs fournisseurs | `vitesse-et-tables-de-totaux.md:28`, `:94` ; `tableau-de-bord.md:71` | unicité (etablissement_id, jour, societe_id, fournisseur_id) |
| `fournisseurs` (niveau Société) | societe/fournisseurs | identifiant et seul nom, archivés compris, des fournisseurs des achats comptés | meilleurs fournisseurs | `isolation-espace-de-la-societe.md:60` (filtré par la société et par les fournisseurs des achats, sans nom d'établissement) | clé primaire (societe_id, id) |
| `totaux_stock_jour` | etablissement/produits | valeur du stock à la fin du jour | graphique de la valeur du stock | `vitesse-et-tables-de-totaux.md:30`, `:94` | unicité (etablissement_id, jour) |
| `totaux_a_encaisser` | etablissement/paiements | nombre, restant dû, dont contre-passé, par vendeur, jour d'échéance, facture ou retenue ; le retard se calcule à la lecture | carte « Factures à encaisser », chiffre clé du restant dû et de sa part en retard, graphique par ancienneté | `vitesse-et-tables-de-totaux.md:34`, `:94` ; `tableau-de-bord.md:34`–`36` | unicité (etablissement_id, vendeur_id, jour_echeance, nature) |
| `totaux_avoirs_ouverts` | etablissement/avoirs | nombre et montant restant | carte « Avoirs non utilisés » | `vitesse-et-tables-de-totaux.md:35`, `:94` ; `tableau-de-bord.md:65`–`66` | unicité (etablissement_id, avoir ou client) |
| `TvaDeLaPeriode` (lecture, pas une table) | societe/tva | TVA collectée moins déductible du mois, période, report du crédit | chiffre clé et graphique de la TVA | `tableau-de-bord.md:72`, `:85` ; `vitesse-et-tables-de-totaux.md:94` | celles de `societe/tva` |
| `lignes_achat` et `factures_achat` validées | etablissement/factures-d-achat | jour, produit, quantité, coût unitaire net en centimes ; nom actuel du produit | « Écart des prix d'achat », seul graphique qui lit des lignes | `isolation-espace-de-la-societe.md:60` ; `tableau-de-bord.md:81`–`83` ; `vitesse-et-tables-de-totaux.md:94` | (etablissement_id, valide_le, produit_id) : à demander (point ouvert 10) |
| `factures` (tickets compris) | etablissement/factures | uuid, numéro, nom du client figé, instant d'émission, vendeur, TTC, état, restant dû, échéance | « Dernières ventes » (six lignes), lignes de « Factures à encaisser », brouillons | `tableau-de-bord.md:30`, `:34` ; `vitesse-et-tables-de-totaux.md` (un écran ne lit que ce qu'il montre) | (etablissement_id, emise_le décroissant), (etablissement_id, vendeur_id, emise_le décroissant), partiel (etablissement_id, echeance) où restant dû > 0 : à demander (point ouvert 10) |
| `clotures_caisse_personnelles` | etablissement/les-caisses | dernier `jusqu_au` de chaque vendeur | état des caisses (« Aujourd'hui ») | `vitesse-et-tables-de-totaux.md:94` (« les caisses ouvertes ») ; `caisse-et-clotures.md:84` | (etablissement_id, vendeur_id, jusqu_au décroissant) : point ouvert 9 |
| `preferences_tableau_de_bord` (niveau Société) | societe/tableau-de-bord | `reglages` de la ligne (societe_id, user_id, ecran = 'etablissement') | graphiques affichés, ordre, type, filtres | `tableau-de-bord.md:88` | unicité (societe_id, user_id, ecran) |
| `fonctions_societe` (niveau Société) | societe/fonctions-et-options | par la seule garde commune : « Chiffres clés », « TVA en temps réel » prises au jour | blocs soumis à une fonction | `abonnements-formules.md:55` ; `vitesse-et-tables-de-totaux.md:89` (l'écran ne lit pas l'abonnement : point ouvert 12) | celui de la garde |
| `affectations`, `autorisations_affectations` | etablissement/equipe-de-l-etablissement | rôle du compte, « Je vends moi-même ici », cases (voir toute l'équipe, encaisser, voir les graphiques…) | « Bonjour » et son rôle, chaque garde de bloc et de bouton | `tableau-de-bord.md:16` ; `comptes-et-equipe.md:50`, `:54`, `:56` | celles de leur partie |
| `questions_pieces` (niveau Lien) | cabinet/ventes-et-achats | nombre et date attendue des questions des pièces que le compte voit | entrée « Comptable · N questions… », page N15.5 | `echanges-cabinet-client.md:26` | celui de sa partie, par établissement et pièce |
| `preuves_operation`, `bordereaux_detaxe`, `visas_detaxe` | etablissement/factures | état de preuve et date, bordereau et date limite du visa | entrée « Preuves et visas », page N7.5 | `territoires-et-ventes-hors-de-france.md:85`, `:97`, `:102`, `:105` | ceux de sa partie, par établissement et état |
| `demandes_personnes` (niveau Société) | societe/donnees-personnelles | demandes notées depuis une fiche de l'établissement | entrée du responsable, « Ouvrir la demande » | `tableau-de-bord.md:55` | celui de sa partie, filtré par l'établissement de la fiche |
| `clients` | etablissement/clients | nom, dernière activité, nombre de documents des fiches de particulier inactives depuis 3 ans | entrée et fenêtre « Fiches à anonymiser » (N4.6) | `catalogue.md:33` | partiel (etablissement_id, derniere_activite_le) des fiches de particulier non anonymisées (`cahier/2`, `clients.md`) |
| `regimes_tva_societe` (niveau Société) | societe/parametres-fiscaux | régime choisi ou non | carte « Choisir le régime de TVA de la société » (E3.8) | `societe-et-etablissements.md:60` | celui de sa partie |

## Chiffres clés et graphiques

Toutes ces tables sont des tables d'établissement, lues dans l'établissement de la session pour la seule période affichée (`vitesse-et-tables-de-totaux.md:18`, `:94`).

| Chiffre clé ou graphique | Table de totaux | Partie qui la tient |
|---|---|---|
| CA HT du mois net des avoirs et sa variation sur un an ; ventes ; CA par an ou par exercice ; particuliers et professionnels ; articles et services ; nombre de ventes et panier moyen ; avoirs ; jours de la semaine ; marge brute | `totaux_ventes_jour` | etablissement/factures |
| Achats HT nets (chiffre clé, seulement avec « Revente d'articles ») ; achats ; meilleurs fournisseurs (avec le nom du fournisseur, `societe/fournisseurs`) | `totaux_achats_jour` | etablissement/factures-d-achat |
| TVA à payer (chiffre clé, toujours « estimation ») ; TVA | `TvaDeLaPeriode` (`totaux_ventes_taux_jour`, `totaux_achats_jour`) | societe/tva |
| Restant dû des clients et sa part en retard ; factures à encaisser par ancienneté | `totaux_a_encaisser` | etablissement/paiements |
| Par taux | `totaux_ventes_taux_jour` | etablissement/factures |
| Encaissements par mode, remboursements à part | `totaux_encaissements_jour` | etablissement/paiements |
| Meilleurs produits ; meilleurs clients (à qui voit les fiches clients) | `totaux_produits_jour`, `totaux_clients_jour` | etablissement/factures |
| Valeur du stock | `totaux_stock_jour` | etablissement/produits |
| Par établissement | `totaux_ventes_jour` ; dans le panneau, un seul établissement, sans filtre d'établissement (`tableau-de-bord.md:77`) | etablissement/factures |
| Écart des prix d'achat (avec « Revente d'articles », à qui voit les achats) | lignes des achats validés de la période, par un index, seule exception | etablissement/factures-d-achat |

## Tables d'autres parties écrites

| Table | Action de la partie qui la tient | Geste |
|---|---|---|
| `preferences_tableau_de_bord` | action d'enregistrement des préférences de societe/tableau-de-bord, `ecran = 'etablissement'`, en arrière-plan, valeur inconnue refusée (`tableau-de-bord.md:88`) | W1 |
| `clients` (`anonymise_le`, colonnes vidées) | action « Anonymiser » de etablissement/clients, qui relit chaque fiche dans l'établissement actif (protocole, point 2) et refuse une fiche qui a une facture due, un devis en cours ou un brouillon (`catalogue.md:34`) | W2 |

## Entrées de l'« À faire » et de l'« À surveiller » de l'établissement

Chaque entrée est fournie par la partie qui tient ses données, lue par son index, et ajoutée par le lot de cette partie ; L29 pose l'assemblage, les filtres et les entrées des lots déjà faits. Les entrées « jamais dans un établissement » (`tableau-de-bord.md:43`–`47`, `:59`, `:60`, `:62`, `:63`) n'y sont pas.

| Entrée | Source (partie) | Index | Pour qui | Geste | Lot |
|---|---|---|---|---|---|
| Brouillons de facture, devis envoyé à 7 jours de sa fin, devis accepté | etablissement/factures, etablissement/devis | partiels par état : à demander (point ouvert 10) | qui peut faire le geste ; « À surveiller » : propriétaire, responsables, administrateurs qui voient ces documents (`tableau-de-bord.md:17`–`20`) | N13, N12a, N12b | L21, L25 |
| Brouillons de facture d'achat, d'avoir fournisseur, d'inventaire d'ouverture ; factures reçues ; achats sans pièce | etablissement/factures-d-achat, avoirs-fournisseur, inventaire-d-ouverture | partiel (etablissement_id, date_facture) où pièce manquante (`factures_achat.md`) | qui voit les achats | N13, N12c | L17, L18, L19, L40 |
| Fiche de stock en brouillon, inventaire à 11 mois puis urgent à 12, don sans attestation | etablissement/produits | `fiches_stock` : partiels brouillon et don ; (etablissement_id, complet, valide_le) | propriétaire, responsables, comptes qui ajustent le stock (`tableau-de-bord.md:21`) | N13 (« Compter »), N12d | L78 |
| Modèle répété à revoir | etablissement/factures | celui des modèles | qui peut le modifier (`tableau-de-bord.md:22`) | N12a | L98 |
| Caisse à fermer | etablissement/les-caisses | celui des relevés | qui tient une caisse | N6 | L24 |
| Taxe de séjour, retenue échue, attestation d'assurance, dépôt de garantie à rendre | taxe-de-sejour, retenues-a-encaisser, attestations-d-assurance, contrats-de-location | ceux de leurs parties | qui peut faire le geste (`tableau-de-bord.md:37`–`41`) | N12h, N12g, N12i, N12j | L31, L32, L33 |
| Dépôt-vente échu, somme due au déposant | etablissement/livre-de-police | celui des dépôts | qui tient le livre | N12m | L44 |
| Questions de votre comptable | cabinet/ventes-et-achats | par établissement et pièce | tout compte qui voit la pièce | N12k | L52 |
| Preuves et visas à suivre | etablissement/factures | par établissement et état | qui note les preuves (`societe-et-etablissements.md:19`) | N12l | lot de sa partie (point ouvert 13) |
| Rétractation : avoir à émettre, remboursement | etablissement/devis, etablissement/avoirs | par état | qui émet l'avoir (`devis.md:56`) | N12e, N13 | L25, L23 |
| Facture rejetée, refusée ou non transmise | societe/facture-electronique (`transmissions_pdp`, niveau Établissement) | par établissement et état | qui voit ces factures (`tableau-de-bord.md:64`) | N12a | L39, L41 |
| Paiement par lien : contestation, trop-perçu, remboursement à noter ou en échec, compte à reconnecter | etablissement/paiement-en-ligne, societe/integrations | ceux de leurs parties | qui « Intégrations et paiement en ligne » nomme (`tableau-de-bord.md:58`) | N13 (« Noter », « Reconnecter »), N12a | L82 |
| Demande d'une personne notée depuis une fiche | societe/donnees-personnelles | celui de sa partie | responsable (`tableau-de-bord.md:55`) | N12n | L80 |
| Fiches à anonymiser ; fiche dont l'anonymisation est devenue possible | etablissement/clients | partiel des particuliers inactifs | qui peut anonymiser (`catalogue.md:33`, `tableau-de-bord.md:57`) | L1, W2 | L80 |
| Régime de TVA à choisir | societe/parametres-fiscaux | celui de sa partie | tout compte, établissement d'un territoire de la TVA seulement (`societe-et-etablissements.md:60`) | aucun bouton | L10 |

## Champs des écrans

| Donnée affichée | Source | Index ou calcul |
|---|---|---|
| « Bonjour », rôle, date du jour | compte et affectation ; calendrier du territoire de l'établissement | calculé |
| Ventes du jour TTC puis HT, nombres de tickets et de factures | `totaux_ventes_jour` du jour | unicité de la table |
| Encaissé par mode, « Remboursé » par mode, dépôts reçus et rendus | `totaux_encaissements_jour` du jour | unicité de la table |
| Panier moyen TTC | TTC du jour ÷ nombre de ventes, en centimes, arrondi une fois | calculé |
| État des caisses | relevés et encaissements du jour par vendeur | point ouvert 9 |
| CA de la semaine, du mois, de l'année et leurs écarts (« vs semaine dernière, mêmes jours ») | `totaux_ventes_jour`, sommes de jours | calculé (`tableau-de-bord.md:29`) |
| Dernières ventes | `factures` | (etablissement_id, emise_le décroissant), six lignes |
| Factures à encaisser : total, nombre, en retard, à échoir, contre-passées, retenues | `totaux_a_encaisser` ; lignes : `factures` | unicité ; partiel restant dû |
| Stock à surveiller | `produits` | partiel stock ≤ seuil |
| Avoirs non utilisés : nombre et montant | `totaux_avoirs_ouverts` | unicité |
| Compteurs des filtres d'urgence et de chaque entrée | sources de l'« À faire » | index de chaque source ; filtrage dans le navigateur |
| Quatre chiffres clés du mois et leur variation sur un an | `totaux_ventes_jour`, `totaux_achats_jour`, `TvaDeLaPeriode`, `totaux_a_encaisser` | calculé, même jour de l'an passé (`tableau-de-bord.md:29`) |
| Dix-neuf graphiques, détail d'une barre, « Voir les chiffres » | tables de totaux de la période, reçues en une lecture | calculé dans le navigateur (`tableau-de-bord.md:87`) |
| Phrase grise des établissements non comptés | aucune dans le panneau d'un établissement (un seul établissement) | sans objet |
| Message « Les totaux de cette page ont été refaits cette nuit… », 30 jours | journal de la vérification de chaque nuit (L91) | `vitesse-et-tables-de-totaux.md:19` |
| Fenêtre « Fiches à anonymiser » : nom, dernière activité, nombre de documents, « N fiches cochées sur M » | `clients` ; documents du client | partiel des particuliers inactifs ; compte par l'index des documents du client ; « cochées » calculé dans le navigateur |
| N15.5 : pièce, fournisseur, date, montant, question, date attendue | `questions_pieces`, `factures_achat` | celui de cabinet/ventes-et-achats |
| N7.5 : quatre groupes et leurs compteurs, document, client, date, nature, ce qui manque | `preuves_operation`, `bordereaux_detaxe` | par établissement et état ; filtres dans le navigateur |
