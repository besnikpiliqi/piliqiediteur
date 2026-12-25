# taux_factures_achat

- Niveau : Établissement
- Partie : etablissement/factures-d-achat
- Reprend : `database/migrations/2026_10_07_100007_create_taux_factures_achat_table.php`
- Rôle : base et TVA de chaque taux d'une facture d'achat ou d'un avoir fournisseur, telles que les écrit la pièce.
- Règles : prix-et-tva-des-achats.md:15-20,23-27, achats-et-stock.md:98,99,103, tva-exigible-et-regimes.md:20,34, declaration-de-tva.md:73, comptes-et-equipe.md:63
- Droits : ajouter, modifier (base_ht, montant_tva, tva_proposee, tva_deductible, ecart_confirme_le, ecart_confirme_par_id), supprimer
- Formulaire : taux_tva, base_ht, montant_tva
- Conservation : dix ans, sans effacement ; celles d'un brouillon se suppriment avec lui
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| facture_achat_id | → factures_achat | oui | — | facture d'achat |
| avoir_fournisseur_id | → avoirs_fournisseur | oui | — | avoir fournisseur |
| taux_tva | taux(0,2700) | non | — | taux de TVA |
| base_ht | centimes(0,99999999999) | non | — | HT du taux, escompte déduit |
| montant_tva | centimes(0,99999999999) | non | — | TVA retenue : celle de la pièce, ou celle que la société autoliquide |
| tva_proposee | centimes(0,99999999999) | non | — | TVA que PILIQI a proposée ; l'écart avec la TVA retenue se compare à la tolérance |
| tva_deductible | centimes(0,99999999999) | non | 0 | part déductible : toute la TVA retenue, ou rien quand elle ne se récupère pas |
| ecart_confirme_le | instant | oui | — | instant où un écart au-delà de la tolérance est confirmé |
| ecart_confirme_par_id | → users | oui | — | compte qui l'a confirmé |

- Unique : (etablissement_id, facture_achat_id, taux_tva)
- Unique : (etablissement_id, avoir_fournisseur_id, taux_tva)
- Contrôle : `taux_factures_achat_un_document` : `num_nonnulls(facture_achat_id, avoir_fournisseur_id) = 1`
- Contrôle : `taux_factures_achat_taux_nul` : `taux_tva > 0 OR (montant_tva = 0 AND tva_proposee = 0)`
- Contrôle : `taux_factures_achat_tva_deductible` : `tva_deductible IN (0, montant_tva)`
- Contrôle : `taux_factures_achat_ecart_confirme` : `(ecart_confirme_le IS NULL) = (ecart_confirme_par_id IS NULL)`
- Figé : toujours : facture_achat_id, avoir_fournisseur_id, taux_tva
- Déclencheur : `taux_factures_achat_20_document_modifiable` : refuse d'ajouter, de changer ou de supprimer un taux d'un achat validé hors une correction permise ou sa facture reçue, d'un avoir émis dont la note est reçue, ou, après la transaction de son import, d'un document importé d'une facture reçue
- Déclencheur : `taux_factures_achat_20_plafond_de_l_avoir` : refuse un avoir qui rend plus que la base ou la TVA restantes du taux sur sa facture d'achat
- Déclencheur : `taux_factures_achat_90_totaux_du_document` : différé à la fin de la transaction, refuse un achat validé ou un avoir émis dont les totaux ne sont pas les sommes de ses taux
