# lignes_devis

- Niveau : Établissement
- Partie : etablissement/devis
- Reprend : `database/migrations/2026_10_03_100002_create_lignes_devis_table.php`
- Rôle : ligne d'un devis, calculée une seule fois comme une ligne de facture, sans débours, taxe de séjour ni acompte.
- Règles : devis.md:70, documents-de-vente.md:66-77, documents-de-vente.md:138-144, prix-et-tva.md:51-94, prix-et-tva.md:141, tva-sur-la-marge.md:21-38, hebergement-chantiers-location.md:80-95, territoires-et-ventes-hors-de-france.md:21-33, guichet-unique-oss.md:35-46, catalogue.md:56,57, societe-et-etablissements.md:83
- Droits : ajouter, modifier, supprimer
- Formulaire : produit_id, service_id, nature, description, reference, quantite, prix_unitaire_ttc, taux_tva, motif_sans_tva, remise_pourcentage, remise_montant, regime_tva, consommation, travaux_logement, garantie_decennale, lieu_taxation, service_electronique, prestation_immaterielle, operation_metier, logement_social
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| devis_id | → devis | non | — | devis de la ligne |
| ordre | petit(1,9999) | non | — | place de la ligne sur le document |
| nature | liste(bien, service) | non | — | livraison de bien ou prestation de services |
| produit_id | → produits | oui | — | produit vendu |
| service_id | → services | oui | — | service vendu |
| description | texte(1,500) | non | — | article, service ou somme, imprimé |
| reference | texte(1,60) | oui | — | référence imprimée |
| quantite | entier(1,999999) | non | 1 | quantité, toujours entière |
| unite_nom | texte(1,50) | oui | — | nom de l'unité, copié du produit ; vide : « unité » |
| unite_code | liste(C62, H87, PR, SET, DZN, XBX, XPK, XBO, XRO, XSA) | non | C62 | code de l'unité, copié du produit |
| prix_unitaire_ttc | centimes(0,99999999999) | non | — | PU TTC de l'article, au taux compris dans ce prix |
| prix_unitaire_ht | grand(0,999999999990000) | oui | — | PU HT exact, en millionièmes d'euro ; vide pour une ligne sans TVA de vente ou sur la marge |
| taux_tva_du_prix | taux(0,2700) | oui | — | taux compris dans le PU TTC ; il diffère du taux de la ligne quand la vente se paie hors taxe |
| taux_tva | taux(0,2700) | oui | — | taux de TVA, de TGCA ou du pays du guichet unique |
| motif_sans_tva | texte(1,60) | oui | — | clé du motif d'une ligne à 0 %, qui mène à son code VATEX |
| mention_sans_tva | texte(1,500) | oui | — | mention imprimée de ce motif, avec son article |
| remise_pourcentage | taux(1,10000) | oui | — | remise de la ligne saisie en pourcentage ; vide pour une remise en euros |
| remise_montant | centimes(0,99999999999) | non | 0 | remise TTC de la ligne, arrondie une fois |
| part_remise_totale | centimes(0,99999999999) | non | 0 | part de la ligne dans la remise sur le total, ajoutée à sa remise imprimée |
| montant_ttc | centimes(0,99999999999) | non | — | TTC de la ligne, remises déduites |
| montant_tva | centimes(0,99999999999) | non | — | TVA de la ligne, centime d'ajustement du taux compris ; sur la marge, TVA de la marge |
| montant_ht | centimes(0,99999999999) | non | — | HT de la ligne ; sur la marge, HT de la marge |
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
| logement_social | liste(llts, lls, pls, lli, psla, les) | oui | — | qualification du logement qui ouvre le taux de 2 % de TGCA |
| pays_oss | texte(2) | oui | — | pays du client d'une ligne du guichet unique, dont elle porte le taux |

- Unique : (etablissement_id, devis_id, ordre)
- Contrôle : `lignes_devis_fiche_unique` : `num_nonnulls(produit_id, service_id) <= 1 AND (produit_id IS NULL OR nature = 'bien') AND (service_id IS NULL OR nature = 'service')` — un produit est un bien, un service une prestation, hors la ligne libre
- Contrôle : `lignes_devis_taux_d_une_vente` : `num_nonnulls(taux_tva, taux_tva_du_prix) = 2`
- Contrôle : `lignes_devis_sans_tva_motivee` : `(motif_sans_tva IS NULL) = (mention_sans_tva IS NULL) AND (motif_sans_tva IS NULL OR taux_tva = 0)` — un motif a sa mention et ne va qu'à une ligne à 0 %
- Contrôle : `lignes_devis_ttc_de_la_ligne` : `CASE WHEN taux_tva = taux_tva_du_prix THEN montant_ttc = quantite::bigint * prix_unitaire_ttc - remise_montant - part_remise_totale ELSE montant_ttc <= quantite::bigint * prix_unitaire_ttc - remise_montant - part_remise_totale END` — quantité × PU TTC, remises déduites ; une vente qui se paie hors taxe retire la TVA comprise dans le prix
- Contrôle : `lignes_devis_ht_et_tva_de_la_ligne` : `CASE WHEN regime_tva = 'marge_globale' THEN montant_ht = 0 AND montant_tva = 0 WHEN regime_tva = 'marge' THEN montant_ht + montant_tva = GREATEST(montant_ttc - prix_achat, 0) ELSE montant_ht + montant_tva = montant_ttc END` — le HT est le TTC moins la TVA ; sur la marge, les deux font la marge, nulle si elle est négative
- Contrôle : `lignes_devis_objet_sur_la_marge` : `(regime_tva = 'marge') = (prix_achat IS NOT NULL) AND (regime_tva = 'normal' OR (nature = 'bien' AND quantite = 1))` — un objet unique, avec son prix d'achat
- Contrôle : `lignes_devis_marge_sans_prix_ht` : `regime_tva = 'normal' OR prix_unitaire_ht IS NULL` — le PU HT d'une ligne sur la marge ne s'écrit nulle part
- Contrôle : `lignes_devis_remise_dans_le_prix` : `remise_montant + part_remise_totale <= quantite::bigint * prix_unitaire_ttc` — une remise ne dépasse pas le prix
- Contrôle : `lignes_devis_eco_et_copie_gardees` : `eco_contribution + copie_privee = 0 OR (quantite::bigint * prix_unitaire_ttc - remise_montant - part_remise_totale >= quantite::bigint * (eco_contribution + copie_privee))` — une remise ne réduit ni l'éco-contribution ni la copie privée
- Contrôle : `lignes_devis_guichet_unique` : `pays_oss IS NULL OR (pays_oss ~ '^[A-Z]{2}$' AND regime_tva = 'normal')`
- Contrôle : `lignes_devis_qualifications_d_un_service` : `(nature = 'service') = (lieu_taxation IS NOT NULL) AND (lieu_taxation IS NOT DISTINCT FROM 'regle_generale' OR NOT (service_electronique OR prestation_immaterielle)) AND (consommation IS NULL OR nature IN ('bien', 'service'))` — un service a son lieu de taxation ; ses deux cases ne valent qu'en règle générale
- Déclencheur : `lignes_devis_20_devis_brouillon` : le devis verrouillé en partage, refuse d'ajouter, de changer ou de supprimer une ligne d'un devis émis
