# Partie 5 · Clients, produits, services, fournisseurs

Les clients, les produits et les services sont d'un établissement ; les fournisseurs sont de la société, partagés par ses établissements, et toute ligne d'un établissement les vise par (societe_id, fournisseur_id) (S123). Un produit naît de la validation d'une facture d'achat, d'un inventaire d'ouverture ou de l'inscription d'un objet au livre de police (S85).

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| [`clients`](clients.md) | Établissement | à changer | Client · BelongsToEtablissement |
| [`fournisseurs`](fournisseurs.md) | Société | à changer | la garde des établissements ouverts à l'expert-comptable disparaît ; fournisseurs_jamais_ecrits_par_un_comptable refuse toute écriture d'un compte d'un cabinet ou d'un expert-comptable déclaré (RG-M18-07) ; étude de la partie 20 : un contact (nom et fonction), effacé trois ans après l'archivage (D3, Q20.3 a ; M20.45) |
| [`produits`](produits.md) | Établissement | à changer | montants en centimes, coût moyen en dix-millièmes d'euro (S149), taux en centièmes de point ; origine, objet racheté et régime de TVA (cahier, partie 4 du 6 décembre 2026 ; S85, S51) ; étude de la partie 19 : catégorie, unité de vente, quantité nette et unité de mesure des étiquettes, date du dernier comptage, index du rappel d'inventaire et de la cession (M19.45, M19.49, M19.50 ; Q19.1, option recommandée) |
| [`services`](services.md) | Établissement | à changer | prix en centimes, taux en centièmes de point ; étude de la partie 19 : catégorie de l'établissement (M19.33, M19.50) |
| [`consultations_vies`](consultations_vies.md) | Établissement | existe | ConsultationVies · BelongsToEtablissement |
| [`rib_fournisseurs`](rib_fournisseurs.md) | Société | nouvelle | Le compte bancaire d'un fournisseur et son historique : IBAN chiffré, ses quatre derniers caractères, une empreinte à clé propre à la société ; un compte saisi par un administrateur attend la confirmation du propriétaire (étude de la partie 20). |
| [`pieces_jointes_fournisseurs`](pieces_jointes_fournisseurs.md) | Société | nouvelle | Les documents de la fiche d'un fournisseur (RIB reçu, attestation, conditions générales, catalogue), dans l'espace de la société seulement, gardés dix ans, retirés sans être effacés (étude de la partie 20). |
