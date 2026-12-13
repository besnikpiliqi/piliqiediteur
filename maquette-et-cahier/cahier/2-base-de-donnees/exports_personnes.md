# `exports_personnes`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 21 : l'export d'une personne, en CSV et en PDF dans un ZIP, et l'export des pièces de paie d'un salarié nommé par le cabinet lié ou l'expert-comptable déclaré ; le fichier s'efface au septième jour, la ligne restant (D2, C21.3, IL21.2, IL21.3, M21.44)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : ExportPersonne · BelongsToSociete
- État : nouvelle
- Source : `donnees-personnelles.md`, « Ce que fait chaque droit », « Lectures permises hors portée » ; `caisse-et-clotures.md`, « Seules s'effacent » ; `cahier/4`, R341 ; étude de la partie 21 (D2, C21.3, IL21.2, IL21.3, M21.44)
- Rôle : Un export préparé en tâche de fond pour répondre à une personne : ses fiches, ses documents et leurs PDF, ses lignes du livre de police et ses pièces de paie pour qui les lit, dans les établissements choisis ; ou les pièces de paie d'un salarié nommé, préparées par le comptable de la société sous le partage « paie ».

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne l'export dans l'écran, l'adresse du téléchargement et l'e-mail, jamais un chemin devinable |
| `societe_id` | bigint | non | — | société des données exportées |
| `nature` | varchar(20) | non | — | personne (export d'une personne, depuis sa demande) ou paie_salarie (pièces de paie d'un salarié nommé) |
| `demande_id` | bigint | oui | — | demande que l'export sert ; obligatoire pour un export d'une personne |
| `selection` | jsonb | non | — | références json : `etablissements[]` → `etablissements`, `clients[]` → `clients` ; établissements et fiches choisis, et, pour la paie, le nom du salarié tel qu'il figure sur ses pièces |
| `etat` | varchar(20) | non | en_preparation | en_preparation, pret, echec, efface |
| `chemin` | varchar(255) | oui | — | clé tirée au hasard du ZIP dans l'espace de la société ; vidée à l'effacement, le fichier effacé |
| `empreinte` | char(64) | oui | — | empreinte SHA-256 du ZIP |
| `taille` | bigint | oui | — | taille du ZIP en octets |
| `motif_echec` | varchar(255) | oui | — | motif d'un échec, sans donnée d'une personne |
| `preparee_par` | bigint | oui | — | compte de la société qui l'a préparé (propriétaire, administrateur de tous les établissements, responsable, expert-comptable déclaré pour la paie) |
| `cabinet_id` | bigint | oui | — | cabinet lié dont un membre l'a préparé, pour la paie |
| `lien_id` | bigint | oui | — | lien du cabinet ou déclaration de l'expert-comptable sous lesquels la paie est lue |
| `preparee_par_cabinet` | bigint | oui | — | membre du cabinet qui l'a préparé : le gestionnaire de paie ou le signataire du dossier |
| `preparee_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `prepare_le` | timestamptz | oui | — | instant où le ZIP est prêt |
| `efface_le` | timestamptz | oui | — | instant de l'effacement du fichier, au septième jour ou plus tôt quand un retrait des droits de qui l'a préparé le rend caduc |
| `created_at` | timestamptz | oui | — | demande de l'export |
| `updated_at` | timestamptz | oui | — | dernière écriture |

- Unicités : 
  - (uuid)
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, demande_id) → demandes_personnes (societe_id, id)
  - (societe_id, preparee_par) → users (societe_id, id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (cabinet_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (cabinet_id, preparee_par_cabinet) → users (societe_id, id)
- Contraintes : 
  - `exports_personnes_nature_connue` : `nature IN ('personne', 'paie_salarie')`
  - `exports_personnes_etat_connu` : `etat IN ('en_preparation', 'pret', 'echec', 'efface')`
  - `exports_personnes_demande_d_une_personne` : `nature <> 'personne' OR demande_id IS NOT NULL`
  - `exports_personnes_un_seul_auteur` : `num_nonnulls(preparee_par, preparee_par_cabinet) = 1 AND (preparee_par_cabinet IS NULL) = (cabinet_id IS NULL) AND (cabinet_id IS NULL OR (lien_id IS NOT NULL AND nature = 'paie_salarie'))`
  - `exports_personnes_fichier_pret` : `(etat = 'pret') = (chemin IS NOT NULL) AND (chemin IS NULL) = (empreinte IS NULL) AND (chemin IS NULL) = (taille IS NULL) AND (etat = 'efface') = (efface_le IS NOT NULL) AND (etat = 'echec') = (motif_echec IS NOT NULL) AND (etat <> 'pret' OR prepare_le IS NOT NULL) AND (etat NOT IN ('en_preparation', 'echec') OR prepare_le IS NULL)`
  - `exports_personnes_empreinte_lisible` : `empreinte IS NULL OR empreinte ~ '^[0-9a-f]{64}$'`
  - `exports_personnes_taille_au_moins_0` : `taille IS NULL OR taille >= 0`
  - `exports_personnes_selection_objet` : `jsonb_typeof(selection) = 'object'`
- Déclencheurs : 
  - `exports_personnes_jamais_supprimes`
  - `exports_personnes_partage_paie_du_lien`
- Ce que font ses déclencheurs : 
  - `exports_personnes_jamais_supprimes` : refuse toute suppression d'une ligne et tout `TRUNCATE` ; l'effacement vide le chemin, l'empreinte et la taille, posé une seule fois, la ligne restant avec son auteur et ses dates.
  - `exports_personnes_partage_paie_du_lien` : refuse un export de nature `paie_salarie` préparé par un membre d'un cabinet hors d'un lien actif qui a le partage « paie », ou par un compte qui n'est ni le gestionnaire de paie ni le signataire du dossier de ce client, ou par l'expert-comptable déclaré sans ce partage ; refuse un établissement de la sélection que le lien ou la déclaration n'ouvre pas, ou qui n'est pas employeur.
- Index : partiel (prepare_le) sur les exports prêts, pour l'effacement au septième jour ; (societe_id, demande_id), pour la fiche d'une demande ; l'export se lit sur son uuid, dans la société (`developpement.md`, « Vitesse », « Données personnelles »).
- La tâche qui prépare l'export est filtrée par la société et par les uuid des fiches choisies, établissement par établissement ; elle ne lit le livre de police et la paie que pour qui les lit, et inscrit chaque ligne du livre au journal des consultations de son livre ; le ZIP passe le contrôle antivirus avant d'être prêt.
- Le téléchargement relit les droits de qui l'a préparé à chaque clic : un compte qui ne les a plus reçoit la réponse d'un export absent ; il s'inscrit au journal d'audit de la société, sans jeton (`paiements-et-avoirs.md`, « Demandes répétées »).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'exports_personnes' where not exists (select 1 from pg_constraint c where c.conrelid = 'exports_personnes'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from exports_personnes t join demandes_personnes r on r.id = t.demande_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from exports_personnes t join users r on r.id = t.preparee_par where r.societe_id <> t.societe_id;
-- Compte cité : un membre du cabinet du lien
select t.id from exports_personnes t join users r on r.id = t.preparee_par_cabinet where r.societe_id <> t.cabinet_id;
-- Lien et pont
select t.id from exports_personnes t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id or (t.cabinet_id is not null and r.cabinet_id <> t.cabinet_id);
-- Références json : établissements de la même société
select t.id from exports_personnes t cross join lateral jsonb_array_elements_text(coalesce(t.selection -> 'etablissements', '[]'::jsonb)) v(e) where not exists (select 1 from etablissements r where r.id = v.e::bigint and r.societe_id = t.societe_id);
-- Références json : fiches d'un établissement de la même société
select t.id from exports_personnes t cross join lateral jsonb_array_elements_text(coalesce(t.selection -> 'clients', '[]'::jsonb)) v(c) where not exists (select 1 from clients r join etablissements e on e.id = r.etablissement_id where r.id = v.c::bigint and e.societe_id = t.societe_id);
```
