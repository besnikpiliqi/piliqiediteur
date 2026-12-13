# `honoraires_a_facturer`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : TA, partie 7.3 ; EF-M17-05 ; étude de la partie 17 : « Honoraires à facturer », table du cabinet et non du lien (D5, Q17.6, option recommandée, C17.9)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : HonoraireAFacturer · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : TA, partie 7.3 ; EF-M17-05 ; étude de la partie 17 (D5, Q17.6, C17.9) ; `production-comptable-du-cabinet.md`, « Honoraires du cabinet »
- Rôle : Une ligne d'honoraires que PILIQI propose depuis une lettre de mission signée (forfait d'une période, temps passé d'une mission au temps, honoraires complémentaires saisis), qu'un compte autorisé à vendre émet en facture dans l'établissement de facturation du dossier, ou met de côté ; rien ne s'émet seul.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — |  |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `lettre_mission_id` | bigint | non | — | lettre de mission signée qui la fonde |
| `mission_id` | bigint | oui | — | mission de la lettre |
| `honoraire_id` | bigint | oui | — | honoraires convenus de la mission |
| `etablissement_id` | bigint | non | — | établissement de facturation du dossier au moment de la proposition |
| `nature` | varchar(15) | non | — | forfait, abonnement, temps ou complementaire |
| `periode_du` | date | non | — |  |
| `periode_au` | date | non | — |  |
| `libelle` | varchar(255) | non | — | libellé proposé pour la ligne de la facture |
| `minutes` | integer | oui | — | temps valorisé, pour une ligne au temps |
| `montant_ht` | bigint | non | — | centimes |
| `etat` | varchar(12) | non | a_emettre | a_emettre, emise ou mise_de_cote |
| `facture_id` | bigint | oui | — | facture émise dans l'établissement de facturation |
| `emise_le` | timestamptz | oui | — |  |
| `motif` | varchar(255) | oui | — | motif de la mise de côté |
| `traitee_par` | bigint | oui | — | compte qui émet ou met de côté |
| `traitee_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (uuid)
  - honoraires_a_facturer_une_par_periode : (societe_id, lettre_mission_id, mission_id, nature, periode_du) où nature <> 'complementaire'
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, lettre_mission_id) → lettres_mission (societe_id, id)
  - (societe_id, mission_id) → missions_dossier (societe_id, id)
  - (societe_id, honoraire_id) → honoraires_dossier (societe_id, id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (etablissement_id, facture_id) → factures (etablissement_id, id)
  - (societe_id, traitee_par) → users (societe_id, id)
- Contraintes : 
  - `honoraires_a_facturer_nature_connue` : `nature IN ('forfait', 'abonnement', 'temps', 'complementaire')`
  - `honoraires_a_facturer_etat_connu` : `etat IN ('a_emettre', 'emise', 'mise_de_cote')`
  - `honoraires_a_facturer_dans_l_ordre` : `periode_du <= periode_au`
  - `honoraires_a_facturer_montant_positif` : `montant_ht > 0`
  - `honoraires_a_facturer_temps_compte` : `(nature = 'temps') = (minutes IS NOT NULL AND minutes > 0)`
  - `honoraires_a_facturer_emise_liee` : `(etat = 'emise') = (facture_id IS NOT NULL AND emise_le IS NOT NULL)`
  - `honoraires_a_facturer_mise_de_cote_motivee` : `(etat = 'mise_de_cote') = (motif IS NOT NULL)`
  - `honoraires_a_facturer_traitee_entiere` : `(etat = 'a_emettre') = (traitee_par IS NULL) AND (traitee_par IS NULL) = (traitee_par_nom IS NULL)`
- Déclencheurs : 
  - `honoraires_a_facturer_d_une_lettre_signee`
  - `honoraires_a_facturer_traitee_figee`
  - `honoraires_a_facturer_sans_suppression_delete`
  - `honoraires_a_facturer_sans_suppression_truncate`
- honoraires_a_facturer_d_une_lettre_signee : refuse une ligne dont la lettre de mission n'est pas signée des deux côtés (dans PILIQI, ou par le client hors de PILIQI), ou n'est pas du même dossier.
- honoraires_a_facturer_traitee_figee : une ligne émise ou mise de côté ne change plus ; la facture émise est une facture ordinaire de l'établissement, sous le jeton de son émission.
- L'unicité honoraires_a_facturer_une_par_periode tient une mission vide pour une même valeur (NULLS NOT DISTINCT) : une ligne par lettre, mission, nature et période.
- Index partiel (societe_id, dossier_id, periode_du) où etat = 'a_emettre', pour la file des lignes à émettre (`developpement.md`, « Vitesse »).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'honoraires_a_facturer' where not exists (select 1 from pg_constraint c where c.conrelid = 'honoraires_a_facturer'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from honoraires_a_facturer t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from honoraires_a_facturer t join lettres_mission r on r.id = t.lettre_mission_id where r.societe_id <> t.societe_id or r.dossier_id <> t.dossier_id;
-- Référence entre lignes
select t.id from honoraires_a_facturer t join missions_dossier r on r.id = t.mission_id where r.societe_id <> t.societe_id or r.dossier_id <> t.dossier_id;
-- Référence entre lignes
select t.id from honoraires_a_facturer t join honoraires_dossier r on r.id = t.honoraire_id where r.societe_id <> t.societe_id or r.dossier_id <> t.dossier_id;
-- Référence entre lignes
select t.id from honoraires_a_facturer t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from honoraires_a_facturer t join factures r on r.id = t.facture_id where r.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from honoraires_a_facturer t join users r on r.id = t.traitee_par where r.societe_id <> t.societe_id;
```
