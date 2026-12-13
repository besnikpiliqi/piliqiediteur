# `lignes_fiche_stock`

- Partie : [7 · Achats et stock](partie-07-achats-et-stock.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 19 : la ligne d'une fiche de comptage, de casse ou de transfert, désignée par son uuid, avec l'instant, l'auteur et la note de chaque comptage (D1, D3 ; Q19.2 et Q19.3, options recommandées ; M19.42, M19.50)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : LigneFicheStock · BelongsToEtablissement
- État : nouvelle
- Source : étude de la partie 19 (D1, D3, Q19.2, Q19.3, M19.42, M19.50) ; `achats-et-stock.md`, « Comptage, casse et don » ; `cahier/4`, R300, R302, R306 et R308
- Rôle : Une ligne d'une fiche de stock : un produit suivi en stock, sa quantité comptée, sortie ou entrée, l'instant et l'auteur de sa dernière saisie et, figés à la validation, la quantité du grand livre, l'écart, le coût moyen, la valeur HT et la TVA à reverser.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne hors de la base (écran de comptage, ajout, note) |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie le compte qui compte à cette société |
| `fiche_stock_id` | bigint | non | — | fiche de la ligne |
| `produit_id` | bigint | non | — | produit suivi en stock |
| `position` | smallint | non | — | rang de la ligne dans la fiche |
| `quantite_comptee` | integer | oui | — | pour un comptage : quantité comptée, somme des ajouts de tous ceux qui comptent |
| `quantite_mouvement` | integer | oui | — | pour une casse ou un transfert : quantité qui sort, ou qui entre pour un transfert en entrée |
| `choix_non_compte` | varchar(20) | oui | — | pour un produit non compté d'un inventaire complet : compter_a_zero (« Compter à 0 ») ou garder_livre (« Garder la quantité du livre »), choisi à la validation |
| `compte_le` | timestamptz | oui | — | instant de la dernière saisie de la ligne : la quantité du livre se lit à cet instant |
| `compte_par` | bigint | oui | — | compte de la dernière saisie |
| `compte_par_nom` | varchar(255) | oui | — | nom du compte, figé au moment de l'acte |
| `note` | text | oui | — | explication de l'écart, exigée à la validation au-delà de 10 % de la quantité du livre ou de 50 € au coût moyen |
| `quantite_au_livre` | integer | oui | — | stock du grand livre à l'instant de la ligne, figé à la validation |
| `ecart` | integer | oui | — | figé à la validation : comptée moins au livre (0 pour garder_livre), moins la quantité d'une casse ou d'un transfert en sortie, plus celle d'un transfert en entrée |
| `cout_unitaire_ht` | bigint | oui | — | dix-millièmes d'euro : coût moyen pondéré à la validation (S149), ou coût de l'unité recopié du bon pour un transfert en entrée |
| `tva_deduite_unitaire` | bigint | oui | — | dix-millièmes d'euro : TVA déduite moyenne de l'unité, tenue comme le coût moyen, sur les mêmes mouvements, dans le même ordre et avec le même arrondi (entrée d'achat : TVA déductible de sa ligne ; inventaire d'ouverture : son taux de TVA déduite à l'achat ; entrée d'un transfert : celle de son bon ; objet sur la marge ou entré par le livre de police : rien ; une sortie la garde) |
| `valeur_ht` | bigint | oui | — | centimes : écart × coût moyen, arrondi au centime une fois, à la validation ; à 0 € pour un surplus d'un produit sans coût moyen |
| `tva_a_reverser` | bigint | oui | — | centimes : unités sorties × tva_deduite_unitaire, arrondi au centime une fois, à la validation, jamais recalculé ; 0 quand la fiche n'a rien à reverser |
| `created_at` | timestamptz | non | — | instant de l'inscription |
| `updated_at` | timestamptz | oui | — | instant de la dernière modification |

- Unicités : 
  - (uuid)
  - (etablissement_id, id)
  - (fiche_stock_id, produit_id)
  - (fiche_stock_id, position)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (etablissement_id, fiche_stock_id) → fiches_stock (etablissement_id, id)
  - (etablissement_id, produit_id) → produits (etablissement_id, id)
  - (societe_id, compte_par) → users (societe_id, id)
- Contraintes : 
  - `lignes_fiche_stock_une_quantite` : `num_nonnulls(quantite_comptee, quantite_mouvement) = 1 OR (choix_non_compte = 'garder_livre' AND quantite_comptee IS NULL AND quantite_mouvement IS NULL)`
  - `lignes_fiche_stock_comptee_positive` : `quantite_comptee IS NULL OR quantite_comptee >= 0`
  - `lignes_fiche_stock_mouvement_positif` : `quantite_mouvement IS NULL OR quantite_mouvement > 0`
  - `lignes_fiche_stock_choix_connu` : `choix_non_compte IS NULL OR choix_non_compte IN ('compter_a_zero', 'garder_livre')`
  - `lignes_fiche_stock_compte_a_zero` : `choix_non_compte IS DISTINCT FROM 'compter_a_zero' OR quantite_comptee = 0`
  - `lignes_fiche_stock_saisie_datee` : `(compte_le IS NULL) = (compte_par IS NULL)`
  - `lignes_fiche_stock_tva_positive` : `tva_a_reverser IS NULL OR tva_a_reverser >= 0`
  - `lignes_fiche_stock_tva_avec_sa_base` : `(tva_a_reverser IS NULL) = (tva_deduite_unitaire IS NULL) AND (tva_deduite_unitaire IS NULL OR tva_deduite_unitaire >= 0)`
  - `lignes_fiche_stock_figee_ensemble` : `(ecart IS NULL) = (valeur_ht IS NULL) AND (ecart IS NULL) = (quantite_au_livre IS NULL) AND (ecart IS NULL) = (tva_a_reverser IS NULL)`
- Déclencheurs : 
  - `lignes_fiche_stock_de_sa_fiche_ouverte`
  - `lignes_fiche_stock_produit_suivi`
  - `lignes_fiche_stock_quantite_selon_la_nature`
  - `lignes_fiche_stock_compteur_autorise`
  - `lignes_fiche_stock_sortie_dans_le_stock`
  - `lignes_fiche_stock_note_d_un_grand_ecart`
- Ce que font ses déclencheurs : 
  - `lignes_fiche_stock_de_sa_fiche_ouverte` : refuse l'ajout, la modification et la suppression d'une ligne d'une fiche validée ; seule la validation pose, une fois et dans sa transaction, choix_non_compte, quantite_au_livre, ecart, cout_unitaire_ht, tva_deduite_unitaire, valeur_ht et tva_a_reverser.
  - `lignes_fiche_stock_produit_suivi` : refuse un produit qui n'est pas suivi en stock ; refuse un objet d'occasion (produit né du livre de police) dans un comptage ou un transfert, et l'accepte dans une casse pour une quantité de 1 (Q19.3).
  - `lignes_fiche_stock_quantite_selon_la_nature` : refuse quantite_comptee ou choix_non_compte sur une casse ou un transfert, quantite_mouvement sur un comptage, et choix_non_compte hors d'un inventaire complet.
  - `lignes_fiche_stock_compteur_autorise` : refuse un compte_par qui n'est pas un compte de la société de l'établissement, qui est un compte d'un cabinet ou un expert-comptable déclaré, ou qui n'est ni le propriétaire, ni un responsable de l'établissement, ni un compte à qui « ajuster le stock » (produit.ajuster_stock) est cochée dans cet établissement.
  - `lignes_fiche_stock_sortie_dans_le_stock` : refuse, à la validation, une ligne de casse ou de transfert en sortie dont la quantité dépasse le stock du livre à cet instant.
  - `lignes_fiche_stock_note_d_un_grand_ecart` : refuse, à la validation, une ligne de comptage sans note dont l'écart dépasse 10 % de la quantité du livre ou 50 € au coût moyen.
- Plusieurs comptes comptent la même fiche en même temps : un ajout écrit quantite_comptee = quantite_comptee + n, compte_le et compte_par dans une seule requête, jamais la valeur lue par l'écran, chacun avec son jeton (`paiements-et-avoirs.md`) ; une lecture de code-barres ajoute une unité.
- Qui ne voit pas la valeur du stock (produit.voir_valeur_stock) ne lit ni cout_unitaire_ht, ni tva_deduite_unitaire, ni valeur_ht, ni tva_a_reverser ; qui compte une fiche où masquer_livre est vrai ne lit ni quantite_au_livre ni ecart.
- La quantité du livre à l'instant d'une ligne se lit dans la quantité gardée après le dernier mouvement du produit à cet instant (`developpement.md`, « Vitesse ») : la partie 19 ne se code qu'après la partie 5 qui la garde (M5.43, M19.46).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'lignes_fiche_stock' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_fiche_stock'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_fiche_stock t join fiches_stock r on r.id = t.fiche_stock_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_fiche_stock t join produits r on r.id = t.produit_id where r.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from lignes_fiche_stock t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.compte_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from lignes_fiche_stock t join affectations a on a.user_id = t.compte_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Objet d'occasion hors d'une casse (Q19.3)
select t.id from lignes_fiche_stock t join fiches_stock f on f.id = t.fiche_stock_id join produits p on p.id = t.produit_id where p.objet_rachete_id is not null and f.nature <> 'casse';
-- Établissement dans la société de la ligne
select t.id from lignes_fiche_stock t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
