# `totaux_ajustements_stock_jour`

- Partie : [7 · Achats et stock](partie-07-achats-et-stock.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 19 : les totaux par jour des fiches de stock validées (quantités, valeur HT, TVA à reverser, par nature et par motif), écrits à la validation de chaque fiche, jamais relus dans les fiches (D1, D2 ; M19.44 ; LR19.12)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : TotalAjustementsStockJour · BelongsToEtablissement
- État : nouvelle
- Source : étude de la partie 19 (D1, D2, M19.44, LR19.12) ; `developpement.md`, « Vitesse », tables de totaux des ventes, des achats et du stock
- Rôle : Les totaux d'un jour de l'établissement, par nature de fiche, par motif et selon la démarque inconnue : quantités sorties et entrées, valeur HT au coût moyen et TVA à reverser ; ils donnent les pertes du jour, du mois et de l'année, la démarque des douze derniers mois et la TVA à reverser de la CA3.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — | établissement des totaux |
| `jour` | date | non | — | date de la fiche (fiches_stock.date_fiche), dans le calendrier de l'établissement |
| `nature` | varchar(20) | non | — | comptage, casse ou transfert |
| `motif` | varchar(20) | non | — | pour un comptage : ecart ; pour une casse : destruction, perte, vol ou don ; pour un transfert : sortie ou entree |
| `demarque_inconnue` | boolean | non | false | les manquants d'un comptage notés « Démarque inconnue » |
| `nombre_fiches` | integer | non | 0 | fiches validées comptées |
| `quantite_sortie` | integer | non | 0 | unités sorties |
| `quantite_entree` | integer | non | 0 | unités entrées |
| `valeur_sortie_ht` | bigint | non | 0 | centimes : valeur HT des sorties, somme des valeur_ht figées des lignes qui sortent, comptée en positif |
| `valeur_entree_ht` | bigint | non | 0 | centimes : valeur HT des entrées, somme des valeur_ht figées des lignes qui entrent |
| `tva_a_reverser` | bigint | non | 0 | centimes : somme des tva_a_reverser figées des fiches |
| `updated_at` | timestamptz | non | — | instant de la dernière écriture |

- Unicités : 
  - (etablissement_id, id)
  - totaux_ajustements_stock_jour_un_par_motif : (etablissement_id, jour, nature, motif, demarque_inconnue)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
- Contraintes : 
  - `totaux_ajustements_stock_jour_motif_selon_la_nature` : `(nature = 'comptage' AND motif = 'ecart') OR (nature = 'casse' AND motif IN ('destruction', 'perte', 'vol', 'don')) OR (nature = 'transfert' AND motif IN ('sortie', 'entree'))`
  - `totaux_ajustements_stock_jour_demarque_d_un_comptage` : `NOT demarque_inconnue OR nature = 'comptage'`
  - `totaux_ajustements_stock_jour_positifs` : `nombre_fiches >= 0 AND quantite_sortie >= 0 AND quantite_entree >= 0 AND valeur_sortie_ht >= 0 AND valeur_entree_ht >= 0 AND tva_a_reverser >= 0`
- Déclencheurs : 
  - `totaux_ajustements_stock_jour_sans_suppression_delete`
  - `totaux_ajustements_stock_jour_sans_suppression_truncate`
- Écrite à la validation de chaque fiche, dans sa transaction, par une seule requête d'ajout ou d'addition sur sa ligne (jamais la valeur lue), comme les autres tables de totaux (`developpement.md`, « Vitesse ») ; une fiche ne s'y compte qu'une fois et rien ne s'y recalcule ; la vérification d'intégrité de la nuit compare chaque ligne aux fiches validées de son jour et prévient l'éditeur d'un écart.
- Qui ne voit pas la valeur du stock n'en lit que les quantités.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'totaux_ajustements_stock_jour' where not exists (select 1 from pg_constraint c where c.conrelid = 'totaux_ajustements_stock_jour'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Totaux d'un jour sans fiche validée de cet établissement ce jour-là
select t.id from totaux_ajustements_stock_jour t where t.nombre_fiches > 0 and not exists (select 1 from fiches_stock f where f.etablissement_id = t.etablissement_id and f.date_fiche = t.jour and f.statut = 'validee' and f.nature = t.nature);
```
