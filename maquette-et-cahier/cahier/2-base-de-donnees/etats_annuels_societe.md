# `etats_annuels_societe`

- Partie : [11 · Banque et comptabilité de la société](partie-11-banque-de-la-societe.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Plan, module 11, seconde partie (étape 5) ; décision de l'éditeur du 09/12/2026 (toute la comptabilité) ; cahier/4, CS1

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : EtatAnnuelSociete · BelongsToSociete
- État : nouvelle
- Source : Plan, module 11, seconde partie (étape 5) ; décision de l'éditeur du 09/12/2026 (toute la comptabilité) ; cahier/4, CS1
- Rôle : Les comptes annuels ou la liasse fiscale d'un exercice clos de la société, figés avec leurs valeurs.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | désigne la ligne hors de la base (jamais son id) |
| `societe_id` | bigint | non | — | société de la ligne |
| `exercice_id` | bigint | non | — |  |
| `nature` | varchar(20) | non | — | comptes_annuels (bilan, compte de résultat, annexe) ou liasse |
| `formulaire_millesime` | smallint | oui | — | formulaire de la liasse, selon le régime de la société |
| `formulaire_code` | varchar(20) | oui | — |  |
| `valeurs` | jsonb | non | — | postes ou cases et leurs montants en centimes, remplis depuis la balance par `correspondances_liasse` |
| `chemin_fichier` | varchar(255) | non | — | PDF sur le disque privé de la société |
| `empreinte_sha256` | char(64) | non | — |  |
| `produit_par` | bigint | non | — | compte auteur |
| `produit_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `transmis_le` | timestamptz | oui | — | transmission de la liasse par le canal EDI-TDFC (module 17) |
| `accuse_reference` | varchar(100) | oui | — | référence de l'accusé de réception |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - etats_annuels_societe_un_par_nature : (societe_id, exercice_id, nature)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, exercice_id) → exercices_comptables (societe_id, id)
  - (formulaire_millesime, formulaire_code) → formulaires_fiscaux (millesime, code)
  - (societe_id, produit_par) → users (societe_id, id)
- Contraintes : 
  - `etats_annuels_societe_nature_connue` : `nature IN ('comptes_annuels', 'liasse')`
  - `etats_annuels_societe_formulaire_de_la_liasse` : `(nature = 'liasse') = (formulaire_code IS NOT NULL) AND (formulaire_code IS NULL) = (formulaire_millesime IS NULL)`
  - `etats_annuels_societe_transmission_de_la_liasse` : `(transmis_le IS NULL) = (accuse_reference IS NULL) AND (transmis_le IS NULL OR nature = 'liasse')`
  - `etats_annuels_societe_empreinte_lisible` : `empreinte_sha256 ~ '^[0-9a-f]{64}$'`
- Déclencheurs : 
  - `etats_annuels_societe_sans_suppression_delete`
  - `etats_annuels_societe_sans_suppression_truncate`
  - `etats_annuels_societe_transmis_le_figee`
  - `etats_annuels_societe_contenu_inchangeable`
  - `etats_annuels_societe_d_un_exercice_clos`
  - `etats_annuels_societe_compte_qui_tient_la_comptabilite`
- Ce que font ses déclencheurs : 
  - `etats_annuels_societe_contenu_inchangeable` : refuse tout changement de la nature, du formulaire, des valeurs, du fichier et de son empreinte.
  - `etats_annuels_societe_d_un_exercice_clos` : refuse des états d'un exercice qui n'est pas clos, ou dont la tenue n'est pas piliqi.
  - `etats_annuels_societe_compte_qui_tient_la_comptabilite` : refuse `produit_par` qui n'est pas le propriétaire de la société ou son expert-comptable déclaré non retiré ; jamais un compte d'un cabinet, un administrateur, un comptable, un vendeur ni un observateur ; la transmission demande en plus l'accord du propriétaire et la double authentification.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'etats_annuels_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'etats_annuels_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from etats_annuels_societe t join exercices_comptables r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from etats_annuels_societe t join users u on u.id = t.produit_par where u.societe_id <> t.societe_id;
```
