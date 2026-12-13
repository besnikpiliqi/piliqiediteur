# `mouvements_stock`

- Partie : [7 · Achats et stock](partie-07-achats-et-stock.md)
- Niveau : Établissement
- Nom dans le code existant : `mouvements_stock`
- Migration existante : `database/migrations/2026_10_02_200004_create_mouvements_stock_table.php`
- État : à changer
- Ce qui change : coût en dix-millièmes d'euro ; une seule entrée par objet du livre (RG-OCC-01) ; nouvelle garde d'auteur ; aucun mouvement pour l'avoir d'annulation ni la facture d'un ticket transformé (G1) ; déclaration en douane et facture de frais justifient la seule correction du coût d'un achat (G6) ; étude de la partie 19 : la fiche de stock (comptage, casse, transfert) et la période d'activité close pour cession justifient un mouvement (M19.51)
- Voir aussi : [Du livre au stock : facture d'achat, lot et produit](partie-08-livre-de-police.md) ; [Revue des tables qui ouvraient les établissements au cabinet et à l'expert-comptable](partie-03-cabinet-et-dossiers.md)

## Description

- Ancien nom : `mouvements_stock`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : MouvementStock · BelongsToEtablissement
- État : à changer : coût en dix-millièmes d'euro ; une seule entrée par objet du livre (RG-OCC-01) ; nouvelle garde d'auteur ; aucun mouvement pour l'avoir d'annulation ni la facture d'un ticket transformé (G1) ; déclaration en douane et facture de frais justifient la seule correction du coût d'un achat (G6) ; étude de la partie 19 : la fiche de stock (comptage, casse, transfert) et la période d'activité close pour cession justifient un mouvement (M19.51)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `produit_id` | bigint | non | — |  |
| `type` | varchar(30) | non | — |  |
| `quantite` | integer | non | — |  |
| `cout_unitaire_ht` | bigint | oui | — | dix-millièmes d'euro ; était decimal(14,4) |
| `source_type` | varchar(255) | oui | — | référence polymorphe |
| `source_id` | bigint | oui | — | référence polymorphe |
| `objet_rachete_id` | bigint | oui | — | pour l'entrée d'un objet inscrit au livre : son objet |
| `survenu_le` | timestamptz | non | — |  |
| `cree_par` | bigint | oui | — |  |
| `cree_par_nom` | varchar(255) | oui | — |  |
| `note` | text | oui | — |  |
| `created_at` | timestamptz | non | — |  |

- Unicités : 
  - (objet_rachete_id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
  - (etablissement_id, produit_id) → produits (etablissement_id, id)
  - (etablissement_id, objet_rachete_id) → objets_rachetes (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `mouvements_stock_achat_coherent`
  - `mouvements_stock_ajout_seul_delete`
  - `mouvements_stock_ajout_seul_truncate`
  - `mouvements_stock_ajout_seul_update`
  - `mouvements_stock_auteur_du_document`
  - `mouvements_stock_compte`
  - `mouvements_stock_justifies`
  - `mouvements_stock_auteur_de_l_etablissement`
- Décision du 7 décembre 2026 : mouvements_stock_auteur_de_l_etablissement refuse un auteur qui n'est pas un compte de la société de l'établissement, ou qui est un collaborateur d'un cabinet ou un expert-comptable déclaré ; elle remplace etablissements_ouverts_a_l_expert_comptable, qui laissait un comptable écrire dans un établissement ouvert.
- source_type et source_id désignent le document de l'établissement qui justifie le mouvement : facture d'achat validée, inventaire d'ouverture, vente, avoir, avoir fournisseur, mention de correction du livre (S47), déclaration en douane d'une importation (portée par sa facture d'achat) et facture de frais rattachée à un achat (`frais_approche_achat`), ces deux dernières pour la seule correction du coût de cet achat, sans quantité (G6) ; mouvements_stock_justifies le vérifie.
- mouvements_stock_justifies refuse tout mouvement justifié par l'avoir d'annulation d'un ticket transformé en facture (`avoirs.ticket_annule_id` rempli) ou par la facture née de cette transformation (`factures.ticket_transforme_id` rempli), la marchandise n'étant pas revenue (G1, `achats-et-stock.md`).
- Étude de la partie 19 (M19.51) : mouvements_stock_justifies accepte aussi une fiche de stock validée de l'établissement (nom polymorphe fiche_stock), un mouvement par ligne qui a un écart ou une quantité, au nom de qui la valide, de type ajustement_comptage (écart d'un comptage), sortie_casse, sortie_transfert ou entree_transfert, et la période d'activité de l'établissement close pour cession (nom polymorphe periode_activite), de type sortie_cession, un mouvement par produit dont le stock n'est pas nul, au coût moyen, une quantité négative sortant à 0 € ; il refuse un mouvement d'une fiche en brouillon, un mouvement d'un objet d'occasion venu d'un comptage ou d'un transfert, et une seconde sortie de cession d'un même produit.
- Index (`developpement.md`, « Vitesse ») : (etablissement_id, produit_id, survenu_le), sur lequel se lit la quantité du livre d'un produit à l'instant d'une ligne de comptage.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'mouvements_stock' where not exists (select 1 from pg_constraint c where c.conrelid = 'mouvements_stock'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from mouvements_stock t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from mouvements_stock t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from mouvements_stock t join produits r on r.id = t.produit_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from mouvements_stock t join objets_rachetes r on r.id = t.objet_rachete_id where r.etablissement_id <> t.etablissement_id;
-- Mouvement de l'avoir d'annulation ou de la facture d'un ticket transformé en facture (G1)
select t.id from mouvements_stock t join avoirs a on a.id = t.source_id where t.source_type = 'avoir' and a.ticket_annule_id is not null;
select t.id from mouvements_stock t join factures f on f.id = t.source_id where t.source_type = 'facture' and f.ticket_transforme_id is not null;
-- Établissement dans la société de la ligne
select t.id from mouvements_stock t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
