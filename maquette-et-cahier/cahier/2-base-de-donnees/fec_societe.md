# `fec_societe`

- Partie : [11 · Banque et comptabilité de la société](partie-11-banque-de-la-societe.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Plan, module 11, seconde partie (étape 5) ; décision de l'éditeur du 09/12/2026 (toute la comptabilité) ; cahier/4, CS1

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : FecSociete · BelongsToSociete
- État : nouvelle
- Source : Plan, module 11, seconde partie (étape 5) ; décision de l'éditeur du 09/12/2026 (toute la comptabilité) ; cahier/4, CS1
- Rôle : Un export comptable produit pour la société : le FEC de l'exercice quand PILIQI tient sa comptabilité, ou les écritures de gestion au format du FEC ; son fichier, son descriptif et son empreinte.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | désigne la ligne hors de la base (jamais son id) |
| `societe_id` | bigint | non | — | société de la ligne |
| `exercice_id` | bigint | non | — |  |
| `nature` | varchar(20) | non | — | cloture (le FEC définitif, archivé à la clôture) ou demande (un export à la demande) |
| `tenue` | varchar(20) | non | — | tenue de l'exercice à la production : piliqi donne le FEC et son nom légal, les autres les écritures de gestion |
| `periode_debut` | date | non | — |  |
| `periode_fin` | date | non | — |  |
| `nom_fichier` | varchar(80) | non | — | `<SIREN>FEC<AAAAMMJJ>.txt` pour la tenue piliqi, `<SIREN>-ecritures-PILIQI-<AAAAMMJJ>-<AAAAMMJJ>.txt` sinon |
| `chemin_fichier` | varchar(255) | non | — | ZIP du fichier et de son descriptif, sur le disque privé de la société |
| `empreinte_sha256` | char(64) | non | — | SHA-256 du fichier des écritures |
| `nombre_lignes` | integer | non | — |  |
| `total_debit` | bigint | non | — | centimes |
| `total_credit` | bigint | non | — | centimes |
| `produit_par` | bigint | non | — | compte auteur |
| `produit_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de la production |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - fec_societe_un_definitif : (societe_id, exercice_id) où nature = 'cloture'
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, exercice_id) → exercices_comptables (societe_id, id)
  - (societe_id, produit_par) → users (societe_id, id)
- Contraintes : 
  - `fec_societe_nature_connue` : `nature IN ('cloture', 'demande')`
  - `fec_societe_tenue_connue` : `tenue IN ('piliqi', 'cabinet_lie', 'hors_piliqi')`
  - `fec_societe_definitif_de_la_tenue_piliqi` : `nature <> 'cloture' OR tenue = 'piliqi'`
  - `fec_societe_periode_dans_l_ordre` : `periode_debut <= periode_fin`
  - `fec_societe_equilibre` : `total_debit = total_credit AND total_debit >= 0 AND nombre_lignes >= 0`
  - `fec_societe_empreinte_lisible` : `empreinte_sha256 ~ '^[0-9a-f]{64}$'`
- Déclencheurs : 
  - `fec_societe_ajout_seul_delete`
  - `fec_societe_ajout_seul_update`
  - `fec_societe_ajout_seul_truncate`
  - `fec_societe_dans_son_exercice`
  - `fec_societe_compte_qui_tient_la_comptabilite`
- Ce que font ses déclencheurs : 
  - `fec_societe_dans_son_exercice` : refuse une période hors de son exercice, un FEC définitif d'un exercice qui n'est pas à la sixième étape de sa clôture, et une tenue qui n'est pas celle de l'exercice.
  - `fec_societe_compte_qui_tient_la_comptabilite` : refuse `produit_par` qui n'est pas le propriétaire de la société ou son expert-comptable déclaré non retiré ; jamais un compte d'un cabinet, un administrateur, un comptable, un vendeur ni un observateur.
- Seul un fichier qui passe le contrôle de `base/calculs/fec.js` s'enregistre et se télécharge ; chaque production s'inscrit au journal d'audit de la société, catégorie « exports ».

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'fec_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'fec_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from fec_societe t join exercices_comptables r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from fec_societe t join users u on u.id = t.produit_par where u.societe_id <> t.societe_id;
```
