# prix_de_vente

- Niveau : Établissement
- Partie : etablissement/produits
- Reprend : nouvelle
- Rôle : chaque prix de vente qu'un produit, un article fabriqué ou un objet d'occasion a eu, avec sa date, son auteur et son origine.
- Règles : catalogue.md:54, prix-et-tva.md:29
- Droits : ajout seul
- Formulaire : aucune
- Conservation : jamais supprimée

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| produit_id | → produits | non | — | produit de ce prix |
| prix_ttc | centimes(0,99999999999) | non | — | prix de vente TTC, en vigueur jusqu'au prix suivant |
| origine | liste(achat, inventaire, livre_de_police, fiche) | non | — | validation d'un achat ou d'un inventaire d'ouverture, livre de police, ou fiche du produit |
| auteur_id | → users | non | — | compte qui a fixé ce prix |

- Index : (etablissement_id, produit_id, created_at DESC, id DESC) — onglet « Prix », et le prix le plus bas des 30 derniers jours
