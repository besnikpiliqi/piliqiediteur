# ecarts_sirene

- Niveau : Société et établissement
- Partie : societe/verification
- Reprend : `database/migrations/2026_10_02_100015_create_ecarts_sirene_table.php`
- Rôle : un écart relevé au répertoire Sirene après la validation, montré une seule fois jusqu'à « C'est vérifié ».
- Règles : inscription-et-verification.md:56,58, cabinets.md:20,23, conservation-et-effacements.md:33
- Droits : ajouter, modifier (verifie_le, verifie_par_id, verifie_par_nom)
- Formulaire : aucune
- Conservation : cinq ans après la fin de la relation (`societes.verification_conservee_jusqu_au`), puis supprimé par la fonction des effacements

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| nature | liste(ferme, introuvable, autre_siren, territoire, code_activite) | non | — | unité ou établissement fermé, introuvable, rattaché à un autre SIREN, dans un autre territoire, ou, pour un cabinet, code d'activité qui n'est plus celui d'un cabinet |
| valeur_lue | texte(1,255) | oui | — | ce que le répertoire donne : date de fermeture, territoire ou code ; vide pour une unité introuvable ou un autre SIREN, dont rien ne se dit |
| verifie_le | instant | oui | — | « C'est vérifié » |
| verifie_par_id | → users | oui | — | propriétaire, ou administrateur qui peut rouvrir cet établissement |
| verifie_par_nom | texte(1,255) | oui | — | son nom à cet instant |

- Unique : `ecarts_sirene_une_seule_fois` : (societe_id, etablissement_id, nature, valeur_lue) nuls égaux
- Contrôle : `ecarts_sirene_valeur_de_sa_nature` : `(nature IN ('introuvable', 'autre_siren')) = (valeur_lue IS NULL)` — un écart dit ce qui a été lu
- Contrôle : `ecarts_sirene_portee_de_sa_nature` : `(nature NOT IN ('autre_siren', 'territoire') OR etablissement_id IS NOT NULL) AND (nature <> 'code_activite' OR etablissement_id IS NULL)` — le territoire est celui d'un établissement, le code celui du cabinet
- Contrôle : `ecarts_sirene_verification_entiere` : `num_nonnulls(verifie_le, verifie_par_id, verifie_par_nom) IN (0, 3)` — par qui et quand
- Index : (societe_id, created_at DESC, id DESC) où `verifie_le IS NULL` — « À faire » de l'espace de la société
- Figé : toujours : nature, valeur_lue — un écart relevé ne se réécrit pas
- Figé : quand `verifie_le IS NOT NULL` : toute la ligne — « C'est vérifié » est définitif
