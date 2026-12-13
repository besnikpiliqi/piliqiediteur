# `ouvertures_editeur`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 25 : l'ouverture qui seule permet à l'éditeur de lire les données métier d'une société, de son espace ou d'un établissement qu'elle nomme, en lecture seule, 24 heures au plus ; à la demande du propriétaire, pour un incident ou pour une réquisition ; ne se crée qu'avec la réponse de l'éditeur sur les outils extérieurs de son espace (Q25.7, ouverte) (D3, Q25.4, Q25.9, M25.41)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : OuvertureEditeur · BelongsToSociete ; l'espace de l'éditeur la lit dans le contexte de sa seule société
- État : nouvelle
- Source : `administration-de-l-editeur.md`, « Ouverture » ; `developpement.md`, « Sécurité » ; `cahier/4`, R422 ; étude de la partie 25 (D3, Q25.4, Q25.9, C25.10, M25.41)
- Rôle : Une ouverture : son origine, son motif, ce qu'elle vise, qui l'a demandée et prise, son début, son terme, sa fin, et le nombre de pages lues.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique : désigne l'ouverture dans « Assistance de PILIQI », le cadre rouge et le journal |
| `societe_id` | bigint | non | — | société ouverte |
| `etablissement_id` | bigint | oui | — | établissement nommé ; vide, l'espace de la société, sans aucun document d'un établissement |
| `origine` | varchar(20) | non | — | demande (du propriétaire), incident ou requisition |
| `motif` | varchar(255) | non | — | motif écrit, montré au propriétaire |
| `demandee_par` | bigint | oui | — | propriétaire qui l'a demandée |
| `demandee_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `demandee_le` | timestamptz | non | — | instant de la demande, ou de la décision des deux opérateurs |
| `geste_id` | bigint | oui | — | geste à deux qui l'a décidée, pour un incident ou une réquisition |
| `reference_requisition` | varchar(100) | oui | — | référence de la réquisition |
| `piece_chemin` | varchar(255) | oui | — | clé tirée au hasard de la pièce chiffrée : réquisition, interdiction de l'autorité |
| `cachee_jusqu_au` | date | oui | — | jour où finit l'interdiction expresse et écrite de l'autorité de la montrer au propriétaire |
| `operateur_id` | bigint | oui | — | opérateur qui l'a prise, seul à lire |
| `ouverte_le` | timestamptz | oui | — | instant de la prise |
| `fin_au_plus_tard_le` | timestamptz | oui | — | 24 heures après la prise, sans prolongation |
| `fermee_le` | timestamptz | oui | — | instant de la fermeture, ou de l'échéance d'une demande non prise |
| `fermee_par` | varchar(20) | oui | — | proprietaire, operateur ou terme |
| `fermee_par_compte` | bigint | oui | — | propriétaire qui l'a fermée |
| `statut` | varchar(20) | non | demandee | demandee, ouverte, fermee ou echue (demande non prise dans les sept jours) |
| `nombre_pages` | integer | non | 0 | nombre de pages lues, que montre le journal d'audit de la société |
| `conservee_jusqu_au` | date | oui | — | dix ans après la fin, avec la ligne du journal de l'éditeur qui l'inscrit |
| `created_at` | timestamptz | non | — | instant de l'inscription |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (uuid)
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, demandee_par) → users (societe_id, id)
  - (societe_id, fermee_par_compte) → users (societe_id, id)
  - geste_id → gestes_a_deux (id)
  - operateur_id → operateurs_editeur (id)
- Contraintes : 
  - `ouvertures_editeur_origine_connue` : `origine IN ('demande', 'incident', 'requisition') AND (origine = 'demande') = (demandee_par IS NOT NULL) AND (demandee_par IS NULL) = (demandee_par_nom IS NULL) AND (origine = 'demande') = (geste_id IS NULL) AND (origine = 'requisition' OR (reference_requisition IS NULL AND cachee_jusqu_au IS NULL)) AND (origine <> 'requisition' OR piece_chemin IS NOT NULL)`
  - `ouvertures_editeur_statut_connu` : `statut IN ('demandee', 'ouverte', 'fermee', 'echue') AND (statut IN ('demandee', 'echue')) = (ouverte_le IS NULL) AND (statut IN ('demandee', 'ouverte')) = (fermee_le IS NULL) AND (ouverte_le IS NULL) = (operateur_id IS NULL) AND (ouverte_le IS NULL) = (fin_au_plus_tard_le IS NULL) AND (statut NOT IN ('demandee', 'echue') OR origine = 'demande')`
  - `ouvertures_editeur_vingt_quatre_heures` : `fin_au_plus_tard_le IS NULL OR (fin_au_plus_tard_le = ouverte_le + interval '24 hours' AND (fermee_le IS NULL OR fermee_le <= fin_au_plus_tard_le))`
  - `ouvertures_editeur_fermeture_complete` : `(fermee_le IS NULL) = (fermee_par IS NULL) AND (fermee_par IS NULL OR fermee_par IN ('proprietaire', 'operateur', 'terme')) AND (fermee_par IS NOT DISTINCT FROM 'proprietaire') = (fermee_par_compte IS NOT NULL) AND (statut <> 'echue' OR fermee_par = 'terme') AND (fermee_le IS NULL) = (conservee_jusqu_au IS NULL)`
  - `ouvertures_editeur_pages_positives` : `nombre_pages >= 0`
- Déclencheurs : 
  - `ouvertures_editeur_effacement_apres_expiration_delete`
  - `ouvertures_editeur_effacement_apres_expiration_truncate`
  - `ouvertures_editeur_cadre_fige`
  - `ouvertures_editeur_demande_du_proprietaire`
- Ce que font ses déclencheurs : 
  - `ouvertures_editeur_effacement_apres_expiration_delete` : laisse effacer une ouverture dont `conservee_jusqu_au` est passée, ses pages lues déjà effacées, par la fonction unique des effacements, une société à la fois ; refuse toute autre suppression (`caisse-et-clotures.md`, « Seules s'effacent »).
  - `ouvertures_editeur_cadre_fige` : refuse tout changement de la société, de l'établissement, de l'origine, du motif, de la demande, du geste, de la référence et de la pièce ; la prise, puis la fermeture ou l'échéance, se posent une seule fois, dans cet ordre ; `nombre_pages` ne fait que croître, et seulement pendant que l'ouverture est ouverte ; `cachee_jusqu_au` ne se pose ou ne se prolonge que par un geste à deux.
  - `ouvertures_editeur_demande_du_proprietaire` : refuse une demande d'un compte qui n'est pas le propriétaire de la société au moment de la demande, et la prise d'une demande plus de sept jours après `demandee_le`.
- Index : (societe_id, demandee_le) pour « Assistance de PILIQI » et la fiche de la société ; partiel (fin_au_plus_tard_le) des seules ouvertures ouvertes, pour la tâche qui les ferme à leur terme ; partiel (demandee_le) des seules demandes en attente, pour la file « À traiter » (`developpement.md`, « Vitesse », « Espace de l'éditeur »).
- Le propriétaire voit chaque ouverture, sauf, tant que `cachee_jusqu_au` n'est pas passée, celle d'une réquisition dont l'autorité interdit de la montrer ; le cabinet lié et l'expert-comptable déclaré n'en voient aucune.
- Une ouverture de l'espace de la société n'ouvre aucun document d'un établissement ; une page d'un établissement exige une ouverture qui le nomme.
- La demande, la fermeture par le propriétaire et la prise portent chacune leur jeton (`actions_traitees_de_la_societe`, `actions_traitees_editeur`) ; le début, la fin et le nombre de pages lues s'inscrivent au journal d'audit de la société, auteur « L'éditeur ».

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'ouvertures_editeur' where not exists (select 1 from pg_constraint c where c.conrelid = 'ouvertures_editeur'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from ouvertures_editeur t join users r on r.id = t.demandee_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from ouvertures_editeur t join users r on r.id = t.fermee_par_compte where r.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.id from ouvertures_editeur t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Ouverture restée ouverte après son terme
select t.id from ouvertures_editeur t where t.statut = 'ouverte' and t.fin_au_plus_tard_le < now() - interval '1 hour';
```
