# `journal_editeur`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Site (globale)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 25 : le journal de l'éditeur, en ajout seul, une chaîne HMAC par durée de conservation (dix ans pour les actes, un an pour les connexions des opérateurs et leurs adresses IP), qui cite au plus une société et un établissement par leur clé ; ne se crée qu'avec la réponse de l'éditeur sur les outils extérieurs de son espace (Q25.7, ouverte) (D2, Q25.5, F25.4, M25.41)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : EntreeJournalEditeur, sans scope : table de l'éditeur, d'aucune société ; une société n'y lit rien, son journal d'audit recevant à part ce qu'elle peut savoir
- État : nouvelle
- Source : `administration-de-l-editeur.md`, « Journal de l'éditeur » ; `caisse-et-clotures.md`, « Seules s'effacent » ; `cahier/4`, R421 ; étude de la partie 25 (D2, Q25.5, F25.4, M25.41)
- Rôle : Chaque acte de l'éditeur (résultat fait ou refusé) et chaque connexion, échec ou session d'un opérateur, chaînés par nature et effacés à leur terme, la plus ancienne ligne d'abord.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la ligne dans le journal de l'éditeur |
| `nature` | varchar(20) | non | — | acte (gardé dix ans) ou connexion (gardée un an) ; chaque nature a sa chaîne |
| `sequence` | bigint | non | — | rang de la ligne dans la chaîne de sa nature |
| `action` | varchar(60) | non | — | action de l'éditeur, ou connexion, echec_connexion, fin_de_session |
| `operateur_id` | bigint | oui | — | opérateur qui agit ; vide pour une tâche ou la commande du serveur |
| `second_operateur_id` | bigint | oui | — | opérateur qui a approuvé un geste à deux |
| `geste_id` | bigint | oui | — | geste à deux dont la ligne inscrit la fin |
| `societe_id` | bigint | oui | — | société visée |
| `etablissement_id` | bigint | oui | — | établissement visé, de cette société |
| `categorie_motif` | varchar(30) | oui | — | catégorie montrée à la société : demande_societe, erreur, securite, requisition, justice, impaye ou fraude |
| `justification` | text | oui | — | justification entière, jamais montrée à la société |
| `piece_chemin` | varchar(255) | oui | — | clé tirée au hasard de la pièce chiffrée |
| `details` | jsonb | oui | — | références json : `compte` → `users`, `ouverture` → `ouvertures_editeur`, `recuperation` → `recuperations_propriete` ; ce qui change, avant et après, chaque ligne citée par son uuid |
| `resultat` | varchar(10) | non | — | fait ou refuse |
| `motif_refus` | varchar(255) | oui | — | motif d'un acte refusé |
| `adresse_ip` | varchar(45) | oui | — | adresse IP d'une connexion, d'un échec ou d'une session, seules lignes qui la gardent |
| `navigateur` | varchar(255) | oui | — | navigateur d'une connexion |
| `cle_id` | varchar(40) | non | — | clé HMAC qui a signé la ligne |
| `empreinte` | char(64) | non | — | HMAC-SHA256 du contenu de la ligne et de l'empreinte de la précédente de sa chaîne |
| `expire_le` | timestamptz | non | — | terme de la ligne : dix ans après un acte, un an après une connexion |
| `created_at` | timestamptz | non | — | instant de l'acte ou de la connexion |

- Unicités : 
  - (uuid)
  - journal_editeur_sequence : (nature, sequence)
- Clés étrangères : 
  - operateur_id → operateurs_editeur (id)
  - second_operateur_id → operateurs_editeur (id)
  - geste_id → gestes_a_deux (id)
  - societe_id → societes (id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
- Contraintes : 
  - `journal_editeur_nature_connue` : `(nature = 'acte' AND expire_le = created_at + interval '10 years') OR (nature = 'connexion' AND expire_le = created_at + interval '1 year' AND societe_id IS NULL AND geste_id IS NULL)`
  - `journal_editeur_adresse_des_seules_connexions` : `nature = 'connexion' OR (adresse_ip IS NULL AND navigateur IS NULL)`
  - `journal_editeur_resultat_connu` : `resultat IN ('fait', 'refuse') AND (resultat = 'refuse') = (motif_refus IS NOT NULL)`
  - `journal_editeur_deux_operateurs` : `second_operateur_id IS NULL OR (operateur_id IS NOT NULL AND second_operateur_id <> operateur_id)`
  - `journal_editeur_etablissement_de_la_societe` : `etablissement_id IS NULL OR societe_id IS NOT NULL`
  - `journal_editeur_categorie_connue` : `categorie_motif IS NULL OR categorie_motif IN ('demande_societe', 'erreur', 'securite', 'requisition', 'justice', 'impaye', 'fraude')`
- Déclencheurs : 
  - `journal_editeur_effacement_apres_expiration_delete`
  - `journal_editeur_effacement_apres_expiration_update`
  - `journal_editeur_effacement_apres_expiration_truncate`
  - `journal_editeur_dans_l_ordre_de_sa_chaine`
- Ce que font ses déclencheurs : 
  - `journal_editeur_effacement_apres_expiration_delete` : laisse effacer, par la fonction unique des effacements, une ligne dont `expire_le` est passée et qui est la plus ancienne de sa chaîne, la tête de la chaîne gardant son empreinte ; refuse toute autre suppression (`caisse-et-clotures.md`, « Seules s'effacent »).
  - `journal_editeur_dans_l_ordre_de_sa_chaine` : à l'insertion, refuse une ligne dont `sequence` ne suit pas celle de la tête de sa nature (`tetes_journal_editeur`), que la même transaction avance ; une ligne ne se modifie jamais (`journal_editeur_effacement_apres_expiration_update`).
- Index : (created_at) pour le journal, 50 lignes par page ; (societe_id, created_at), partiel aux lignes qui citent une société, pour la fiche d'une société ; (operateur_id, created_at) pour le filtre par opérateur (`developpement.md`, « Vitesse », « Espace de l'éditeur »).
- La chaîne se vérifie chaque nuit, ligne par ligne, depuis la première ligne gardée et l'empreinte qui la précédait, que garde sa tête ; une rupture alerte chaque administrateur de l'éditeur.
- Chaque acte sur une société s'inscrit aussi à son journal d'audit, auteur « L'éditeur », avec sa nature, sa date, sa catégorie de motif et ce qui change, jamais le nom de l'opérateur, la justification entière ni la pièce ; un acte qui touche deux sociétés s'inscrit à chacune sans rien de l'autre.
- Une table de l'éditeur peut citer une société : sa clé `societe_id` vise la société, et l'établissement suit par la clé composée (societe_id, etablissement_id) ; la ligne n'en devient pas une table de la société, qui ne la lit jamais.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Établissement dans la société de la ligne
select t.id from journal_editeur t join etablissements r on r.id = t.etablissement_id where r.societe_id is distinct from t.societe_id;
```
