# etablissements_cabinet

- Niveau : Lien et établissement
- Partie : societe/cabinet-comptable
- Reprend : `database/migrations/2026_10_02_100026_create_magasins_cabinet_table.php` (`magasins_cabinet`)
- Rôle : une ligne par établissement que la société ouvre à son comptable, quand elle n'ouvre pas tous les établissements, présents et futurs.
- Règles : cabinets.md:62,63, cabinet-hors-des-etablissements.md:37, tables-de-la-base.md:38, isolation-cabinets.md:19,63, isolation-et-lectures.md:44,51, demandes-repetees.md:25
- Droits : ajouter, supprimer
- Formulaire : aucune
- Conservation : supprimée quand l'établissement se retire ; celles d'un lien fini restent avec lui ; chaque geste est au journal d'audit et au journal des événements de l'établissement
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|

- Unique : (societe_id, lien_id, etablissement_id)
- Déclencheur : `etablissements_cabinet_20_lien_en_cours` : refuse d'ouvrir ou de retirer un établissement hors d'un lien actif ou d'une déclaration en cours, relu sous verrou
- Déclencheur : `etablissements_cabinet_20_une_selection` : refuse une ligne quand le lien ouvre « Tous les établissements, présents et futurs »
