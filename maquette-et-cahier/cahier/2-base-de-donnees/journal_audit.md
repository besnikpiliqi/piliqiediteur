# `journal_audit`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Société
- Nom dans le code existant : `journal_audit`
- Migration existante : `database/migrations/2026_10_02_100008_create_journal_audit_table.php`
- État : à changer
- Ce qui change : l'unicité (societe_id, id), que vise traces_audit (RG-BD-02) ; étude de la partie 1 (Q1.2 a, M1.14) : entrées « Connexion » dans une catégorie à part, effacées après un an ; index (societe_id, created_at)
- Voir aussi : [Revue des tables qui ouvraient les établissements au cabinet et à l'expert-comptable](partie-03-cabinet-et-dossiers.md)

## Description

- Ancien nom : `journal_audit`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : EntreeAudit · BelongsToSociete
- État : à changer : l'unicité (societe_id, id), que vise traces_audit (RG-BD-02) ; étude de la partie 1 (Q1.2 a, M1.14) : entrées « Connexion » dans une catégorie à part, effacées après un an ; index (societe_id, created_at)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique |
| `societe_id` | bigint | non | — |  |
| `etablissement_id` | bigint | oui | — |  |
| `categorie` | varchar(30) | non | — |  |
| `sequence` | bigint | non | — |  |
| `origine` | varchar(20) | non | — |  |
| `auteur_id` | bigint | oui | — |  |
| `auteur_libelle` | varchar(255) | oui | — |  |
| `action` | varchar(60) | non | — |  |
| `cible_type` | varchar(60) | oui | — | nom de NomsPolymorphes |
| `cible_id` | bigint | oui | — |  |
| `anciennes_valeurs` | json | oui | — | références json : `etablissement` → `etablissements`, `portee[]` → `etablissements` ; ne cite une ligne que par son uuid, sous une de ces clés (`portee` : « tous » ou la liste des établissements d'un administrateur) |
| `nouvelles_valeurs` | json | oui | — | références json : `etablissement` → `etablissements`, `portee[]` → `etablissements` ; ne cite une ligne que par son uuid, sous une de ces clés (`portee` : « tous » ou la liste des établissements d'un administrateur) |
| `justification` | text | oui | — |  |
| `operateur` | json | oui | — |  |
| `cle_id` | varchar(40) | non | — |  |
| `empreinte` | char(64) | non | — |  |
| `expire_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | non | — |  |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - journal_audit_sequence_etablissement : (etablissement_id, categorie, sequence) où etablissement_id IS NOT NULL
  - journal_audit_sequence_societe : (societe_id, categorie, sequence) où etablissement_id IS NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - auteur_id → users (id) ; clé simple : un compte du cabinet lié écrit au journal du client ; gardée par `journal_audit_auteur_de_la_societe_ou_de_son_cabinet`
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `journal_audit_effacement_apres_expiration_delete`
  - `journal_audit_effacement_apres_expiration_truncate`
  - `journal_audit_effacement_apres_expiration_update`
  - `journal_audit_auteur_de_la_societe_ou_de_son_cabinet`
- Ce que font ses déclencheurs :
  - `journal_audit_effacement_apres_expiration_delete` : laisse effacer une entrée dont expire_le est passée et, sans expire_le, une entrée de la catégorie verification dont la société, révoquée ou résiliée (statut revoquee ou resiliee), a passé sa date verification_conservee_jusqu_au ; refuse toute autre suppression.
  - `journal_audit_auteur_de_la_societe_ou_de_son_cabinet` : à l'insertion, refuse un auteur (auteur_id) qui n'est ni un compte de la société de l'entrée ni un compte d'un cabinet que liens_cabinet lie à cette société ; un auteur vide (l'éditeur, un traitement) passe, un compte absent est refusé par la clé auteur_id. Une entrée ne se modifie jamais (journal_audit_effacement_apres_expiration_update).
- auteur_id peut être un compte du cabinet lié ou de l'expert-comptable déclaré : un export CSV de « Ventes et achats » s'écrit au journal du client (cahier, partie 4). C'est pourquoi sa clé vers users reste simple : une clé composée (societe_id, auteur_id) refuserait le compte du cabinet, d'une autre société. Le déclencheur journal_audit_auteur_de_la_societe_ou_de_son_cabinet refuse à l'écriture tout autre compte, et « Comptes cités » le vérifie chaque nuit.
- S111 ajoute des catégories, pas de colonne : écritures comptables, livre de police, consultations des données des salariés et des foyers fiscaux, valeur avant et après d'un paramètre.
- Étude de la partie 1 (Q1.2 a) : chaque connexion d'un compte, réussie ou non, s'inscrit au journal de sa société, établissement vide, action « Connexion », dans une catégorie à part (connexions), avec `expire_le` posé un an après `created_at` ; son adresse IP et son navigateur vont dans traces_audit, qui expirent de même. Sa chaîne n'a que des entrées d'un an : la tâche des effacements la coupe par le début, la vérification reprenant à la première entrée gardée (tetes_journal_audit, reprise_sequence et reprise_empreinte), sans trou au milieu d'une autre chaîne. La page de connexion, hors panneau, n'écrit que dans la société du compte ; un identifiant inconnu n'écrit rien. Les autres catégories gardent leur durée (`caisse-et-clotures.md`, « Seules s'effacent »).
- Index : (societe_id, created_at), pour « Journal d'audit » (102), les entrées de la période choisie, et pour le journal d'audit du cabinet sur une période bornée ; partiel (societe_id, expire_le) où expire_le IS NOT NULL, pour les effacements (étude de la partie 1, M1.14 ; `developpement.md`, « Vitesse »).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'journal_audit' where not exists (select 1 from pg_constraint c where c.conrelid = 'journal_audit'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from journal_audit t join users u on u.id = t.auteur_id where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.societe_id = t.societe_id and l.cabinet_id = u.societe_id);
-- Établissement dans la société de la ligne
select t.id from journal_audit t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
