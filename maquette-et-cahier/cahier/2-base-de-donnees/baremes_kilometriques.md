# baremes_kilometriques

- Niveau : Site (globale)
- Partie : societe/charges
- Reprend : nouvelle
- Rôle : le barème kilométrique publié, une ligne par type de véhicule, puissance et tranche de distance.
- Règles : outillage.md:53-55,60, charges-et-tva.md:50,53, isolation-et-lectures.md:55, tables-de-la-base.md:30
- Droits : ajout seul
- Formulaire : aucune — une migration ou une commande de l'éditeur écrit la table
- Conservation : sans effacement
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| publie_le | jour | non | — | date de publication ; un trajet prend le dernier barème publié à sa date |
| annee_revenus | petit(2020,2200) | non | — | année des revenus que vise le barème |
| type_vehicule | liste(automobile, deux_roues, cyclomoteur) | non | — | automobile, deux-roues de plus de 50 cm³, ou cyclomoteur |
| puissance_min | petit(1,99) | oui | — | plus petite puissance administrative de la ligne ; vide pour un cyclomoteur |
| puissance_max | petit(1,99) | oui | — | plus grande puissance ; vide : « et plus », ou un cyclomoteur |
| distance_de | entier(0,9999999) | non | — | la tranche commence au-dessus de cette distance de l'année, en kilomètres |
| distance_a | entier(1,9999999) | oui | — | dernière distance de la tranche ; vide pour la dernière |
| coefficient | entier(1,99999) | non | — | montant d'un kilomètre, en millièmes d'euro |
| somme_fixe | centimes(0,9999999) | non | 0 | somme qui s'ajoute au produit des kilomètres par le coefficient |
| majoration_electrique | petit(0,100) | non | — | majoration d'un véhicule 100 % électrique, en points |
| source | texte(1,300) | non | — | texte publié, avec sa référence |
| lu_le | jour | non | — | date de la lecture de la source ; de deux lectures du même barème, la dernière vaut pour le barème entier |

- Unique : (type_vehicule, publie_le, lu_le, puissance_min, distance_de) nuls égaux
- Contrôle : `baremes_kilometriques_puissance_du_type` : `CASE WHEN type_vehicule = 'cyclomoteur' THEN num_nonnulls(puissance_min, puissance_max) = 0 ELSE puissance_min IS NOT NULL AND (puissance_max IS NULL OR puissance_max >= puissance_min) END` — un cyclomoteur n'a pas de puissance
- Contrôle : `baremes_kilometriques_tranche` : `distance_a IS NULL OR distance_a > distance_de` — la fin de la tranche suit son début
