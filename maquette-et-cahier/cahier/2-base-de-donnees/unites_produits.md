# unites_produits

- Niveau : Établissement
- Partie : etablissement/produits
- Reprend : nouvelle
- Rôle : unité de vente des produits et des articles fabriqués de l'établissement, avec son code de la facture électronique.
- Règles : catalogue.md:81
- Droits : ajouter, modifier (nom, archive_le)
- Formulaire : nom, code_unece
- Conservation : jamais supprimée

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| nom | texte(1,50) | non | — | nom affiché |
| nom_cle | clé(nom) | non | — | nom sans casse ni accents |
| code_unece | liste(C62, H87, PR, SET, DZN, XBX, XPK, XBO, XRO, XSA) | non | C62 | unité, pièce, paire, lot, douzaine, boîte, paquet, bouteille, rouleau ou sac : une unité qui se compte en nombres entiers |
| archive_le | instant | oui | — | archivage : elle reste sur ses fiches et ne se choisit plus |

- Unique : (etablissement_id, nom_cle)
- Contrôle : `unites_produits_nom_ecrit` : `nom ~ '\S'`
- Figé : toujours : code_unece — une autre unité se crée et se choisit
