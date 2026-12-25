# totaux_produits_jour

- Niveau : Établissement
- Partie : etablissement/factures
- Reprend : nouvelle
- Rôle : ventes d'un produit en un jour, avoirs déduits, écrites à l'émission.
- Règles : vitesse-et-tables-de-totaux.md:18-19, vitesse-et-tables-de-totaux.md:27, vitesse-et-tables-de-totaux.md:94, achats-et-stock.md:113
- Droits : ajouter, modifier (quantite, ht, cout)
- Formulaire : aucune
- Conservation : dix ans, sans effacement
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| jour | jour | non | — | jour au calendrier de l'établissement |
| produit_id | → produits | non | — | produit |
| quantite | entier(-999999999,999999999) | non | 0 | quantité vendue nette |
| ht | centimes(-99999999999,99999999999) | non | 0 | HT net |
| cout | centimes(-99999999999,99999999999) | non | 0 | coût de sortie net |

- Unique : (etablissement_id, jour, produit_id)
- Index : (etablissement_id, produit_id, jour) — ventes d'un produit sur 28 jours, sa fiche et la commande proposée depuis le stock bas
- Figé : toujours : jour, produit_id — une ligne garde sa clé
