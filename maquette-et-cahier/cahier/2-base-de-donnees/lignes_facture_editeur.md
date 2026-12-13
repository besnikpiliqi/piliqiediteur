# `lignes_facture_editeur`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 24 : une ligne par établissement compté, ou la ligne « Espace du cabinet », avec ses jours comptés, son prix, son territoire, son taux ou sa mention ; ne se crée qu'avec l'accord de l'éditeur sur Q24.1, Q24.4 et Q24.5, ouvertes (D1, D2, Q24.9 a, Q24.11 a, M24.42 ; C24.2 : le territoire de chaque établissement au lieu du seul siège)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : LigneFactureEditeur · BelongsToSociete
- État : nouvelle
- Source : `abonnements.md`, « Abonnement » (jour compté), « Factures de PILIQI » (lignes, TVA) ; `cahier/4`, R400 et R401 ; étude de la partie 24 (D1, D2, Q24.9 a, Q24.11 a, M24.42)
- Rôle : Les lignes d'une facture ou d'un avoir de PILIQI, calculées une seule fois, ligne par ligne.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société de la facture |
| `facture_editeur_id` | bigint | non | — | la facture ou l'avoir |
| `position` | smallint | non | — | rang de la ligne dans la pièce |
| `objet` | varchar(20) | non | — | etablissement ou espace_cabinet |
| `etablissement_id` | bigint | oui | — | établissement compté ; nul pour la ligne « Espace du cabinet » |
| `etablissement_nom` | varchar(150) | oui | — | nom de l'établissement, figé |
| `etablissement_code` | varchar(10) | oui | — | code de l'établissement, figé |
| `formule_id` | bigint | non | — | version de la formule appliquée à ces jours |
| `du` | date | non | — | premier jour de la ligne, au calendrier du territoire |
| `au` | date | non | — | dernier jour de la ligne |
| `jours_comptes` | smallint | non | — | jours comptés de la ligne |
| `jours_du_mois` | smallint | non | — | jours du mois facturé |
| `prix_mensuel_ht` | bigint | non | — | centimes : prix de la version, figé |
| `montant_ht` | bigint | non | — | centimes : prix × jours comptés ÷ jours du mois, arrondi une fois ; négatif sur un avoir |
| `territoire` | varchar(30) | non | — | territoire de l'établissement à la fin du mois facturé ; celui du siège pour « Espace du cabinet » |
| `taux_tva` | smallint | non | — | centièmes de point (2000, 850 ou 0), lu dans `taux_tva_territoires` à la fin du mois facturé |
| `montant_tva` | bigint | non | — | centimes : TVA de la ligne, arrondie une fois |
| `mention_tva` | varchar(300) | oui | — | mention d'une ligne sans TVA, dans la loi en vigueur à l'émission |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (facture_editeur_id, position)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, facture_editeur_id) → factures_editeur (societe_id, id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - formule_id → formules_abonnement (id)
- Contraintes : 
  - `lignes_facture_editeur_objet_connu` : `objet IN ('etablissement', 'espace_cabinet') AND (objet = 'etablissement') = (etablissement_id IS NOT NULL AND etablissement_nom IS NOT NULL AND etablissement_code IS NOT NULL)`
  - `lignes_facture_editeur_jours` : `du <= au AND jours_du_mois BETWEEN 28 AND 31 AND jours_comptes BETWEEN 1 AND jours_du_mois AND jours_comptes <= au - du + 1`
  - `lignes_facture_editeur_taux_et_mention` : `taux_tva >= 0 AND (taux_tva = 0) = (mention_tva IS NOT NULL)`
  - `lignes_facture_editeur_prix_positif` : `prix_mensuel_ht > 0`
- Déclencheurs : 
  - `lignes_facture_editeur_effacement_avec_sa_piece_delete`
  - `lignes_facture_editeur_effacement_avec_sa_piece_truncate`
  - `lignes_facture_editeur_figees`
  - `lignes_facture_editeur_dans_sa_transaction`
- Ce que font ses déclencheurs : 
  - `lignes_facture_editeur_effacement_avec_sa_piece_delete` : laisse effacer une ligne seulement avec sa pièce, quand la `conservee_jusqu_au` de sa pièce est passée ; refuse toute autre suppression.
  - `lignes_facture_editeur_effacement_avec_sa_piece_truncate` : refuse tout `TRUNCATE`.
  - `lignes_facture_editeur_figees` : refuse toute modification.
  - `lignes_facture_editeur_dans_sa_transaction` : refuse une ligne ajoutée hors de la transaction qui émet sa pièce, une ligne « Espace du cabinet » d'une société qui n'est pas un cabinet, et une ligne d'avoir dont l'établissement n'est pas sur la facture corrigée.
- Index : (societe_id, facture_editeur_id) pour le PDF et le détail d'une pièce ; aucun écran ne lit les lignes d'une autre pièce.
- La ligne ne se montre qu'à qui voit toute la société : aucun écran d'un établissement ne la lit (`abonnements.md`, « Qui voit quoi »).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'lignes_facture_editeur' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_facture_editeur'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Facture dans la société de la ligne
select t.id from lignes_facture_editeur t join factures_editeur r on r.id = t.facture_editeur_id where r.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.id from lignes_facture_editeur t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Établissement compté hors de toute période d'activité de la ligne
select t.id from lignes_facture_editeur t join factures_editeur f on f.id = t.facture_editeur_id where f.nature = 'facture' and t.etablissement_id is not null and not exists (select 1 from periodes_activite p where p.societe_id = t.societe_id and p.etablissement_id = t.etablissement_id and p.debut < (t.au + 2)::timestamptz and (p.fin is null or p.fin >= (t.du - 1)::timestamptz));
```
