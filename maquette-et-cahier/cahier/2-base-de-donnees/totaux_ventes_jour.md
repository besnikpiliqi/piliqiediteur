# totaux_ventes_jour

- Niveau : Établissement
- Partie : etablissement/factures
- Reprend : nouvelle
- Rôle : ventes d'un vendeur en un jour, avoirs déduits, écrites dans la transaction qui émet chaque ticket, facture et avoir.
- Règles : vitesse-et-tables-de-totaux.md:18-23, vitesse-et-tables-de-totaux.md:94, vitesse-et-tables-de-totaux.md:96, administration-de-l-editeur.md:69, tableau-de-bord.md:14, tva-exigible-et-regimes.md:78-80
- Droits : ajouter, modifier (ht, ttc, tickets, factures, avoirs, avoirs_ht, avoirs_ttc, particuliers_ht, professionnels_ht, articles_ht, services_ht, articles_suivis_ht, articles_suivis_cout)
- Formulaire : aucune
- Conservation : dix ans, sans effacement
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| jour | jour | non | — | jour au calendrier de l'établissement |
| vendeur_id | → users | non | — | vendeur à qui les ventes comptent |
| ht | centimes(-99999999999,99999999999) | non | 0 | chiffre d'affaires hors taxe net des avoirs, sans débours, taxe de séjour ni dépôt ; une ligne sur la marge y compte pour son TTC moins la TVA de sa marge ; ni facture d'acompte ni avoir d'acompte n'y comptent |
| ttc | centimes(-99999999999,99999999999) | non | 0 | TTC net des avoirs, de même |
| tickets | entier(0,99999999) | non | 0 | tickets émis |
| factures | entier(0,99999999) | non | 0 | factures émises ; une facture d'acompte n'y compte pas, sa vente comptant à la facture finale |
| avoirs | entier(0,99999999) | non | 0 | avoirs émis, hors avoirs d'acompte |
| avoirs_ht | centimes(0,99999999999) | non | 0 | HT des avoirs, en positif |
| avoirs_ttc | centimes(0,99999999999) | non | 0 | TTC des avoirs, en positif |
| particuliers_ht | centimes(-99999999999,99999999999) | non | 0 | HT net vendu à des particuliers |
| professionnels_ht | centimes(-99999999999,99999999999) | non | 0 | HT net vendu à des professionnels et à des entités publiques |
| articles_ht | centimes(-99999999999,99999999999) | non | 0 | HT net des biens |
| services_ht | centimes(-99999999999,99999999999) | non | 0 | HT net des services |
| articles_suivis_ht | centimes(-99999999999,99999999999) | non | 0 | HT net des articles suivis en stock |
| articles_suivis_cout | centimes(-99999999999,99999999999) | non | 0 | leur coût de sortie ; le prix d'achat pour un objet sur la marge |

- Unique : (etablissement_id, jour, vendeur_id)
- Contrôle : `totaux_ventes_jour_parts_du_ht` : `particuliers_ht + professionnels_ht = ht AND articles_ht + services_ht = ht` — chaque partage redonne le HT
- Index : (etablissement_id, vendeur_id, jour) — tableau de bord d'un vendeur, mois et année compris
- Index : (jour, tickets, factures, avoirs) — statistiques de l'éditeur, qui comptent les documents sans lire aucun montant
- Figé : toujours : jour, vendeur_id — une ligne garde sa clé
