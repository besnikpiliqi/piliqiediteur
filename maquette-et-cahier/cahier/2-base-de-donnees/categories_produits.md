# categories_produits

- Niveau : Établissement
- Partie : etablissement/produits
- Reprend : nouvelle
- Rôle : catégorie des produits, des articles fabriqués et des services de l'établissement, ou modèle qui regroupe les tailles et les couleurs d'un même produit.
- Règles : catalogue.md:52,81
- Droits : ajouter, modifier (nom, archive_le)
- Formulaire : nom
- Conservation : jamais supprimée

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| sorte | liste(categorie, modele) | non | categorie | catégorie, ou modèle de déclinaisons ; un modèle ne se choisit que pour un produit |
| nom | texte(1,100) | non | — | nom affiché |
| nom_cle | clé(nom) | non | — | nom sans casse ni accents |
| archive_le | instant | oui | — | archivage : elle reste sur ses fiches et ne se choisit plus |

- Unique : (etablissement_id, sorte, nom_cle)
- Contrôle : `categories_produits_nom_ecrit` : `nom ~ '\S'`
- Figé : toujours : sorte — une catégorie ne devient jamais un modèle
