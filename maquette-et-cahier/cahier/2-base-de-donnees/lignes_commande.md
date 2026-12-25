# lignes_commande

- Niveau : Établissement
- Partie : etablissement/commandes-aux-fournisseurs
- Reprend : nouvelle
- Rôle : ligne d'une commande à un fournisseur : un produit suivi en stock ou un texte libre, sa quantité, son prix indicatif et ce que les achats validés en ont reçu.
- Règles : achats-et-stock.md:113
- Droits : ajouter, modifier (ordre, produit_id, description, reference, quantite, prix_unitaire_ht, quantite_recue), supprimer
- Formulaire : produit_id, description, reference, quantite, prix_unitaire_ht
- Conservation : dix ans, sans effacement ; celles d'un brouillon se suppriment avec lui

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| commande_fournisseur_id | → commandes_fournisseur | non | — | commande |
| ordre | petit(1,32000) | non | — | rang dans la commande |
| produit_id | → produits | oui | — | produit suivi en stock ; vide pour une ligne libre |
| description | texte(1,500) | non | — | désignation |
| reference | texte(1,60) | oui | — | référence |
| quantite | entier(1,999999) | non | 1 | quantité commandée |
| prix_unitaire_ht | grand(0,999999999990000) | oui | — | PU HT indicatif, en millionièmes d'euro |
| quantite_recue | entier(0,999999) | non | 0 | quantité reprise par les achats validés, qui peut dépasser la quantité commandée |
| reste_a_recevoir | calculé entier : `greatest(quantite - quantite_recue, 0)` | non | — | quantité commandée non reçue |

- Contrôle : `lignes_commande_designation_ecrite` : `description ~ '\S'`
- Index : (etablissement_id, commande_fournisseur_id, ordre) — lignes d'une commande
- Index : (etablissement_id, produit_id) où `produit_id IS NOT NULL AND quantite_recue < quantite` — « Proposer depuis le stock bas » : quantités commandées non reçues d'un produit
- Figé : toujours : commande_fournisseur_id
- Déclencheur : `lignes_commande_20_commande_modifiable` : refuse d'ajouter, de changer ou de supprimer une ligne d'une commande envoyée, hors sa quantité reçue, et une quantité reçue sur un brouillon ou une commande annulée
- Déclencheur : `lignes_commande_20_produit_commandable` : refuse un produit sans stock suivi, archivé ou d'occasion
