### categories_produits

- Niveau : Établissement
- Partie : etablissement/produits
- Reprend : nouvelle
- Rôle : catégorie des produits, des articles fabriqués et des services de l'établissement, ou modèle qui regroupe les tailles et les couleurs d'un même produit.
- Règles : CAT52,81
- Droits : ajouter, modifier (nom, reference, categorie_id, archive_le)
- Formulaire : nom, reference, categorie_id
- Conservation : jamais supprimée

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| sorte | liste(categorie, modele) | non | categorie | catégorie, ou modèle de déclinaisons ; un modèle ne se choisit que pour un produit |
| nom | texte(1,100) | non | — | nom affiché |
| nom_cle | clé(nom) | non | — | nom sans casse ni accents |
| reference | texte(1,60) | oui | — | référence d'un modèle |
| categorie_id | → categories_produits | oui | — | catégorie d'un modèle, de sorte « catégorie » |
| archive_le | instant | oui | — | archivage : elle reste sur ses fiches et ne se choisit plus |

- Unique : (etablissement_id, sorte, nom_cle)
- Contrôle : `categories_produits_nom_ecrit` : `nom ~ '\S'`
- Contrôle : `categories_produits_du_seul_modele` : `sorte = 'modele' OR num_nonnulls(reference, categorie_id) = 0` — une catégorie n'a ni référence ni catégorie
- Contrôle : `categories_produits_pas_elle_meme` : `categorie_id IS NULL OR categorie_id <> id`
- Figé : toujours : sorte — une catégorie ne devient jamais un modèle
- Déclencheur : `categories_produits_20_categorie_d_un_modele` : refuse, quand elle change, une catégorie archivée ou de sorte « modèle »
