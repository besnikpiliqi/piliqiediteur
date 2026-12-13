# `dossiers_cabinet`

- Partie : [3 · Cabinet, dossiers et lien avec le client](partie-03-cabinet-et-dossiers.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : S71 (dossiers par SIREN, liés ou non) ; S126 (états du dossier) ; S74 (coordonnées) ; EF-M01-01, EF-M01-13, EF-M22-01, EF-M24-01

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : DossierCabinet · BelongsToSociete
- État : nouvelle
- Source : S71 (dossiers par SIREN, liés ou non) ; S126 (états du dossier) ; S74 (coordonnées) ; EF-M01-01, EF-M01-13, EF-M22-01, EF-M24-01
- Rôle : Le dossier d'un client dans le cabinet : une entreprise par son SIREN, ou le foyer fiscal d'un dirigeant (M22).

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | identifiant des adresses |
| `societe_id` | bigint | non | — | société du cabinet |
| `nature` | varchar(20) | non | — | entreprise ou foyer_fiscal |
| `siren` | char(9) | oui | — | vide pour un foyer fiscal |
| `denomination` | varchar(200) | non | — | raison sociale, ou nom du foyer |
| `forme_juridique` | varchar(30) | oui | — |  |
| `code_ape` | varchar(6) | oui | — |  |
| `date_creation` | date | oui | — |  |
| `adresse` | varchar(255) | oui | — |  |
| `complement_adresse` | varchar(255) | oui | — |  |
| `code_postal` | varchar(10) | oui | — |  |
| `ville` | varchar(100) | oui | — |  |
| `email` | varchar(150) | oui | — | saisi par le cabinet, ce que les registres ne donnent pas (S74) |
| `telephone` | varchar(30) | oui | — | idem |
| `referentiel` | varchar(20) | non | pcg | pcg, bnc, sci, lmnp, associations ou agricole (EF-M24-01) |
| `categorie_comptable` | varchar(10) | oui | — | micro, petite, moyenne ou grande (EF-M01-05) |
| `etat` | varchar(20) | non | non_lie | non_lie, invitation_en_cours, lie ou lien_termine (S126) |
| `lien_id` | bigint | oui | — | lien avec la société cliente, une fois lié |
| `dossier_entreprise_id` | bigint | oui | — | pour un foyer fiscal : le dossier de l'entreprise du dirigeant |
| `etablissement_facturation_id` | bigint | non | — | établissement du cabinet où se font la fiche client et les factures d'honoraires du dossier |
| `fin_relation_le` | date | oui | — | fin de la relation avec le client ou refus de la mission, notée par le propriétaire ou le signataire ; part des cinq ans de la vigilance |
| `archive_le` | timestamptz | oui | — | fin de mission, après l'export complet (EF-M01-13) |
| `cree_par` | bigint | non | — | compte du cabinet qui l'a créé |
| `cree_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - dossiers_cabinet_siren : (societe_id, siren) où siren IS NOT NULL
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (societe_id, dossier_entreprise_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, etablissement_facturation_id) → etablissements (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
- Contraintes : 
  - `dossiers_cabinet_nature_connue` : `nature IN ('entreprise', 'foyer_fiscal')`
  - `dossiers_cabinet_siren_d_une_entreprise` : `(nature = 'foyer_fiscal') = (siren IS NULL)`
  - `dossiers_cabinet_etat_connu` : `etat IN ('non_lie', 'invitation_en_cours', 'lie', 'lien_termine')`
  - `dossiers_cabinet_lien_d_un_dossier_lie` : `(etat IN ('lie', 'lien_termine')) = (lien_id IS NOT NULL)`
  - `dossiers_cabinet_referentiel_connu` : `referentiel IN ('pcg', 'bnc', 'sci', 'lmnp', 'associations', 'agricole')`
- Déclencheurs : 
  - `dossiers_cabinet_d_un_cabinet`
  - `dossiers_cabinet_sans_suppression_delete`
  - `dossiers_cabinet_sans_suppression_truncate`
- Le SIREN d'un dossier est unique dans le cabinet seulement, jamais dans tout le logiciel (S71, S122).
- Créer un dossier ne lit jamais les sociétés inscrites ; seul le geste « Inviter sur PILIQI » apprend que le SIREN est inscrit (S126).
- dossiers_cabinet_d_un_cabinet : la société de la ligne est de type cabinet.
- L'établissement de facturation se choisit à la création du dossier, proposé d'office quand le cabinet n'en a qu'un ; son changement vaut pour les factures suivantes (`equipe-du-cabinet.md`).
- Index : (societe_id, etat, denomination), pour la liste par pages de 50, et (societe_id, etablissement_facturation_id) pour son filtre (`developpement.md`, « Vitesse »).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'dossiers_cabinet' where not exists (select 1 from pg_constraint c where c.conrelid = 'dossiers_cabinet'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from dossiers_cabinet t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.societe_id;
-- Référence entre lignes
select t.id from dossiers_cabinet t join dossiers_cabinet r on r.id = t.dossier_entreprise_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from dossiers_cabinet t join users r on r.id = t.cree_par where r.societe_id <> t.societe_id;
-- Lien et pont
-- dossiers_cabinet : le lien du dossier est un lien de ce cabinet
select t.id from dossiers_cabinet t join liens_cabinet l on l.id = t.lien_id where l.cabinet_id <> t.societe_id;
```
