# `demandes_personnes`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 21 : la demande d'une personne qui exerce ses droits, de la société, seul responsable ; elle remplace `demandes_donnees_personnelles` du plan, table d'établissement (D1, D3, Q21.1 a, Q21.2 a, C21.5, M21.44)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : DemandePersonne · BelongsToSociete
- État : nouvelle
- Source : `donnees-personnelles.md`, « Demandes des personnes », « Ce que fait chaque droit », « Demande reçue par l'éditeur » ; `cahier/4`, R340 à R342 ; étude de la partie 21 (D1, D3, Q21.1 a, Q21.2 a, C21.5, M21.44)
- Rôle : Une demande d'accès, de rectification, d'effacement, de limitation, d'opposition ou de portabilité reçue par la société, ou transmise par l'éditeur, avec son échéance, ses gestes et sa réponse ; ses données de la personne et sa réponse s'effacent cinq ans après la réponse, la ligne restant.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne la demande dans les écrans, les adresses et les gestes |
| `societe_id` | bigint | non | — | société qui tient les données et répond |
| `etat` | varchar(20) | non | recue | transmise (arrivée de l'éditeur, pas encore notée), recue, prolongee, faite, faite_en_partie, refusee |
| `personne_nom` | varchar(150) | oui | — | nom de la personne, tel que la société le note ; vidé à l'effacement |
| `personne_email` | varchar(150) | oui | — | adresse e-mail de la personne, en minuscules, si elle la donne ; vidée à l'effacement |
| `natures` | text[] | non | — | ensemble fermé, au moins une : acces, rectification, effacement, limitation, opposition, portabilite |
| `recue_le` | date | oui | — | jour de la réception, au calendrier du territoire du siège de la société ; nul tant que la demande transmise n'est pas notée |
| `canal` | varchar(20) | non | — | courrier, email, comptoir, telephone, editeur, autre |
| `texte_transmis` | text | oui | — | texte de la demande transmise par l'éditeur ; vidé à l'effacement |
| `transmise_le` | timestamptz | oui | — | instant de la transmission par l'éditeur |
| `echeance_le` | date | oui | — | réception plus un mois au même quantième, ou dernier jour du mois qui n'en a pas ; plus deux mois au plus à la prolongation ; écrite par l'action, contrôlée par la base |
| `prolongee_le` | timestamptz | oui | — | instant de la prolongation, notée avant l'échéance |
| `prolongee_motif` | text | oui | — | motif de la prolongation |
| `prolongee_par` | bigint | oui | — | compte qui l'a notée |
| `prolongee_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `motifs_gardes` | jsonb | non | '[]' | références json : aucune ; liste des catégories gardées, chacune avec son motif (obligation_legale et son texte, facture_due, defense_droit) et son terme |
| `etablissement_id` | bigint | oui | — | établissement de la fiche d'origine, quand la demande est notée depuis la fiche d'un client |
| `client_id` | bigint | oui | — | fiche d'origine |
| `etablissements_vises` | jsonb | non | '[]' | références json : `[]` → `etablissements` ; établissements de la société que la demande vise, établis par la recherche |
| `notee_le` | timestamptz | oui | — | instant de la note ; nul pour une demande transmise pas encore notée |
| `notee_par` | bigint | oui | — | compte qui l'a notée : le propriétaire, l'administrateur de tous les établissements, ou le responsable de l'établissement d'origine |
| `notee_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `repondue_le` | timestamptz | oui | — | instant de la réponse |
| `repondue_par` | bigint | oui | — | compte qui a répondu |
| `repondue_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `reponse_chemin` | varchar(255) | oui | — | clé tirée au hasard du PDF de la réponse, dans l'espace de la société ; vidée à l'effacement, le fichier effacé |
| `reponse_empreinte` | char(64) | oui | — | empreinte SHA-256 du PDF de la réponse |
| `effacee_le` | timestamptz | oui | — | instant de l'effacement des données de la personne et de la réponse, cinq ans après la réponse, par la fonction unique des effacements |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière écriture |

- Unicités : 
  - (uuid)
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (etablissement_id, client_id) → clients (etablissement_id, id)
  - (societe_id, notee_par) → users (societe_id, id)
  - (societe_id, prolongee_par) → users (societe_id, id)
  - (societe_id, repondue_par) → users (societe_id, id)
- Contraintes : 
  - `demandes_personnes_etat_connu` : `etat IN ('transmise', 'recue', 'prolongee', 'faite', 'faite_en_partie', 'refusee')`
  - `demandes_personnes_natures_connues` : `cardinality(natures) >= 1 AND natures <@ ARRAY['acces', 'rectification', 'effacement', 'limitation', 'opposition', 'portabilite']::text[]`
  - `demandes_personnes_canal_connu` : `canal IN ('courrier', 'email', 'comptoir', 'telephone', 'editeur', 'autre')`
  - `demandes_personnes_transmise_par_l_editeur` : `(canal = 'editeur') = (transmise_le IS NOT NULL) AND (etat <> 'transmise' OR (canal = 'editeur' AND notee_le IS NULL))`
  - `demandes_personnes_notee_complete` : `(etat = 'transmise') = (notee_le IS NULL) AND (notee_le IS NULL) = (recue_le IS NULL) AND (notee_le IS NULL) = (echeance_le IS NULL) AND (notee_par IS NULL) = (notee_par_nom IS NULL) AND (notee_le IS NULL OR notee_par IS NOT NULL)`
  - `demandes_personnes_echeance_apres_reception` : `echeance_le IS NULL OR (echeance_le > recue_le AND echeance_le <= recue_le + interval '3 months')`
  - `demandes_personnes_prolongation_complete` : `(prolongee_le IS NULL) = (prolongee_motif IS NULL) AND (prolongee_le IS NULL) = (prolongee_par IS NULL) AND (prolongee_par IS NULL) = (prolongee_par_nom IS NULL) AND (etat <> 'prolongee' OR prolongee_le IS NOT NULL)`
  - `demandes_personnes_reponse_complete` : `(etat IN ('faite', 'faite_en_partie', 'refusee')) = (repondue_le IS NOT NULL) AND (repondue_le IS NULL) = (repondue_par IS NULL) AND (repondue_par IS NULL) = (repondue_par_nom IS NULL) AND (effacee_le IS NOT NULL OR (repondue_le IS NULL) = (reponse_chemin IS NULL)) AND (reponse_chemin IS NULL) = (reponse_empreinte IS NULL) AND (reponse_empreinte IS NULL OR reponse_empreinte ~ '^[0-9a-f]{64}$')`
  - `demandes_personnes_origine_complete` : `(etablissement_id IS NULL) = (client_id IS NULL)`
  - `demandes_personnes_listes_json` : `jsonb_typeof(motifs_gardes) = 'array' AND jsonb_typeof(etablissements_vises) = 'array'`
  - `demandes_personnes_effacee_videe` : `effacee_le IS NULL OR (repondue_le IS NOT NULL AND personne_nom IS NULL AND personne_email IS NULL AND texte_transmis IS NULL AND reponse_chemin IS NULL AND reponse_empreinte IS NULL)`
  - `demandes_personnes_personne_nommee` : `effacee_le IS NOT NULL OR personne_nom ~ '\S'`
- Déclencheurs : 
  - `demandes_personnes_jamais_supprimees`
  - `demandes_personnes_reponse_figee`
  - `demandes_personnes_echeance_calculee`
- Ce que font ses déclencheurs : 
  - `demandes_personnes_jamais_supprimees` : refuse toute suppression d'une ligne et tout `TRUNCATE` ; l'effacement de cinq ans vide les données de la personne et la réponse, la ligne restant avec son état, ses dates et ses natures.
  - `demandes_personnes_reponse_figee` : après la réponse, refuse toute modification, hors l'effacement, posé une seule fois, au plus tôt cinq ans après `repondue_le` ; avant elle, refuse une prolongation notée après l'échéance ou une seconde prolongation.
  - `demandes_personnes_echeance_calculee` : refuse une échéance qui n'est pas la réception plus un mois au même quantième, ou le dernier jour du mois qui n'en a pas, ou, après une prolongation, cette date plus le nombre de mois noté, deux au plus (reçue le 2027-01-31 : 2027-02-28 ; reçue le 2028-01-31 : 2028-02-29 ; reçue le 2027-03-15 : 2027-04-15).
- Index : (societe_id, etat, echeance_le), partiel sur les demandes ouvertes (`etat IN ('transmise', 'recue', 'prolongee')`), pour la liste, l'« À faire » et l'e-mail à huit jours de l'échéance ; (societe_id, etablissement_id), pour le responsable, qui ne voit que les demandes notées depuis une fiche de son établissement ; partiel (repondue_le) sur les demandes répondues non effacées, pour la fonction unique des effacements (`developpement.md`, « Vitesse », « Données personnelles »).
- La demande se désigne par son uuid ; un uuid inconnu ou d'une autre société répond « Page introuvable. », la même page que partout (`ecrans.md`, pages de refus ; `donnees-personnelles.md`, l. 19), sans rien dire de plus. PILIQI ne cherche jamais une personne dans plusieurs sociétés et ne relie jamais deux fiches de deux sociétés.
- Une demande transmise par l'éditeur s'écrit dans la seule société que désignent le SIREN ou la dénomination exacte donnés par la personne, par sa procédure (`donnees-personnelles.md`, « Lectures permises hors portée ») ; la société la note ensuite comme toute demande.
- Les gestes `demande_personne.noter`, `.prolonger`, `.exporter`, `.repondre` portent chacun leur jeton (`paiements-et-avoirs.md`, « Demandes répétées »), relisent la demande et ses fiches dans la société avant d'écrire et s'inscrivent au journal d'audit de la société, sans la donnée effacée ; `.rechercher` n'écrit que son entrée au journal d'audit.
- Lecture seule d'une société suspendue, résiliée ou révoquée : la demande se lit, se note et reçoit sa réponse (`donnees-personnelles.md`, « Société suspendue, résiliée ou révoquée »).
- Aucune copie d'une pièce d'identité n'y entre : la table n'a aucune colonne pour elle.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'demandes_personnes' where not exists (select 1 from pg_constraint c where c.conrelid = 'demandes_personnes'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Établissement dans la société de la ligne
select t.id from demandes_personnes t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from demandes_personnes t join clients r on r.id = t.client_id where r.etablissement_id <> t.etablissement_id;
-- Compte cité
select t.id from demandes_personnes t join users r on r.id = t.notee_par where r.societe_id <> t.societe_id or r.role_societe = 'expert_comptable';
-- Compte cité
select t.id from demandes_personnes t join users r on r.id = t.prolongee_par where r.societe_id <> t.societe_id or r.role_societe = 'expert_comptable';
-- Compte cité
select t.id from demandes_personnes t join users r on r.id = t.repondue_par where r.societe_id <> t.societe_id or r.role_societe = 'expert_comptable';
-- Références json : établissements visés de la même société
select t.id from demandes_personnes t cross join lateral jsonb_array_elements_text(t.etablissements_vises) v(e) where not exists (select 1 from etablissements r where r.id = v.e::bigint and r.societe_id = t.societe_id);
```
