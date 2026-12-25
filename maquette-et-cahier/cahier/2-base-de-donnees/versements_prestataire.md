# versements_prestataire

- Niveau : Société et établissement
- Partie : etablissement/paiement-en-ligne
- Reprend : nouvelle
- Rôle : versement de Stripe à la banque de la société, avec ce qu'il porte, jusqu'à son rapprochement d'une opération de banque ; la ligne porte l'établissement quand le compte Stripe est le sien.
- Règles : integrations-et-paiement-en-ligne.md:42,48, vitesse-et-tables-de-totaux.md:87, commission-paiement-en-ligne.md:31, comptabilite-cloture-banque-et-tresorerie.md:36,37, tableau-de-bord.md:58
- Droits : ajouter, modifier (echoue_le, operation_bancaire_id)
- Formulaire : aucune
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| compte_id | → comptes_paiement_en_ligne | non | — | compte Stripe qui verse |
| reference_stripe | texte(1,255) | non | — | référence du versement chez Stripe (`po_…`) |
| verse_le | jour | non | — | jour d'arrivée à la banque que donne Stripe |
| montant_net | centimes(-99999999999,99999999999) | non | — | montant versé, comparé à l'opération de banque ; négatif quand Stripe reprend plus qu'il ne verse |
| paiements | centimes(0,99999999999) | non | 0 | paiements qu'il porte |
| remboursements | centimes(0,99999999999) | non | 0 | remboursements qu'il déduit |
| contestations | centimes(-99999999999,99999999999) | non | 0 | contestations qu'il déduit, moins celles que Stripe rend |
| frais | centimes(-99999999999,99999999999) | non | 0 | frais que Stripe retient, moins ceux qu'il rend |
| commissions | centimes(0,99999999999) | non | 0 | commissions de PILIQI retenues sur ses paiements |
| commissions_remboursees | centimes(0,99999999999) | non | 0 | commissions remboursées par l'éditeur qu'il ajoute |
| echoue_le | instant | oui | — | échec annoncé par Stripe ; ses paiements redeviennent « pas encore versés » |
| operation_bancaire_id | → operations_bancaires | oui | — | opération de banque affectée au versement ; vidée quand l'affectation se défait |

- Unique : (societe_id, reference_stripe)
- Unique : (societe_id, operation_bancaire_id)
- Index : (societe_id, verse_le) où `operation_bancaire_id IS NULL AND echoue_le IS NULL` — versements à affecter, banque de la société et « À faire » de qui tient la comptabilité
- Figé : toujours : compte_id, reference_stripe, verse_le, montant_net, paiements, remboursements, contestations, frais, commissions, commissions_remboursees
- Figé : quand `echoue_le IS NOT NULL` : echoue_le
- Déclencheur : `versements_prestataire_20_operation_du_meme_montant` : refuse une opération de banque dont le montant n'est pas le montant net du versement
