# paiements_factures_editeur

- Niveau : Société
- Partie : editeur/abonnements
- Reprend : nouvelle
- Rôle : chaque mouvement d'une facture ou d'un avoir de PILIQI : paiement, retour d'un paiement, crédit d'un avoir, ou excédent d'une facture payée en trop, imputé ou remboursé ; un avoir s'impute d'abord, dans la transaction qui l'émet, sur ce qui reste dû de la facture qu'il corrige ; un retour ne retire jamais le paiement.
- Règles : abonnements.md:50, abonnements.md:52, abonnements.md:55, abonnements.md:58, abonnements.md:61, abonnements.md:62, abonnements.md:65, abonnements.md:85, commission-paiement-en-ligne.md:25, commission-paiement-en-ligne.md:30, demandes-repetees.md:32, vitesse-et-tables-de-totaux.md:92, conservation-et-effacements.md:48
- Droits : ajouter, modifier (encaissee_transmise_le)
- Lecture : hors établissement
- Formulaire : montant, jour, reference
- Conservation : avec sa facture

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| facture_editeur_id | → factures_editeur | non | — | facture payée, ou avoir ou facture payée en trop dont le crédit est remboursé |
| sorte | liste(paiement, retour, imputation, remboursement) | non | — | paiement reçu, retour de ce paiement, crédit d'une autre pièce imputé sur cette facture, ou crédit de celle-ci remboursé |
| moyen | liste(prelevement_sepa, carte, virement, retenue_stripe) | oui | — | moyen du mouvement ; la retenue de Stripe paie les commissions et rend celles que l'éditeur rembourse ; vide pour une imputation |
| moyen_paiement_id | → moyens_paiement_abonnement | oui | — | mandat ou carte enregistrés qui ont payé |
| avoir_id | → factures_editeur | oui | — | avoir dont le crédit est imputé, sur la facture qu'il corrige ou sur une suivante, ou facture payée en trop dont l'excédent s'impute sur la suivante |
| paiement_retourne_id | → paiements_factures_editeur | oui | — | paiement qui revient |
| motif_retour | liste(rejet, refus_carte, remboursement_huit_semaines, contestation) | oui | — | raison d'un retour |
| montant | centimes(1,99999999999) | non | — | montant, toujours positif |
| jour | jour | non | — | jour où les fonds sont à la disposition de l'éditeur, jour de la retenue par Stripe, ou jour du retour, de l'imputation ou du remboursement |
| evenement_prestataire | texte(1,255) | oui | — | événement du prestataire qui a fait la ligne ; il tient lieu de jeton de demande répétée |
| reference | texte(1,255) | oui | — | référence du paiement chez le prestataire, ou du virement |
| encaissee_transmise_le | instant | oui | — | statut « Encaissée » de ce paiement reçu par la plateforme de l'éditeur, ou, pour une facture en PDF seul, paiement entré dans son e-reporting |

- Unique : (societe_id, evenement_prestataire)
- Unique : (societe_id, paiement_retourne_id)
- Unique : `paiements_factures_editeur_une_retenue_par_jour` : (societe_id, facture_editeur_id, jour) où `moyen = 'retenue_stripe'`
- Contrôle : `paiements_factures_editeur_moyen` : `(moyen IS NULL) = (sorte = 'imputation') AND (moyen_paiement_id IS NULL OR coalesce(moyen IN ('prelevement_sepa', 'carte'), false)) AND NOT coalesce(moyen = 'retenue_stripe' AND sorte = 'retour', false)`
- Contrôle : `paiements_factures_editeur_imputation` : `(sorte = 'imputation') = (avoir_id IS NOT NULL) AND avoir_id IS DISTINCT FROM facture_editeur_id` — une imputation cite la pièce dont vient le crédit
- Contrôle : `paiements_factures_editeur_retour` : `(sorte = 'retour') = (paiement_retourne_id IS NOT NULL) AND (sorte = 'retour') = (motif_retour IS NOT NULL)` — un retour cite son paiement et sa raison
- Contrôle : `paiements_factures_editeur_evenement` : `evenement_prestataire IS NOT NULL OR sorte NOT IN ('paiement', 'retour') OR moyen NOT IN ('prelevement_sepa', 'carte')` — un paiement chez le prestataire vient de sa notification
- Contrôle : `paiements_factures_editeur_encaissee` : `encaissee_transmise_le IS NULL OR sorte = 'paiement'`
- Index : (societe_id, facture_editeur_id, jour, id) — mouvements d'une facture ou d'un avoir
- Index : (created_at) où `sorte = 'paiement' AND encaissee_transmise_le IS NULL` — tâche qui transmet le statut « Encaissée »
- Figé : toujours : facture_editeur_id, sorte, moyen, moyen_paiement_id, avoir_id, paiement_retourne_id, motif_retour, montant, jour, evenement_prestataire, reference — un mouvement ne change plus
- Figé : quand `encaissee_transmise_le IS NOT NULL` : encaissee_transmise_le
- Déclencheur : `paiements_factures_editeur_20_dans_le_reste_du` : sous le verrou de la facture, refuse une imputation au-delà de son reste dû, une imputation ou un remboursement au-delà du crédit de l'avoir ou de l'excédent de la facture payée en trop, un retour au-delà de son paiement, et des retenues de Stripe qui dépassent ensemble le total de leur facture de commissions ou de son avoir, dont le reste dû est toujours nul
- Déclencheur : `paiements_factures_editeur_20_piece_de_sa_sorte` : refuse un remboursement ailleurs que sur un avoir ou une facture payée en trop, tout autre mouvement ailleurs que sur une facture, le retour d'autre chose qu'un paiement de la même facture, et la retenue de Stripe hors des commissions
