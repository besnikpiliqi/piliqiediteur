# Partie 5 · Clients, produits, services, fournisseurs

Les clients, les produits et les services sont d'un établissement ; les fournisseurs sont de la société, partagés par ses établissements, et toute ligne d'un établissement les vise par (societe_id, fournisseur_id) (S123). Un produit naît de la validation d'une facture d'achat, d'un inventaire d'ouverture ou de l'inscription d'un objet au livre de police (S85).

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| [`clients`](clients.md) | Établissement | existe | Client · BelongsToEtablissement |
| [`fournisseurs`](fournisseurs.md) | Société | à changer | la garde des établissements ouverts à l'expert-comptable disparaît ; fournisseurs_jamais_ecrits_par_un_comptable refuse toute écriture d'un compte d'un cabinet ou d'un expert-comptable déclaré (RG-M18-07) |
| [`produits`](produits.md) | Établissement | à changer | montants en centimes, coût moyen en dix-millièmes d'euro (S149), taux en centièmes de point ; origine, objet racheté et régime de TVA (cahier, partie 4 du 6 décembre 2026 ; S85, S51) |
| [`services`](services.md) | Établissement | à changer | prix en centimes, taux en centièmes de point |
| [`consultations_vies`](consultations_vies.md) | Établissement | existe | ConsultationVies · BelongsToEtablissement |
