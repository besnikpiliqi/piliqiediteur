# lignes_cloture

- Niveau : Établissement
- Partie : etablissement/clotures-de-caisse
- Reprend : nouvelle
- Rôle : un montant d'une clôture du jour, du mois ou de l'exercice, par rubrique et par taux ou par mode, avec son grand total perpétuel.
- Règles : caisse-et-clotures.md:49-60,62,63,66,68-74,78,79,119, conservation-et-effacements.md:16,50, vitesse-et-tables-de-totaux.md:17, tables-de-la-base.md:91,94
- Droits : ajout seul
- Formulaire : aucune
- Conservation : dix ans, sans effacement, hors les lignes d'un ticket Z retiré avec lui par la fonction de la base que deux opérateurs font agir

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| cloture_caisse_id | → clotures_caisse | oui | — | clôture du jour |
| cloture_periode_id | → clotures_periodes | oui | — | ou clôture du mois ou de l'exercice |
| rubrique | liste(ventes, avoirs, marge_ventes, marge_avoirs, acomptes_biens, acomptes_autres, acomptes_regularises, factures_pro, avoirs_pro, debours, taxe_sejour, sejours_en_cours, encaissements, remboursements, credit_avoir, detaxe, reglements_deposants, paiements_rachat, depots_recus, depots_rendus, depots_gardes, indemnites) | non | — | ventes et avoirs de particuliers, une vente pour ce qui reste après ses acomptes ; lignes sur la marge des ventes et des avoirs de tout client ; acomptes reçus, part de biens d'un particulier, comptée dans le net, et autres parts ; acomptes repris par une facture finale ; factures et avoirs aux professionnels, pour information, hors lignes sur la marge ; débours ; taxe de séjour ; séjours en cours ; encaissements ; remboursements aux clients ; crédit d'avoir utilisé ; remboursements de détaxe ; règlements de déposants ; paiements de rachats ; dépôts de garantie reçus, rendus et gardés ; indemnités |
| taux | taux(0,2700) | oui | — | taux de TVA, ou de TGCA à Saint-Martin, des neuf premières rubriques ; vide sur leur ligne qui ne porte que le nombre de leurs documents, et pour les autres rubriques |
| mode | liste(especes, carte_bancaire, cheque, virement, prelevement, titres_restaurant, cheques_vacances, paiement_en_ligne, reprise, depot_garantie) | oui | — | mode d'un encaissement ou d'un remboursement |
| nombre | entier(0,2147483647) | non | 0 | documents, paiements ou séjours ; à un taux, documents qui portent ce taux |
| contre_passations | entier(0,2147483647) | non | 0 | contre-passations, déduites du montant |
| ht | centimes(-99999999999999,99999999999999) | non | 0 | HT ; pour la marge, HT de la marge |
| tva | centimes(-99999999999999,99999999999999) | non | 0 | TVA ou TGCA ; pour la marge, TVA de la marge |
| ttc | centimes(-99999999999999,99999999999999) | non | 0 | TTC, ou montant d'une rubrique sans taux ; un avoir s'écrit en valeur positive ; pour la marge, le reste du TTC est la part hors marge |
| grand_total_tva | centimes(-9000000000000000,9000000000000000) | non | 0 | TVA de la ligne depuis la première vente de l'établissement |
| grand_total_ttc | centimes(-9000000000000000,9000000000000000) | non | 0 | TTC ou montant de la ligne depuis la première vente de l'établissement |

- Unique : `lignes_cloture_une_par_rubrique_taux_et_mode` : (etablissement_id, cloture_caisse_id, cloture_periode_id, rubrique, taux, mode) nuls égaux
- Contrôle : `lignes_cloture_une_cloture` : `num_nonnulls(cloture_caisse_id, cloture_periode_id) = 1`
- Contrôle : `lignes_cloture_taux_ou_mode_de_la_rubrique` : `CASE WHEN rubrique IN ('ventes', 'avoirs', 'marge_ventes', 'marge_avoirs', 'acomptes_biens', 'acomptes_autres', 'acomptes_regularises', 'factures_pro', 'avoirs_pro') THEN mode IS NULL WHEN rubrique = 'encaissements' THEN taux IS NULL AND mode IS NOT NULL WHEN rubrique = 'remboursements' THEN taux IS NULL AND mode IS NOT NULL AND mode IN ('especes', 'carte_bancaire', 'cheque', 'virement', 'paiement_en_ligne') ELSE taux IS NULL AND mode IS NULL END`
- Contrôle : `lignes_cloture_montants_de_la_rubrique` : `CASE WHEN rubrique NOT IN ('ventes', 'avoirs', 'marge_ventes', 'marge_avoirs', 'acomptes_biens', 'acomptes_autres', 'acomptes_regularises', 'factures_pro', 'avoirs_pro') THEN ht = 0 AND tva = 0 AND grand_total_tva = 0 WHEN taux IS NULL THEN ht = 0 AND tva = 0 AND ttc = 0 AND grand_total_tva = 0 AND grand_total_ttc = 0 ELSE rubrique IN ('marge_ventes', 'marge_avoirs') OR ttc = ht + tva END`
- Contrôle : `lignes_cloture_avoirs_positifs` : `rubrique NOT IN ('avoirs', 'marge_avoirs', 'avoirs_pro') OR least(ht, tva, ttc) >= 0`
- Contrôle : `lignes_cloture_contre_passations_d_un_mouvement` : `contre_passations = 0 OR rubrique IN ('acomptes_biens', 'acomptes_autres', 'encaissements', 'remboursements', 'credit_avoir', 'detaxe', 'reglements_deposants', 'paiements_rachat', 'depots_recus', 'depots_rendus', 'depots_gardes', 'indemnites')`
- Contrôle : `lignes_cloture_sejours_du_jour` : `rubrique <> 'sejours_en_cours' OR (cloture_caisse_id IS NOT NULL AND grand_total_ttc = 0)` — un total provisoire ne s'additionne ni d'un jour à l'autre ni dans un mois
- Déclencheur : `lignes_cloture_20_avec_sa_cloture` : refuse d'ajouter une ligne à une clôture déjà signée au registre et, même à la fonction de la base qui retire un ticket Z, d'en supprimer une
- Déclencheur : `lignes_cloture_20_suit_la_precedente` : refuse, à la fin de la transaction, une ligne du jour dont un grand total n'est pas celui de la même rubrique, du même taux et du même mode à la clôture du jour d'avant plus son montant, et l'absence d'une ligne que celle-ci portait, hors les séjours en cours
- Déclencheur : `lignes_cloture_20_somme_des_jours` : refuse, à la fin de la transaction, une clôture de période dont une ligne n'est pas, par rubrique, taux et mode, la somme de celles de ses clôtures du jour, ou dont un grand total n'est pas celui de la dernière, et l'absence d'une ligne que porte l'une d'elles, hors les séjours en cours
