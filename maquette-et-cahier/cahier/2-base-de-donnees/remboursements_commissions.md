# remboursements_commissions

- Niveau : Société
- Partie : editeur/abonnements
- Reprend : nouvelle
- Rôle : remboursement d'une commission que l'éditeur a fait à la main chez Stripe, vu par une notification ou par le rapprochement de la nuit, puis constaté par un avoir de PILIQI.
- Règles : commission-paiement-en-ligne.md:29-31, commission-paiement-en-ligne.md:33, commission-paiement-en-ligne.md:34, administration-de-l-editeur.md:30, administration-de-l-editeur.md:91, conservation-et-effacements.md:48
- Droits : ajouter, modifier (avoir_id)
- Lecture : hors établissement
- Formulaire : aucune
- Conservation : dix ans après la fin de l'exercice de l'éditeur où il est né, sans effacement d'ici là

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| commission_id | → commissions_paiement_en_ligne | non | — | commission remboursée |
| remboursement_stripe | texte(1,255) | non | — | remboursement chez Stripe (`fr_…`) |
| montant | centimes(1,99999999999) | non | — | montant rendu, lu chez Stripe |
| rembourse_le | instant | non | — | instant de sa création, lu chez Stripe |
| avoir_id | → factures_editeur | oui | — | avoir de PILIQI qui le constate ; vide jusqu'à lui |

- Unique : (societe_id, remboursement_stripe)
- Contrôle : `remboursements_commissions_reference` : `remboursement_stripe ~ '^fr_[A-Za-z0-9]+$'`
- Index : (societe_id, commission_id) — total déjà remboursé d'une commission
- Index : (societe_id, rembourse_le) où `avoir_id IS NULL` — remboursements que l'éditeur peut mettre sur un avoir
- Figé : toujours : commission_id, remboursement_stripe, montant, rembourse_le — un remboursement lu ne change pas
- Figé : quand `avoir_id IS NOT NULL` : avoir_id — un remboursement n'est constaté qu'une fois
- Déclencheur : `remboursements_commissions_20_dans_la_retenue` : refuse, la commission verrouillée d'abord, un remboursement qui porterait leur total au-delà de la somme retenue
- Déclencheur : `remboursements_commissions_20_avoir_de_sa_facture` : refuse un avoir qui ne corrige pas la facture portant cette commission
