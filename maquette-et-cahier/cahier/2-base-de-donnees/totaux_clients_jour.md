# totaux_clients_jour

- Niveau : Établissement
- Partie : etablissement/factures
- Reprend : nouvelle
- Rôle : ventes à un client en un jour, avoirs déduits, écrites à l'émission.
- Règles : vitesse-et-tables-de-totaux.md:18-19, vitesse-et-tables-de-totaux.md:27, vitesse-et-tables-de-totaux.md:94, catalogue.md:83
- Droits : ajouter, modifier (ht)
- Formulaire : aucune
- Conservation : dix ans, sans effacement
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| jour | jour | non | — | jour au calendrier de l'établissement |
| client_id | → clients | non | — | client |
| ht | centimes(-99999999999,99999999999) | non | 0 | HT net |

- Unique : (etablissement_id, jour, client_id)
- Index : (etablissement_id, client_id, jour) — ventes d'une fiche client, et cumul de la remise de fidélité
- Figé : toujours : jour, client_id — une ligne garde sa clé
