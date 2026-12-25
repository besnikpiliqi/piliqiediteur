# commissions_paiement_en_ligne

- Niveau : Établissement
- Partie : etablissement/lien-de-paiement
- Reprend : nouvelle
- Rôle : commission de PILIQI sur un paiement réussi par un lien, retenue par Stripe et facturée le mois suivant ; elle reste due quoi que devienne le paiement.
- Règles : commission-paiement-en-ligne.md:20-23,25,26,29-33, vitesse-et-tables-de-totaux.md:88, isolation-et-lectures.md:81
- Droits : ajouter, modifier (charge_stripe, commission_stripe, facture_editeur_id)
- Formulaire : aucune
- Conservation : dix ans après la fin de l'exercice de l'éditeur où elle est née, sans effacement d'ici là

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| paiement_en_ligne_id | → paiements_en_ligne | non | — | passage qui l'a fait naître |
| facture_editeur_id | → factures_editeur | oui | — | facture des commissions du mois qui la porte ; vide jusqu'à elle |
| compte_stripe | texte(6,255) | non | — | identifiant du compte connecté qui a encaissé |
| payment_intent | texte(1,255) | non | — | paiement chez Stripe (`pi_…`) |
| charge_stripe | texte(1,255) | oui | — | débit chez Stripe (`ch_…`), écrit une fois connu |
| commission_stripe | texte(1,255) | oui | — | commission chez Stripe (`fee_…`), écrite une fois connue |
| reference_paiement | texte(1,40) | non | — | référence du paiement propre à PILIQI, imprimée sur la facture des commissions |
| etablissement_nom | texte(1,150) | non | — | nom de l'établissement à cet instant, imprimé sur la facture des commissions |
| etablissement_code | texte(2,10) | non | — | son code à cet instant |
| territoire | liste(metropole, corse, guadeloupe, martinique, reunion, guyane, mayotte, saint_martin, saint_barthelemy, saint_pierre_et_miquelon) | non | — | territoire de l'établissement, qui fixe le taux |
| taux | taux(0,2000) | non | — | taux de TVA du territoire le jour du paiement |
| somme_retenue | centimes(1,99999999999) | non | — | somme TTC retenue par Stripe, celle que le passage a figée |
| jour | jour | non | — | jour du paiement, au calendrier de Paris |
| mois | calculé jour : `jour - (extract(day FROM jour)::integer - 1)` | non | — | premier jour du mois du paiement, celui de sa facture |
| etat | calculé texte : `CASE WHEN facture_editeur_id IS NULL THEN 'retenue' ELSE 'facturee' END` | non | — | état montré au propriétaire et à l'éditeur |

- Unique : (societe_id, payment_intent)
- Unique : (etablissement_id, paiement_en_ligne_id)
- Unique : (societe_id, commission_stripe)
- Index : (societe_id, mois, jour, id) — facture des commissions du mois et contrôle de chaque nuit du total du mois
- Index : (mois, jour, id) — onglet « Commissions » de l'espace de l'éditeur
- Index : (compte_stripe, payment_intent) — fonction qui retrouve la commission d'un paiement, avant tout contexte
- Index : (compte_stripe, commission_stripe) où `commission_stripe IS NOT NULL` — même fonction, par la commission de Stripe
- Index : (compte_stripe, jour) où `commission_stripe IS NULL` — commissions possibles d'un paiement illisible, même fonction
- Figé : toujours : paiement_en_ligne_id, compte_stripe, payment_intent, reference_paiement, etablissement_nom, etablissement_code, territoire, taux, somme_retenue, jour
- Figé : quand `charge_stripe IS NOT NULL` : charge_stripe
- Figé : quand `commission_stripe IS NOT NULL` : commission_stripe
- Figé : quand `facture_editeur_id IS NOT NULL` : facture_editeur_id — une commission ne se facture qu'une fois
