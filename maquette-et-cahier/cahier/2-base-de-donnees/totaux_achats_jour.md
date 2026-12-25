# totaux_achats_jour

- Niveau : Établissement
- Sans uuid
- Partie : etablissement/factures-d-achat
- Reprend : nouvelle
- Rôle : achats validés et avoirs fournisseur émis d'un jour par fournisseur, leur TVA déductible par taux, et le prix d'achat des objets entrés sur la marge, ou retirés d'elle, par taux du bien neuf ; tenus dans la transaction qui les change et recomptés chaque nuit.
- Règles : vitesse-et-tables-de-totaux.md:16-19,28,29,94, isolation-et-lectures.md:65, catalogue.md:94, tva-sur-la-marge.md:43
- Droits : ajouter, modifier (achats, achats_ht, avoirs, avoirs_ht, tva_deductible, prix_achat_marge, prix_achat_retire)
- Formulaire : aucune
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| jour | jour | non | — | date de l'achat ou du retour ; pour la TVA, jour où elle devient déductible ou se réduit ; pour la marge, jour de l'inscription, de la vente du dépôt ou de la correction, et de la vente pour un prix d'achat retiré |
| fournisseur_id | → fournisseurs | oui | — | fournisseur ; vide pour une personne qui vend ou un déposant |
| nature | liste(document, tva, marge) | non | — | documents du jour, TVA d'un taux, ou objets sur la marge d'un taux |
| taux_tva | taux(0,2700) | oui | — | taux de la TVA déductible, ou du bien neuf ; vide pour les documents |
| achats | entier(0,2147483647) | non | 0 | achats validés |
| achats_ht | centimes(0,99999999999999) | non | 0 | leur HT |
| avoirs | entier(0,2147483647) | non | 0 | avoirs fournisseur émis |
| avoirs_ht | centimes(0,99999999999999) | non | 0 | leur HT, en positif |
| tva_deductible | centimes(-99999999999999,99999999999999) | non | 0 | TVA déductible du taux, avoirs déduits |
| prix_achat_marge | centimes(-99999999999999,99999999999999) | non | 0 | prix d'achat des objets entrés sur la marge, corrections et avoirs déduits |
| prix_achat_retire | centimes(-99999999999999,99999999999999) | non | 0 | prix d'achat des objets exportés ou vendus « TVA sur le prix total », que la marge globale retire des achats, avoirs déduits |

- Unique : (etablissement_id, jour, fournisseur_id, nature, taux_tva) nuls égaux
- Contrôle : `totaux_achats_jour_montants_de_sa_nature` : `(nature = 'document') = (taux_tva IS NULL) AND (nature = 'document' OR (achats = 0 AND achats_ht = 0 AND avoirs = 0 AND avoirs_ht = 0)) AND (nature = 'tva' OR tva_deductible = 0) AND (nature = 'marge' OR (prix_achat_marge = 0 AND prix_achat_retire = 0))`
- Index : (societe_id, fournisseur_id, nature, etablissement_id, jour) — page « Fournisseurs » : nombre, montant et dernier achat par établissement
- Index : (etablissement_id, nature, jour) — achats d'une période, meilleurs fournisseurs et globalisation
- Figé : toujours : jour, fournisseur_id, nature, taux_tva — une ligne garde sa clé
