# `comptes_bancaires_dossier`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M01-11 ; EF-M05-01 ; EF-M05-11 ; section 4.2

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : CompteBancaireDossier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M01-11 ; EF-M05-01 ; EF-M05-11 ; section 4.2
- Rôle : Un compte bancaire suivi dans le dossier.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `iban_chiffre` | text | oui | — | IBAN chiffré, pour un compte relevé hors de la connexion de la société |
| `iban_fin` | char(4) | oui | — |  |
| `journal_id` | bigint | non | — | journal de banque |
| `compte_general` | varchar(10) | non | — | compte 512 |
| `mode_releve` | varchar(20) | non | — | connexion_societe, ebics ou import |
| `client_societe_id` | bigint | oui | — | pont vers la société cliente |
| `lien_id` | bigint | oui | — | pont : lien entre le cabinet et le client |
| `compte_bancaire_id` | bigint | oui | — | compte de la société cliente relevé par sa connexion |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, journal_id) → journaux_dossier (societe_id, id)
  - (client_societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (client_societe_id, compte_bancaire_id) → comptes_bancaires_societe (societe_id, id)
- Contraintes : 
  - `comptes_bancaires_dossier_mode_connu` : `mode_releve IN ('connexion_societe', 'ebics', 'import')`
  - `comptes_bancaires_dossier_pont` : `(mode_releve = 'connexion_societe') = (compte_bancaire_id IS NOT NULL AND lien_id IS NOT NULL AND client_societe_id IS NOT NULL) AND (mode_releve = 'connexion_societe' OR iban_chiffre IS NOT NULL)`
- Déclencheurs : aucun
