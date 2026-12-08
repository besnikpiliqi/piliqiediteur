# `connexions_pdp`

- Partie : [9 · Facture électronique](partie-09-facture-electronique.md)
- Niveau : Société
- Nom dans le code existant : `mandats_pdp`
- Migration existante : `database/migrations/2026_10_02_100018_create_mandats_pdp_table.php`
- État : à changer
- Ce qui change : une connexion par société, faite par son propriétaire, au lieu d'un mandat par établissement (règle de la facture électronique) ; les adresses de réception passent dans adresses_reception_pdp

## Description

- Ancien nom : `mandats_pdp`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : ConnexionPdp · BelongsToSociete
- État : à changer : une connexion par société, faite par son propriétaire, au lieu d'un mandat par établissement (règle de la facture électronique) ; les adresses de réception passent dans adresses_reception_pdp

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société connectée |
| `prestataire_pdp` | varchar(60) | non | — |  |
| `mandat_externe_id` | varchar(255) | oui | — |  |
| `statut` | varchar(20) | non | pending |  |
| `perimetre` | varchar(20) | non | both |  |
| `accorde_par` | bigint | oui | — |  |
| `consentement_ip` | varchar(45) | oui | — |  |
| `consentement_user_agent` | varchar(255) | oui | — |  |
| `consentement_a` | timestamptz | oui | — |  |
| `active_a` | timestamptz | oui | — |  |
| `revoque_a` | timestamptz | oui | — |  |
| `reponse_brute` | json | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (societe_id)
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, accorde_par) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `connexions_pdp_par_le_proprietaire`
- connexions_pdp_par_le_proprietaire : accorde_par est le propriétaire de la société.
