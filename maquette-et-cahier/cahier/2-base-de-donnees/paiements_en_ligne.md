# paiements_en_ligne

- Niveau : Établissement
- Partie : etablissement/paiement-en-ligne
- Reprend : nouvelle
- Rôle : passage d'un client sur la page de paiement de Stripe depuis un lien, avec ce qui s'y est payé, sa contestation et le versement qui le porte.
- Règles : integrations-et-paiement-en-ligne.md:35,39,41-43,45-48, vitesse-et-tables-de-totaux.md:85-87, commission-paiement-en-ligne.md:21,22,29, tableau-de-bord.md:58
- Droits : ajouter, modifier (payment_intent, statut, recu_le, paiement_id, conteste_le, paiement_litige_id, versement_prestataire_id)
- Formulaire : aucune
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| lien_paiement_id | → liens_paiement | non | — | lien suivi |
| compte_id | → comptes_paiement_en_ligne | non | — | compte Stripe qui encaisse |
| compte_stripe | texte(6,255) | non | — | identifiant de ce compte, figé, que lit la fonction du rapprochement des commissions |
| session_stripe | texte(1,255) | non | — | session de paiement chez Stripe (`cs_…`) |
| payment_intent | texte(1,255) | oui | — | paiement chez Stripe (`pi_…`) ; vide tant que Stripe ne l'a pas donné |
| reference | texte(1,40) | non | — | référence du paiement propre à PILIQI, que portent la facture des commissions et l'espace de l'éditeur |
| montant | centimes(1,99999999999) | non | — | restant dû de la facture au moment du passage |
| commission_ttc | centimes(0,99999999999) | non | — | somme TTC que Stripe retient pour la commission, lue dans le tarif en vigueur au passage ; nulle sous un forfait propre sans commission |
| expire_le | instant | non | — | une heure après l'ouverture du passage |
| statut | liste(ouvert, en_attente, recu, refuse, abandonne, expire) | non | ouvert | état du passage ; « en_attente » n'enregistre aucun paiement |
| recu_le | instant | oui | — | confirmation de Stripe que la somme est à la disposition de la société |
| paiement_id | → paiements | oui | — | paiement enregistré ; vide pour un passage reçu qui n'a pu s'enregistrer (établissement fermé, société en lecture seule) |
| conteste_le | instant | oui | — | contestation ouverte chez Stripe |
| paiement_litige_id | → paiements | oui | — | paiement enregistré quand la société gagne la contestation |
| versement_prestataire_id | → versements_prestataire | oui | — | versement à la banque qui le porte ; vidé si ce versement échoue |

- Unique : (etablissement_id, session_stripe)
- Unique : (societe_id, payment_intent)
- Unique : (etablissement_id, reference)
- Unique : `paiements_en_ligne_un_passage_ouvert` : (etablissement_id, lien_paiement_id) où `statut IN ('ouvert', 'en_attente')`
- Unique : (etablissement_id, paiement_id)
- Unique : (etablissement_id, paiement_litige_id)
- Contrôle : `paiements_en_ligne_reception` : `(statut = 'recu') = (recu_le IS NOT NULL) AND (recu_le IS NULL OR payment_intent IS NOT NULL)`
- Contrôle : `paiements_en_ligne_suites_d_un_recu` : `recu_le IS NOT NULL OR num_nonnulls(paiement_id, conteste_le, paiement_litige_id, versement_prestataire_id) = 0`
- Contrôle : `paiements_en_ligne_litige_gagne` : `paiement_litige_id IS NULL OR (conteste_le IS NOT NULL AND paiement_id IS NOT NULL)`
- Index : (etablissement_id, compte_id) où `recu_le IS NOT NULL AND versement_prestataire_id IS NULL` — paiements reçus pas encore versés, page « Paiement en ligne »
- Index : (compte_stripe, session_stripe) — fonction du rapprochement des commissions, chaque nuit
- Index : (expire_le) où `statut = 'ouvert'` — tâche qui ferme les passages au bout d'une heure
- Index : (etablissement_id, created_at) où `statut = 'en_attente'` — passages en attente, page « Paiement en ligne »
- Index : (etablissement_id, conteste_le) où `conteste_le IS NOT NULL` — contestations de l'« À faire »
- Index : (societe_id, recu_le) où `recu_le IS NOT NULL AND paiement_id IS NULL` — paiements reçus par Stripe et non enregistrés, « À faire » du propriétaire
- Figé : toujours : lien_paiement_id, compte_id, compte_stripe, session_stripe, reference, montant, commission_ttc, expire_le
- Figé : quand `payment_intent IS NOT NULL` : payment_intent
- Figé : quand `statut = 'recu'` : statut, recu_le
- Figé : quand `paiement_id IS NOT NULL` : paiement_id
- Figé : quand `conteste_le IS NOT NULL` : conteste_le
- Figé : quand `paiement_litige_id IS NOT NULL` : paiement_litige_id
- Déclencheur : `paiements_en_ligne_20_un_passage_par_facture` : refuse un passage ouvert ou en attente quand un autre lien de la même facture en a déjà un
