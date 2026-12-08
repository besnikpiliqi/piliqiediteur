# `declarations_sociales`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M19-06 ; EF-M19-07 ; EF-M19-08

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : DeclarationSociale · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M19-06 ; EF-M19-07 ; EF-M19-08
- Rôle : Une DSN ou une DPAE.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `nature` | varchar(25) | non | — | dsn_mensuelle, dsn_evenementielle, dpae |
| `mois` | char(7) | oui | — |  |
| `salarie_id` | bigint | oui | — |  |
| `evenement` | varchar(30) | oui | — | arret, reprise, fin_de_contrat, embauche |
| `statut` | varchar(15) | non | preparee | preparee, deposee, acceptee, rejetee |
| `reference` | varchar(100) | oui | — |  |
| `deposee_le` | timestamptz | oui | — |  |
| `deposee_par` | bigint | oui | — | compte auteur |
| `deposee_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, deposee_par) → users (societe_id, id)
  - (societe_id, salarie_id) → salaries (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun
