# `fils_messages`

- Partie : [14 · Échanges entre le cabinet et le client lié (M18)](partie-14-echanges-cabinet-client.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M18-10 ; S163 ; étude de la partie 15 : uuid, lien, nature « Paie », auteur par clé composée, dernier message (M15.31, M15.32, M15.34, D2)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : FilMessages · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M18-10 ; S163 ; étude de la partie 15 (M15.31, M15.32, M15.34, D2)
- Rôle : Un fil de messages du dossier, un par sujet.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique ; désigne le fil dans les écrans |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `client_societe_id` | bigint | non | — | pont vers la société cliente |
| `lien_id` | bigint | non | — | lien du dossier à l'ouverture du fil |
| `sujet` | varchar(200) | non | — |  |
| `nature` | varchar(10) | non | general | general ou paie ; « Paie » ne se retire jamais (D2 de l'étude de la partie 15) |
| `ouvert_par_type` | varchar(10) | non | — | cabinet, client ou piliqi (message d'un réglage fiscal) |
| `ouvert_par` | bigint | oui | — | compte du cabinet |
| `ouvert_par_client` | bigint | oui | — | compte de la société cliente |
| `ouvert_par_nom` | varchar(255) | oui | — | nom du compte, figé ; vide pour PILIQI |
| `dernier_message_le` | timestamptz | non | — | instant du dernier message, pour trier et compter les fils non lus |
| `clos_le` | timestamptz | oui | — |  |
| `clos_par` | bigint | oui | — | compte du cabinet |
| `clos_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (client_societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (societe_id, ouvert_par) → users (societe_id, id)
  - (client_societe_id, ouvert_par_client) → users (societe_id, id)
  - (societe_id, clos_par) → users (societe_id, id)
- Contraintes : 
  - `fils_messages_nature_connue` : `nature IN ('general', 'paie')`
  - `fils_messages_un_auteur_de_son_cote` : `ouvert_par_type IN ('cabinet', 'client', 'piliqi') AND (ouvert_par_type = 'cabinet') = (ouvert_par IS NOT NULL) AND (ouvert_par_type = 'client') = (ouvert_par_client IS NOT NULL) AND (ouvert_par_type = 'piliqi') = (ouvert_par_nom IS NULL)`
  - `fils_messages_clos_entier` : `(clos_le IS NULL) = (clos_par IS NULL) AND (clos_le IS NULL) = (clos_par_nom IS NULL)`
- Déclencheurs : 
  - `fils_messages_paie_jamais_retiree`
- fils_messages_paie_jamais_retiree : refuse le passage de nature de paie à general.
- Un compte du cabinet ou de la société cliente du lien ouvre le fil, visé par sa clé composée, la base exigeant exactement un auteur, ou PILIQI pour le message d'un réglage fiscal (étude de la partie 15, C15.5, M15.32) ; la clé simple `ouvert_par` et sa garde `fils_messages_ouvert_par_le_cabinet_ou_le_client_lie` disparaissent.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'fils_messages' where not exists (select 1 from pg_constraint c where c.conrelid = 'fils_messages'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from fils_messages t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from fils_messages t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.client_societe_id;
-- Référence entre lignes
select t.id from fils_messages t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.societe_id;
-- Compte cité
select t.id from fils_messages t join users r on r.id = t.ouvert_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from fils_messages t join users r on r.id = t.ouvert_par_client where r.societe_id is distinct from t.client_societe_id;
-- Compte cité
select t.id from fils_messages t join users r on r.id = t.clos_par where r.societe_id <> t.societe_id;
```
