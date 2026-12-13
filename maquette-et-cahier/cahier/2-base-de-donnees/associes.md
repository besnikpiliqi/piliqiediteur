# `associes`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M20-01 ; EF-M20-04 ; étude de la partie 18 : passe dans la société cliente (ou au cabinet pour un dossier non lié), uuid, pourcentage du capital, domicile en France, travailleur indépendant, auteur par clé composée (Q18.3, option recommandée ; D3, D4 ; C18.6)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : Associe · BelongsToSociete
- État : nouvelle
- Source : EF-M20-01 ; EF-M20-04 ; étude de la partie 18 (Q18.3, D3, D4, C18.6) ; `missions-du-cabinet.md`, « Approbation des comptes et décisions des associés », « Dividendes »
- Rôle : Un associé de la société : nom, titres et pourcentage du capital ; tenu par le propriétaire, l'expert-comptable déclaré sous le partage « juridique » et, sous ce partage, le juriste ou le signataire du cabinet lié ; il sert au prorata d'une distribution et aux rappels de la 2777 et de l'IFU.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — |  |
| `societe_id` | bigint | non | — | société qui tient la ligne : la société cliente, ou la société du cabinet pour un dossier non lié |
| `dossier_id` | bigint | oui | — | dossier non lié du cabinet, quand la ligne est au cabinet ; vide pour une ligne de la société cliente |
| `nature` | varchar(20) | non | — | personne_physique ou personne_morale |
| `nom` | varchar(150) | non | — |  |
| `prenoms` | varchar(150) | oui | — |  |
| `siren` | char(9) | oui | — |  |
| `adresse` | varchar(255) | oui | — |  |
| `domicilie_en_france` | boolean | non | — | personne physique domiciliée en France : rappels de la 2777 et de l'IFU |
| `travailleur_independant` | boolean | non | false | dirigeant travailleur indépendant : avertissement d'une distribution (code de la sécurité sociale, L. 136-3, II, 2°) |
| `nombre_titres` | integer | non | — |  |
| `pourcentage_capital` | integer | non | — | millionièmes (250000 = 25 %) |
| `entree_le` | date | non | — |  |
| `sortie_le` | date | oui | — |  |
| `cabinet_id` | bigint | oui | — | société du cabinet lié, quand un de ses membres écrit par le lien |
| `lien_id` | bigint | oui | — | lien entre le cabinet et la société cliente, quand un membre du cabinet écrit |
| `saisi_par` | bigint | oui | — | compte de la société qui tient la ligne : propriétaire ou expert-comptable déclaré de la société cliente, ou membre du cabinet pour un dossier non lié |
| `membre_id` | bigint | oui | — | membre du cabinet lié qui écrit par le lien actif |
| `auteur_nom` | varchar(255) | non | — | nom de l'auteur, figé |
| `auteur_qualite` | varchar(20) | non | — | proprietaire, expert_comptable, juriste ou signataire |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (cabinet_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (societe_id, saisi_par) → users (societe_id, id)
  - (cabinet_id, membre_id) → users (societe_id, id)
  - cabinet_id → societes (id)
- Contraintes : 
  - `associes_nature_connue` : `nature IN ('personne_physique', 'personne_morale')`
  - `associes_personne_physique` : `nature = 'personne_physique' OR (NOT domicilie_en_france AND NOT travailleur_independant)`
  - `associes_titres_positifs` : `nombre_titres > 0 AND pourcentage_capital BETWEEN 0 AND 1000000`
  - `associes_sortie_apres_entree` : `sortie_le IS NULL OR sortie_le >= entree_le`
  - `associes_un_auteur` : `(saisi_par IS NULL OR membre_id IS NULL) AND (membre_id IS NULL) = (lien_id IS NULL) AND (lien_id IS NULL) = (cabinet_id IS NULL) AND (dossier_id IS NULL OR lien_id IS NULL)`
  - `associes_qualite_connue` : `(saisi_par IS NOT NULL OR membre_id IS NOT NULL) AND auteur_qualite IN ('proprietaire', 'expert_comptable', 'juriste', 'signataire') AND (dossier_id IS NOT NULL OR (membre_id IS NOT NULL) = (auteur_qualite IN ('juriste', 'signataire')))`
- Déclencheurs : 
  - `associes_sans_suppression_delete`
  - `associes_sans_suppression_truncate`
  - `associes_d_un_lien_actif`
- Ce que font ses déclencheurs :
  - `associes_d_un_lien_actif` : refuse une ligne écrite ou changée par un membre du cabinet quand son lien n'est pas actif, ou quand le partage « juridique » n'est pas accordé ; refuse aussi une ligne d'un établissement que le lien n'ouvre pas.
- Chaque changement s'inscrit au journal d'audit de la société qui tient la ligne, avec son auteur ; un associé sorti reste lisible.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'associes' where not exists (select 1 from pg_constraint c where c.conrelid = 'associes'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from associes t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Société visée
select t.id from associes t join societes r on r.id = t.societe_id where t.dossier_id is not null and r.type_activite <> 'cabinet';
-- Référence entre lignes
select t.id from associes t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from associes t join liens_cabinet r on r.id = t.lien_id where r.cabinet_id <> t.cabinet_id;
-- Compte cité
select t.id from associes t join users r on r.id = t.saisi_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from associes t join users r on r.id = t.membre_id where r.societe_id <> t.cabinet_id;
-- Société visée
select t.id from associes t join societes r on r.id = t.cabinet_id where r.type_activite <> 'cabinet';
```
