# totaux_encaissements_jour

- Niveau : Établissement
- Sans uuid
- Partie : etablissement/paiements
- Reprend : nouvelle
- Rôle : encaissements d'un établissement par jour, vendeur et mode, chaque sorte à part, tenus dans la transaction de chaque paiement, contre-passation, imputation d'un crédit, remboursement noté et geste d'un dépôt, et recomptés chaque nuit.
- Règles : vitesse-et-tables-de-totaux.md:18,19,26,83, tableau-de-bord.md:27,28, paiements-et-avoirs.md:50,82
- Droits : ajouter, modifier (encaisse, contre_passe, credit_avoir_utilise, rembourse, depots_recus, depots_rendus, depots_gardes)
- Formulaire : aucune
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| jour | jour | non | — | jour de l'enregistrement, au calendrier de l'établissement |
| vendeur_id | → users | oui | — | compte qui a enregistré ; vide pour un paiement en ligne |
| mode | liste(virement, cheque, especes, carte_bancaire, prelevement, titres_restaurant, cheques_vacances, paiement_en_ligne, reprise, depot_garantie, avoir) | non | — | mode du paiement ; « avoir » pour le crédit d'avoir utilisé |
| encaisse | centimes(0,99999999999999) | non | 0 | encaissements, sans déduire les contre-passations |
| contre_passe | centimes(0,99999999999999) | non | 0 | encaissements contre-passés ce jour-là, en positif |
| credit_avoir_utilise | centimes(-99999999999999,99999999999999) | non | 0 | crédit d'avoir utilisé, moins celui qu'une contre-passation rend |
| rembourse | centimes(-99999999999999,99999999999999) | non | 0 | remboursements notés, moins ceux contre-passés ce jour-là |
| depots_recus | centimes(-99999999999999,99999999999999) | non | 0 | dépôts de garantie reçus, contre-passations déduites |
| depots_rendus | centimes(-99999999999999,99999999999999) | non | 0 | dépôts rendus, de même |
| depots_gardes | centimes(-99999999999999,99999999999999) | non | 0 | parts de dépôts gardées en indemnité, de même ; celle qui règle une facture est un encaissement du mode « Dépôt de garantie » |

- Unique : (etablissement_id, jour, vendeur_id, mode) nuls égaux
- Contrôle : `totaux_encaissements_jour_avoir_a_part` : `CASE WHEN mode = 'avoir' THEN encaisse = 0 AND contre_passe = 0 AND rembourse = 0 AND depots_recus = 0 AND depots_rendus = 0 AND depots_gardes = 0 ELSE credit_avoir_utilise = 0 END` — le crédit d'avoir n'est jamais un encaissement
- Index : (etablissement_id, vendeur_id, jour) — tableau de bord d'un vendeur qui ne voit que ses encaissements
- Figé : toujours : jour, vendeur_id, mode
