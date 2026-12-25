# lignes_facture

- Niveau : Établissement
- Partie : etablissement/factures
- Reprend : `database/migrations/2026_10_03_100004_create_lignes_facture_table.php`
- Rôle : ligne d'un ticket ou d'une facture, calculée une seule fois, en centimes, et reprise telle quelle par les avoirs, les totaux, les clôtures et la TVA.
- Règles : documents-de-vente.md:66-77, documents-de-vente.md:108-114, documents-de-vente.md:132-144, prix-et-tva.md:51-94, prix-et-tva.md:112-141, tva-sur-la-marge.md:21-38, hebergement-chantiers-location.md:45-52, hebergement-chantiers-location.md:66-67, territoires-et-ventes-hors-de-france.md:21-33, territoires-et-ventes-hors-de-france.md:72, guichet-unique-oss.md:35-46, catalogue.md:56,57, societe-et-etablissements.md:80,83, regime-micro-et-reel.md:15, declaration-de-tva.md:63, production-comptable-du-cabinet.md:28,29, equipe-du-cabinet.md:46, tva-exigible-et-regimes.md:45
- Droits : ajouter, modifier, supprimer
- Formulaire : produit_id, service_id, nature, description, reference, quantite, prix_unitaire_ttc, taux_tva, motif_sans_tva, remise_pourcentage, remise_montant, regime_tva, consommation, travaux_logement, garantie_decennale, lieu_taxation, service_electronique, prestation_immaterielle, operation_metier, cession_investissement, logement_social, avancement_cumule
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| facture_id | → factures | non | — | document de la ligne |
| ordre | petit(1,9999) | non | — | place de la ligne sur le document |
| nature | liste(bien, service, debours, taxe_sejour, acompte) | non | — | livraison de bien, prestation de services, débours, taxe de séjour ou acompte déduit, gardé en positif |
| produit_id | → produits | oui | — | produit vendu |
| service_id | → services | oui | — | service vendu |
| ligne_devis_id | → lignes_devis | oui | — | ligne du devis que reprend une ligne de situation |
| honoraire_a_facturer_id | → honoraires_a_facturer | oui | — | ligne d'« Honoraires à facturer » qu'elle reprend, dans un établissement d'un cabinet |
| avancement_cumule | taux(0,10000) | oui | — | avancement cumulé de la ligne de situation ; ses montants sont ceux de ce seul document |
| facture_acompte_id | → factures | oui | — | facture d'acompte déduite |
| recu_acompte_id | → recus_paiement | oui | — | reçu d'acompte déduit |
| acompte_sur | liste(bien, service) | oui | — | nature des lignes que payait la part déduite |
| description | texte(1,500) | non | — | article, service ou somme, imprimé |
| reference | texte(1,60) | oui | — | référence imprimée, ou celle de la pièce d'un débours |
| quantite | entier(1,999999) | non | 1 | quantité, toujours entière |
| unite_nom | texte(1,50) | oui | — | nom de l'unité, copié du produit ; vide : « unité » |
| unite_code | liste(C62, H87, PR, SET, DZN, XBX, XPK, XBO, XRO, XSA) | non | C62 | code de l'unité, copié du produit |
| prix_unitaire_ttc | centimes(-1,99999999999) | non | — | PU TTC de l'article, au taux compris dans ce prix |
| prix_unitaire_ht | grand(-10000,999999999990000) | oui | — | PU HT exact, en millionièmes d'euro ; vide pour une ligne sans TVA de vente ou sur la marge |
| taux_tva_du_prix | taux(0,2700) | oui | — | taux compris dans le PU TTC ; il diffère du taux de la ligne quand la vente se paie hors taxe |
| taux_tva | taux(0,2700) | oui | — | taux de TVA, de TGCA ou du pays du guichet unique ; vide pour un débours et la taxe de séjour |
| motif_sans_tva | texte(1,60) | oui | — | clé du motif d'une ligne à 0 %, qui mène à son code VATEX |
| mention_sans_tva | texte(1,500) | oui | — | mention imprimée de ce motif, avec son article |
| remise_pourcentage | taux(1,10000) | oui | — | remise de la ligne saisie en pourcentage ; vide pour une remise en euros |
| remise_montant | centimes(0,99999999999) | non | 0 | remise TTC de la ligne, arrondie une fois |
| part_remise_totale | centimes(0,99999999999) | non | 0 | part de la ligne dans la remise sur le total, ajoutée à sa remise imprimée |
| montant_ttc | centimes(-1,99999999999) | non | — | TTC de la ligne, remises déduites ; la part d'un acompte peut valoir 0 € ou − 0,01 € |
| montant_tva | centimes(0,99999999999) | non | — | TVA de la ligne, centime d'ajustement du taux compris ; sur la marge, TVA de la marge |
| montant_ht | centimes(-2,99999999999) | non | — | HT de la ligne, TTC moins TVA ; sur la marge, HT de la marge |
| regime_tva | liste(normal, marge, marge_globale) | non | normal | régime général, marge objet par objet, ou marge globalisée, qui se calcule par mois hors de la ligne |
| prix_achat | centimes(0,99999999999) | oui | — | prix d'achat de l'objet vendu sur la marge |
| chiffre_affaires | calculé centimes : `CASE WHEN nature IN ('bien', 'service') THEN montant_ttc - montant_tva ELSE 0 END` | non | — | chiffre d'affaires hors taxe de la ligne, part hors marge comprise |
| hors_marge | calculé centimes : `CASE WHEN regime_tva = 'marge' THEN montant_ttc - montant_ht - montant_tva ELSE 0 END` | non | — | part hors marge d'une ligne sur la marge |
| consommation | liste(sur_place, a_emporter) | oui | — | mode de la ligne dans un établissement « Restauration » |
| eco_contribution | centimes(0,99999999) | non | 0 | éco-contribution TTC d'un article, comprise dans son prix |
| copie_privee | centimes(0,99999999) | non | 0 | copie privée TTC d'un article, comprise dans son prix |
| travaux_logement | booléen | non | false | travaux dans un logement au taux intermédiaire ou réduit |
| garantie_decennale | booléen | non | false | travaux soumis à l'assurance décennale |
| garantie_conformite | booléen | non | false | garantie légale de conformité à mentionner |
| lieu_taxation | liste(regle_generale, immeuble, restauration, hebergement, location_courte_duree, transport_personnes, manifestation) | oui | — | où le service est taxé, copié de sa fiche ; vide pour un bien |
| service_electronique | booléen | non | false | service électronique, de télécommunication ou de radiodiffusion, copié de même |
| prestation_immaterielle | booléen | non | false | prestation immatérielle, copiée de même |
| operation_metier | booléen | non | false | « Opération métier (CIBS L. 233-11) », copiée de la fiche du service ou de l'article fabriqué |
| cession_investissement | booléen | non | false | « Cession d'un bien d'investissement de la société » : la ligne n'entre ni dans les cumuls du régime micro et de la franchise, ni en ligne A1 de la CA3 |
| logement_social | liste(llts, lls, pls, lli, psla, les) | oui | — | qualification du logement qui ouvre le taux de 2 % de TGCA |
| pays_oss | texte(2) | oui | — | pays du client d'une ligne du guichet unique, dont elle porte le taux |
| part_communale | centimes(0,99999999999) | oui | — | part de la commune dans la ligne « Taxe de séjour » |
| departementale | centimes(0,99999999999) | oui | — | taxe additionnelle du département ou de la métropole de Lyon |
| idf_grands_projets | centimes(0,99999999999) | oui | — | taxe additionnelle d'Île-de-France de L. 2531-17 |
| idf_mobilites | centimes(0,99999999999) | oui | — | taxe additionnelle d'Île-de-France de L. 2531-18 |
| lignes_nouvelles | centimes(0,99999999999) | oui | — | taxe additionnelle de L. 4332-4, L. 4332-5 ou L. 4332-6 |

- Unique : (etablissement_id, facture_id, ordre)
- Unique : `lignes_facture_acompte_deduit_une_fois` : (etablissement_id, facture_id, facture_acompte_id, recu_acompte_id, acompte_sur, taux_tva, regime_tva) nuls égaux où `nature = 'acompte'`
- Contrôle : `lignes_facture_fiche_unique` : `num_nonnulls(produit_id, service_id) <= 1 AND (produit_id IS NULL OR nature = 'bien') AND (service_id IS NULL OR nature = 'service')` — un produit est un bien, un service une prestation, hors la ligne libre
- Contrôle : `lignes_facture_acompte_designe` : `num_nonnulls(facture_acompte_id, recu_acompte_id) = CASE WHEN nature = 'acompte' THEN 1 ELSE 0 END AND (nature = 'acompte') = (acompte_sur IS NOT NULL)` — une déduction désigne la facture ou le reçu d'acompte
- Contrôle : `lignes_facture_taux_d_une_vente` : `(nature IN ('bien', 'service')) = (taux_tva_du_prix IS NOT NULL) AND (nature IN ('debours', 'taxe_sejour')) = (taux_tva IS NULL)`
- Contrôle : `lignes_facture_sans_tva_motivee` : `(motif_sans_tva IS NULL) = (mention_sans_tva IS NULL) AND (motif_sans_tva IS NULL OR taux_tva = 0)` — un motif a sa mention et ne va qu'à une ligne à 0 %
- Contrôle : `lignes_facture_ttc_de_la_ligne` : `avancement_cumule IS NOT NULL OR NOT (nature IN ('bien', 'service')) OR CASE WHEN taux_tva = taux_tva_du_prix THEN montant_ttc = quantite::bigint * prix_unitaire_ttc - remise_montant - part_remise_totale ELSE montant_ttc <= quantite::bigint * prix_unitaire_ttc - remise_montant - part_remise_totale END` — quantité × PU TTC, remises déduites ; une vente qui se paie hors taxe retire la TVA comprise dans le prix
- Contrôle : `lignes_facture_ht_et_tva_de_la_ligne` : `CASE WHEN nature IN ('debours', 'taxe_sejour') THEN montant_ht = 0 AND montant_tva = 0 WHEN regime_tva = 'marge_globale' THEN montant_ht = 0 AND montant_tva = 0 WHEN regime_tva = 'marge' AND prix_achat IS NULL THEN montant_ht + montant_tva <= montant_ttc WHEN regime_tva = 'marge' THEN montant_ht + montant_tva = GREATEST(montant_ttc - prix_achat, 0) ELSE montant_ht + montant_tva = montant_ttc END` — le HT est le TTC moins la TVA ; sur la marge, les deux font la marge, nulle si elle est négative ; un débours et une taxe n'ont ni HT ni TVA ; la part d'un acompte sur la marge porte celle de la marge, sans prix d'achat
- Contrôle : `lignes_facture_objet_sur_la_marge` : `(prix_achat IS NULL OR (regime_tva = 'marge' AND nature = 'bien')) AND (regime_tva = 'normal' OR nature = 'acompte' OR (nature = 'bien' AND quantite = 1))` — un objet unique
- Contrôle : `lignes_facture_marge_sans_prix_ht` : `regime_tva = 'normal' OR prix_unitaire_ht IS NULL` — le PU HT d'une ligne sur la marge ne s'écrit nulle part
- Contrôle : `lignes_facture_remise_dans_le_prix` : `remise_montant + part_remise_totale = 0 OR remise_montant + part_remise_totale <= quantite::bigint * prix_unitaire_ttc` — une remise ne dépasse pas le prix
- Contrôle : `lignes_facture_eco_et_copie_gardees` : `eco_contribution + copie_privee = 0 OR (nature = 'bien' AND quantite::bigint * prix_unitaire_ttc - remise_montant - part_remise_totale >= quantite::bigint * (eco_contribution + copie_privee))` — une remise ne réduit ni l'éco-contribution ni la copie privée
- Contrôle : `lignes_facture_guichet_unique` : `pays_oss IS NULL OR (pays_oss ~ '^[A-Z]{2}$' AND regime_tva = 'normal')`
- Contrôle : `lignes_facture_qualifications_d_un_service` : `(nature = 'service') = (lieu_taxation IS NOT NULL) AND (lieu_taxation IS NOT DISTINCT FROM 'regle_generale' OR NOT (service_electronique OR prestation_immaterielle)) AND (consommation IS NULL OR nature IN ('bien', 'service')) AND (nature IN ('bien', 'service') OR NOT (operation_metier OR cession_investissement))` — un service a son lieu de taxation ; ses deux cases ne valent qu'en règle générale
- Contrôle : `lignes_facture_hors_vente_sans_remise` : `nature IN ('bien', 'service') OR (remise_montant = 0 AND part_remise_totale = 0 AND montant_ttc = quantite::bigint * prix_unitaire_ttc)` — ni débours, ni taxe de séjour, ni acompte ne porte de remise
- Contrôle : `lignes_facture_debours_avec_sa_piece` : `nature <> 'debours' OR reference IS NOT NULL` — un débours cite la pièce du tiers
- Contrôle : `lignes_facture_taxe_de_sejour_detaillee` : `CASE WHEN nature = 'taxe_sejour' THEN num_nonnulls(part_communale, departementale, idf_grands_projets, idf_mobilites, lignes_nouvelles) = 5 AND part_communale + departementale + idf_grands_projets + idf_mobilites + lignes_nouvelles = montant_ttc ELSE num_nonnulls(part_communale, departementale, idf_grands_projets, idf_mobilites, lignes_nouvelles) = 0 END` — la ligne est la somme de ses taxes
- Contrôle : `lignes_facture_situation_d_un_devis` : `(avancement_cumule IS NULL) = (ligne_devis_id IS NULL)` — l'avancement est celui d'une ligne du devis
- Contrôle : `lignes_facture_honoraire_d_un_service` : `honoraire_a_facturer_id IS NULL OR nature = 'service'`
- Déclencheur : `lignes_facture_20_facture_brouillon` : la facture verrouillée en partage, refuse d'ajouter, de changer ou de supprimer une ligne d'une facture émise
- Déclencheur : `lignes_facture_20_ligne_permise` : refuse un avancement hors d'une facture de situation ou de solde, ou inférieur au dernier avancement cumulé de la ligne, avoirs compris, une ligne sur la marge sans prix d'achat hors d'une facture d'acompte, et un prix ou un montant négatif hors de la part d'un acompte
- Déclencheur : `lignes_facture_20_acompte_du_document` : refuse de déduire un acompte d'un autre client ou d'un devis qui n'est pas celui de la facture ni une version qu'il remplace, ou plus que son reste non imputé ; une facture refaite reprend les acomptes que l'originale déduisait
- Déclencheur : `lignes_facture_20_honoraire_du_client` : refuse un honoraire d'un autre dossier que celui de la fiche client, et un honoraire que reprend déjà une facture qu'aucun avoir n'annule, ou un reçu d'acompte qu'aucun avoir ne rend
