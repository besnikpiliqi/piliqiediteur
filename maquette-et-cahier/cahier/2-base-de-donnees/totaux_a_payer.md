# totaux_a_payer

- Niveau : Établissement
- Sans uuid
- Partie : etablissement/factures-d-achat
- Reprend : nouvelle
- Rôle : total des achats à payer d'un établissement par jour d'échéance, tenu dans la transaction de chaque validation, avoir, affectation d'une opération de banque, paiement noté et son retrait, espèces ou reprise qui règlent le lot d'un professionnel et leur contre-passation, et recompté chaque nuit ; un achat payé n'y compte plus.
- Règles : prix-et-tva-des-achats.md:22, vitesse-et-tables-de-totaux.md:18,19, comptabilite-cloture-banque-et-tresorerie.md:50, isolation-espace-de-la-societe.md:55
- Droits : ajouter, modifier (nombre, restant_a_payer)
- Formulaire : aucune
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| jour_echeance | jour | oui | — | échéance ; vide pour un achat sans échéance |
| nombre | entier(0,2147483647) | non | 0 | achats à payer |
| restant_a_payer | centimes(0,99999999999999) | non | 0 | leur restant à payer |

- Unique : (etablissement_id, jour_echeance) nuls égaux
- Contrôle : `totaux_a_payer_coherents` : `(nombre = 0) = (restant_a_payer = 0)`
- Index : (etablissement_id, jour_echeance) où `nombre > 0` — échéances de la trésorerie, tableau de bord et « À faire »
- Figé : toujours : jour_echeance — une ligne garde sa clé
