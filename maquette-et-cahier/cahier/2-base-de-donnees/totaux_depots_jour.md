# totaux_depots_jour

- Niveau : Établissement
- Sans uuid
- Partie : etablissement/livre-de-police
- Reprend : nouvelle
- Rôle : mouvements et état du dépôt-vente d'un établissement pour un jour, tenus dans la transaction de chaque réception, vente, avoir, règlement, restitution, casse et retour d'un objet à l'établissement, et recomptés chaque nuit ; un jour sans ligne garde l'état du jour précédent.
- Règles : vitesse-et-tables-de-totaux.md:18,19,33,95, livre-de-police-et-occasion.md:76,79-87
- Droits : ajouter, modifier (recus, vendus, rendus, en_depot, estimation_en_depot, somme_due, somme_reglee)
- Formulaire : aucune
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| jour | jour | non | — | jour, dans le calendrier de l'établissement |
| recus | entier(0,2147483647) | non | 0 | objets reçus en dépôt ce jour |
| vendus | entier(-2147483647,2147483647) | non | 0 | objets vendus ce jour, avoirs déduits |
| rendus | entier(0,2147483647) | non | 0 | objets rendus à leur déposant ce jour |
| en_depot | entier(0,2147483647) | non | — | objets en dépôt à la fin du jour |
| estimation_en_depot | centimes(0,99999999999999) | non | — | leur estimation |
| somme_due | centimes(0,99999999999999) | non | — | somme due aux déposants à la fin du jour, pas encore réglée |
| somme_reglee | centimes(-99999999999999,99999999999999) | non | 0 | somme réglée ce jour, contre-passations déduites |

- Unique : (etablissement_id, jour)
- Contrôle : `totaux_depots_jour_estimation_d_un_objet` : `(en_depot = 0) = (estimation_en_depot = 0)`
- Figé : toujours : jour — une ligne garde sa clé
