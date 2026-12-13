# `comptes_bancaires_societe`

- Partie : [11 · Banque de la société](partie-11-banque-de-la-societe.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Section 4.2 du cahier ; EF-M05-11 ; étude de la partie 16 : `connexion_id` jamais rempli (C16.6)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : CompteBancaireSociete · BelongsToSociete
- État : nouvelle
- Source : Section 4.2 du cahier ; EF-M05-11
- Rôle : Un compte bancaire de la société.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société de la ligne |
| `connexion_id` | bigint | oui | — | jamais rempli : la banque de la société entre par l'import de ses relevés (`comptabilite.md`, « Banque ») ; une connexion attend le choix de l'éditeur (S116) |
| `iban_chiffre` | text | non | — | IBAN chiffré par la clé de l'application |
| `iban_fin` | char(4) | non | — | quatre derniers caractères, affichés |
| `bic` | varchar(11) | oui | — |  |
| `libelle` | varchar(150) | non | — |  |
| `ferme_le` | date | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, connexion_id) → connexions_bancaires (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'comptes_bancaires_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'comptes_bancaires_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from comptes_bancaires_societe t join connexions_bancaires r on r.id = t.connexion_id where r.societe_id <> t.societe_id;
```
