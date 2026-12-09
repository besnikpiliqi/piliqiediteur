# `fiches_stock`

- Partie : [7 · Achats et stock](partie-07-achats-et-stock.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 7 (stock avancé, L78) ; module 19 de la maquette : fiche de comptage ou de casse, document numéroté qui seul justifie un ajustement du stock

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : FicheStock · BelongsToEtablissement
- État : nouvelle
- Source : Étape 7 (stock avancé, L78) ; module 19 de la maquette : fiche de comptage ou de casse, document numéroté qui seul justifie un ajustement du stock
- Rôle : La fiche de comptage ou de casse d'un établissement : un document numéroté, avec son motif, validé par un compte autorisé, que désigne chaque mouvement d'ajustement du grand livre du stock.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `nature` | varchar(20) | non | — | comptage ou casse |
| `numero` | varchar(30) | oui | — | numéro de la séquence de l'établissement (type fiche_stock), donné à la validation |
| `motif` | text | non | — | motif écrit par l'auteur |
| `motif_casse` | varchar(20) | oui | — | pour une casse : destruction, perte ou vol (ST1) ; vide pour un comptage |
| `reference_plainte` | varchar(100) | oui | — | pour un vol : référence du dépôt de plainte, qui évite le reversement de la TVA déduite (ST1) |
| `demarque_inconnue` | boolean | non | false | pour un comptage : le manquant est une démarque inconnue (vols de faible importance d'un commerce de détail), sans TVA à reverser (BOI-TVA-DED-60-30, § 50 ; ST1) |
| `statut` | varchar(20) | non | 'brouillon' | brouillon ou validee |
| `compte_le` | timestamptz | oui | — | instant du comptage : le grand livre se lit à cet instant |
| `valide_le` | timestamptz | oui | — | instant de la validation |
| `valide_par` | bigint | oui | — | compte qui valide la fiche |
| `valide_par_nom` | varchar(255) | oui | — | nom du compte, figé au moment de l'acte |
| `cree_par` | bigint | non | — | compte qui écrit la fiche |
| `cree_par_nom` | varchar(255) | non | — | nom du compte, figé au moment de l'acte |
| `tva_a_reverser` | bigint | oui | — | centimes : TVA déduite à reverser, somme des lignes faite par l'application à la validation (ST1) |
| `created_at` | timestamptz | non | — | instant de l'inscription |
| `updated_at` | timestamptz | oui | — | instant de la dernière modification |

- Unicités : 
  - (uuid)
  - (etablissement_id, id)
  - (etablissement_id, numero)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, valide_par) → users (societe_id, id)
  - (societe_id, cree_par) → users (societe_id, id)
- Contraintes : 
  - `fiches_stock_nature_connue` : `nature IN ('comptage', 'casse')`
  - `fiches_stock_statut_connu` : `statut IN ('brouillon', 'validee')`
  - `fiches_stock_validation_complete` : `(statut = 'brouillon' AND numero IS NULL AND valide_le IS NULL AND valide_par IS NULL) OR (statut = 'validee' AND numero IS NOT NULL AND valide_le IS NOT NULL AND valide_par IS NOT NULL)`
  - `fiches_stock_motif_ecrit` : `motif ~ '\S'`
  - `fiches_stock_motif_de_casse` : `(nature = 'casse' AND motif_casse IN ('destruction', 'perte', 'vol')) OR (nature = 'comptage' AND motif_casse IS NULL)`
  - `fiches_stock_plainte_d_un_vol` : `reference_plainte IS NULL OR motif_casse = 'vol'`
  - `fiches_stock_comptage_date` : `nature <> 'comptage' OR statut = 'brouillon' OR compte_le IS NOT NULL`
  - `fiches_stock_tva_positive` : `tva_a_reverser IS NULL OR tva_a_reverser >= 0`
  - `fiches_stock_demarque_d_un_comptage` : `NOT demarque_inconnue OR nature = 'comptage'`
- Déclencheurs : 
  - `fiches_stock_validee_jamais_supprimee`
  - `fiches_stock_numero_figee`
  - `fiches_stock_validee_intouchable`
  - `fiches_stock_valideur_autorise`
  - `fiches_stock_auteur_de_l_etablissement`
  - `fiches_stock_d_un_etablissement_qui_revend`
- Ce que font ses déclencheurs : 
  - `fiches_stock_validee_jamais_supprimee` : refuse la suppression d'une fiche validée ; un brouillon se supprime, ses lignes d'abord, dans la transaction de l'action (D3 du plan, comme un document de vente en brouillon).
  - `fiches_stock_validee_intouchable` : refuse toute modification d'une fiche validée (statut validee avant l'écriture) : une erreur se corrige par une nouvelle fiche.
  - `fiches_stock_valideur_autorise` : refuse la validation par un compte qui n'est ni le propriétaire, ni un responsable de l'établissement, ni un compte à qui l'autorisation « ajuster le stock » (produit.ajuster_stock) est cochée dans cet établissement ; jamais un compte d'un cabinet ni un expert-comptable déclaré (S70).
  - `fiches_stock_auteur_de_l_etablissement` : refuse un auteur ou un valideur qui n'est pas un compte de la société de l'établissement, ou qui est un compte d'un cabinet ou un expert-comptable déclaré.
  - `fiches_stock_d_un_etablissement_qui_revend` : refuse une fiche dans un établissement qui n'a pas coché « Revente d'articles » (TA 3.2).
- Démarque inconnue : la case s'offre à la validation d'un comptage qui a un manquant ; l'écran avertit que la dispense ne vaut que tant que les disparitions restent dans les proportions habituellement constatées dans l'établissement (BOI-TVA-DED-60-30, § 50) ; aucune plainte n'est demandée.
- La validation donne le numéro, lit le grand livre à compte_le, fige chaque ligne et inscrit un mouvement par ligne qui a un écart, dont la source est la fiche (nom polymorphe fiche_stock, ajouté au nettoyage du module 19).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'fiches_stock' where not exists (select 1 from pg_constraint c where c.conrelid = 'fiches_stock'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from fiches_stock t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.valide_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité
select t.id from fiches_stock t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.cree_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from fiches_stock t join affectations a on a.user_id = t.valide_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Compte cité : un membre l'est de cet établissement
select t.id from fiches_stock t join affectations a on a.user_id = t.cree_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from fiches_stock t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
