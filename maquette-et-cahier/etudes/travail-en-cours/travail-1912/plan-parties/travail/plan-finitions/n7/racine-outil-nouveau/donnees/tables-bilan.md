# Tables qui existent déjà dans PILIQI : relevé pour le plan

- Fichiers de table de `cahier/2` : 272 ; à créer : 272 (hors tables supprimées et tables d'une autre base).
- États : nouvelle 182, à changer 57, existe 33.
- Niveaux des tables à créer : Cabinet (société du cabinet) 76, Société 72, Établissement 72, Site (globale) 27, Lien (société cliente) 13, Technique 8, Dérivée 2, Racine 1, Lien et établissement (société cliente) 1.
- Migrations du code existant : 93 tables créées ; 10 avec une suppression en cascade ; 0 avec la sécurité au niveau des lignes.
- Tables de `cahier/2` déjà créées par une migration du code existant : 90.
- Tables des migrations sans fichier dans `cahier/2` : demonstrations, messages_vers_la_demonstration, site_de_la_base.
- Cycles de clés : 2 : societes ↔ users ; factures_achat ↔ lignes_achat ↔ objets_rachetes ↔ produits ↔ rachats.

Un cycle se ferme par la migration de la seconde table, qui ajoute la clé vers la première (`tables-de-la-base.md`). Ordre complet : `tables-ordre.txt`.

## Ce qui manque pour la fiche de création

La phase « base » du plan complète chaque fiche de création (`tables-de-la-base.md`).

| Manque | Tables | Cas |
| --- | --- | --- |
| clé sans index déclaré | 229 | 713 |
| politique de sécurité au niveau des lignes à écrire | 235 | 235 |
| droits du rôle de PILIQI à écrire | 235 | 235 |
| aucun index déclaré | 209 | 209 |
| pas de colonne uuid | 135 | 135 |
| aucune contrainte de contrôle | 116 | 116 |
| la migration existante a des suppressions en cascade | 10 | 10 |
| pas de contrôle de la nuit | 1 | 1 |
