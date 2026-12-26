---
paths:
  - "database/migrations/*_create_postes_reconnus_table.php"
  - "app/Domain/Tenancy/Models/PosteReconnu.php"
  - "tests/Feature/**/PosteReconnu*"
  - "tests/Unit/**/PosteReconnu*"
---

# Postes reconnus · etablissement · tables

Fiche de la table de la partie `etablissement/postes-reconnus`. Les conventions de la base sont celles de `commun/tables-de-la-base.md`, citées, jamais réécrites.

## Tables de la partie

### postes_reconnus

- Niveau : Établissement. Partie propriétaire : etablissement/postes-reconnus. Reprise : `database/migrations/2026_10_02_200007_create_postes_reconnus_table.php` et `cahier/2/postes_reconnus.md:1`, à changer. Rang de création : après `etablissements`, `users` et `affectations` (L04), avant `sessions` change (L07).
- Modèle : `PosteReconnu`, `BelongsToEtablissement`, `$fillable` : `nom` seul ; toute autre colonne s'écrit par l'action seule.

| Colonne | Type | Nul | Défaut | Contrôle | Sens | Règle | Saisie |
|---|---|---|---|---|---|---|---|
| `id` | bigint identité | non | — | — | clé primaire | `cahier/2/postes_reconnus.md:19` | action seule |
| `uuid` | uuid | non | `uuidv7()` | — | uuid public que porte le témoin | `cahier/2/postes_reconnus.md:20` | action seule |
| `etablissement_id` | bigint | non | — | — | établissement du poste | `cahier/2/postes_reconnus.md:21` | action seule |
| `societe_id` | bigint | non | — | — | société de l'établissement | `cahier/2/postes_reconnus.md:22` | action seule |
| `nom` | varchar(100) | non | — | `char_length(btrim(nom)) between 1 and 100` | nom donné au poste | `cahier/2/postes_reconnus.md:23` | formulaire |
| `jeton_hache` | char(64) | non | — | `jeton_hache ~ '^[0-9a-f]{64}$'` | empreinte du secret du témoin, sans unicité | `cahier/2/postes_reconnus.md:24` | action seule |
| `reconnu_par` | bigint | non | — | — | compte qui a reconnu le poste | `cahier/2/postes_reconnus.md:25` | action seule |
| `reconnu_par_nom` | varchar(255) | non | — | — | nom du compte, copié | `cahier/2/postes_reconnus.md:26` | action seule |
| `derniere_connexion_le` | timestamptz(6) | non | `now()` | — | dernière connexion réussie depuis le poste | section 2, « Postes reconnus » | action seule |
| `retire_par` | bigint | oui | — | vide avec `retire_par_nom` | compte qui a retiré, vide pour un retrait d'office | `cahier/2/postes_reconnus.md:27` | action seule |
| `retire_par_nom` | varchar(255) | oui | — | — | nom du compte, copié | `cahier/2/postes_reconnus.md:28` | action seule |
| `retire_le` | timestamptz(6) | oui | — | rempli dès que `retire_par` l'est | instant du retrait | `cahier/2/postes_reconnus.md:29` | action seule |
| `created_at` | timestamptz(6) | non | `now()` | — | création | `tables-de-la-base.md:78` | action seule |
| `updated_at` | timestamptz(6) | non | `now()` | — | dernier changement | `tables-de-la-base.md:78` | action seule |

- Unicités : `postes_reconnus_uuid_unique (uuid)` ; `postes_reconnus_portee_unique (etablissement_id, id)`.
- Clés étrangères, toutes en `ON DELETE RESTRICT` : (societe_id, etablissement_id) → etablissements (societe_id, id) ; (societe_id, reconnu_par) → users (societe_id, id) ; (societe_id, retire_par) → users (societe_id, id).
- Contraintes de contrôle : `postes_reconnus_nom_rempli`, `postes_reconnus_empreinte_hexa`, `postes_reconnus_retrait_complet` (`retire_par` rempli seulement avec `retire_le`), chacune refusant la ligne qui ne la suit pas.
- Index : `postes_reconnus_etablissement_idx (etablissement_id, retire_le, derniere_connexion_le DESC)`, liste de N26.20 et retrait d'office de la nuit ; son EXPLAIN est dans `postes-reconnus.donnees-2.md`.
- Sécurité au niveau des lignes : `USING (etablissement_id = piliqi_etablissement_actif())`, même `WITH CHECK` ; aucune lecture hors portée.
- Droits du rôle de PILIQI : `SELECT`, `INSERT`, `UPDATE (retire_par, retire_par_nom, retire_le, derniere_connexion_le, updated_at)` ; ni `DELETE` hors de l'effacement d'un poste retiré depuis un an.
- Ce qui se fige : une ligne retirée ne change plus.
- Conservation : la ligne d'un poste retiré s'efface un an après son retrait (section 2, « Postes reconnus »), le journal d'audit gardant les gestes.
- `app:verifier-isolation` : les requêtes de `cahier/2/postes_reconnus.md:48` à reprendre, chacune rendant zéro ligne.
