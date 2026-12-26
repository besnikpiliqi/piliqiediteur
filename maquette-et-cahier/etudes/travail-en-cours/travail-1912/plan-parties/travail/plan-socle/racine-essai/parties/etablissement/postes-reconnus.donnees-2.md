---
paths:
  - "app/Domain/Tenancy/Models/**"
  - "tests/Feature/**/*Poste*"
  - "tests/Unit/**/*Poste*"
  - "database/migrations/*_create_postes_reconnus_table.php"
---

# Postes reconnus · etablissement · index, lectures et tests du serveur

Suite de `postes-reconnus.donnees.md`.

## Index et lectures

| Index | Lecture | EXPLAIN |
|---|---|---|
| `postes_reconnus_etablissement_idx` | liste de N26.20 : postes de l'établissement actif, non retirés d'abord, par dernière connexion | `Index Scan using postes_reconnus_etablissement_idx on postes_reconnus`, sans tri ni lecture de toute la table, sur la grappe d'essai à 10 000 postes dans 50 établissements |
| `postes_reconnus_etablissement_idx` | retrait d'office de la nuit : postes non retirés sans connexion depuis 13 mois, établissement par établissement | `Index Scan using postes_reconnus_etablissement_idx`, condition `retire_le IS NULL AND derniere_connexion_le < $2` |

### Index demandés

| Index demandé | Partie | Lectures | EXPLAIN |
|---|---|---|---|
| `affectations_compte_etablissement_idx ON affectations (etablissement_id, user_id)` | etablissement/equipe-de-l-etablissement | droit du compte qui ouvre la page | à faire par la partie propriétaire, dans sa fiche |

## Tests du serveur

- `tests/Feature/Etablissement/PostesReconnusTest.php` : reconnaître et retirer, permis au propriétaire, au responsable et à l'administrateur de la portée, refusés au vendeur, à l'observateur et à un administrateur hors de sa portée ; « Retirer » permis en lecture seule ; « Reconnaître ce navigateur » refusé dans un établissement cédé ou fermé pour cessation ; un poste d'un autre établissement ou d'une autre société répond comme un poste inconnu ; chaque geste inscrit sa ligne au journal d'audit.
- `tests/Unit/Etablissement/PosteReconnuDuTemoinTest.php` : un témoin faux, retiré, inconnu ou d'une autre société rend rien, par la même réponse.
- Concurrence (groupe `concurrence`) : deux retraits du même poste en même temps, un seul réussit et un seul journal s'inscrit ; une reconnaissance pendant la fermeture de l'établissement, `GardeEquipeQuiSeGere` sous verrou partagé faisant attendre l'une ou l'autre, jamais un poste reconnu dans un établissement fermé.
