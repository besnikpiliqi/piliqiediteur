# `autorisations_affectations`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Dérivée
- Nom dans le code existant : `autorisations_affectations`
- Migration existante : `database/migrations/2026_10_02_100006_create_autorisations_affectations_table.php`
- État : à changer
- Ce qui change : ses lignes ne s'effacent plus en cascade avec leur affectation (écart 4, RG-BD-07)
- Voir aussi : [Revue des tables qui ouvraient les établissements au cabinet et à l'expert-comptable](partie-03-cabinet-et-dossiers.md)

## Description

- Ancien nom : `autorisations_affectations`
- Niveau : Dérivée · portée `DERIVEE`
- Modèle et scope : aucun : lue par Affectation
- État : à changer : ses lignes ne s'effacent plus en cascade avec leur affectation (écart 4, RG-BD-07)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `affectation_id` | bigint | non | — |  |
| `autorisation` | varchar(60) | non | — |  |

- Unicités :
  - clé primaire (affectation_id, autorisation)
- Clés étrangères :
  - affectation_id → affectations (id)
  - autorisation → referentiel_autorisations_etablissement (cle)
- Contraintes : aucune
- Déclencheurs :
  - `autorisations_affectations_sans_responsable`
  - `autorisations_d_articles_seulement_avec_des_articles`
- Ce que font ses déclencheurs :
  - `autorisations_affectations_sans_responsable` : refuse sur l'affectation d'un responsable toute case autre que documents.telecharger, tableau_de_bord.graphiques et charges.ajouter, que le propriétaire coche seul ; tableau_de_bord.graphiques et charges.ajouter sur l'affectation d'un vendeur ou d'un observateur ; charges.notes_de_frais sur celle d'un observateur.
  - `autorisations_d_articles_seulement_avec_des_articles` : une autorisation de la famille articles n'existe que dans un établissement qui coche « Revente d'articles » : refusée sur l'affectation d'un établissement qui ne la coche pas, et sur une affectation à tous les établissements quand aucun établissement de la société ne la coche ; livre_police.inscrire de même avec « Objets d'occasion ».
- Toute action qui supprime une affectation supprime d'abord ses autorisations, puis l'affectation, dans la même transaction (écart 4).
- Concurrence : chaque garde prend en partage (FOR SHARE) la ligne de l'affectation qu'elle lit, et celle des articles l'établissement dont l'activité permet la case ; un changement de rôle ou une activité décochée attend donc la fin de l'écriture de la case, puis la voit.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Tables dérivées et racine
-- autorisations_affectations : son affectation porte la société
select a.affectation_id from autorisations_affectations a left join affectations f on f.id = a.affectation_id where f.id is null;
```
