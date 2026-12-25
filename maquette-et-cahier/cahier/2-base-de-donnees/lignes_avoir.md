# lignes_avoir

- Niveau : Établissement
- Partie : etablissement/avoirs
- Reprend : `database/migrations/2026_10_05_100002_create_lignes_avoir_table.php`
- Rôle : ligne d'un avoir : ce qu'il rend d'une ligne de facture ou de ticket, ou d'un reçu d'acompte.
- Règles : documents-de-vente.md:138-144, prix-et-tva.md:105-122, tva-sur-la-marge.md:29, hebergement-chantiers-location.md:46, hebergement-chantiers-location.md:68, territoires-et-ventes-hors-de-france.md:99-113, guichet-unique-oss.md:52-55, tva-exigible-et-regimes.md:45
- Droits : ajout seul
- Formulaire : quantite, avancement_ramene, remis_en_stock
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| avoir_id | → avoirs | non | — | avoir de la ligne |
| ordre | petit(1,9999) | non | — | place de la ligne sur l'avoir |
| ligne_facture_id | → lignes_facture | oui | — | ligne corrigée, qui garde l'article, le prix, le motif et le pays ; vide pour l'avoir d'un reçu d'acompte |
| nature | liste(bien, service, debours, taxe_sejour) | non | — | nature de la ligne corrigée |
| description | texte(1,500) | oui | — | texte imprimé de l'acompte rendu, sans ligne corrigée |
| quantite | entier(1,999999) | oui | — | quantité rendue ; vide pour une situation et pour un acompte, rendu en somme |
| avancement_ramene | taux(0,10000) | oui | — | avancement cumulé auquel l'avoir ramène la ligne d'une situation |
| taux_tva | taux(0,2700) | oui | — | taux de la ligne corrigée, ou 0 après le visa d'une détaxe ; vide pour un débours et la taxe de séjour |
| regime_tva | liste(normal, marge, marge_globale) | non | normal | régime de la ligne corrigée |
| prix_achat | centimes(0,99999999999) | oui | — | prix d'achat de l'objet, rendu à l'identique |
| montant_ttc | centimes(-1,99999999999) | non | — | TTC rendu, en positif ; la part d'un acompte peut valoir 0 € ou − 0,01 € |
| montant_tva | centimes(0,99999999999) | non | — | TVA rendue ; sur la marge, celle de la ligne, à l'identique |
| montant_ht | centimes(-2,99999999999) | non | — | HT rendu ; sur la marge, celui de la ligne, à l'identique |
| chiffre_affaires | calculé centimes : `CASE WHEN nature IN ('bien', 'service') THEN montant_ttc - montant_tva ELSE 0 END` | non | — | chiffre d'affaires hors taxe rendu, part hors marge comprise |
| hors_marge | calculé centimes : `CASE WHEN regime_tva = 'marge' THEN montant_ttc - montant_ht - montant_tva ELSE 0 END` | non | — | part hors marge rendue |
| remis_en_stock | booléen | non | false | l'article rendu revient en stock |
| part_communale | centimes(0,99999999999) | oui | — | part de la commune dans la taxe de séjour rendue |
| departementale | centimes(0,99999999999) | oui | — | taxe additionnelle du département ou de la métropole de Lyon rendue |
| idf_grands_projets | centimes(0,99999999999) | oui | — | taxe additionnelle d'Île-de-France de L. 2531-17 rendue |
| idf_mobilites | centimes(0,99999999999) | oui | — | taxe additionnelle d'Île-de-France de L. 2531-18 rendue |
| lignes_nouvelles | centimes(0,99999999999) | oui | — | taxe additionnelle de L. 4332-4, L. 4332-5 ou L. 4332-6 rendue |

- Unique : (etablissement_id, avoir_id, ordre)
- Unique : (etablissement_id, avoir_id, ligne_facture_id)
- Contrôle : `lignes_avoir_ligne_ou_description` : `(ligne_facture_id IS NULL) = (description IS NOT NULL)` — l'acompte d'un reçu n'a pas de ligne à corriger
- Contrôle : `lignes_avoir_quantite_ou_avancement` : `num_nonnulls(quantite, avancement_ramene) <= 1 AND (ligne_facture_id IS NOT NULL OR num_nonnulls(quantite, avancement_ramene) = 0)` — une ligne corrigée rend une quantité ou ramène un avancement ; un acompte ne rend qu'une somme
- Contrôle : `lignes_avoir_taux_d_une_vente` : `(nature IN ('debours', 'taxe_sejour')) = (taux_tva IS NULL)`
- Contrôle : `lignes_avoir_ht_et_tva_de_la_ligne` : `CASE WHEN nature IN ('debours', 'taxe_sejour') OR regime_tva = 'marge_globale' THEN montant_ht = 0 AND montant_tva = 0 WHEN regime_tva = 'marge' AND prix_achat IS NULL THEN montant_ht + montant_tva <= montant_ttc WHEN regime_tva = 'marge' THEN montant_ht + montant_tva = GREATEST(montant_ttc - prix_achat, 0) ELSE montant_ht + montant_tva = montant_ttc END` — mêmes égalités que la ligne corrigée
- Contrôle : `lignes_avoir_objet_sur_la_marge` : `(prix_achat IS NULL OR (regime_tva = 'marge' AND nature = 'bien')) AND (regime_tva = 'normal' OR nature IN ('bien', 'service'))`
- Contrôle : `lignes_avoir_stock_d_un_bien` : `NOT remis_en_stock OR (nature = 'bien' AND quantite IS NOT NULL)`
- Contrôle : `lignes_avoir_taxe_de_sejour_detaillee` : `CASE WHEN nature = 'taxe_sejour' THEN num_nonnulls(part_communale, departementale, idf_grands_projets, idf_mobilites, lignes_nouvelles) = 5 AND part_communale + departementale + idf_grands_projets + idf_mobilites + lignes_nouvelles = montant_ttc ELSE num_nonnulls(part_communale, departementale, idf_grands_projets, idf_mobilites, lignes_nouvelles) = 0 END` — la taxe rendue garde le détail de chaque taxe
- Déclencheur : `lignes_avoir_20_avec_son_avoir` : refuse une ligne ajoutée après la transaction où son avoir est né
- Déclencheur : `lignes_avoir_20_facture_du_client` : refuse une ligne d'une facture qui n'est pas émise, d'un autre client que celui de l'avoir, ou d'un acompte déduit, et une nature, un régime ou un taux qui ne sont pas ceux de la ligne corrigée, hors le taux 0 après le visa d'une détaxe, et un montant négatif hors de la part d'un acompte
- Déclencheur : `lignes_avoir_20_reste_a_rendre` : ligne corrigée verrouillée, exige une quantité ou un avancement, refuse de rendre plus que sa quantité et ses montants, tous avoirs compris, et de rendre en partie une ligne sur la marge ; une ligne de facture d'acompte, sans quantité, se borne à ses seuls montants, marge comprise
