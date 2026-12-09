# `journal_editeur`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Site (globale)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 13 (L84) ; module 25 de la maquette : chaque acte d'un opérateur de l'éditeur, en ajout seul

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : JournalEditeur · aucun scope (table de l'éditeur, lue seulement dans son espace)
- État : nouvelle
- Source : Étape 13 (L84) ; module 25 de la maquette : chaque acte d'un opérateur de l'éditeur, en ajout seul
- Rôle : Le journal des actes des opérateurs de l'éditeur (connexion, procédure, accès aux données d'un établissement, suspension) ; chaque acte sur une société s'inscrit aussi au journal d'audit de cette société, origine « éditeur ».

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `operateur_editeur_id` | bigint | non | — | opérateur qui agit |
| `second_operateur_editeur_id` | bigint | oui | — | second opérateur d'une procédure grave |
| `action` | varchar(60) | non | — | nom de l'acte (procédure editeur:*, connexion, lecture) |
| `societe_id` | bigint | oui | — | société visée |
| `etablissement_id` | bigint | oui | — | établissement visé |
| `justification` | text | oui | — | justification écrite par l'opérateur |
| `piece_empreinte` | char(64) | oui | — | empreinte SHA-256 de la pièce jointe |
| `resultat` | varchar(20) | non | — | fait ou refuse |
| `survenu_le` | timestamptz | non | — |  |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (uuid)
- Clés étrangères : 
  - operateur_editeur_id → operateurs_editeur (id)
  - second_operateur_editeur_id → operateurs_editeur (id)
  - societe_id → societes (id)
  - etablissement_id → etablissements (id)
- Contraintes : 
  - `journal_editeur_deux_operateurs_distincts` : `second_operateur_editeur_id IS DISTINCT FROM operateur_editeur_id`
  - `journal_editeur_resultat_connu` : `resultat IN ('fait', 'refuse')`
- Déclencheurs : 
  - `journal_editeur_ajout_seul_delete`
  - `journal_editeur_ajout_seul_truncate`
  - `journal_editeur_ajout_seul_update`
- Hors de `BelongsToSociete` : le journal est celui de tout le site ; une ligne peut ne viser aucune société (connexion d'un opérateur) ; seul l'espace de l'éditeur le lit, et une lecture des actes sur une société filtre explicitement par `societe_id` (`CLAUDE.md`, point 2) ; la société lit les mêmes actes dans son propre journal d'audit, origine « éditeur ». Le contrôle de la nuit, qui vérifie que l'établissement cité est dans la société citée, est dans `0-controle-verifier-isolation.md`, « Tables de l'éditeur hors des scopes ».
