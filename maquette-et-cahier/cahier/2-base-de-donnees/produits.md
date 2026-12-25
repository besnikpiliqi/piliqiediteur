# produits

- Niveau : Établissement
- Partie : etablissement/produits
- Reprend : `database/migrations/2026_10_02_200003_create_produits_table.php`
- Rôle : fiche d'un produit acheté pour la revente, d'un article fabriqué ou préparé par l'entreprise, ou d'un objet d'occasion, avec son prix, son stock et son coût moyen.
- Règles : catalogue.md:36-43,47-54,70-74,81, achats-et-stock.md:22,37-42,54-64,67,74-76,112, livre-de-police-et-occasion.md:72-77,84, prix-et-tva.md:23,29-37,52-60,66,134,139, societe-et-etablissements.md:83, vitesse-et-tables-de-totaux.md:57,59,60, tableau-de-bord.md:21,31
- Droits : ajouter, modifier (code_barres, nom, taille, couleur, categorie_id, modele_id, unite_id, quantite_nette, unite_mesure, fournisseur_id, prix_vente_ttc, prix_a_revoir, taux_tva, taux_tva_sur_place, menu, composants_noms, composants_prix_ttc, composants_taux, composants_taux_sur_place, eco_contribution, copie_privee, garantie_legale, denree_alimentaire, prix_impose, pain_ou_riz, premiere_necessite, operation_metier, regime_tva, renove_motif, en_depot, etat_registre, suivi_stock, seuil_alerte, cout_dernier_achat_ht, dernier_comptage_le, derniere_vente_le, archive_le)
- Formulaire : reference, code_barres, nom, taille, couleur, categorie_id, modele_id, unite_id, quantite_nette, unite_mesure, prix_vente_ttc, taux_tva, taux_tva_sur_place, menu, composants_noms, composants_prix_ttc, composants_taux, composants_taux_sur_place, eco_contribution, copie_privee, garantie_legale, denree_alimentaire, prix_impose, pain_ou_riz, premiere_necessite, operation_metier, renove_motif, suivi_stock, seuil_alerte
- Conservation : jamais supprimé

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| sorte | liste(achete, fabrique, occasion) | non | — | produit né d'un achat ou d'un inventaire d'ouverture, article fabriqué ou préparé, ou objet d'occasion né du livre de police ou d'un inventaire d'ouverture |
| reference | texte(1,60) | non | — | référence telle que saisie, ou tirée de la séquence de l'établissement (« P000123 ») |
| reference_cle | clé(reference) | non | — | référence sans casse ni accents |
| code_barres | texte(1,50) | oui | — | code-barres, que plusieurs produits peuvent partager ; l'IMEI ou le numéro de série d'un objet d'occasion |
| nom | texte(1,200) | non | — | nom |
| nom_cle | clé(nom) | non | — | nom sans casse ni accents |
| taille | texte(1,20) | oui | — | taille |
| taille_cle | clé(taille) | oui | — | taille sans casse ni accents |
| couleur | texte(1,30) | oui | — | couleur |
| couleur_cle | clé(couleur) | oui | — | couleur sans casse ni accents |
| categorie_id | → categories_produits | oui | — | catégorie, de sorte « catégorie » |
| modele_id | → categories_produits | oui | — | modèle qui regroupe ses tailles et ses couleurs, de sorte « modèle » |
| unite_id | → unites_produits | oui | — | unité de vente ; vide : « unité » (C62) |
| quantite_nette | entier(1,999999999) | oui | — | quantité nette du conditionnement, pour le seul prix à l'unité de mesure des étiquettes |
| unite_mesure | liste(g, ml, mm) | oui | — | grammes, millilitres ou millimètres de la quantité nette |
| fournisseur_id | → fournisseurs | oui | — | fournisseur du dernier achat validé ; vide sans achat ou pour un objet acheté à un particulier |
| prix_vente_ttc | centimes(0,99999999999) | oui | — | prix de vente TTC ; vide pour un objet d'occasion tant qu'il n'est pas fixé |
| prix_a_revoir | booléen | non | false | puce « Prix à revoir » : le barème donnerait un autre prix depuis le dernier achat |
| taux_tva | taux(0,2000) | non | — | taux de TVA de la vente ; à emporter dans un établissement « Restauration » |
| taux_tva_sur_place | taux(0,2000) | oui | — | taux sur place, dans un établissement « Restauration » ; vide tant qu'il n'est pas confirmé |
| menu | booléen | non | false | menu à prix unique ; il ne se vend pas sans ses composants |
| composants_noms | liste de texte | oui | — | noms des composants du menu, dans leur ordre |
| composants_prix_ttc | liste de grand | oui | — | prix TTC à la carte de chacun, en centimes, dans le même ordre |
| composants_taux | liste de petit | oui | — | taux de TVA à emporter de chacun, en centièmes de point |
| composants_taux_sur_place | liste de petit | oui | — | taux de TVA sur place de chacun, en centièmes de point |
| eco_contribution | centimes(1,99999999999) | oui | — | éco-contribution DEEE TTC d'une unité, comprise dans le prix |
| copie_privee | centimes(1,99999999999) | oui | — | copie privée TTC d'une unité, comprise dans le prix |
| garantie_legale | booléen | non | false | « Garantie légale de conformité à mentionner » |
| denree_alimentaire | booléen | non | false | « Denrée alimentaire ou aliment pour animaux de compagnie revendu en l'état » |
| prix_impose | booléen | non | false | « Prix imposé (livre) » : jamais tarifé par le barème |
| pain_ou_riz | booléen | non | false | « Pain ou riz », exonéré d'office en Guadeloupe, en Martinique et à La Réunion |
| premiere_necessite | booléen | non | false | « Produit de première nécessité (liste de l'art. 50 duodecies) » |
| operation_metier | booléen | non | false | « Opération métier (CIBS L. 233-11) » d'un article fabriqué |
| regime_tva | liste(normal, marge) | non | normal | régime de revente d'un objet d'occasion |
| renove_motif | texte(1,500) | oui | — | motif de « Rénové ou transformé : n'est plus un bien d'occasion » ; vide : la case est décochée |
| objet_rachete_id | → objets_rachetes | oui | — | objet du livre de police dont le produit est né |
| en_depot | booléen | non | false | objet en dépôt-vente, hors de la valeur du stock |
| etat_registre | liste(en_atelier, reserve) | oui | — | état d'un objet d'occasion au registre des objets, sans effet sur le stock ; vide quand il est en vente |
| suivi_stock | booléen | non | — | stock suivi : jamais pour un article fabriqué, toujours pour un objet d'occasion |
| stock_quantite | entier | non | 0 | somme du grand livre du stock, écrite par ses seuls mouvements |
| cout_moyen_ht | grand(0,99999999999999) | oui | — | coût moyen pondéré HT en dix-millièmes d'euro, écrit par les seuls mouvements ; le prix d'achat d'un objet d'occasion |
| cout_dernier_achat_ht | grand(0,99999999999999) | oui | — | coût d'entrée unitaire du dernier achat validé, à défaut de l'inventaire d'ouverture, en dix-millièmes d'euro : base du barème et du seuil de revente à perte |
| seuil_alerte | entier(0,999999999) | non | 0 | stock auquel l'alerte part |
| dernier_comptage_le | jour | oui | — | date de la dernière fiche de comptage validée qui l'a compté |
| derniere_vente_le | instant | oui | — | sa dernière vente émise |
| marge_ht | calculé centimes : `CASE WHEN regime_tva = 'marge' AND prix_vente_ttc * 100 > cout_moyen_ht THEN round((prix_vente_ttc - cout_moyen_ht / 100.0) * 10000 / (10000 + taux_tva)) WHEN regime_tva = 'marge' THEN round(prix_vente_ttc - cout_moyen_ht / 100.0) ELSE round(prix_vente_ttc * 10000.0 / (10000 + taux_tva)) - round(cout_moyen_ht / 100.0) END` | oui | — | marge HT d'une unité ; vide sans prix ou sans coût |
| marge_sans_tva | calculé centimes : `prix_vente_ttc - round(cout_moyen_ht / 100.0)` | oui | — | la même quand la société vend sans TVA |
| archive_le | instant | oui | — | archivage : il n'est plus proposé et se restaure |

- Unique : (etablissement_id, reference_cle)
- Unique : (etablissement_id, objet_rachete_id)
- Unique : `produits_une_declinaison` : (etablissement_id, modele_id, taille_cle, couleur_cle) où `modele_id IS NOT NULL` nuls égaux
- Contrôle : `produits_nom_ecrit` : `nom ~ '\S' AND reference ~ '\S'`
- Contrôle : `produits_reference_du_livre` : `(objet_rachete_id IS NOT NULL) = (reference ~* '^occ-[0-9]+$')` — « OCC- » suivi d'un numéro est réservé aux objets du livre de police
- Contrôle : `produits_modele_hors_occasion` : `modele_id IS NULL OR sorte <> 'occasion'`
- Contrôle : `produits_mesure_complete` : `(quantite_nette IS NULL) = (unite_mesure IS NULL)`
- Contrôle : `produits_prix_d_un_produit` : `prix_vente_ttc IS NOT NULL OR sorte = 'occasion'`
- Contrôle : `produits_prix_a_revoir_du_bareme` : `NOT prix_a_revoir OR (sorte = 'achete' AND NOT prix_impose)`
- Contrôle : `produits_contributions_comprises` : `prix_vente_ttc IS NULL OR coalesce(eco_contribution, 0) + coalesce(copie_privee, 0) <= prix_vente_ttc`
- Contrôle : `produits_achete_seulement` : `sorte = 'achete' OR (NOT denree_alimentaire AND NOT prix_impose)`
- Contrôle : `produits_fabrique` : `sorte = 'fabrique' OR (NOT operation_metier AND NOT menu)`
- Contrôle : `produits_fabrique_sans_achat` : `sorte <> 'fabrique' OR num_nonnulls(fournisseur_id, cout_moyen_ht, cout_dernier_achat_ht, dernier_comptage_le) = 0`
- Contrôle : `produits_composants_d_un_menu` : `CASE WHEN composants_noms IS NULL THEN num_nonnulls(composants_prix_ttc, composants_taux, composants_taux_sur_place) = 0 ELSE menu AND cardinality(composants_noms) BETWEEN 1 AND 30 AND cardinality(composants_prix_ttc) = cardinality(composants_noms) AND cardinality(composants_taux) = cardinality(composants_noms) AND cardinality(composants_taux_sur_place) = cardinality(composants_noms) END IS TRUE` — un nom, un prix et deux taux par composant
- Contrôle : `produits_composants_valeurs` : `composants_noms IS NULL OR (array_position(composants_noms, NULL) IS NULL AND 0 < ALL (composants_prix_ttc) AND 0 <= ALL (composants_taux) AND 2000 >= ALL (composants_taux) AND 0 <= ALL (composants_taux_sur_place) AND 2000 >= ALL (composants_taux_sur_place)) IS TRUE`
- Contrôle : `produits_occasion` : `CASE WHEN sorte = 'occasion' THEN eco_contribution IS NULL AND archive_le IS NULL AND NOT pain_ou_riz AND NOT premiere_necessite ELSE regime_tva = 'normal' AND renove_motif IS NULL AND objet_rachete_id IS NULL AND NOT en_depot END` — un objet d'occasion ne s'archive pas : son stock à 0 le sort des ventes
- Contrôle : `produits_renove_au_regime_general` : `renove_motif IS NULL OR (regime_tva = 'normal' AND renove_motif ~ '\S')`
- Contrôle : `produits_depot_du_livre` : `NOT en_depot OR (objet_rachete_id IS NOT NULL AND cout_moyen_ht IS NULL)`
- Contrôle : `produits_stock_selon_la_sorte` : `CASE sorte WHEN 'fabrique' THEN NOT suivi_stock AND stock_quantite = 0 WHEN 'occasion' THEN suivi_stock AND stock_quantite IN (0, 1) ELSE suivi_stock OR stock_quantite = 0 END`
- Index : (etablissement_id, nom_cle, id) où `archive_le IS NULL` — liste des produits et tri « Produit », cinquante par page
- Index : (etablissement_id, stock_quantite, id) où `archive_le IS NULL` — tri « Stock », filtres « En stock » et « En rupture »
- Index : (etablissement_id, prix_vente_ttc, id) où `archive_le IS NULL` — tri « PV TTC »
- Index : (etablissement_id, taux_tva, id) où `archive_le IS NULL` — tri « TVA »
- Index : (etablissement_id, derniere_vente_le DESC NULLS LAST, id DESC) où `archive_le IS NULL` — tri « Dernière vente »
- Index : (etablissement_id, marge_ht, id) où `archive_le IS NULL` — tri « Marge HT »
- Index : (etablissement_id, marge_sans_tva, id) où `archive_le IS NULL` — tri « Marge HT » d'une société qui vend sans TVA
- Index : (etablissement_id, sorte, nom_cle, id) où `archive_le IS NULL` — filtres des articles fabriqués et des objets d'occasion, et leurs compteurs
- Index : (etablissement_id, categorie_id, nom_cle, id) — filtre « Catégorie », et les fiches d'une catégorie
- Index : (etablissement_id, fournisseur_id, nom_cle, id) où `archive_le IS NULL` — filtre « Fournisseur », et « Proposer depuis le stock bas » d'une commande
- Index : (etablissement_id, taille_cle, nom_cle, id) où `taille IS NOT NULL AND archive_le IS NULL` — filtre « Taille »
- Index : (etablissement_id, couleur_cle, nom_cle, id) où `couleur IS NOT NULL AND archive_le IS NULL` — filtre « Couleur »
- Index : (etablissement_id, nom_cle, id) où `archive_le IS NOT NULL` — produits archivés et leur compteur
- Index : (etablissement_id, nom_cle, id) où `prix_a_revoir AND archive_le IS NULL` — filtre « Prix à revoir »
- Index : (etablissement_id, nom_cle, id) où `sorte = 'occasion' AND prix_vente_ttc IS NULL AND stock_quantite = 1` — filtre « Prix à fixer »
- Index : (etablissement_id, nom_cle, id) où `sorte = 'achete' AND suivi_stock AND stock_quantite <= seuil_alerte AND archive_le IS NULL` — tuile « À réapprovisionner » et stock à surveiller du tableau de bord
- Index : (etablissement_id, dernier_comptage_le NULLS FIRST, id) où `sorte = 'achete' AND suivi_stock AND archive_le IS NULL` — produits non comptés depuis douze mois
- Index : (etablissement_id, created_at, id) où `sorte = 'occasion' AND stock_quantite = 1` — objets d'occasion en stock, et ceux en stock depuis plus de 90 jours
- Index : (etablissement_id, id) où `stock_quantite <> 0` — produits qu'une cession fait sortir, par paquets de 500
- Index : (etablissement_id, code_barres) où `code_barres IS NOT NULL` — lecture d'un code-barres, avertissement d'un code déjà porté
- Index : (etablissement_id, nom_cle) trigrammes — recherche d'un produit dans la liste, à la caisse et sur un document
- Figé : toujours : sorte, reference, objet_rachete_id — la naissance d'un produit et sa référence ne changent jamais
- Figé : quand `renove_motif IS NOT NULL AND derniere_vente_le IS NOT NULL` : renove_motif, regime_tva — la case ne se décoche plus après une vente
- Déclencheur : `produits_20_nait_de_son_document` : refuse un produit acheté ou d'occasion créé hors de la transaction qui valide sa facture d'achat ou son inventaire d'ouverture, ou qui inscrit son objet au livre de police, un tel produit dans un établissement sans « Revente d'articles », et tout produit né avec un stock ou un coût moyen
- Déclencheur : `produits_20_choix_permis` : refuse, quand il change, une catégorie, un modèle ou une unité archivés, une catégorie de sorte « modèle » et un modèle de sorte « catégorie »
