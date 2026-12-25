# inventaires_ouverture

- Niveau : Établissement
- Partie : etablissement/inventaire-d-ouverture
- Reprend : `database/migrations/2026_10_07_100005_create_inventaires_ouverture_table.php`
- Rôle : stock existant au démarrage d'un établissement, avec son coût, sans TVA ni fournisseur ; sa validation crée ses produits et entre leur stock.
- Règles : achats-et-stock.md:22,37-41, conservation-et-effacements.md:20, vitesse-et-tables-de-totaux.md:62
- Droits : ajouter, modifier (statut, numero, valeur_ht, valide_le, valide_par_id), supprimer
- Formulaire : aucune
- Conservation : dix ans, sans effacement, avec le fichier qui l'a importé ; un brouillon se supprime avec ses lignes

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| import_fichier_id | → imports_fichiers | oui | — | import qui a créé ce brouillon |
| statut | liste(brouillon, valide) | non | brouillon | état |
| numero | texte(1,40) | oui | — | numéro de la série des inventaires d'ouverture, donné à la validation |
| valeur_ht | centimes(0,99999999999999) | non | 0 | somme des valeurs de ses lignes |
| cree_par_id | → users | non | — | compte qui l'a saisi ou importé |
| valide_le | instant | oui | — | instant de la validation |
| valide_par_id | → users | oui | — | compte qui a validé |

- Unique : (etablissement_id, numero)
- Unique : (etablissement_id, import_fichier_id)
- Contrôle : `inventaires_ouverture_validation_complete` : `num_nonnulls(numero, valide_le, valide_par_id) = CASE WHEN statut = 'valide' THEN 3 ELSE 0 END`
- Index : (etablissement_id, created_at DESC, id DESC) — liste des inventaires d'ouverture
- Index : (etablissement_id, created_at, id) où `statut = 'brouillon'` — brouillons à valider et leur compteur, « À faire »
- Figé : toujours : import_fichier_id, cree_par_id
- Figé : quand `statut = 'valide'` : toute la ligne — un inventaire validé ne change plus et ne se supprime pas
- Déclencheur : `inventaires_ouverture_20_etablissement_qui_revend` : refuse un inventaire d'ouverture dans un établissement sans « Revente d'articles »
- Déclencheur : `inventaires_ouverture_20_avant_la_premiere_vente` : refuse de créer ou de valider un inventaire après la première vente d'un produit suivi en stock de l'établissement
- Déclencheur : `inventaires_ouverture_20_import_applique` : refuse un import d'une autre nature qu'un inventaire d'ouverture
- Déclencheur : `inventaires_ouverture_90_valeur_des_lignes` : différé à la fin de la transaction, refuse un inventaire validé sans ligne, dont une ligne n'a pas son produit ou dont la valeur n'est pas la somme de ses lignes
