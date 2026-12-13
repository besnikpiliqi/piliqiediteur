# `fils_declaration`

- Partie : [14 · Échanges entre le cabinet et le client lié (M18)](partie-14-echanges-cabinet-client.md)
- Niveau : Lien (société cliente)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 15 : les fils de messages de l'expert-comptable déclaré, données de la société, copiés dans le dossier du cabinet au rattachement (Q15.1, option recommandée ; M15.39)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Lien (société cliente) · portée `SOCIETE`
- Modèle et scope : FilDeclaration · BelongsToSociete (société cliente)
- État : nouvelle
- Source : étude de la partie 15 (Q15.1, option recommandée ; M15.39)
- Rôle : Un fil de messages entre la société et son expert-comptable déclaré, un par sujet.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique ; désigne le fil dans les écrans |
| `societe_id` | bigint | non | — | société cliente |
| `lien_id` | bigint | non | — | déclaration de l'expert-comptable |
| `sujet` | varchar(200) | non | — |  |
| `nature` | varchar(10) | non | general | general ou paie ; « Paie » ne se retire jamais (D2 de l'étude de la partie 15) |
| `ouvert_par` | bigint | non | — | compte de l'expert-comptable déclaré ou de la société |
| `ouvert_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `dernier_message_le` | timestamptz | non | — | instant du dernier message, pour trier et compter les fils non lus |
| `clos_le` | timestamptz | oui | — |  |
| `clos_par` | bigint | oui | — | compte de l'expert-comptable déclaré |
| `clos_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `copie_le` | timestamptz | oui | — | instant de la copie dans le dossier du cabinet, au rattachement de la déclaration ; une seule fois |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, ouvert_par) → users (societe_id, id)
  - (societe_id, clos_par) → users (societe_id, id)
- Contraintes : 
  - `fils_declaration_nature_connue` : `nature IN ('general', 'paie')`
  - `fils_declaration_clos_entier` : `(clos_le IS NULL) = (clos_par IS NULL) AND (clos_le IS NULL) = (clos_par_nom IS NULL)`
- Déclencheurs : 
  - `fils_declaration_paie_jamais_retiree`
  - `fils_declaration_d_une_declaration`
- fils_declaration_paie_jamais_retiree : refuse le passage de nature de paie à general.
- fils_declaration_d_une_declaration : refuse un fil dont le lien n'est pas une déclaration (`liens_cabinet` à l'état `declare`) au moment de son inscription, et un second `copie_le`.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'fils_declaration' where not exists (select 1 from pg_constraint c where c.conrelid = 'fils_declaration'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from fils_declaration t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from fils_declaration t join users r on r.id = t.ouvert_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from fils_declaration t join users r on r.id = t.clos_par where r.societe_id <> t.societe_id;
```
