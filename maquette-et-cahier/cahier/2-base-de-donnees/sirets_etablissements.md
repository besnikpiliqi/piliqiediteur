# sirets_etablissements

- Niveau : Société et établissement
- Partie : societe/etablissements
- Reprend : `database/migrations/2026_10_02_100003_create_sirets_magasins_table.php` (`sirets_magasins`)
- Rôle : chaque SIRET réservé par un établissement d'une société validée, l'actuel et ceux d'avant un déménagement.
- Règles : tables-de-la-base.md:59, societe-et-etablissements.md:28, societe-et-etablissements.md:105, inscription-et-verification.md:57, inscription-et-verification.md:60, isolation-et-lectures.md:91, administration-de-l-editeur.md:87
- Droits : ajouter, modifier (remplace_le, libere_le, motif_liberation)
- Formulaire : aucune
- Conservation : jamais supprimée

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| siret | texte(14,14) | non | — | SIRET réservé, unique dans tout le logiciel tant qu'il n'est pas libéré |
| reserve_le | instant | non | — | validation de la société, création de l'établissement ou déménagement |
| remplace_le | instant | oui | — | déménagement qui a donné un autre SIRET à l'établissement ; celui-ci reste réservé |
| libere_le | instant | oui | — | libération par l'éditeur, ou à la révocation ou à l'effacement de la société |
| motif_liberation | liste(saisi_par_erreur, usurpe, territoire_mal_lu, societe_revoquee, societe_effacee) | oui | — | raison de la libération |

- Unique : `sirets_etablissements_siret_reserve` : (siret) où `libere_le IS NULL`
- Unique : `sirets_etablissements_un_actuel` : (societe_id, etablissement_id) où `remplace_le IS NULL AND libere_le IS NULL`
- Contrôle : `sirets_etablissements_d_un_etablissement` : `etablissement_id IS NOT NULL` — un SIRET a toujours son établissement
- Contrôle : `sirets_etablissements_siret_forme` : `siret ~ '^[0-9]{14}$'` — quatorze chiffres
- Contrôle : `sirets_etablissements_dans_l_ordre` : `(remplace_le IS NULL OR remplace_le >= reserve_le) AND (libere_le IS NULL OR libere_le >= reserve_le)` — rien ne précède la réservation
- Contrôle : `sirets_etablissements_liberation_motivee` : `(libere_le IS NULL) = (motif_liberation IS NULL)` — une libération a sa raison
- Figé : toujours : siret, reserve_le — un SIRET réservé ne se réécrit pas
- Figé : quand `remplace_le IS NOT NULL` : remplace_le — un remplacement ne se reprend pas
- Figé : quand `libere_le IS NOT NULL` : toute la ligne — une libération est définitive
- Déclencheur : `sirets_etablissements_20_siret_actuel` : refuse, à l'ajout, un SIRET autre que celui que porte l'établissement
