# Partie 5 · Clients, produits, services, fournisseurs

Les clients, les produits et les services sont d'un établissement ; les fournisseurs sont de la société, partagés par ses établissements, et toute ligne d'un établissement les vise par (societe_id, fournisseur_id) (S123). Un produit naît de la validation d'une facture d'achat, d'un inventaire d'ouverture ou de l'inscription d'un objet au livre de police (S85).

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| [`clients`](clients.md) | Établissement | existe | Client · BelongsToEtablissement |
| [`fournisseurs`](fournisseurs.md) | Société | à changer | la garde des établissements ouverts à l'expert-comptable disparaît ; fournisseurs_jamais_ecrits_par_un_comptable refuse toute écriture d'un compte d'un cabinet ou d'un expert-comptable déclaré (RG-M18-07) |
| [`produits`](produits.md) | Établissement | à changer | montants en centimes, coût moyen en dix-millièmes d'euro (S149), taux en centièmes de point ; origine, objet racheté et régime de TVA (cahier, partie 4 du 6 décembre 2026 ; S85, S51) |
| [`services`](services.md) | Établissement | à changer | prix en centimes, taux en centièmes de point |
| [`consultations_vies`](consultations_vies.md) | Établissement | existe | ConsultationVies · BelongsToEtablissement |
| [`pieces_jointes`](pieces_jointes.md) | Établissement | nouvelle | Une pièce jointe d'une fiche (client, produit) ou d'un document (devis, facture, avoir, facture d'achat, avoir fournisseur) d'un établissement : un seul porteur, l'original gardé octet pour octet. |
| [`pieces_jointes_fournisseurs`](pieces_jointes_fournisseurs.md) | Société | nouvelle | Une pièce jointe d'une fiche fournisseur de la société (RIB, contrat, attestation) ; l'original gardé octet pour octet. |
| [`contacts_clients`](contacts_clients.md) | Établissement | nouvelle | Les personnes à joindre chez un client de l'établissement ; un seul contact principal par client ; un contact s'archive, et s'efface à l'anonymisation de son client (DP1). |
| [`contacts_fournisseurs`](contacts_fournisseurs.md) | Société | nouvelle | Les personnes à joindre chez un fournisseur de la société ; un seul contact principal par fournisseur ; un contact s'archive. |
| [`rib_fournisseurs`](rib_fournisseurs.md) | Société | nouvelle | Les coordonnées bancaires d'un fournisseur de la société : une ligne en cours par fournisseur, chaque changement une nouvelle ligne qui remplace la précédente, au journal d'audit avec sa valeur avant et après (S111). |
| [`demandes_donnees_personnelles`](demandes_donnees_personnelles.md) | Établissement | nouvelle | La demande d'une personne sur ses données de client d'un établissement : export (accès, portabilité) ou anonymisation (effacement), reçue par la société, responsable du traitement, et faite ou refusée avec son motif dans le délai d'un mois. |
