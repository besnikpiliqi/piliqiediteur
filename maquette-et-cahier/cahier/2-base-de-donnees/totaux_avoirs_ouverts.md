# totaux_avoirs_ouverts

- Niveau : Établissement
- Partie : etablissement/avoirs
- Reprend : nouvelle
- Rôle : crédit d'avoir qui reste à utiliser, par bon d'avoir et par client, écrit dans la transaction de chaque avoir, utilisation et remboursement.
- Règles : vitesse-et-tables-de-totaux.md:18-19, vitesse-et-tables-de-totaux.md:35, tableau-de-bord.md:65, tables-de-la-base-suite.md:25
- Droits : ajouter, modifier (nombre, montant)
- Formulaire : aucune
- Conservation : dix ans, sans effacement
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| avoir_id | → avoirs | oui | — | bon d'avoir du client comptoir |
| client_id | → clients | oui | — | client dont le total réunit les crédits |
| nombre | entier(0,99999999) | non | 0 | avoirs au crédit restant non nul |
| montant | centimes(0,99999999999) | non | 0 | crédit restant |

- Unique : (etablissement_id, avoir_id)
- Unique : (etablissement_id, client_id)
- Contrôle : `totaux_avoirs_ouverts_bon_ou_client` : `num_nonnulls(avoir_id, client_id) = 1` — un bon d'avoir ou les crédits d'un client
- Contrôle : `totaux_avoirs_ouverts_nombre_et_montant` : `(nombre = 0) = (montant = 0) AND (avoir_id IS NULL OR nombre <= 1)`
- Index : (etablissement_id, client_id) où `montant > 0` — avoirs non utilisés du tableau de bord, et crédits à régler avant le départ d'un cabinet
- Figé : toujours : avoir_id, client_id — une ligne garde son bon ou son client
