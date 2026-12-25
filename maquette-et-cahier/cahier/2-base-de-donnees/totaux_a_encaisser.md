# totaux_a_encaisser

- Niveau : Établissement
- Sans uuid
- Partie : etablissement/paiements
- Reprend : nouvelle
- Rôle : total des factures, et des acomptes redevenus dus sur leur reçu, à encaisser d'un établissement, par vendeur, jour d'échéance et nature, tenu dans la transaction de chaque émission, paiement, contre-passation et imputation, et recompté chaque nuit ; le retard se calcule à la lecture.
- Règles : vitesse-et-tables-de-totaux.md:18,19,34, tableau-de-bord.md:34-36, comptabilite-cloture-banque-et-tresorerie.md:50, isolation-et-lectures.md:61, isolation-espace-de-la-societe.md:42, paiements-et-avoirs.md:53,78-80
- Droits : ajouter, modifier (nombre, restant_du, nombre_contre_passe, restant_du_contre_passe)
- Formulaire : aucune
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| vendeur_id | → users | non | — | vendeur des factures |
| jour_echeance | jour | oui | — | échéance, ou jour de la contre-passation pour un reçu d'acompte ; vide pour une retenue de garantie dont l'échéance n'est pas encore connue |
| nature | liste(facture, retenue) | non | — | restant dû de la facture ou du reçu d'acompte, ou la retenue de garantie de la facture, comptée à part |
| nombre | entier(0,2147483647) | non | 0 | factures et reçus d'acompte qui ont un restant dû |
| restant_du | centimes(0,99999999999999) | non | 0 | leur restant dû |
| nombre_contre_passe | entier(0,2147483647) | non | 0 | dont ceux qui ont un paiement contre-passé |
| restant_du_contre_passe | centimes(0,99999999999999) | non | 0 | dont restant dû de celles-ci |

- Unique : (etablissement_id, vendeur_id, jour_echeance, nature) nuls égaux
- Contrôle : `totaux_a_encaisser_coherents` : `(nombre = 0) = (restant_du = 0) AND (nombre_contre_passe = 0) = (restant_du_contre_passe = 0)` — une facture n'y compte que tant qu'elle a un restant dû
- Contrôle : `totaux_a_encaisser_dont` : `nombre_contre_passe <= nombre AND restant_du_contre_passe <= restant_du`
- Index : (etablissement_id, nature, vendeur_id, jour_echeance) où `nombre > 0` — « À faire », tableau de bord, échéances de la trésorerie
- Figé : toujours : vendeur_id, jour_echeance, nature
