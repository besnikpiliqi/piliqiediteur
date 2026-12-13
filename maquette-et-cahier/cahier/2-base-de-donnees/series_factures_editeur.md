# `series_factures_editeur`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 24 : la série des factures et avoirs de PILIQI d'une société, son code de seize caractères tiré au hasard, sans unicité dans tout le logiciel, et son dernier numéro ; jamais une suite commune qui laisserait compter les sociétés ; ne se crée qu'avec l'accord de l'éditeur sur Q24.1, Q24.4 et Q24.5, ouvertes (D1, M24.5, M24.42 ; l'étude la disait globale : elle porte la société et ne se lit que par elle)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : SerieFacturesEditeur · BelongsToSociete
- État : nouvelle
- Source : `abonnements.md`, « Factures de PILIQI » (numéro) ; `cahier/4`, R400 ; étude de la partie 24 (D1, M24.5, M24.42)
- Rôle : Le verrou de numérotation des factures et avoirs que l'éditeur adresse à une société : une série par société, un numéro continu dans la série.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société de la série |
| `code` | char(16) | non | — | code de la série, tiré au hasard à la première facture (lettres majuscules sans I ni O, chiffres sans 0 ni 1 : 80 bits) ; jamais tapé ni montré à une autre société |
| `dernier_numero` | integer | non | 0 | dernier numéro attribué dans la série |
| `created_at` | timestamptz | non | — | instant de l'inscription |
| `updated_at` | timestamptz | oui | — | instant de la dernière modification |

- Unicités : 
  - (societe_id, id)
  - series_factures_editeur_une_par_societe : (societe_id)
- Clés étrangères : 
  - societe_id → societes (id)
- Contraintes : 
  - `series_factures_editeur_code_lisible` : `code ~ '^[2-9A-HJ-NP-Z]{16}$'`
  - `series_factures_editeur_numero_positif` : `dernier_numero >= 0`
- Déclencheurs : 
  - `series_factures_editeur_sans_suppression_delete`
  - `series_factures_editeur_sans_suppression_truncate`
  - `series_factures_editeur_numero_croissant`
- Ce que font ses déclencheurs : 
  - `series_factures_editeur_sans_suppression_delete` et `series_factures_editeur_sans_suppression_truncate` : refusent toute suppression et tout `TRUNCATE`, même après « Effacer maintenant » : la série reste celle de la société.
  - `series_factures_editeur_numero_croissant` : refuse toute modification de `societe_id`, de `code` et de `created_at`, et tout `dernier_numero` qui n'est pas l'ancien plus un.
- Le code n'a aucune unicité dans tout le logiciel, que la liste fermée du protocole de rigueur (point 2) ne permet pas : ses seize caractères tirés au hasard (80 bits) rendent un doublon entre deux séries sans vraisemblance, et la vérification de la nuit le contrôle sans que rien ne se montre à une société ; aucun écran, aucun message ni aucune recherche ne lit le code ailleurs que sur les pièces de sa société, et aucune pièce ne se cherche par lui hors de sa société.
- La facture verrouille sa série (`select … for update`) dans la transaction qui l'émet, puis prend `dernier_numero + 1` (`factures_editeur`, `factures_editeur_numero_continu`).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'series_factures_editeur' where not exists (select 1 from pg_constraint c where c.conrelid = 'series_factures_editeur'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Code de série tiré deux fois (vérification de l'éditeur, jamais montrée à une société)
select t.code from series_factures_editeur t group by t.code having count(*) > 1;
-- Dernier numéro en retard sur une pièce de la série
select t.id from series_factures_editeur t where t.dernier_numero < coalesce((select max(f.numero_dans_la_serie) from factures_editeur f where f.societe_id = t.societe_id), 0);
```
