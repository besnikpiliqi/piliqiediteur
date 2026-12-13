# `recuperations_propriete`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 25 : la procédure de récupération de l'accès du propriétaire ou de transfert forcé de la propriété d'une société, née du rapprochement d'une demande, du courrier à la décision des deux opérateurs, avec ses sept jours d'opposition ; une seule en cours par société ; ne se crée qu'avec la réponse de l'éditeur sur les outils extérieurs de son espace (Q25.7, ouverte) (D4, Q25.8, F25.5, M25.41)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : RecuperationPropriete · BelongsToSociete ; l'espace de l'éditeur la lit dans le contexte de sa seule société
- État : nouvelle
- Source : `administration-de-l-editeur.md`, « Récupération de l'accès du propriétaire et transfert forcé de la propriété » ; `comptes-et-equipe.md`, « Transmission de la propriété » ; `connexion-et-securite.md`, « Double authentification » ; `cahier/4`, R423 et R8 ; étude de la partie 25 (D4, Q25.8, M25.41)
- Rôle : Une procédure de l'éditeur sur une société : sa demande, le propriétaire au rapprochement, le courrier et le code, le délai d'opposition, la décision des deux opérateurs et sa fin.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la procédure sur la page d'opposition, dans l'« À faire » et les e-mails |
| `societe_id` | bigint | non | — | société visée |
| `demande_id` | bigint | non | — | demande rapprochée de la société par un opérateur |
| `nature` | varchar(20) | non | — | recuperation ou transfert, celle de la demande |
| `proprietaire_id` | bigint | non | — | propriétaire de la société au rapprochement |
| `courrier_envoye_le` | timestamptz | oui | — | envoi du courrier recommandé, dont le code se garde dans `codes_confirmation` |
| `code_saisi_le` | timestamptz | oui | — | saisie du bon code, dans les 30 jours de l'envoi |
| `opposition_jusqu_au` | timestamptz | oui | — | sept jours de 24 heures après la saisie du code |
| `opposee_le` | timestamptz | oui | — | instant de la première opposition, qui arrête la procédure |
| `opposee_par` | bigint | oui | — | compte qui s'est opposé, jamais nommé à la société ni au demandeur |
| `nouvelle_adresse` | varchar(255) | oui | — | pour une récupération : adresse de connexion demandée, confirmée par un lien valable 24 heures |
| `compte_cible_id` | bigint | oui | — | pour un transfert : administrateur actif désigné, ou compte nouveau né de l'invitation |
| `adresse_nouveau_compte` | varchar(255) | oui | — | pour un transfert sans administrateur actif : adresse de la personne que le représentant légal nomme |
| `geste_id` | bigint | oui | — | geste à deux de la décision |
| `statut` | varchar(20) | non | attente_code | attente_code, opposition, a_decider, decidee, faite, opposee, abandonnee, refusee ou close (transmission faite par le propriétaire pendant elle) |
| `fin_le` | timestamptz | oui | — | instant de la fin |
| `conservee_jusqu_au` | date | oui | — | dix ans après la fin |
| `created_at` | timestamptz | non | — | instant du rapprochement |
| `updated_at` | timestamptz | oui | — | dernière étape |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - recuperations_propriete_une_en_cours : (societe_id) où fin_le IS NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - demande_id → demandes_recuperation (id)
  - (societe_id, proprietaire_id) → users (societe_id, id)
  - (societe_id, opposee_par) → users (societe_id, id)
  - (societe_id, compte_cible_id) → users (societe_id, id)
  - geste_id → gestes_a_deux (id)
- Contraintes : 
  - `recuperations_propriete_nature_connue` : `nature IN ('recuperation', 'transfert') AND (nature = 'recuperation' OR nouvelle_adresse IS NULL) AND (nature = 'transfert' OR (compte_cible_id IS NULL AND adresse_nouveau_compte IS NULL))`
  - `recuperations_propriete_statut_connu` : `statut IN ('attente_code', 'opposition', 'a_decider', 'decidee', 'faite', 'opposee', 'abandonnee', 'refusee', 'close') AND (statut IN ('attente_code', 'opposition', 'a_decider', 'decidee')) = (fin_le IS NULL) AND (fin_le IS NULL) = (conservee_jusqu_au IS NULL) AND (statut = 'opposee') = (opposee_le IS NOT NULL) AND (opposee_le IS NULL) = (opposee_par IS NULL) AND (statut NOT IN ('decidee', 'faite', 'refusee') OR geste_id IS NOT NULL)`
  - `recuperations_propriete_sept_jours` : `(code_saisi_le IS NULL) = (opposition_jusqu_au IS NULL) AND (opposition_jusqu_au IS NULL OR opposition_jusqu_au = code_saisi_le + interval '7 days') AND (code_saisi_le IS NULL OR (courrier_envoye_le IS NOT NULL AND code_saisi_le <= courrier_envoye_le + interval '30 days')) AND (opposee_le IS NULL OR (code_saisi_le IS NOT NULL AND opposee_le <= opposition_jusqu_au))`
- Déclencheurs : 
  - `recuperations_propriete_effacement_apres_expiration_delete`
  - `recuperations_propriete_effacement_apres_expiration_truncate`
  - `recuperations_propriete_etapes_figees`
  - `recuperations_propriete_decision_permise`
- Ce que font ses déclencheurs : 
  - `recuperations_propriete_effacement_apres_expiration_delete` : laisse effacer une procédure dont `conservee_jusqu_au` est passée, avec sa demande, par la fonction unique des effacements, une société à la fois ; refuse toute autre suppression (`caisse-et-clotures.md`, « Seules s'effacent »).
  - `recuperations_propriete_etapes_figees` : refuse tout changement de la société, de la demande, de la nature et du propriétaire au rapprochement ; chaque étape se pose une seule fois, dans l'ordre (courrier, code, opposition ou décision, fin) ; refuse une opposition d'un compte qui n'est ni le propriétaire ni un administrateur de tous les établissements de la société.
  - `recuperations_propriete_decision_permise` : refuse la décision avant `opposition_jusqu_au`, après une opposition, ou quand le propriétaire de la société n'est plus `proprietaire_id` ; une transmission de la propriété acceptée pendant la procédure la clôt (statut close).
- Index : partiel (opposition_jusqu_au) des seules procédures en opposition ou à décider, pour la file « À traiter » et la tâche qui fait passer le délai (`developpement.md`, « Vitesse », « Espace de l'éditeur »).
- La décision d'une récupération change l'adresse de connexion du propriétaire par `users.nouvelle_adresse` et son lien de confirmation, remet à zéro sa double authentification, retire ses appareils de confiance et ferme ses sessions ; celle d'un transfert crée la transmission (`transmissions_propriete.recuperation_id`), que le compte cible accepte comme toute transmission.
- La page d'opposition et ses e-mails ne lisent que la procédure en cours de la société du compte connecté, par son uuid, sans le nom du demandeur ; « Je m'oppose » et la saisie du code portent leur jeton (`actions_traitees_de_la_societe`).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'recuperations_propriete' where not exists (select 1 from pg_constraint c where c.conrelid = 'recuperations_propriete'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from recuperations_propriete t join users r on r.id = t.proprietaire_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from recuperations_propriete t join users r on r.id = t.opposee_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from recuperations_propriete t join users r on r.id = t.compte_cible_id where r.societe_id <> t.societe_id;
-- Demande du même SIREN que la société
select t.id from recuperations_propriete t join demandes_recuperation d on d.id = t.demande_id join societes s on s.id = t.societe_id where d.siren <> s.siren or d.nature <> t.nature;
```
