# lignes_inventaire_ouverture

- Niveau : Établissement
- Partie : etablissement/inventaire-d-ouverture
- Reprend : `database/migrations/2026_10_07_100006_create_lignes_inventaire_ouverture_table.php`
- Rôle : produit suivi en stock à créer par un inventaire d'ouverture, avec sa quantité et son coût ; dans un établissement « Objets d'occasion », objet déjà en stock avec son numéro dans l'ancien livre de police.
- Règles : achats-et-stock.md:37-41, prix-et-tva.md:28,30, catalogue.md:49,52,81, livre-de-police-et-occasion.md:17
- Droits : ajouter, modifier (ordre, produit_id, nom, reference, code_barres, taille, couleur, modele_id, categorie_id, unite_id, prix_vente_ttc, taux_tva, seuil_alerte, denree_alimentaire, prix_impose, quantite, cout_unitaire_ht, taux_tva_deduite, regime_tva, numero_ancien_livre), supprimer
- Formulaire : nom, reference, code_barres, taille, couleur, modele_id, categorie_id, unite_id, prix_vente_ttc, taux_tva, seuil_alerte, denree_alimentaire, prix_impose, quantite, cout_unitaire_ht, taux_tva_deduite, regime_tva, numero_ancien_livre
- Conservation : dix ans, sans effacement ; celles d'un brouillon se suppriment avec lui

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| inventaire_ouverture_id | → inventaires_ouverture | non | — | inventaire d'ouverture |
| ordre | petit(1,32000) | non | — | rang dans l'inventaire |
| produit_id | → produits | oui | — | produit créé par la validation ; vide dans un brouillon |
| nom | texte(1,200) | non | — | nom du produit |
| reference | texte(1,60) | oui | — | référence ; vide, PILIQI la donne à la validation |
| code_barres | texte(1,50) | oui | — | code-barres |
| taille | texte(1,20) | oui | — | taille |
| couleur | texte(1,30) | oui | — | couleur |
| modele_id | → categories_produits | oui | — | modèle |
| categorie_id | → categories_produits | oui | — | catégorie |
| unite_id | → unites_produits | oui | — | unité |
| prix_vente_ttc | centimes(0,99999999999) | oui | — | prix de vente, saisi ou proposé par le barème |
| taux_tva | taux(0,2000) | non | — | taux de TVA de la vente ; pour un objet sur la marge, celui du bien neuf |
| seuil_alerte | entier(0,999999) | oui | — | seuil du stock bas |
| denree_alimentaire | booléen | non | false | « Denrée alimentaire ou aliment pour animaux de compagnie revendu en l'état au consommateur » |
| prix_impose | booléen | non | false | « Prix imposé (livre) » |
| quantite | entier(1,999999) | non | 1 | quantité en stock |
| cout_unitaire_ht | grand(0,99999999999999) | non | — | coût d'une unité en dix-millièmes d'euro ; prix d'achat d'un objet sur la marge |
| valeur_ht | calculé centimes : `(quantite::bigint * cout_unitaire_ht + 50) / 100` | non | — | valeur de la ligne, au centime le plus proche, un demi-centime au centime supérieur |
| taux_tva_deduite | taux(0,2000) | non | — | taux de la TVA déduite à l'achat, qui ne sert qu'à la TVA à reverser d'une fiche de stock |
| regime_tva | liste(normal, marge) | non | normal | régime de revente ; « marge » pour un objet d'occasion |
| numero_ancien_livre | texte(1,30) | oui | — | numéro de l'objet dans l'ancien livre de police |

- Unique : (etablissement_id, produit_id)
- Contrôle : `lignes_inventaire_ouverture_objet_d_occasion` : `CASE WHEN regime_tva = 'marge' THEN quantite = 1 AND taux_tva_deduite = 0 AND numero_ancien_livre IS NOT NULL AND cout_unitaire_ht % 100 = 0 ELSE numero_ancien_livre IS NULL END` — un objet sur la marge a son numéro et un prix d'achat en centimes
- Contrôle : `lignes_inventaire_ouverture_nom_ecrit` : `nom ~ '\S'`
- Index : (etablissement_id, inventaire_ouverture_id, ordre) — lignes d'un inventaire d'ouverture, cinquante par page
- Figé : toujours : inventaire_ouverture_id
- Déclencheur : `lignes_inventaire_ouverture_20_inventaire_modifiable` : refuse d'ajouter, de changer ou de supprimer une ligne d'un inventaire validé
- Déclencheur : `lignes_inventaire_ouverture_20_objet_permis` : refuse un objet sur la marge dans un établissement sans « Objets d'occasion » et une référence réservée aux objets du livre de police
