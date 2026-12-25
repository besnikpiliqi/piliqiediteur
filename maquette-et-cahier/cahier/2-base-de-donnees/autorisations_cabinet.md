# autorisations_cabinet

- Niveau : Lien
- Partie : societe/cabinet-comptable
- Reprend : `database/migrations/2026_10_02_100024_create_autorisations_cabinet_table.php`
- Rôle : une ligne par case ou par partage que la société accorde à son comptable, cabinet lié ou expert-comptable déclaré ; décocher supprime la ligne.
- Règles : cabinet-hors-des-etablissements.md:16,28,32,37,38, cabinets.md:58-65,89,91, tables-de-la-base.md:37, isolation-et-lectures.md:44,51, isolation-cabinets.md:20,28,29, demandes-repetees.md:25
- Droits : ajouter, supprimer
- Formulaire : autorisation
- Conservation : supprimée quand la case se décoche ; celles d'un lien fini restent avec lui ; chaque geste est au journal d'audit
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| sorte | liste(cabinet, partage) | non | — | une des huit cases, ou un partage du dossier |
| autorisation | texte(1,60) | non | — | clé de la case ou du partage dans le référentiel |

- Unique : (societe_id, lien_id, sorte, autorisation)
- Clé : (sorte, autorisation) → referentiel_autorisations_etablissement (espace, cle)
- Déclencheur : `autorisations_cabinet_20_lien_en_cours` : refuse de cocher ou de décocher hors d'un lien actif ou d'une déclaration en cours, relu sous verrou
- Déclencheur : `autorisations_cabinet_20_banque_de_tous` : refuse le partage « banque en lecture seule » quand le lien n'ouvre pas tous les établissements
