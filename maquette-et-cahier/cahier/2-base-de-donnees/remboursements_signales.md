# remboursements_signales

- Niveau : Établissement
- Partie : etablissement/paiement-en-ligne
- Reprend : nouvelle
- Rôle : remboursement que la société a fait chez Stripe d'un paiement en ligne, signalé à PILIQI, qui prépare sa note sans rien enregistrer d'autre.
- Règles : integrations-et-paiement-en-ligne.md:42,43,47, vitesse-et-tables-de-totaux.md:87, paiements-et-avoirs.md:61-64, tableau-de-bord.md:58
- Droits : ajouter, modifier (echec_le, paiement_id)
- Formulaire : aucune
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| paiement_en_ligne_id | → paiements_en_ligne | non | — | passage remboursé |
| reference_stripe | texte(1,255) | non | — | référence du remboursement chez Stripe (`re_…`), proposée comme référence de sa note |
| montant | centimes(1,99999999999) | non | — | montant remboursé |
| rembourse_le | jour | non | — | jour du remboursement au calendrier de l'établissement, proposé comme date de sa note |
| signale_le | instant | non | — | instant où Stripe l'a signalé |
| echec_le | instant | oui | — | échec annoncé par Stripe ; sa note préparée se retire, ou, déjà faite, se corrige |
| paiement_id | → paiements | oui | — | remboursement noté ; vidé quand cette note est contre-passée |

- Unique : (etablissement_id, reference_stripe)
- Unique : (etablissement_id, paiement_id)
- Index : (etablissement_id, signale_le) où `paiement_id IS NULL AND echec_le IS NULL OR paiement_id IS NOT NULL AND echec_le IS NOT NULL` — « À faire » de qui note un remboursement, à noter, ou noté puis échoué chez Stripe
- Figé : toujours : paiement_en_ligne_id, reference_stripe, montant, rembourse_le, signale_le
- Figé : quand `echec_le IS NOT NULL` : echec_le
- Déclencheur : `remboursements_signales_20_au_plus_le_paiement` : refuse des remboursements non échoués qui dépassent ensemble le montant du passage
- Déclencheur : `remboursements_signales_20_note_d_un_remboursement` : refuse de désigner un paiement qui n'est pas un remboursement en mode « Paiement en ligne », ou de vider une note qui n'est pas contre-passée
