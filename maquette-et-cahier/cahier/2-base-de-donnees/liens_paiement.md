# liens_paiement

- Niveau : Établissement
- Partie : etablissement/lien-de-paiement
- Reprend : nouvelle
- Rôle : lien public par lequel le client paie une facture en ligne, de sa création à sa fermeture ; une facture n'a qu'un lien ouvert.
- Règles : integrations-et-paiement-en-ligne.md:28,33-37,39, vitesse-et-tables-de-totaux.md:86,88, isolation-et-lectures.md:98, demandes-repetees.md:31
- Droits : ajouter, modifier (secret_chiffre, statut, ferme_le, retire_par_id, retire_par_nom)
- Formulaire : aucune
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| facture_id | → factures | non | — | facture à payer |
| empreinte_secret | texte(64,64) | non | — | secret : empreinte SHA-256 du secret de 32 octets de l'adresse, comparée en temps constant, sans unicité |
| secret_chiffre | texte(1,1000) | oui | — | secret : celui de l'adresse, chiffré par la clé de la configuration, pour montrer et renvoyer le lien ouvert ; vidé à sa fermeture |
| statut | liste(ouvert, paye, reglee_autrement, expire, retire, ferme) | non | ouvert | état ; « ferme » suit la coupure du compte Stripe ou la fermeture de l'établissement |
| expire_le | instant | non | — | un an après sa création |
| ferme_le | instant | oui | — | instant où il a cessé d'être ouvert |
| auteur_id | → users | non | — | compte qui l'a créé |
| auteur_nom | texte(1,255) | non | — | son nom à cet instant |
| retire_par_id | → users | oui | — | compte qui l'a retiré, d'un geste ou par « Nouveau lien » |
| retire_par_nom | texte(1,255) | oui | — | son nom à cet instant |

- Unique : `liens_paiement_un_ouvert` : (etablissement_id, facture_id) où `statut = 'ouvert'`
- Contrôle : `liens_paiement_empreinte` : `empreinte_secret ~ '^[0-9a-f]{64}$'`
- Contrôle : `liens_paiement_fermeture_entiere` : `(statut = 'ouvert') = (ferme_le IS NULL) AND (statut = 'ouvert') = (secret_chiffre IS NOT NULL)` — un lien fermé ne se montre plus
- Contrôle : `liens_paiement_retrait_signe` : `(statut = 'retire') = (retire_par_id IS NOT NULL) AND (retire_par_id IS NULL) = (retire_par_nom IS NULL)`
- Index : (uuid) — page publique du lien, lue par sa fonction avant tout contexte
- Index : (etablissement_id, facture_id, created_at) — section « Paiement en ligne » de la fiche d'une facture
- Index : (etablissement_id, created_at) où `statut = 'ouvert'` — page « Paiement en ligne » et coupure du compte
- Index : (expire_le) où `statut = 'ouvert'` — tâche qui ferme les liens à leur terme
- Figé : toujours : facture_id, empreinte_secret, expire_le, auteur_id, auteur_nom
- Figé : quand `statut <> 'ouvert'` : secret_chiffre, statut, ferme_le, retire_par_id, retire_par_nom — un lien fermé ne se rouvre pas
- Déclencheur : `liens_paiement_20_facture_payable` : refuse un lien sur une facture qui n'est pas émise, qui n'a plus de restant dû, ou dont le devis signé hors de l'établissement interdit encore tout paiement
